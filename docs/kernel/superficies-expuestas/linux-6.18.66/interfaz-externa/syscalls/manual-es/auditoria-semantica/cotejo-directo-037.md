# CD-20261219-037 — Transferencias mediante splice(2)

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-037.json) · [Base](https://github.com/DeRootty/maGNUx/commit/f7ec4717a1bf2176c1a9ca835b152dbfc959bffb)

19-12-2026. Una página nueva, 407 de 501 (81,24 %). Quedan 94 pendientes.

## CD-20261219-037-01 — [splice(2)](../splice.md) · [Original roff](../original/splice.2)

El borrador perdía la aplicación de las reglas a la salida, la posibilidad de bloqueo con SPLICE_F_NONBLOCK y el significado de dos casos EINVAL. Convertía la recomendación de portabilidad en obligación.

Se distinguen la posición del fichero y el desplazamiento apuntado, el bloqueo de la tubería y el de los descriptores, los cinco casos EINVAL y ESPIPE. Se recupera el carácter recomendado de _FILE_OFFSET_BITS=64 en las condiciones indicadas.

Se cotejaron los 11 apartados de Linux man-pages 6.20, incluidas las tres variantes de entrada y sus equivalentes de salida, los cuatro indicadores, el final de entrada sin escritores, los errores, el cambio de Linux 2.6.31, los recuentos de referencias, el ejemplo y las referencias cruzadas. Los tres bloques se conservan íntegros. Se contrastó el ejemplo C con el roff descontando escapes y espacios.

Se conservaron el original, sus comentarios, las atribuciones, la licencia y el historial de corrección parcial. Los 36 manifiestos previos contienen 406 páginas distintas y ninguna corresponde a splice. El cotejo documental por asistente deja pendientes la revisión humana y las pruebas de ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
