# CD-20261222-103 — Temporizadores mediante descriptores de archivo

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-103.json) · [Base](https://github.com/DeRootty/maGNUx/commit/173af339e0a69529a745a511162985e18579440f)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 485 de 501 (96,81 %). Quedan 16 pendientes.

## CD-20261222-103-01 — [timerfd_create(2)](../timerfd_create.md) · [Original roff](../original/timerfd_create.2)

El borrador omitía la posibilidad de ajustar CLOCK_REALTIME e invertía la propiedad de CLOCK_MONOTONIC («inestable»); confundía el cierre al ejecutar con acceso a una página web, deformaba el armado y desarmado, las condiciones de read y el significado de sus datos de salida. Era impreciso en el tipo uint64_t *, los procesos que esperan, los límites por proceso, las condiciones temporales de cancelación y el rearme posterior al error ECANCELED.

Se cotejaron los cinco relojes, sus versiones y CAP_WAKE_ALARM, la distinción entre indicadores de descripción de archivo abierta y de descriptor, armado si cualquiera de los campos es distinto de cero, desarmado si ambos son cero, intervalo y vencimiento relativo o absoluto, cancelación por cambio discontinuo del reloj. Se distinguió el contador de ocho bytes depositado en el búfer de read del retorno de la llamada, incluyendo bloqueo, EAGAIN, EINVAL, ECANCELED y el posible retorno de cero bytes tras un cambio hacia atrás. Se restituyeron multiplexación, ioctl TFD_IOC_SET_TICKS condicionado a CONFIG_CHECKPOINT_RESTORE, liberación tras el último cierre, semántica de fork y execve, retornos, trece entradas de error, historia, ejemplo y referencias. Se mantuvo la combinación de retorno -1/ECANCELED con rearme satisfactorio descrita por el original.

El párrafo sobre execve no explicita la excepción FD_CLOEXEC, que sí se describe antes; se conserva su redacción sin ampliar las garantías de la fuente. El texto del ejemplo dice que el segundo y tercer argumento son opcionales, pero el código exige uno o tres argumentos de usuario; la sesión dice que Ctrl-C suspende el programa. Se mantienen ambos tal como figuran en el roff, incluido %w64u y la referencia timespec(3). Los comentarios históricos con números de syscall de i386 y envoltorios anteriores a glibc permanecen en el roff, no se presentan como ABI vigente. No se compiló ni ejecutó el ejemplo.

Se cotejaron los doce apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), siete subsecciones y cinco bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `96c946a154d04bfb61014e0dd2fb5a70e2502f14` | `585e8b842ff9ba52317d97e0b49a4f05ae6bcc649a6541ac871fd983c5ee0522` |
| Traducción anterior | `0d67e5607e84b4a9f2b05acbe1d9c0b033c80641` | `49f0cfb1a8f27e365ee69ccf5d8e1796c950a21e4976a33afdc94ec31cb75802` |
| Traducción revisada | `4dab35e0115547fb9511f120d56563f2fb25a8a3` | `66660b2f5a43ad1073773fda10d7f6456fcfb28ec4761ebed1c38efa035029f7` |

Se contrastó el inventario de los 102 manifiestos anteriores: sus 484 entradas corresponden a páginas únicas y ninguna corresponde a timerfd_create(2). Se conservaron el roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
