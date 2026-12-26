# CD-20261218-021 — Colas POSIX y operaciones de fcntl

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-021.json) · [Base](https://github.com/DeRootty/maGNUx/commit/46858fa27aba5157440c17377b8cb71002c8ad78)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 345 de 501 (68,86 %). Quedan 156 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los veinte manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-021-01 | [mq_send](../mq_send.md) · [roff](../original/mq_send.3) | Se confundía encolar con apagar y se perdía el sentido de ETIMEDOUT y MT-Safe. | Se precisa el orden por prioridad y antigüedad, el límite de longitud y la espera con la cola llena. | 11 / 5 |
| CD-20261218-021-02 | [mq_receive](../mq_receive.md) · [roff](../original/mq_receive.3) | La traducción desfiguraba el bloqueo, el vencimiento del plazo y la seguridad entre hilos. | Se precisa la selección del mensaje, el tamaño mínimo del búfer y la espera con la cola vacía. | 11 / 5 |
| CD-20261218-021-03 | [F_NOTIFY](../F_NOTIFY.md) · [roff](../original/F_NOTIFY.2const) | Se perdían la señal predeterminada y el significado de unlink y de las señales que no se encolan. | Se distinguen los seis eventos, la acumulación de máscaras, la duración del registro y la entrega mediante señales. | 9 / 2 |
| CD-20261218-021-04 | [F_GET_RW_HINT](../F_GET_RW_HINT.md) · [roff](../original/F_GET_RW_HINT.2const) | Una frase truncada omitía el uso coherente de las indicaciones. Se desfiguraba el desmontaje. | Se recuperan la persistencia, la distinción entre inodo y descripción de archivo abierto y las duraciones relativas. | 9 / 2 |

## Reservas sobre la fuente

Las dos páginas de colas expresan el límite superior de tv_nsec en EINVAL mediante una comparación estricta. Se mantiene la formulación original sin inferir el tratamiento del valor exacto de mil millones. Se conserva también la declaración de msg_ptr en mq_timedreceive tal como figura en la sinopsis. F_GET_RW_HINT repite la operación de consulta en la cuarta línea de la sinopsis. La traducción lo señala y mantiene el bloque original.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
