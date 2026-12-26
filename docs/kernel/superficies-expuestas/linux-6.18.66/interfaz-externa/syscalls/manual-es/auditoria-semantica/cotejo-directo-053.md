# CD-20261220-053 — Grupos, marcas y notificaciones de acceso con fanotify

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-053.json) · [Base](https://github.com/DeRootty/maGNUx/commit/e7ef7f6a9fc90bb261980375deec679bf1d211b4)

20-12-2026. Se incorporan 2 páginas. El acumulado alcanza 432 de 501 (86,23 %). Quedan 69 pendientes.

## CD-20261220-053-01 — [fanotify_init(2)](../fanotify_init.md) · [Original roff](../original/fanotify_init.2)

El borrador sustituía operadores OR por fragmentos de texto en las dos máscaras compuestas, confundía el modo no bloqueante con el bloqueo y perdía la condición que determina si se comunica un evento de un archivo desvinculado todavía abierto. Se restituyeron ambas máscaras, las clases y su orden de entrega. Se separaron el descriptor de cola y los de los eventos, los identificadores de archivo y los descriptores, la información del padre y del objeto hijo y los límites sin CAP_SYS_ADMIN.

Se cotejaron los 11 apartados y los 2 bloques literales. La explicación sobre los líderes de grupo en FAN_REPORT_PIDFD se conserva como afirmación de esta página. La entrada CLONE_PIDFD de [clone(2)](../clone.md) documenta descriptores para hilos concretos desde Linux 6.9. Esa diferencia entre textos no demuestra que fanotify admita combinar FAN_REPORT_TID y FAN_REPORT_PIDFD.

## CD-20261220-053-02 — [fanotify_mark(2)](../fanotify_mark.md) · [Original roff](../original/fanotify_mark.2)

La traducción decía que mask debía ser «inevitable», rompía tres expresiones de OR y confundía no fijar un inodo en caché con no introducirlo en ella. Se perdía el efecto de añadir una máscara de exclusión a un directorio. Se restituyeron la máscara no vacía, los indicadores de exclusión, las reglas de persistencia y expulsión, el alcance sobre hijos inmediatos y los requisitos de eventos de montaje y permiso. Se diferenciaron la ejecución directa y la lectura por un intérprete, los tres casos EEXIST y los supuestos de EXDEV.

Se cotejaron los 11 apartados y los 4 bloques literales. El roff escribe FAN_MARK_EVICATBLE una vez en la descripción de FAN_MARK_EVICTABLE. La traducción remite al indicador del encabezado sin presentar la errata como una constante distinta. Se conservan las referencias originales a readdir(3) en Descripción y a readdir(2) en Fallos.

Los 52 manifiestos anteriores contienen 430 páginas distintas. Ninguna se repite en este lote. Se conservaron los originales roff con sus comentarios, las atribuciones, las licencias y el historial de correcciones. El manifiesto recoge las secciones, los identificadores de blob de Git y las huellas SHA-256 del original, del borrador y de la traducción revisada. Quedan pendientes la revisión humana y la comprobación en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
