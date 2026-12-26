# CD-20261221-088 — Envío de mensajes mediante sockets

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-088.json) · [Base](https://github.com/DeRootty/maGNUx/commit/6f60045b8c0c608c3c668caf9b18e96760bc2e37)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 470 de 501 (93,81 %). Quedan 31 pendientes.

## CD-20261221-088-01 — [send(2)](../send.md) · [Original roff](../original/send.2)

El borrador invertía la condición de bloqueo del búfer de envío, confundía la atomicidad con «atópicamente», y no distinguía correctamente un socket orientado a conexión de uno que está conectado. Deformaba la función de la capa de enlace, el encaminamiento, la granularidad por llamada de MSG_MORE, el establecimiento de conexión Fast Open, la E/S vectorial, el tamaño del búfer de control, el ámbito de SIGPIPE y varios errores.

Se restituyeron las tres interfaces, las equivalencias de send, el direccionamiento y tamaños, los ocho indicadores, el alcance por llamada frente a la descripción de archivo abierto, las condiciones de envío atómico, los siete miembros de msghdr, los datos auxiliares y el retorno sin garantía implícita de entrega. Se cotejaron las dieciocho entradas de error, incluyendo los dos casos de EAGAIN y los dos de EACCES, los tipos POSIX/glibc, las versiones históricas y referencias. Se conservaron los cinco bloques literales.

Se conserva la formulación inicial de send() para un socket conectado, y la descripción específica de MSG_FASTOPEN con su connect() implícito, sin sustituir el texto por una inferencia de implementación. La sinopsis usa la notación de tamaño anticipado de los parámetros del manual; se conserva literalmente y no se afirma que sea una declaración portable compilable. Los comentarios del roff no se modificaron.

Se cotejaron los trece apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), dos subsecciones y cinco bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `a081fe8952525fc1c331f3af26ca3877404dfc0f` | `e94809fae5e60c5cf288b232ab3f76c64b1beb920b5fd55d444ea74e270ec508` |
| Traducción anterior | `704b2ec271254a9c74effc557920367cf70b2b4f` | `1557f031ea2002a8a87e0c134df0541b290ad9edbdab975d608cb4df451b912d` |
| Traducción revisada | `87873f17a7ac61da0c943a920c412d74ab42d2e5` | `be6e149006e4450189f364e495cd21876b8bca97db6be91c3d73e7bb5a4c8b4e` |

Se contrastaron los 87 manifiestos anteriores: sus 469 entradas corresponden a páginas únicas y ninguna corresponde a send(2). Se conservaron el original roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
