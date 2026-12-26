# CD-20261221-097 — Consulta del estado de archivos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-097.json) · [Base](https://github.com/DeRootty/maGNUx/commit/9ad0634bdd612a5be386f8119296926e2cb49ab4)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 479 de 501 (95,61 %). Quedan 22 pendientes.

## CD-20261221-097-01 — [stat(2)](../stat.md) · [Original roff](../original/stat.2)

El borrador deformaba los requisitos de macros de glibc, la estructura stat (traducida como estatura), la información de estado de distintos instantes, el proceso llamante, la combinación de flags, el enlace simbólico, los límites del prefijo de ruta y las diferencias entre biblioteca C y núcleo. La descripción de las tres llamadas históricas de 32 bits, tamaños de campos, relleno y reempaquetado por glibc mezclaba inglés, errores terminológicos y una frase sin cierre.

Se cotejaron los cuatro prototipos y requisitos de macros, la ausencia de permisos sobre el archivo y la exigencia de búsqueda en los directorios para stat, fstatat y lstat; la diferencia entre enlace y destino y el descriptor de fstat; la posibilidad de estados de distintos instantes en st_mode/st_uid; las rutas relativas y absolutas, AT_FDCWD, AT_EMPTY_PATH (incluido NULL desde Linux 6.11), O_PATH, _GNU_SOURCE, AT_NO_AUTOMOUNT y sus cambios históricos, y AT_SYMLINK_NOFOLLOW. Se precisaron el retorno y las trece entradas de errores, incluida la correspondencia off_t/ino_t/blkcnt_t y el límite (1<<31)-1 sin -D_FILE_OFFSET_BITS=64 en 32 bits. Se restituyeron los requisitos de POSIX.1-2001 y POSIX.1-2008, la portabilidad de st_blocks/st_blksize, las tres variantes de llamada al sistema y sus estructuras, la expansión de UID/GID, los componentes de nanosegundos, la función envoltorio glibc y fstatat64/newfstatat. Se preservó el ejemplo completo y las referencias.

Se conservan en el original los comentarios históricos sobre i_mutex, el commit de AT_EMPTY_PATH, la antigua macro _ATFILE_SOURCE, los errores documentados en SVr4, las definiciones de Linux 2.4 y la nota de Andries Brouwer sobre _STAT_VER y _MKNOD_VER, sin elevarlos a requisitos actuales de ABI. El ejemplo se conserva sin compilar ni ejecutar. No se garantiza que la lectura de stat sea una instantánea atómica ni se certifican permisos en ejecución.

Se cotejaron los diez apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `EXAMPLES`, `SEE ALSO`), tres subsecciones y siete bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `5264cafb6969629405b5d14a56c21810dd13c072` | `59683cf949320f4f1c72d878ed5a0fc7b2dbb94cf208701afa02abe8ee068ecb` |
| Traducción anterior | `9471ff5b7606ffa49d617edf610f2f209c76bd58` | `c5064f7cbbffd498633cf1eb91f33540e4424f93e9da25d2773a2cfafb076fc4` |
| Traducción revisada | `066ab41cf8bdb4adc05eb2665b2bc6f967f0568e` | `43fbf1b1737bf8045acfbe842bf7ad8cd8e2f2a58e613d234c6bf21efe0ef80e` |

Se contrastaron los 96 manifiestos anteriores: sus 478 entradas corresponden a páginas únicas y ninguna corresponde a stat(2). Se conservaron el roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
