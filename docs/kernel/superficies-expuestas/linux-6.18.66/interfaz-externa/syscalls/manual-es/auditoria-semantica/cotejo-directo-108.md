# CD-20261222-108 — Gestión de señales de disponibilidad de E/S

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-108.json) · [Base](https://github.com/DeRootty/maGNUx/commit/c4f1bd7840f1dc649167078337651457621864d8)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 490 de 501 (97,80 %). Quedan 11 pendientes.

## CD-20261222-108-01 — [F_GETSIG(2const)](../F_GETSIG.md) · [Original roff](../original/F_GETSIG.2const)

El borrador confundía los identificadores de proceso y grupo, el destino a un hilo concreto frente a un grupo, la entrega de datos fuera de banda, las comprobaciones de permisos y la interpretación de credenciales guardadas. Truncaba la recomendación histórica sobre gettid y getpid y confundía la eliminación de un comportamiento con su lanzamiento. Era impreciso en el significado de cero para F_GETSIG y F_SETSIG, el encolado de señales de tiempo real y los errores históricos EPERM y de interpretación de PGID por glibc.

Se cotejaron las seis operaciones, O_ASYNC mediante F_SETFL, comprobaciones de kill(2) con las credenciales conservadas en F_SETOWN y descarte silencioso, SIGURG y datos fuera de banda. Se restituyeron los límites temporales de Linux 2.6.11, 2.6.12 y 2.6.32, las diferencias PID/TID/PGID y los tres valores F_OWNER, los signos de los identificadores, el uso de SA_SIGINFO y siginfo_t, el caso si_code=SI_SIGIO, si_fd tras duplicar y cerrar el descriptor original, el encolado de señales >= SIGRTMIN y la vuelta a SIGIO dirigido al proceso entero al alcanzar el límite. Se cotejaron retornos, EINVAL, estándares, historia, la limitación -1 a -4095 y el envoltorio glibc desde 2.11, así como el caso histórico en Linux 2.4 y anteriores donde EPERM no impide que se establezca el propietario. Se conservó la sustancia del pasaje corregido anteriormente.

El texto de Descripción y Fallos mantiene la caracterización de F_GETOWN_EX y F_SETOWN_EX como específicos de Linux, mientras Estándares e Historia consignan POSIX.1-2024; se conserva esta actualización desigual del original sin resolverla mediante una atribución propia. Se mantiene la expresión «estructura aio_sigevent» tal como aparece en el roff, sin afirmar una definición de tipo. Las sinopsis y el signo de PGID y casos históricos se preservan sin certificar ABI ni comportamiento actual. Se conservaron en el roff los comentarios históricos sobre terminales, código del núcleo, credenciales, otras arquitecturas y señales; no se ejecutaron llamadas ni se verificó entrega efectiva de señales.

Se cotejaron los diez apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `BUGS`, `SEE ALSO`), dos subsecciones y cinco bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `247b2860de740866dbd2233829a83c887f110abe` | `676371bfbf2f5b7fb2bcff7dc7f48ddd1c4ce1c49b766b2134ded7a628a53eae` |
| Traducción anterior | `5a8f05dab638b242115a6ebee44a5cdfddbd7b46` | `5f67ffaabcebabd6c027e633174c4ccdaf9e4bfc7cadd70b381da565e4ef20bb` |
| Traducción revisada | `36431ff6367a7b803c9109a5db62ae7a1c097fcc` | `8e09279e2050f07757333effbe7c6918d0014997466be6b6377a26f9d46d62c1` |

Se contrastó el inventario de los 107 manifiestos anteriores: sus 489 entradas corresponden a páginas únicas y ninguna corresponde a F_GETSIG(2const). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y las evidencias del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
