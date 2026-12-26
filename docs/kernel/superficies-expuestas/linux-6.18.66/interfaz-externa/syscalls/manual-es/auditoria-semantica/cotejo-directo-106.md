# CD-20261222-106 — Directorio de trabajo y rutas inalcanzables

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-106.json) · [Base](https://github.com/DeRootty/maGNUx/commit/b1571ca932f50f2bf38b3e9a3e9b06f77bd3d6fb)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 488 de 501 (97,41 %). Quedan 13 pendientes.

## CD-20261222-106-01 — [getcwd(3)](../getcwd.md) · [Original roff](../original/getcwd.3)

El borrador deformaba los requisitos de macros de prueba de características, la terminación nula de la cadena, las reglas de asignación dinámica y liberación de memoria y el significado de PATH_MAX. Traducía EACCES como permiso de registro y ENOENT como directorio inconexo; deformaba la seguridad de hilos. Traducía la cadena literal (unreachable) de dos formas y omitía que cambiar el directorio a otro espacio de nombres de montaje puede provocar este caso, perdiendo una condición relevante para separar rutas y contextos.

Se cotejaron las catorce secciones, incluida la duplicación de VERSIONS, y la subsección de diferencias biblioteca/núcleo. Se precisó el byte nulo final en los límites, la distinción entre buf proporcionado y asignación dinámica de glibc, size=0, PWD correcto, free, ausencia de malloc en getwd, su obsolescencia y la dependencia de PATH_MAX del sistema de archivos. Se conservaron los retornos y las ocho entradas de error, los dos atributos, estándares e historia. Se restituyeron los límites PATH_MAX y tamaño de página anteriores a Linux 3.12, la alternativa de biblioteca, la cadena literal (unreachable), su introducción en Linux 2.6.36, las condiciones chroot y espacio de nombres de montaje, la comprobación de los caracteres iniciales '/' o '(' para datos no fiables, el cambio de glibc 2.27 a ENOENT, la consulta histórica de /proc/self/cwd, la condición EACCES y el uso alternativo de fchdir. Se conservó la sustancia del pasaje corregido anteriormente.

Se conservan los dos encabezados VERSIONS del roff como dos secciones Versiones, y la notación de prototipo con declaración anticipada de size y [[deprecated]] tal como figura en la fuente; no se presenta la sinopsis como prueba de compilación. Se conserva la afirmación de retorno de buf incluso aunque el caso documentado anteriormente buf=NULL de glibc devuelve un puntero recién asignado; se distingue dicha extensión en Descripción. Se preservan las afirmaciones de la fuente sobre los límites, el prefijo (unreachable), las versiones y los comentarios históricos; no se comprobó el código ni el comportamiento de glibc o del núcleo.

Se cotejaron los catorce apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `ATTRIBUTES`, `VERSIONS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `SEE ALSO`), una subsección, una tabla de atributos y cinco bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `4dffde609d2eaceaa771321f9a23d832e7b5578b` | `e6c44ca98bc37cd5218c9605faef4be5afea8d379c028dd07dd1f130601e4620` |
| Traducción anterior | `d88e466a60dc1a61ad67bbaeedd1548623bbd6c5` | `547e521a3fe96c4270f3a7f4fc69bd537b3988ad8722ecc18ffb17e1c0e37684` |
| Traducción revisada | `65f6d30f3b01461616b3f56fc54f1f95cf76f267` | `f1e4ee7988a2a435e99729564aab147fa0d59ea0df7ea27c637bd652b83385f8` |

Se contrastó el inventario de los 105 manifiestos anteriores: sus 487 entradas corresponden a páginas únicas y ninguna corresponde a getcwd(3). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y las evidencias del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
