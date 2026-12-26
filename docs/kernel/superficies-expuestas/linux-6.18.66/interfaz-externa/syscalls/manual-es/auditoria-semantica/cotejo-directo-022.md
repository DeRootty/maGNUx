# CD-20261218-022 — Memoria, epoll, metadatos de archivos y ejecución especulativa

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-022.json) · [Base](https://github.com/DeRootty/maGNUx/commit/5c334d815a92d5c40b3590085eed0e6bf388261e)

18-12-2026. Se incorporan 5 páginas nuevas. El acumulado alcanza 350 de 501 (69,86 %). Quedan 151 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los veintiún manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-022-01 | [UFFDIO_MOVE](../UFFDIO_MOVE.md) · [roff](../original/UFFDIO_MOVE.2const) | Se omitía el signo del error en .move y se confundían las páginas fijadas con páginas en cola. | Se recuperan el valor negativo, los huecos de origen, la exclusividad de las páginas y el carácter de recomendación de las medidas para evitar EBUSY. | 9 / 5 |
| CD-20261218-022-02 | [ioctl_eventpoll](../ioctl_eventpoll.md) · [roff](../original/ioctl_eventpoll.2) | El borrador traducía el sondeo activo como encuestas y votaciones y convertía una preferencia en una obligación. | Se precisan la duración, el máximo de paquetes por intento, la excepción por capacidad y la preferencia del proceso. | 10 / 6 |
| CD-20261218-022-03 | [utime](../utime.md) · [roff](../original/utime.2) | La traducción confundía marcas de tiempo con horarios y dejaba ambiguas las capacidades exigidas en EACCES. | Se distinguen los supuestos de autorización, las dos resoluciones, la actualización de ctime y la retirada de utime en POSIX.1-2024. | 10 / 6 |
| CD-20261218-022-04 | [setxattr](../setxattr.md) · [roff](../original/setxattr.2) | Se desdibujaba el alcance del prefijo del espacio de nombres y el significado de append-only. | Se distinguen los objetos de las tres variantes, las condiciones de creación y sustitución y las dos causas de ENOTSUP. | 9 / 2 |
| CD-20261218-022-05 | [PR_SET_SPECULATION_CTRL](../PR_SET_SPECULATION_CTRL.md) · [roff](../original/PR_SET_SPECULATION_CTRL.2const) | La traducción hacía ininteligibles el ámbito por hilo y las dos características de especulación. | Se identifican los dos selectores, los cuatro valores de control, el efecto de execve y la restricción de arranque. | 9 / 2 |

## Reservas sobre la fuente

Se conserva la notación de la sinopsis de setxattr y el ejemplo original de ioctl_eventpoll, incluido el formato %lu para busy_poll_usecs, declarado como uint32_t. No se ha compilado ese ejemplo. Los bloques literales contabilizados incluyen dos bloques vacíos heredados de la conversión inicial.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
