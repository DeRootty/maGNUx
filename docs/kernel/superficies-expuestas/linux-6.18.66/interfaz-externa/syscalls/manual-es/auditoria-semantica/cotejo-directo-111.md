# CD-20261222-111 — Negociación de características de userfaultfd

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-111.json) · [Base](https://github.com/DeRootty/maGNUx/commit/c1d96352bd1eda1886c582cf65cac2de31c18a4c)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 493 de 501 (98,40 %). Quedan 8 pendientes.

## CD-20261222-111-01 — [UFFDIO_API(2const)](../UFFDIO_API.md) · [Original roff](../original/UFFDIO_API.2const)

El borrador confundía userfaultfd con un usuario temporal o predeterminado, deformaba la negociación de API, las máscaras de bits y la puesta a cero de la estructura. Confundía fallos de página con defectos de usuario o valores predeterminados y alteraba las denominaciones hugetlbfs y shmem, el tratamiento de memoria anónima, la protección de lectura y escritura y el cambio dinámico de modo asíncrono.

Se cotejaron las doce secciones, los tres campos, la detección de características con un descriptor temporal, diferencias históricas antes y desde Linux 4.11, el sondeo con features=0, los bits no admitidos y el retorno EINVAL. Se restituyeron los diecinueve indicadores con sus versiones, los eventos fork/remap/remove/unmap, las áreas hugetlbfs, shmem, tmpfs y memoria compartida, SIGBUS en lugar de eventos de fallo de página, el TID, la dirección exacta y el desplazamiento, los modos minor y protección contra escritura de memoria anónima o respaldada por archivos, POISON, WP_ASYNC, MOVE y los indicadores RWP/RWP_ASYNC de Linux 7.2 con sus dependencias y cambio de modo. Se cotejaron los cuatro bits de operaciones genéricas, el alcance por descriptor de UFFDIO_SET_MODE, los retornos, cuatro entradas de errores, CAP_SYS_PTRACE, la advertencia de reinicializar la estructura tras error, la nota de cierre y reapertura, estándares, historia y referencias.

El texto de EINVAL permite expresamente dos llamadas si la primera no habilitó características, mientras Fallos afirma que debe cerrarse y reabrirse el descriptor entre consulta y habilitación. Se conservan ambos en el orden original y se registra la tensión para contrastarla frente al código de la versión objetivo. Se mantiene la indicación de poner a cero la estructura en el caso concreto de bits no admitidos y el aviso general de que puede quedar a cero en caso de error. RWP, RWP_ASYNC y UFFDIO_SET_MODE están fechados por el original en Linux 7.2, por lo que no se atribuyen al núcleo 6.18.66. El comentario FIXME sobre máscaras genéricas y los commits históricos quedan en el roff. No se verificó el comportamiento real ni se ejecutaron ioctl.

Se cotejaron los doce apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `CAVEATS`, `BUGS`, `EXAMPLES`, `SEE ALSO`), diecinueve indicadores de características, cuatro bits de operaciones y cinco bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `368ba5bb19629338e9a674b87f2e63cf4b91c941` | `c56b36e159aaef7074691d4ac73d79e4f44dff09634fa5c60ea0eaed5d0c4287` |
| Traducción anterior | `3e28abdf2165a4b8c6e4380fb2bca559d4c2c450` | `0522ea5d53c200c38577eff3522a176bde10e0c86c651054e541036f10d60ada` |
| Traducción revisada | `ba03664006ebc39f71f620adf01eba52370e9799` | `499e35b830aee2270cfa925a13adf22c159ae7a06685cb53ef17b935bf42cb09` |

Se contrastó el inventario de los 110 manifiestos anteriores: sus 492 entradas corresponden a páginas únicas y ninguna corresponde a UFFDIO_API(2const). Se conservaron el roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
