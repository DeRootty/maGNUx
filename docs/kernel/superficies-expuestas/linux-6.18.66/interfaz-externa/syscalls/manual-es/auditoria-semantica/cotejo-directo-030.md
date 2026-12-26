# CD-20261218-030 — Capacidades, planificación de hilos y memoria de procesos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-030.json) · [Base](https://github.com/DeRootty/maGNUx/commit/dbba9d82b5a548c0bbe9452847ea690a2e604ed1)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 382 de 501 (76,25 %). Quedan 119 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los veintinueve manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-030-01 | [capget](../capget.md) · [roff](../original/capget.2) | El texto truncaba el requisito de CAP_SETPCAP y confundía el conjunto límite con un «conjunto de atado». | Se separan los casos con y sin capacidades del VFS y se recuperan las condiciones de EPERM para el conjunto heredable. | 9 / 3 |
| CD-20261218-030-02 | [sched_setscheduler](../sched_setscheduler.md) · [roff](../original/sched_setscheduler.2) | El borrador traducía round-robin como «rotulación» y omitía que el identificador de usuario de Solaris podía ser el guardado. | Se aclaran las políticas, sus prioridades, la selección del hilo y la diferencia entre el retorno de Linux y el previsto por POSIX. | 12 / 3 |
| CD-20261218-030-03 | [process_vm_readv](../process_vm_readv.md) · [roff](../original/process_vm_readv.2) | El borrador confundía las macros de glibc con análisis de imágenes y dejaba en inglés parte de la comprobación de acceso. | Se aclaran la dirección de cada transferencia, la validación diferida de la memoria remota y la posible división de un elemento por páginas. | 11 / 4 |
| CD-20261218-030-04 | [process_madvise](../process_madvise.md) · [roff](../original/process_madvise.2) | El borrador describía una solicitud de asesoramiento a otro proceso y llamaba «bytes aconsejados» al resultado. | Se identifica al núcleo como destinatario de las indicaciones y se precisan el alcance por versión, la comprobación de permisos y la aplicación parcial. | 9 / 2 |

## Reservas sobre la fuente

En process_madvise se corrige la referencia `process_vm_write(2)` a `process_vm_writev(2)` según el nombre y la sinopsis de process_vm_readv. En esta última se conserva la precisión de la edición cotejada sobre transferencias parciales dentro de un elemento remoto que abarca varias páginas. El ejemplo pasó `gcc -Wall -Wextra -fsyntax-only` sin ejecutarse.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
