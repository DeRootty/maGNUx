# CD-20261220-046 — Ajuste del reloj del núcleo y estados de NTP

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-046.json) · [Base](https://github.com/DeRootty/maGNUx/commit/c7612342476033a0d6f64093fd6845fb863a4f73)

20-12-2026. Se incorpora una página. El acumulado alcanza 422 de 501 (84,23 %). Quedan 79 pendientes.

## CD-20261220-046-01 — [adjtimex(2)](../adjtimex.md) · [Original roff](../original/adjtimex.2)

El borrador traducía tick como «garrapata», confundía los bits modificables con bits «estables» y perdía el requisito de escritura de EFAULT. También confundía la conexión en caliente con la velocidad del dispositivo. Se aclararon la escala de frecuencia, la resolución, los segundos intercalares, las cuatro condiciones de TIME_ERROR y la capacidad CAP_SYS_TIME. Se separaron el estado del reloj y el fallo de la llamada, y se precisaron los equivalentes MOD_ de la función de biblioteca.

Se cotejaron los 10 apartados y los 6 bloques literales. Se mantienen las cifras distintas de ADJ_FREQUENCY y del EINVAL histórico. En ADJ_SETOFFSET el roff menciona buf.status y ADJ_NANO, combinación que se reproduce tal como figura en la fuente y que conviene contrastar antes de programar.

Los 45 manifiestos anteriores contienen 421 páginas distintas. Ninguna se repite en este lote. Se conservaron los originales roff con sus comentarios, las atribuciones, las licencias y el historial de correcciones. El manifiesto recoge las secciones, los identificadores de blob de Git y las huellas SHA-256 del original, del borrador y de la traducción revisada. Quedan pendientes la revisión humana y la comprobación en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
