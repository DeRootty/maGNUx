# CD-20261219-038 — Migración NUMA y descriptores de PID

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-038.json) · [Base](https://github.com/DeRootty/maGNUx/commit/c4e7778f1d89ec790eeb6da0515ff07dbca2ea34)

19-12-2026. Dos páginas nuevas, 409 de 501 (81,64 %). Quedan 92 pendientes.

## CD-20261219-038-01 — [move_pages(2)](../move_pages.md) · [Original roff](../original/move_pages.2)

El borrador confundía páginas sin migrar con páginas no migratorias y desfiguraba el ID guardado y la escritura de páginas modificadas. Se precisan los permisos hasta Linux 4.12 y desde 4.13, la consulta con nodes nulo, los estados negativos por página, los errores de la llamada y el recuento positivo por causas no fatales desde Linux 4.17.

Se cotejaron los 10 apartados y los 2 bloques literales.

## CD-20261219-038-02 — [pidfd_open(2)](../pidfd_open.md) · [Original roff](../original/pidfd_open.2)

El borrador invertía la recomendación de usar clone con CLONE_PIDFD, confundía el grupo de hilos con uno de lectura y traducía incorrectamente la recogida del estado del hijo. Se recuperan las tres condiciones de estabilidad del PID, el uso recomendado de clone cuando falta alguna, los límites por proceso y del sistema, los eventos EPOLLIN y EPOLLHUP y la distinción entre disponibilidad señalada y lectura efectiva.

Se cotejaron los 11 apartados y los 4 bloques literales.

Se conserva la expresión «cpuset actual» sin atribuirla a un proceso concreto, cuestión que el original deja abierta. En pidfd_open se mantienen las grafías del original, que usa CLONE_PIDFD en la recomendación y CLONE_PID en el apartado de usos. También se conserva EPOLLIN en la explicación y POLLIN en el código.

Se contrastaron los dos ejemplos de pidfd_open descontando espacios y escapes de roff. Se conservaron los originales, comentarios, atribuciones y licencias. Los 37 manifiestos anteriores contienen 407 páginas distintas y ninguna coincide con estas dos. Quedan pendientes la revisión humana y las pruebas de ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
