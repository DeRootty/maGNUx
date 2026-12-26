# CD-20261221-095 — Descriptor de archivo para aceptar señales

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-095.json) · [Base](https://github.com/DeRootty/maGNUx/commit/721668e633a91817f47201403491e7b1818b87d0)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 477 de 501 (95,21 %). Quedan 24 pendientes.

## CD-20261221-095-01 — [signalfd(2)](../signalfd.md) · [Original roff](../original/signalfd.2)

El borrador deformaba la asociación de un conjunto de señales al descriptor, close-on-exec, el bloqueo y las condiciones de lectura, la multiplexación de descriptores, la transferencia por sockets UNIX, los límites por proceso y por sistema y la distinción entre llamada al sistema y función envoltorio. Había dos frases truncadas: el retorno de read (total de bytes leídos) y la lectura única de cada ocurrencia cuando la señal figura en varias máscaras. Las limitaciones relativas a señales síncronas y programas auxiliares eran imprecisas. La sección epoll ya había sido corregida durante el cribado parcial.

Se restituyeron las condiciones de fd igual y distinto de -1, la máscara y las señales SIGKILL/SIGSTOP ignoradas, los dos indicadores combinables por OR bit a bit y sus versiones, la diferencia entre descripción de archivo abierto y descriptor, el tamaño mínimo de búfer, el retorno, el consumo y bloqueo de señales, EAGAIN y la disponibilidad para lectura. Se cotejaron los campos y tipos de signalfd_siginfo, la vigencia de los campos según ssi_code, la semántica de fork, transferencia, execve, hilos y epoll (cuya rectificación anterior se conservó íntegra), el retorno y las siete entradas de errores, las dos llamadas al sistema y sizemask frente al envoltorio glibc, las versiones históricas, las limitaciones de señales síncronas, el desbloqueo antes de execve y la alternativa con manejador tradicional, el fallo histórico, los ejemplos y las referencias.

Se conserva el bloque ilustrativo de signalfd_siginfo tal como está en la fuente: el comentario de ssi_tid no cierra con */ y pad[X] no define un tamaño concreto. Por tanto no se presenta como definición C compilable ni como descripción exhaustiva de la ABI del núcleo. Se preservan en el roff los comentarios históricos sobre ssi_trapno, ssi_addr_lsb, sizemask, glibc 2.7 y la corrección incluida en Linux 2.6.24.5; no se transforman en afirmaciones normativas adicionales. No se compiló ni ejecutó el ejemplo.

Se cotejaron los trece apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), nueve subsecciones y cinco bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `2e1222bde23d01b3b821652b81c3412aabbd20f0` | `48187dadc19bddca815628f56ba6ec594a17ed45cc7090e20360faa47c0a41cc` |
| Traducción anterior | `c10ee9e07df3ebba800b676d014801a76136afe0` | `ec22b81fa703128d7d6af9cba07df6aec63d3fac7c12ca98ec2bd8f6e8e33030` |
| Traducción revisada | `99fb0530af91fa136b1545b0e634149162912587` | `f630d261e81565efa9de7f3e197ca2fdf7a3deb976596daed038cb52e6897b6a` |

Se contrastaron los 94 manifiestos anteriores: sus 476 entradas corresponden a páginas únicas y ninguna corresponde a signalfd(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y la evidencia del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
