# Changelog

Todos los cambios relevantes de Mamoney se documentan aquí.
El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el proyecto usa
[versionado semántico](https://semver.org/lang/es/).

## [Unreleased]

## [0.7.2] - 2026-12-16

### Cambiado

- Los **gastos fijos terminados** (con fecha de fin o desactivados) ya no aparecen en "Todos los
  gastos fijos". La casilla «Mostrar terminados» los vuelve a enseñar; su historial sigue contando
  en "Este mes" e "Historial".

## [0.7.1] - 2026-12-16

### Corregido

- **Historial de gastos fijos**: desactivar un gasto ya no lo borra de los meses pasados; lo que
  pagaste sigue contando en su mes y solo dejan de generarse pagos nuevos.

### Agregado

- Botón **Terminar** en cada gasto fijo: deja de generar pagos desde hoy y conserva el historial.
- Al **eliminar** un gasto fijo, el aviso dice cuántos pagos registrados se borrarán y sugiere
  «Terminar» en su lugar.

## [0.7.0] - 2026-11-14

### Agregado

- **Ordenar, buscar y filtrar listas** en Bienes, Gastos (fijos y movimientos), Inversiones
  (posiciones y operaciones) e Ingresos (fuentes y cobros):
  - en el escritorio se ordena tocando el encabezado de la columna; en el teléfono, con el
    selector "Ordenar por";
  - la búsqueda ignora acentos y mayúsculas;
  - filtros por tipo, categoría, operación o fuente;
  - el orden y el filtro se recuerdan en cada dispositivo.

## [0.6.0] - 2026-11-11

### Cambiado

- **Diseño en el teléfono**:
  - barra inferior con nombres cortos que ya no se enciman (Inicio, Bienes, Invers.…);
  - encabezado y títulos más compactos;
  - alertas plegables ("Ver todas");
  - mosaicos más compactos;
  - Patrimonio, gastos fijos y operaciones como tarjetas en lugar de tablas anchas;
  - los formularios se abren como hoja desde abajo.
  Todo cabe sin desplazamiento lateral desde 320 px de ancho.

### Corregido

- En el iPhone, Safari ya no hace zoom al tocar un campo de texto.

- **Ingreso mensual subestimado**: cada fuente se promediaba desde el primer cobro de *cualquier*
  fuente y contando el mes en curso, así que un sueldo que empezó hace poco salía muy por debajo
  (p. ej. $2,460 en lugar de $9,161). Ahora cada fuente usa sus meses completos; si aún no tiene
  uno, se proyecta con lo esperado.
- Un **aguinaldo** u otro ingreso anual recién cobrado ya no se reparte en pocos meses (salía como
  $577/mes en lugar de $144); se usa 1/12 hasta tener un año de historia. Los **pagos únicos** ya
  no cuentan como ingreso mensual.
- **Gasto variable mensual subestimado**: el primer mes contaba como mes completo aunque empezaras
  a registrar el día 29. Ahora es el ritmo diario de los últimos 3 meses llevado a un mes; con
  poca historia, Resumen indica de cuántos días sale.
- Con eso se corrigen el flujo libre, la tasa de ahorro, la cobertura pasiva, la concentración de
  ingresos, la proyección y el ritmo de las metas, que dependen de esos promedios.

## [0.5.0] - 2026-11-07

### Añadido

- **Respaldos automáticos diarios** en `backupsuto` (se guardan los últimos 14). Ajustes →
  Respaldo muestra cuándo fue el último.
- **Alerta de valores desactualizados**: avisa cuando una cuenta, bien o deuda que capturas a
  mano lleva más de 30 días sin actualizar su valor. El plazo se cambia en Ajustes → Alertas.
  En Patrimonio esos valores se marcan "hace N días".
- **Mamoney como app en el iPhone**: desde Safari, Compartir → Agregar a pantalla de inicio. Se
  abre a pantalla completa, con su propio ícono.

### Corregido

- No se encontraban criptos cuyo símbolo coincide con acciones (p. ej. **BAT**, Basic Attention
  Token): la búsqueda ahora también busca el par en dólares (`BAT-USD`) y pone primero las
  coincidencias exactas.
- Se borran las carpetas que dejaban las actualizaciones anteriores.

## [0.4.1] - 2026-11-02

### Corregido

- Al actualizar desde el icono de la bandeja, Mamoney podía quedarse abierto sin servidor y la
  actualización se cancelaba. Ahora el proceso siempre termina al cerrarse.
  Además, si eso llegara a pasar, el actualizador cierra ese proceso sin servidor y continúa en
  lugar de cancelar.

## [0.4.0] - 2026-11-02

### Añadido

- **Operaciones en MXN** (Inversiones): precio y comisión de una acción, ETF o cripto en dólares se
  pueden capturar en pesos. Mamoney propone el tipo de cambio del día y puedes usar el de tu
  bróker. Cada posición muestra su **ganancia en MXN**, que incluye el efecto del tipo de cambio
  (lo que pagaste en pesos contra lo que vale hoy en pesos).
- **Gastos → Este mes**, nueva vista principal: gasto total del mes contra el anterior, fijos
  pagados y por pagar, variables contra presupuesto, categorías de fijos y variables juntas, los
  pagos fijos del mes y un **historial de 12 meses**. Se puede revisar cualquier mes anterior.
- **Gastos → Fijos**: avance de lo pagado en el mes y opción **Ocultar pagados** en el
  calendario.
- **Resumen** renovado:
  - cambio del patrimonio en el mes;
  - tarjeta **Este mes** con ingreso, lo ya gastado y lo que queda;
  - **composición** del patrimonio;
  - tarjetas de **inversiones** (valor y ganancia) y de **gasto variable** contra presupuesto.

### Cambiado

- El costo y la ganancia en MXN de Inversiones usan el tipo de cambio de la fecha de cada
  operación, no el de hoy.

### Corregido

- Los botones de opción dentro de un formulario (Compra/Venta, moneda) ya no envían el formulario
  al tocarlos.

## [0.3.3] - 2026-10-31

### Corregido

- Una meta ligada a un activo con menos de un mes de historial aparecía como "Atrasada" aunque
  fuera bien. Ahora queda "En curso" hasta tener un mes de datos, y con menos de 6 meses el ritmo
  se calcula desde el primer valor del activo.

## [0.3.2] - 2026-10-31

### Corregido

- Los campos de monto de metas, presupuesto y proyección rechazaban cantidades que no fueran
  múltiplos de 100 (p. ej. 5000 en una meta), y los de porcentaje las que tenían más de un
  decimal. Ahora aceptan cualquier cantidad.

## [0.3.1] - 2026-10-30

### Corregido

- Tras actualizar, Mamoney podía quedarse sin abrir: la ventana (WebView2) se colgaba al arrancar
  mientras el WebView2 de la versión anterior seguía cerrándose, y con ella el servidor. Ahora
  Mamoney usa su propia carpeta de WebView2, el actualizador espera a que la anterior se libere y
  comprueba que la versión nueva responda; si no, la reinicia una vez.

## [0.3.0] - 2026-10-30

### Añadido

- **Gastos variables y presupuesto** (Gastos → Variables y presupuesto): gastos por categoría,
  límite mensual por categoría con avance, alerta y proyección al cierre del mes. El flujo libre y
  la tasa de ahorro ya descuentan tu gasto variable promedio.
- **Importación de estados de cuenta** OFX y CSV de cualquier banco (incluidos los de columnas
  Cargo/Abono y coma decimal): vista previa, categoría sugerida que aprende de lo que ya
  categorizaste, detección de duplicados y opción para tarjetas de crédito.
- **Metas de ahorro** ligadas a un activo o con monto manual: avance, ahorro mensual necesario,
  fecha estimada a tu ritmo y estado (a tiempo, atrasada, vencida).
- **Alertas** en Resumen y en la bandeja: pagos por vencer o vencidos, presupuesto excedido y metas
  atrasadas; cada una se avisa una sola vez. Se configuran en Ajustes → Alertas.
- Registro de accesos remotos con la cuenta y el dispositivo de Tailscale.

### Corregido

- Rendimiento por activo: en cuentas con posiciones, el dinero nuevo ya no cuenta como ganancia.
- La exportación JSON incluye todas las tablas; antes omitía las inversiones.
- La búsqueda de símbolos muestra solo EE. UU. y cripto en dólares.

## [0.2.6] - 2026-10-26

### Añadido

- Inversiones → **Agregar saldo**: registra cuántos títulos tienes (p. ej. 0.05 BTC) sin capturar
  compras ni ventas; el precio se mantiene actualizado. El costo es opcional (si falta, se usa el
  precio de mercado de esa fecha) y el botón **Saldo** de cada posición permite corregirlo después.

## [0.2.5] - 2026-10-25

### Añadido

- Inversiones: cuentas con posiciones de acciones, ETFs de EE. UU. y cripto. Compras y ventas con
  costo promedio, ganancia realizada y no realizada, precios de Yahoo Finance (respaldo Coinbase
  para cripto) cada 30 min y valuación automática de la cuenta (mensual e histórica).

### Corregido

- Las migraciones desactivan las llaves foráneas: reconstruir una tabla podía borrar en cascada
  las valuaciones. Prueba que migra una base con datos.
- Los estilos de campos y botones permiten utilidades de Tailwind (p. ej. iconos dentro de campos).
- Tras actualizar, el navegador ya no muestra la versión anterior: `index.html` se sirve sin caché.
- En el teléfono, las posiciones se muestran como tarjetas con valor y ganancia a la vista.

## [0.2.4] - 2026-10-25

### Corregido

- El acceso desde otros dispositivos por Tailscale respondía "Acceso solo desde este equipo o tu
  tailnet". Uvicorn confiaba en la cabecera `X-Forwarded-For` de `tailscale serve` y cambiaba la
  IP del cliente; ahora Mamoney usa la conexión real y te identifica con tu cuenta de Tailscale.
- Prueba con un Uvicorn real para que este caso no vuelva a pasar inadvertido.

## [0.2.3] - 2026-10-25

### Añadido

- Ajustes → Acceso remoto: botón para publicar y retirar Mamoney en Tailscale con un clic, con la
  dirección para otros dispositivos, código QR para el teléfono y opción de permitir solo tu
  cuenta. Si Tailscale necesita una autorización (HTTPS o Serve), muestra el enlace para darla.

### Corregido

- En pantallas de teléfono, algunas tarjetas eran más anchas que la pantalla y se cortaban.

## [0.2.2] - 2026-10-25

> La versión 0.2.1 no llegó a publicarse: su verificación del ejecutable se quedó colgada en el
> CI. Todos sus cambios están incluidos aquí.

### Corregido

- Mamoney.exe no abría al descargarlo con el navegador: Windows marca los archivos del `.zip`
  como "descargados de internet" y .NET se negaba a cargar los componentes de la ventana. Ahora la
  app quita esa marca de sus propios archivos al arrancar.

### Añadido

- Si la ventana nativa no puede abrirse (por ejemplo, sin WebView2), Mamoney sigue en la bandeja y
  abre el dashboard en el navegador en lugar de cerrarse.
- Registro en `%APPDATA%\Mamoney\mamoney.log` y aviso claro si la app no puede iniciar.
- Abrir Mamoney cuando ya está en ejecución muestra el dashboard existente en lugar de duplicarlo.
- El CI y el flujo de Release prueban el ejecutable con sus archivos marcados como descargados
  (`scripts/test-exe.ps1`), con tiempos límite y diagnóstico de hilos.
- Con la revisión automática desactivada, Mamoney ya no consulta GitHub al abrir el dashboard;
  solo al pulsar "Buscar ahora".

## [0.2.0] - 2026-10-24

> Esta es la primera versión con actualizador: instálala a mano una vez; las siguientes se
> instalan solas desde Mamoney.

### Añadido

- Actualizaciones desde GitHub Releases: revisión al arrancar y cada 6 h, aviso en el dashboard y en
  la bandeja, e instalación con un clic que verifica el SHA-256, respalda la base de datos y restaura
  la versión anterior si algo falla.
- Ajustes → Actualizaciones: versión instalada, búsqueda manual y opción para desactivar la revisión.

### Corregido

- Las notas de cada release ahora incluyen la sección correspondiente del CHANGELOG.
- El ejecutable incluye los metadatos del paquete para reportar su versión correctamente.

## [0.1.0] - 2026-10-24

### Añadido

- Patrimonio: activos y deudas con historial de valuaciones, liquidez y distribución por tipo, moneda y liquidez.
- Ingresos: fuentes activas y pasivas de cualquier tipo, cobros con impuestos retenidos y gráfica mensual por fuente.
- Gastos fijos con frecuencias semanal, quincenal, mensual, bimestral, trimestral, semestral y anual;
  calendario de vencimientos y control de pagos.
- Análisis: cobertura con ingreso pasivo, colchón de liquidez, deuda/activos, concentración de ingresos,
  rendimiento por activo y proyección de patrimonio.
- Multimoneda con base en MXN y actualización automática de tipos de cambio (Frankfurter/BCE).
- App de escritorio para Windows con ventana nativa, icono en la bandeja e inicio con Windows.
- Acceso remoto vía `tailscale serve` con verificación de identidad, lista de usuarios permitidos y PIN.
- Respaldo de la base de datos y exportación/importación JSON.
- CI/CD con GitHub Actions: pruebas en Ubuntu y Windows, prueba de humo y publicación automática de versiones.

[Unreleased]: https://github.com/ahiram1701/Mamoney/compare/v0.7.2...HEAD
[0.7.2]: https://github.com/ahiram1701/Mamoney/compare/v0.7.1...v0.7.2
[0.7.1]: https://github.com/ahiram1701/Mamoney/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/ahiram1701/Mamoney/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/ahiram1701/Mamoney/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/ahiram1701/Mamoney/compare/v0.4.1...v0.5.0
[0.4.1]: https://github.com/ahiram1701/Mamoney/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/ahiram1701/Mamoney/compare/v0.3.3...v0.4.0
[0.3.3]: https://github.com/ahiram1701/Mamoney/compare/v0.3.2...v0.3.3
[0.3.2]: https://github.com/ahiram1701/Mamoney/compare/v0.3.1...v0.3.2
[0.3.1]: https://github.com/ahiram1701/Mamoney/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/ahiram1701/Mamoney/compare/v0.2.6...v0.3.0
[0.2.6]: https://github.com/ahiram1701/Mamoney/compare/v0.2.5...v0.2.6
[0.2.5]: https://github.com/ahiram1701/Mamoney/compare/v0.2.4...v0.2.5
[0.2.4]: https://github.com/ahiram1701/Mamoney/compare/v0.2.3...v0.2.4
[0.2.3]: https://github.com/ahiram1701/Mamoney/compare/v0.2.2...v0.2.3
[0.2.2]: https://github.com/ahiram1701/Mamoney/compare/v0.2.0...v0.2.2
[0.2.0]: https://github.com/ahiram1701/Mamoney/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/ahiram1701/Mamoney/releases/tag/v0.1.0
