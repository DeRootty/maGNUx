# CD-20261221-077 — Resolución de rutas y extensibilidad de open_how

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-077.json) · [Base](https://github.com/DeRootty/maGNUx/commit/12e03aeb7421535aa62dfa6e98a743252f7e1782)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 457 de 501 (91,22 %). Quedan 44 pendientes.

## CD-20261221-077-01 — [openat2(2)](../openat2.md) · [Original roff](../original/openat2.2)

El borrador llamaba «pequeña masa» a la máscara de bits de resolve, introducía una doble negación en RESOLVE_BENEATH y perdía la prohibición de cruzar montajes en RESOLVE_NO_XDEV. La comparación de las versiones de open_how no explicaba con claridad el efecto del relleno. Se restituyeron los seis indicadores de resolución, los casos de enlace final con O_PATH y O_NOFOLLOW, las once entradas adicionales de error y los tres casos de tamaño. Se separó el contenido de la edición 6.20 de la disponibilidad en Linux 6.18.66.

Se cotejaron los 10 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `SEE ALSO`) y se conservaron los bloques literales (4).

### Alcance de la versión

La fuente sitúa `OPENAT2_REGULAR` en Linux 7.2 y describe `EFTYPE` para ese indicador. Se conservaron ambas referencias. En Linux 6.18.66, [la cabecera de la interfaz](https://github.com/gregkh/linux/blob/v6.18.66/include/uapi/linux/openat2.h#L19-L40) define los tres campos y los seis indicadores de resolución. [La máscara VALID_OPEN_FLAGS](https://github.com/gregkh/linux/blob/v6.18.66/include/linux/fcntl.h#L8-L22) no incluye esa nueva opción. [build_open_flags()](https://github.com/gregkh/linux/blob/v6.18.66/fs/open.c#L1254-L1278) comprueba las máscaras, la incompatibilidad entre `RESOLVE_BENEATH` y `RESOLVE_IN_ROOT` y la validez del modo. Los blobs consultados fueron `a5feb7604948791c7a34ec0876c24a97eb5a375b`, `a332e79b3207957d0b8b614679a151e986a07544` y `3d5ff8f58d5c915fe9d10f60a10ae4744b67eab0`, respectivamente.

### Pruebas locales en Linux 6.18.64

Se incluyeron los dos inicializadores del manual en funciones separadas. Sus tres campos coincidieron, incluido el modo a cero. La prueba se compiló con GCC y `-Wall -Wextra -Werror` y utilizó un directorio temporal con un archivo y un enlace simbólico.

| Prueba | Resultado observado |
|---|---|
| Ruta absoluta con `RESOLVE_IN_ROOT` | Se leyó el contenido del archivo relativo a la raíz indicada. |
| Misma ruta con `RESOLVE_BENEATH` | `EXDEV` |
| Enlace con `RESOLVE_NO_SYMLINKS` | `ELOOP` |
| Mismo enlace con `O_PATH` y `O_NOFOLLOW` además de la restricción anterior | `fstat()` confirmó que el descriptor se refería al enlace. |
| Modo no nulo sin creación, tamaño inferior al mínimo o ambos indicadores de raíz juntos | `EINVAL` en las tres pruebas |
| Estructura ampliada en ocho bytes | Con los bytes adicionales a cero, la apertura tuvo éxito. Al poner la extensión a uno se obtuvo `E2BIG`. |

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `dbc1f1e4988ad2c208974f78b547693eecf61189` | `3eb9f02bff9576546b7bab50936580c53acbe8d5da98accede9f91c64cadad13` |
| Traducción anterior | `c31d4884df326875f1cb2e9d5bd98593af1074b6` | `2e8ed995b4ede6a0d0d2e4b24d2829be4d8d3cd7c80bba7113a23ce82ee2b9e8` |
| Traducción revisada | `647e80b7e948880f26af27101ac7dea9baeeef73` | `eb9de6cbf684e60565b09265c0f787de599742b87c5beac015e3c429a14938f6` |

Se han conservado los originales, los comentarios históricos, la autoría y las licencias. Quedan pendientes la revisión humana y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
