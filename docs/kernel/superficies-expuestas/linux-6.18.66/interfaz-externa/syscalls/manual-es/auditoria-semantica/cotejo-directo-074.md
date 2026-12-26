# CD-20261221-074 — Apertura, creación y descriptores de archivo

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-074.json) · [Base](https://github.com/DeRootty/maGNUx/commit/bb3d99d002330b38e93aba092fbcc288f600ac89)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 454 de 501 (90,62 %). Quedan 47 pendientes.

## CD-20261221-074-01 — [open(2)](../open.md) · [Original roff](../original/open.2)

La frase del descriptor devuelto quedaba truncada. El borrador convertía el operador OR de O_NONBLOCK | O_WRONLY en «Silencio», omitía que el directorio de trabajo podía ser propio de cada hilo y confundía transferir la hora de modificación con eliminar metadatos. Se distinguieron descriptor, descripción de archivo abierto e inodo, los modos de acceso y los permisos de creación. Se restituyeron la regla del menor descriptor libre, las condiciones de O_PATH y O_TMPFILE, las garantías de O_DSYNC y O_SYNC, los límites de O_DIRECT y el uso de openat() en la función envoltorio de glibc.

Se cotejaron los 12 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `SEE ALSO`) y se conservaron los bloques literales (9).

Se cotejaron 12 subsecciones, las 17 entradas de indicadores, los 15 modos simbólicos con sus valores octales, los 43 supuestos de error en el orden de la fuente y las referencias cruzadas. Se conservaron los prototipos y las condiciones de las macros anteriores y posteriores a glibc 2.10. La tabla de errores escapa el carácter de OR para que GitHub muestre el operador dentro de la celda.

### Pruebas locales en Linux 6.18.64

Con archivos temporales se comprobó que una apertura de creación para lectura y escritura permitía escribir con el descriptor inicial aunque el archivo se creara con modo `0400`. Dos descriptores relacionados por `dup()` compartieron el desplazamiento y una apertura independiente conservó el suyo.

Una FIFO sin lectores devolvió `ENXIO` con `O_NONBLOCK | O_WRONLY`. Al abrir el enlace simbólico final con `O_NOFOLLOW` se obtuvo `ELOOP`. Al añadir `O_PATH`, se pudo consultar el enlace con `fstat()` y leer su destino con ruta vacía, mientras que `read()` devolvió `EBADF`. Con una ruta relativa se distinguieron el descriptor inválido (`EBADF`) y el de un archivo ordinario usado como directorio (`ENOTDIR`). Se comprobó `EINVAL` para `O_CREAT | O_DIRECTORY`. El descriptor de directorio siguió permitiendo abrir el mismo inodo tras renombrar el directorio.

Se contrastaron los fragmentos de código con la fuente sin ejecutar los ejemplos de `execl()`, `linkat()` ni la consulta del dispositivo. No se ensayaron NFS ni las garantías de persistencia física de las escrituras.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `6d2b6e5eb11a76fb3f6a4397a1b341e70c8345b3` | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` |
| Traducción anterior | `8d33ba82c39eb562022b175e106711a392a3a0ca` | `2b952c5a27f62c90cddc81a9248d31dc89c083691b4bfa4d20a2132cddc151c5` |
| Traducción revisada | `4e64f6e2204f470c7131542c40b61fe5675ce9e0` | `be3d5ebbb3b0669bf593db723e497822673952b111fd700fff07d40f36c15bdc` |

Se han conservado los originales, los comentarios históricos, la autoría y las licencias. Quedan pendientes la revisión humana y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
