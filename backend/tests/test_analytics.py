from datetime import date

import pytest

from mamoney.models import (
    Asset,
    AssetType,
    AssetValuation,
    ExpenseCategory,
    ExpensePayment,
    FixedExpense,
    Frequency,
    FxRate,
    IncomeEntry,
    IncomeSource,
    IncomeType,
    Liquidity,
)
from mamoney.services import analytics as an
from mamoney.services.fx import FxTable

TODAY = date(2026, 6, 15)


def _snapshot() -> an.Snapshot:
    assets = [
        Asset(
            id=1, name="Banco", type=AssetType.bank, currency="MXN", liquidity=Liquidity.immediate
        ),
        Asset(
            id=2,
            name="Broker USD",
            type=AssetType.investment,
            currency="USD",
            liquidity=Liquidity.short,
        ),
        Asset(
            id=3,
            name="Depa",
            type=AssetType.real_estate,
            currency="MXN",
            liquidity=Liquidity.illiquid,
        ),
        Asset(id=4, name="Hipoteca", type=AssetType.mortgage, currency="MXN", is_liability=True),
    ]
    valuations = {
        1: [AssetValuation(id=1, asset_id=1, date=date(2026, 1, 1), value=100_000)],
        2: [
            AssetValuation(id=2, asset_id=2, date=date(2026, 1, 1), value=10_000),
            AssetValuation(id=3, asset_id=2, date=date(2026, 6, 1), value=11_000),
        ],
        3: [AssetValuation(id=4, asset_id=3, date=date(2026, 1, 1), value=2_000_000)],
        4: [AssetValuation(id=5, asset_id=4, date=date(2026, 1, 1), value=1_000_000)],
    }
    sources = [
        IncomeSource(
            id=1,
            name="Sueldo",
            type=IncomeType.salary,
            frequency=Frequency.monthly,
            expected_amount=50_000,
        ),
        IncomeSource(
            id=2,
            name="Renta depa",
            type=IncomeType.rent,
            is_passive=True,
            frequency=Frequency.monthly,
            expected_amount=12_000,
            asset_id=3,
        ),
    ]
    entries = [
        IncomeEntry(
            id=i, source_id=1, date=date(2026, m, 1), gross_amount=55_000, tax_withheld=5_000
        )
        for i, m in enumerate(range(1, 7), start=1)
    ] + [IncomeEntry(id=100, source_id=2, date=date(2026, 6, 5), gross_amount=12_000)]
    expenses = [
        FixedExpense(
            id=1,
            name="Hipoteca",
            category=ExpenseCategory.housing,
            amount=15_000,
            frequency=Frequency.monthly,
            due_day=10,
            start_date=date(2025, 1, 1),
        ),
        FixedExpense(
            id=2,
            name="Luz",
            category=ExpenseCategory.utilities,
            amount=1_200,
            frequency=Frequency.bimonthly,
            due_day=20,
            start_date=date(2026, 2, 1),
        ),
        FixedExpense(
            id=3,
            name="Netflix",
            category=ExpenseCategory.subscriptions,
            amount=15,
            currency="USD",
            frequency=Frequency.monthly,
            due_day=1,
            start_date=date(2026, 1, 1),
        ),
    ]
    payments = [
        ExpensePayment(
            id=1,
            expense_id=1,
            due_date=date(2026, 6, 10),
            paid_date=date(2026, 6, 9),
            amount=15_000,
        )
    ]
    fx = FxTable([FxRate(currency="USD", date=date(2026, 1, 1), rate_to_base=20.0)], base="MXN")
    return an.Snapshot(assets, valuations, sources, entries, expenses, payments, fx, TODAY)


def test_net_worth_converts_currencies_and_subtracts_debt() -> None:
    nw = an.net_worth_at(_snapshot(), TODAY)
    assert nw["assets"] == 100_000 + 11_000 * 20 + 2_000_000
    assert nw["liabilities"] == 1_000_000
    assert nw["net_worth"] == nw["assets"] - 1_000_000


def test_net_worth_history_uses_valuations_in_time() -> None:
    history = an.net_worth_history(_snapshot(), months=6)
    first, last = history[0], history[-1]
    assert first["date"] == "2026-01-31"
    assert first["assets"] == 100_000 + 10_000 * 20 + 2_000_000
    assert last["date"] == TODAY.isoformat()


def test_summary_metrics() -> None:
    s = an.summary(_snapshot())
    fixed = 15_000 + 600 + 15 * 20
    assert s["monthly_fixed_expenses"] == fixed
    # Sueldo: 50 000 netos en cada mes completo (feb-may). Renta: un solo cobro este mes, sin
    # mes completo aún, así que se usa lo esperado (12 000), no 12 000 repartido en 6 meses.
    assert s["monthly_income"] == pytest.approx(50_000 + 12_000)
    assert s["passive_monthly_income"] == pytest.approx(12_000)
    assert s["passive_coverage_pct"] == pytest.approx(round(12_000 / fixed * 100, 2))
    assert s["liquid_assets"] == 100_000 + 220_000
    assert s["runway_months"] == pytest.approx(round(320_000 / fixed, 2))
    assert s["income_this_month"] == 62_000
    assert s["missing_rates"] == []


def test_missing_rate_is_reported_not_fatal() -> None:
    snap = _snapshot()
    snap.fx = FxTable([], base="MXN")
    s = an.summary(snap)
    assert s["missing_rates"] == ["USD"]


def test_upcoming_payment_statuses() -> None:
    rows = an.upcoming_payments(_snapshot(), days=30, past_days=15)
    by_key = {(r["name"], r["due_date"]): r["status"] for r in rows}
    assert by_key[("Hipoteca", "2026-06-10")] == "paid"
    assert by_key[("Netflix", "2026-06-01")] == "overdue"
    assert by_key[("Netflix", "2026-07-01")] == "pending"
    assert ("Luz", "2026-06-20") in by_key


def test_distribution_excludes_liabilities() -> None:
    dist = an.distribution(_snapshot())
    keys = {d["key"] for d in dist["by_type"]}
    assert "mortgage" not in keys
    assert dist["by_currency"][0]["key"] == "MXN"


def test_projection_compounds() -> None:
    points = an.projection(100_000, 1_000, 0, 2)
    assert points[-1]["value"] == 124_000
    grown = an.projection(100_000, 0, 10, 1)
    assert grown[-1]["value"] == pytest.approx(110_000, rel=1e-6)


def test_asset_performance_includes_linked_income() -> None:
    rows = {r["name"]: r for r in an.asset_performance(_snapshot())}
    assert rows["Depa"]["income_base"] == 12_000
    assert rows["Broker USD"]["gain_base"] == 20_000


# --- Gastos del mes, historial y resumen ----------------------------------------------------


def _with_spending() -> an.Snapshot:
    from mamoney.models import Spending, SpendingCategory

    snap = _snapshot()
    snap.spendings = [
        Spending(
            id=1,
            date=date(2026, 6, 3),
            amount=2_000,
            category=SpendingCategory.groceries,
            description="Súper",
        )
    ]
    return snap


def test_expense_month_joins_fixed_and_variable() -> None:
    month = an.expense_month(_with_spending(), {"groceries": 5_000}, 2026, 6)
    fixed = month["fixed"]
    # Hipoteca pagada (15,000), Luz por pagar el 20 (1,200), Netflix vencido (15 USD = 300).
    assert fixed["total"] == 16_500 and fixed["paid"] == 15_000 and fixed["pending"] == 1_500
    assert fixed["paid_count"] == 1 and fixed["overdue_count"] == 1
    assert month["variable"]["total"] == 2_000 and month["variable"]["used_pct"] == 40
    assert month["total"] == 18_500
    # Mayo: Hipoteca y Netflix programados (sin Luz, que es bimestral).
    assert month["previous_total"] == 15_300
    assert month["change_pct"] == pytest.approx(round((18_500 - 15_300) / 15_300 * 100, 2))
    kinds = {(c["kind"], c["category"]): c["value"] for c in month["by_category"]}
    assert kinds[("fixed", "housing")] == 15_000
    assert kinds[("variable", "groceries")] == 2_000
    assert month["by_category"][0]["category"] == "housing"  # de mayor a menor


def test_expense_history_respects_start_dates() -> None:
    history = {r["month"]: r for r in an.expense_history(_with_spending(), months=7)}
    assert history["2025-12"]["fixed"] == 15_000  # Netflix y Luz aún no empezaban
    assert history["2026-01"]["fixed"] == 15_300
    assert history["2026-02"]["fixed"] == 16_500  # primera Luz
    assert history["2026-06"]["variable"] == 2_000
    assert history["2026-06"]["total"] == 18_500


def test_summary_month_change_and_flow() -> None:
    s = an.summary(_with_spending())
    # Cierre de mayo: el broker valía 10,000 USD; hoy 11,000 USD (a 20 MXN).
    assert s["net_worth_change"] == 20_000
    assert s["net_worth_change_pct"] == pytest.approx(round(20_000 / 1_300_000 * 100, 2))
    flow = s["month_flow"]
    assert flow["income"] == 62_000 and flow["fixed_paid"] == 15_000
    assert flow["fixed_pending"] == 1_500 and flow["variable"] == 2_000
    assert flow["available"] == 62_000 - 15_000 - 2_000


def test_summary_without_previous_history_has_no_change() -> None:
    snap = _snapshot()
    for vals in snap.valuations.values():
        for v in vals:
            v.date = date(2026, 6, 1)
    assert an.summary(snap)["net_worth_change"] is None


def test_expense_endpoints(client) -> None:  # type: ignore[no-untyped-def]
    month = client.get("/api/analytics/expenses/month", params={"month": "2026-03"}).json()
    assert month["month"] == "2026-03" and month["total"] == 0
    assert len(client.get("/api/analytics/expenses/history").json()) == 12
    assert "month_flow" in client.get("/api/analytics/summary").json()


def _income_snap(sources: list[IncomeSource], entries: list[IncomeEntry]) -> an.Snapshot:
    fx = FxTable([FxRate(currency="USD", date=date(2026, 1, 1), rate_to_base=20.0)], base="MXN")
    return an.Snapshot([], {}, sources, entries, [], [], fx, date(2026, 11, 10))


def test_income_estimate_for_new_sources_uses_expected() -> None:
    sources = [
        IncomeSource(
            id=1,
            name="Sueldo",
            type=IncomeType.salary,
            frequency=Frequency.biweekly,
            expected_amount=4_580.55,
        ),
        IncomeSource(
            id=2,
            name="Aguinaldo",
            type=IncomeType.salary,
            frequency=Frequency.annual,
            expected_amount=1_731.31,
        ),
        IncomeSource(
            id=3,
            name="Dividendo",
            type=IncomeType.dividends,
            is_passive=True,
            currency="USD",
            frequency=Frequency.once,
            expected_amount=0.03,
        ),
    ]
    entries = [
        IncomeEntry(id=1, source_id=1, date=date(2026, 10, 14), gross_amount=2_801.19),
        IncomeEntry(id=2, source_id=1, date=date(2026, 10, 29), gross_amount=4_580.55),
        IncomeEntry(id=3, source_id=2, date=date(2026, 11, 9), gross_amount=1_731.31),
        IncomeEntry(id=4, source_id=3, date=date(2026, 9, 24), gross_amount=0.03),
    ]
    rows = {r["name"]: r for r in an.income_sources_summary(_income_snap(sources, entries))}
    # El sueldo empezó a medio octubre y noviembre no ha terminado: sin mes completo, lo esperado.
    assert rows["Sueldo"]["actual_monthly_base"] is None
    assert rows["Sueldo"]["monthly_estimate_base"] == pytest.approx(9_161.10)
    # Un aguinaldo cobrado hace un día no son 577 al mes: se usa 1/12 de lo esperado.
    assert rows["Aguinaldo"]["monthly_estimate_base"] == pytest.approx(144.28)
    # Un pago único no es ingreso mensual.
    assert rows["Dividendo"]["monthly_estimate_base"] == 0
    s = an.summary(_income_snap(sources, entries))
    assert s["monthly_income"] == pytest.approx(9_161.10 + 144.28)


def test_income_average_uses_complete_months_after_the_first() -> None:
    source = IncomeSource(
        id=1, name="Sueldo", type=IncomeType.salary, frequency=Frequency.monthly, expected_amount=1
    )
    entries = [
        IncomeEntry(id=1, source_id=1, date=date(2026, 7, 20), gross_amount=3_000),  # parcial
        IncomeEntry(id=2, source_id=1, date=date(2026, 8, 30), gross_amount=10_000),
        IncomeEntry(id=3, source_id=1, date=date(2026, 9, 30), gross_amount=10_000),
        IncomeEntry(id=4, source_id=1, date=date(2026, 10, 30), gross_amount=12_000),
        IncomeEntry(id=5, source_id=1, date=date(2026, 11, 5), gross_amount=99_999),  # en curso
    ]
    row = an.income_sources_summary(_income_snap([source], entries))[0]
    assert row["actual_monthly_base"] == pytest.approx((10_000 + 10_000 + 12_000) / 3)


def test_annual_income_with_a_year_of_history_is_averaged() -> None:
    source = IncomeSource(
        id=1, name="Bono", type=IncomeType.salary, frequency=Frequency.annual, expected_amount=1
    )
    entries = [
        IncomeEntry(id=1, source_id=1, date=date(2025, 6, 1), gross_amount=12_000),  # > 12 meses
        IncomeEntry(id=2, source_id=1, date=date(2026, 6, 1), gross_amount=24_000),
    ]
    row = an.income_sources_summary(_income_snap([source], entries))[0]
    assert row["actual_monthly_base"] == pytest.approx(2_000)


def test_inactive_expense_keeps_paid_history() -> None:
    """Desactivar un gasto no cambia el pasado: lo pagado sigue contando, lo demás desaparece."""
    snap = _with_spending()
    before = an.expense_month(snap, {}, 2026, 6)["fixed"]
    for e in snap.expenses:
        if e.name in ("Hipoteca", "Netflix"):
            e.active = False
    after = an.expense_month(snap, {}, 2026, 6)["fixed"]
    names = {r["name"]: r["status"] for r in after["items"]}
    # Hipoteca se pagó en junio: sigue ahí. Netflix (vencido, sin pagar) ya no se cobra.
    assert names == {"Hipoteca": "paid", "Luz": "pending"}
    assert after["paid"] == before["paid"] == 15_000
    assert after["total"] == before["total"] - 300
