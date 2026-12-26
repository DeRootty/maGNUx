# CD-20261222-102 — Creación de temporizadores POSIX por proceso

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-102.json) · [Base](https://github.com/DeRootty/maGNUx/commit/5ecfe2832f85a10e971908cac8475d33b17d6e19)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 484 de 501 (96,61 %). Quedan 17 pendientes.

## CD-20261222-102-01 — [timer_create(2)](../timer_create.md) · [Original roff](../original/timer_create.2)

El borrador deformaba los requisitos de macros de glibc, omitía que CLOCK_REALTIME puede ajustarse y describía CLOCK_MONOTONIC como inestable en lugar de no ajustable y monótonamente creciente. Mezclaba términos en las notificaciones, perdía el identificador de temporizador de sigev_value.sival_int y rompía el retorno mediante *timerid. Invertía la antigüedad de núcleos en la historia, traducía temporizadores como máquinas y las expiraciones adicionales como sobrecostos, y truncaba la explicación del ejemplo.

Se restituyeron los requisitos de la biblioteca de tiempo real y _POSIX_C_SOURCE, el identificador único por proceso, el puntero no nulo y estado inicialmente desarmado, los ocho relojes, las condiciones de suspensión y CAP_WAKE_ALARM, los identificadores de reloj CPU y las cuatro modalidades de notificación con el límite de una señal pendiente para cada temporizador, incluido el caso de sevp NULL. Se cotejaron el retorno y los cinco errores, las diferencias entre glibc/NPTL y núcleo, las versiones históricas, la no herencia en fork y eliminación en execve, RLIMIT_SIGPENDING, las cinco interfaces de temporizadores, proc y CONFIG_POSIX_TIMERS, la explicación del ejemplo y la salida, el código íntegro y referencias. Se conservó la sustancia del pasaje corregido anteriormente sobre SIGEV_SIGNAL.

Se conserva evp en la explicación de glibc aunque sevp es el nombre de la sinopsis. Se mantiene la expresión «frecuencia» medida en nanosegundos del original, aunque dimensionalmente se refiere al intervalo o período. Se conserva el programa y sus comentarios, incluida la advertencia explícita de que printf() no es seguro en un manejador de señales y no debe emplearse así en producción. Los comentarios históricos sobre CLOCK_MONOTONIC_RAW, commits, IDs de temporizadores y malloc se conservan en el roff. No se compiló ni ejecutó el ejemplo.

Se cotejaron los doce apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `EXAMPLES`, `SEE ALSO`), dos subsecciones y cinco bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `c1655f9cda4e5af952b8f32be2a34c6267d2ce85` | `85b21a575f485e9b0963bc8c4dbf855dcef9fd914901ec4614a0ea63c7500cd8` |
| Traducción anterior | `e9eb31c56312d1ed17def40b85e8a2ba36a1de41` | `418755fd4554d77fd6791dd3004cfb1290577b71f54fc02214c213e540f2f084` |
| Traducción revisada | `8f2657ca4459bedaf7077d20d5021a4abe49ec76` | `5501d56fb810b5baa727d88fd460874ad633b69ddd1d6f481381c49df5f15a8e` |

Se contrastaron los 101 manifiestos anteriores: sus 483 entradas corresponden a páginas únicas y ninguna corresponde a timer_create(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y la evidencia del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
