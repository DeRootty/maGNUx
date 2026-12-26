# CD-20261218-031 — Afinidad de CPU, sellos de archivo, relojes y espera de eventos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-031.json) · [Base](https://github.com/DeRootty/maGNUx/commit/f8c497e5ad435ddc186f2c7de7782de127bb98a7)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 386 de 501 (77,05 %). Quedan 115 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los treinta manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-031-01 | [sched_setaffinity](../sched_setaffinity.md) · [roff](../original/sched_setaffinity.2) | El borrador perdía la aplicación silenciosa de las restricciones y confundía el espacio de nombres de usuario con el espacio de usuario. | Se precisan la máscara efectiva, los permisos, el retorno de la llamada directa y el tratamiento de máscaras grandes. | 11 / 6 |
| CD-20261218-031-02 | [F_GET_SEALS](../F_GET_SEALS.md) · [roff](../original/F_GET_SEALS.2const) | Se traducía seals como «focas» y se perdía la condición de escritura de los mapeos compartidos en EBUSY. | Se aclaran la irreversibilidad, el alcance por inodo y la diferencia entre F_SEAL_WRITE y F_SEAL_FUTURE_WRITE. | 9 / 2 |
| CD-20261218-031-03 | [clock_nanosleep](../clock_nanosleep.md) · [roff](../original/clock_nanosleep.2) | La directiva de inclusión estaba dañada y el borrador confundía tiempo restante con tiempo «sin permiso». | Se restaura la cabecera y se distinguen los plazos, los códigos positivos de error y el tratamiento de remain. | 10 / 2 |
| CD-20261218-031-04 | [epoll_wait](../epoll_wait.md) · [roff](../original/epoll_wait.2) | La repetición «lista lista lista» ocultaba la distinción entre descriptores vigilados y preparados. La explicación de EINTR estaba truncada. | Se aclaran ambas listas, la sustitución atómica de la máscara de señales, las unidades de espera y las condiciones de interrupción. | 11 / 4 |

## Reservas sobre la fuente

En clock_nanosleep se restauró `#include <time.h>` desde el roff fuera de los bloques literales. GCC aceptó una comprobación de la firma con `_POSIX_C_SOURCE=200112L` y el ejemplo de sched_setaffinity pasó `gcc -Wall -Wextra -fsyntax-only`. No se ejecutaron los programas. La descripción de CLOCK_PROCESS_CPUTIME_ID como ajustable y la preferencia por isolcpus frente al ajuste manual se atribuyen al manual, sin comprobarlas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
