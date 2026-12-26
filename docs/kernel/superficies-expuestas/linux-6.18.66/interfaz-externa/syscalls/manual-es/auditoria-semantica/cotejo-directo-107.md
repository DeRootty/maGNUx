# CD-20261222-107 — Apertura y creación de colas de mensajes POSIX

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-107.json) · [Base](https://github.com/DeRootty/maGNUx/commit/99a78bf95f5a63bbb3d332cfdaf95eb6dfb2a24f)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 489 de 501 (97,60 %). Quedan 12 pendientes.

## CD-20261222-107-01 — [mq_open(3)](../mq_open.md) · [Original roff](../original/mq_open.3)

El borrador deformaba el significado de O_CLOEXEC, describía la propiedad por UID y GID de modo impreciso, confundía un proceso sin privilegios con uno no privatizado, los límites por proceso con límites de procesamiento, los valores predeterminados con defectos y la falta de memoria con recuerdo insuficiente. La descripción de la estructura y la diferencia entre el nombre POSIX y el argumento al núcleo eran poco claras.

Se cotejaron las doce secciones, los tres modos mutuamente excluyentes de acceso, los cuatro indicadores adicionales combinables, la creación condicional y propiedad, O_EXCL, el comportamiento no bloqueante EAGAIN y la aplicación de umask a mode. Se restituyeron los argumentos adicionales, la dirección del puntero attr, los cuatro campos con dos utilizados y dos ignorados, el caso attr=NULL y los atributos predeterminados controlables desde Linux 3.5. Se precisaron el retorno (mqd_t) -1, las doce entradas de error, los límites msg_max, msgsize_max, HARD_MAX, la capacidad CAP_SYS_RESOURCE, RLIMIT_NOFILE, queues_max, MT-Safe y el paso de name+1 al núcleo tras comprobar la barra inicial en el envoltorio de la biblioteca. Se cotejaron estándares, historia, el fallo anterior a Linux 2.6.14 y referencias. Se conservó la sustancia del pasaje corregido anteriormente.

En una entrada EINVAL el roff escribe attr->mq_msqsize, mientras la estructura y las demás menciones usan attr->mq_msgsize; se conserva el identificador de aquella entrada y se registra la errata, sin tratarlo como un miembro ABI válido. La descripción visible de O_CREAT habla de UID/GID efectivos; un comentario del roff señala que en Linux se usan los identificadores del sistema de archivos. Se mantiene la distinción entre el texto visible y dicho comentario, sin resolverla mediante una garantía propia de autorización. Los comentarios sobre sem_open y commits permanecen en el roff; no se ejecutaron llamadas ni se comprobaron permisos o límites del núcleo.

Se cotejaron los doce apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `ATTRIBUTES`, `VERSIONS`, `STANDARDS`, `HISTORY`, `BUGS`, `SEE ALSO`), una subsección, una tabla de atributos y tres bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `de0bf63088403cc6aaae05e6c8c9a397281af794` | `1c130ba54ff8695eb393395c88d7db79d26a66c1804259dc60974dac9e912278` |
| Traducción anterior | `7cf9e696be350cea0fe309d9e2f8dfe1a6cd0a16` | `f95f989dab48e7a5a63d2b5a64474230a34cd3b5f9e1ae14c13fa17826ae9770` |
| Traducción revisada | `1067adaa9ace485c3478f53758e9eddd953c170b` | `15354b86c6f371516f2cc05f319f7c57b063027bda1a19f0d6eb1f5f1a5ec070` |

Se contrastó el inventario de los 106 manifiestos anteriores: sus 488 entradas corresponden a páginas únicas y ninguna corresponde a mq_open(3). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y las evidencias del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
