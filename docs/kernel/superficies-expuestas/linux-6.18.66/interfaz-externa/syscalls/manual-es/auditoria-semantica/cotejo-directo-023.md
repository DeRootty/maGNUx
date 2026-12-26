# CD-20261218-023 — Montajes, terminales, señales y creación de procesos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-023.json) · [Base](https://github.com/DeRootty/maGNUx/commit/d16a16fa7ac5c015cb02548dd4e024d12f814731)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 354 de 501 (70,66 %). Quedan 147 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los veintidós manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-023-01 | [fsmount](../fsmount.md) · [roff](../original/fsmount.2) | Se perdían la limitación de una llamada por contexto y el desmontaje diferido. El cierre al ejecutar se traducía como acceso a una página web. | Se restablecen los estados del contexto, la vigencia de las referencias abiertas y las reglas de flags y attr_flags. | 10 / 3 |
| CD-20261218-023-02 | [TCSETS](../TCSETS.md) · [roff](../original/TCSETS.2const) | El formato de los punteros estaba dañado y el vaciado del búfer de salida resultaba confuso. | Se distinguen la espera de transmisión y el descarte de entrada, las tres estructuras y el uso de BOTHER. | 10 / 7 |
| CD-20261218-023-03 | [signal](../signal.md) · [roff](../original/signal.2) | Faltaba la advertencia sobre un posible bucle infinito y se omitía que las macros pertinentes están definidas por defecto. | Se recuperan la advertencia y sus condiciones, la portabilidad y la distinción entre la llamada del núcleo y el envoltorio de glibc. | 11 / 6 |
| CD-20261218-023-04 | [vfork](../vfork.md) · [roff](../original/vfork.2) | El texto perdía la alternativa entre reserva y sobreasignación de memoria y confundía vaciar con desactivar los búferes de stdio. | Se recuperan la suspensión del hilo invocante, la memoria compartida, las restricciones del hijo, las diferencias entre bibliotecas y las advertencias históricas. | 10 / 4 |

## Reservas sobre la fuente

Se conserva la distinción entre el comportamiento histórico de BSD y System V y el de Linux. En vfork se mantiene la referencia del original a _exit(3). Los ejemplos de fsmount y TCSETS se cotejaron como texto, sin compilarlos ni ejecutarlos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
