# CD-20261222-105 — Marcas temporales de archivos y permisos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-105.json) · [Base](https://github.com/DeRootty/maGNUx/commit/84199493870a0b16037b637dc15a7e49d6439bb1)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 487 de 501 (97,21 %). Quedan 14 pendientes.

## CD-20261222-105-01 — [utimensat(2)](../utimensat.md) · [Original roff](../original/utimensat.2)

El borrador deformaba la descripción de las macros de prueba de características, omitía el requisito de acceso de escritura al archivo en la sección de permisos y confundía marcas temporales con horarios y sellos. Invertía la prohibición de pasar path=NULL al envoltorio de glibc, omitía la frase que vincula futimens(fd,times) a su implementación, deformaba la seguridad en presencia de hilos («seguridad de los panes») y el contraste histórico entre permisos sobre el archivo y modo de acceso del descriptor.

Se cotejaron las trece secciones y tres subsecciones, la precisión del tiempo, atime/mtime/ctime, la época y el redondeo hacia el mayor valor representable no superior al solicitado, UTIME_NOW y UTIME_OMIT con tv_sec ignorado, times=NULL, las tres condiciones alternativas de permisos, las rutas relativas/absolutas y dirfd, AT_FDCWD, AT_EMPTY_PATH desde Linux 5.8 y AT_SYMLINK_NOFOLLOW. Se restituyeron las catorce entradas de error, incluida la conjunción de condiciones de EACCES y las alternativas de EPERM, capacidades CAP_FOWNER y CAP_DAC_OVERRIDE, límites de tv_nsec, MT-Safe, diferencias entre la llamada al núcleo y el envoltorio glibc, retorno EINVAL del envoltorio con path=NULL, estándares, historia, notas y los tres fallos históricos anteriores a Linux 2.6.26. Se mantuvieron las referencias y los cinco bloques literales.

El original contiene una formulación problemática en el paréntesis sobre permisos y EPERM: excluye ambos valores especiales aunque el texto de EPERM incluye explícitamente el caso mixto UTIME_NOW/UTIME_OMIT. Se conserva el sentido literal de ambos pasajes y se registra la tensión; no se utiliza como regla de autorización acreditada. La entrada ENOENT menciona una cadena vacía sin explicitar allí AT_EMPTY_PATH, que se describe antes. Se mantiene ESRCH para la denegación de permiso de búsqueda tal como figura en el roff, sin sustituir el código por otro. La afirmación general sobre ctime y el caso de ambos UTIME_OMIT se conservan, sin inferir un comportamiento adicional. Los comentarios de fallos en Linux 2.6.22 y POSIX.1-2008 permanecen en el original; no se ejecutaron llamadas ni se certificó el comportamiento actual del núcleo.

Se cotejaron los trece apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `ATTRIBUTES`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `SEE ALSO`), tres subsecciones, una tabla de atributos y cinco bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `5d01dd55c1c2aad5aa1e3327af754ad52269c8be` | `6ca7d2d93d702340e528cbc72f04d09df60192f36c794674bb591eb17ce181b0` |
| Traducción anterior | `9a822f57a309e0f4b06a61dc18f3dfcc8210cf54` | `150147c45440f1b6ba20586d1cc631a8b81671c00e3c793843a0b0ab324fd803` |
| Traducción revisada | `1535f6c8265bdd959ca420185bf5a16614886f28` | `d60e1799eec106acc0c71d26d54d16c649ebab1d51d665182e4057bd934c7cfd` |

Se contrastó el inventario de los 104 manifiestos anteriores: sus 486 entradas corresponden a páginas únicas y ninguna corresponde a utimensat(2). Se conservaron el roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
