# CD-20261218-032 — Consolas virtuales, cuotas XFS, futex y módulos del núcleo

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-032.json) · [Base](https://github.com/DeRootty/maGNUx/commit/e08b62bcf7bda081b295cfaacaffa72cb9084c29)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 390 de 501 (77,84 %). Quedan 111 pendientes.

Se cotejaron todas las secciones con el roff de Linux man-pages 6.20. Se conservaron licencias y bloques literales. Se verificaron SHA-256 y blobs de originales y borradores y se descartaron duplicados con los 31 manifiestos previos. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-032-01 | [ioctl_vt](../ioctl_vt.md) · [roff](../original/ioctl_vt.2) | El borrador invertía el efecto de VT_DISALLOCATE y traducía la confirmación de cambio como «interruptor de reconocimiento». | Se restituye la liberación de memoria y se aclaran los modos de cambio, el estado y los parámetros de pantalla. | 7 / 7 |
| CD-20261218-032-02 | [Q_XGETQSTATV](../Q_XGETQSTATV.md) · [roff](../original/Q_XGETQSTATV.2const) | El borrador negaba que qfs_ino contuviera un número de inodo y confundía la reserva para futuras ampliaciones con una prueba. | Se aclaran los campos, las unidades de alineación y la discrepancia del original sobre la constante de versión. | 9 / 6 |
| CD-20261218-032-03 | [FUTEX_CMP_REQUEUE_PI](../FUTEX_CMP_REQUEUE_PI.md) · [roff](../original/FUTEX_CMP_REQUEUE_PI.2const) | El texto confundía los hilos en espera con camareros y el requisito de alineación con el tamaño de la dirección. | Se identifican las dos colas, el máximo de un hilo despertado, el recuento de traslados y las causas de error. | 9 / 2 |
| CD-20261218-032-04 | [delete_module](../delete_module.md) · [roff](../original/delete_module.2) | Se omitía el requisito de privilegios, se deformaba el prototipo histórico y se traducía unkillable como «incalculable». | Se restablecen el requisito, el prototipo y las consecuencias de la espera no interrumpible y la descarga forzada. | 10 / 2 |

## Observaciones

La sinopsis de Q_XGETQSTATV y la cabecera local linux/dqblk_xfs.h coinciden en FS_QSTATV_VERSION1. La descripción inglesa omite la V tras STAT. La cabecera local linux/vt.h confirma que VT_DISALLOCATE libera memoria. La previsión sobre O_NONBLOCK en delete_module se mantiene en su contexto histórico de Linux 3.7.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
