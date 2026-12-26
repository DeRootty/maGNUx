# CD-20261218-026 — Intercambio, contabilidad de procesos, memoria secreta y atributos de inodos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-026.json) · [Base](https://github.com/DeRootty/maGNUx/commit/bfd394b8353d97391b1f0adb20a7c55e0e7deeb0)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 366 de 501 (73,05 %). Quedan 135 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los veinticinco manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-026-01 | [swapon](../swapon.md) · [roff](../original/swapon.2) | TRIM aparecía como «trío» y la asignación cíclica como «forma redonda». | Se restituye el descarte antes de reutilizar las páginas, el orden de prioridad y el reparto en caso de empate. | 10 / 3 |
| CD-20261218-026-02 | [acct](../acct.md) · [roff](../original/acct.2) | El borrador confundía los procesos que nunca terminan con procesos «no de determinación» y las macros con análisis de imágenes. | Se precisa cuándo se añade el registro, qué procesos quedan fuera y qué requisitos corresponden a glibc y al núcleo. | 10 / 3 |
| CD-20261218-026-03 | [memfd_secret](../memfd_secret.md) · [roff](../original/memfd_secret.2) | Se había perdido la asignación al producirse fallos de página y resultaban ininteligibles el cierre al ejecutar y la exclusión de get_user_pages. | Se precisan el ciclo de vida del descriptor, la asignación bajo demanda y los límites de las protecciones. | 10 / 2 |
| CD-20261218-026-04 | [FS_IOC_SETFLAGS](../FS_IOC_SETFLAGS.md) · [roff](../original/FS_IOC_SETFLAGS.2const) | El diario se traducía como publicación, la asignación de bloques como bloqueo y la recuperación de archivos como delegación. | Se restituyen las 14 letras, las operaciones, los requisitos de capacidad y las excepciones de herencia. | 6 / 3 |

## Reservas sobre la fuente

En swapon se conserva la referencia a dos entradas reservadas por CONFIG_MIGRATION junto con la reducción de tres desde Linux 5.19. En memfd_secret el original utiliza `secretmem_enable=1` en errores y `secretmem.enable=y` en historia. Se conservan ambas grafías sin dar por comprobada su equivalencia.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
