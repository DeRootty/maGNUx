# CD-20261220-051 — Notificación de eventos y vigilancia de descriptores

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-051.json) · [Base](https://github.com/DeRootty/maGNUx/commit/7279bb55aef0720a58b3e5670bc8a0a4d20d50e3)

20-12-2026. Se incorporan 2 páginas. El acumulado alcanza 429 de 501 (85,63 %). Quedan 72 pendientes.

## CD-20261220-051-01 — [epoll_ctl(2)](../epoll_ctl.md) · [Original roff](../original/epoll_ctl.2)

El borrador glosaba la baja del descriptor como «registrar», confundía la notificación única con una instantánea y mezclaba el cierre del descriptor de epoll con la retirada del descriptor vigilado. Se recuperaron los cuatro límites del período de procesamiento de EPOLLWAKEUP, la omisión silenciosa sin CAP_BLOCK_SUSPEND y su causa histórica. Se precisaron el fin de archivo tras consumir los datos, el rearme, la entrega a una o más instancias exclusivas y los cinco supuestos de EINVAL.

Se cotejaron los 11 apartados y los 2 bloques literales. En Fallos se conserva la denominación flags del original. La sinopsis expone event y la descripción sitúa los indicadores en su miembro events. En Linux 6.18.64 se registró un eventfd mediante select.epoll de Python 3.12. Con EPOLLIN y EPOLLONESHOT se observó una notificación, ninguna al repetir la consulta y una nueva tras el rearme con modify. Se leyó la suma 4 + 7 = 11 y se dio de baja el descriptor.

## CD-20261220-051-02 — [eventfd(2)](../eventfd.md) · [Original roff](../original/eventfd.2)

El borrador confundía FD_CLOEXEC con el acceso a una página web, el límite por proceso con un límite de procesamiento y la seguridad entre hilos con «seguridad de los panes». La explicación del ejemplo perdía la llamada a fork(). Se distinguieron contador ordinario y semáforo, escritura máxima y desbordamiento por KAIO, herencia de descriptores, límites EMFILE y ENFILE y las interfaces eventfd() y eventfd2(). Se recuperaron la ruta de fdinfo y la multiplexación de eventos.

Se cotejaron los 13 apartados y los 5 bloques literales. En Linux 6.18.64 con glibc 2.41, el ejemplo original compilado con GCC 14.2 (-std=gnu2x -Wall -Wextra) reprodujo 28 (0x1c) para 1 2 4 7 14. GCC avisó de la comparación entre size_t e int en el bucle del hijo (-Wsign-compare). Se conservó el código. Pruebas independientes con Python 3.12 verificaron lecturas de semáforo, EAGAIN al leer en vacío o superar el máximo en modo no bloqueante y EINVAL con búferes de siete bytes o al escribir el entero de 64 bits con todos los bits a uno.

Los 50 manifiestos anteriores contienen 427 páginas distintas. Ninguna se repite en este lote. Se conservaron los originales roff con sus comentarios, las atribuciones, las licencias y el historial de correcciones. El manifiesto recoge las secciones, los identificadores de blob de Git y las huellas SHA-256 del original, del borrador y de la traducción revisada. Quedan pendientes la revisión humana y la comprobación en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
