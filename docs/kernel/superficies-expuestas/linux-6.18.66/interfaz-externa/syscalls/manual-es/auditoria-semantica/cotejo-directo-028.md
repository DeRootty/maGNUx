# CD-20261218-028 — Cuotas de XFS, transferencia de datos y colas de mensajes

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-028.json) · [Base](https://github.com/DeRootty/maGNUx/commit/4840b33d4c7f351b9278af17e49f5f50028d730d)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 374 de 501 (74,65 %). Quedan 127 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los veintisiete manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-028-01 | [Q_XGETQSTAT](../Q_XGETQSTAT.md) · [roff](../original/Q_XGETQSTAT.2const) | El borrador negaba que qfs_ino contuviera un número de inodo y dejaba sin traducir la unidad de qfs_nblks. | Se identifica el número de inodo y se precisa que el recuento utiliza bloques de 512 bytes. Se distingue la estructura de los campos qfs_ según la sinopsis. | 9 / 6 |
| CD-20261218-028-02 | [sendfile](../sendfile.md) · [roff](../original/sendfile.2) | El borrador traducía seekable como «deseable» y confundía bytes pendientes de envío con bytes no deseados. | Se separan los dos usos de offset, se aclara ESPIPE y se restituye el reintento tras una transferencia parcial. | 11 / 2 |
| CD-20261218-028-03 | [mq_notify](../mq_notify.md) · [roff](../original/mq_notify.3) | El borrador confundía cancelar el registro con no registrarse, situaba la función de aviso en el envío y traducía thread safety como «seguridad de los panes». | Se precisan el momento de entrega, la vigencia del registro ante un receptor en espera, su renovación y el atributo MT-Safe. | 12 / 3 |
| CD-20261218-028-04 | [msgget](../msgget.md) · [roff](../original/msgget.2) | El borrador traducía key como «tecla» y oscurecía qué bits de msgflg se conservan con IPC_PRIVATE. | Se separan las condiciones de creación, se aclaran los nueve bits de permisos y se distinguen MSGMNB y MSGMNI. | 11 / 2 |

## Reservas sobre la fuente

En Q_XGETQSTAT el original repite `struct fs_quota_stat` en el segundo subtítulo. La traducción emplea `struct fs_qfilestat` para los tres campos `qfs_`, tal como los declara la sinopsis. En sendfile se remite a Historia para la excepción de los archivos regulares en Linux 2.4 y anteriores. El ejemplo de mq_notify pasó la comprobación `gcc -Wall -Wextra -fsyntax-only` sin ejecutarse.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
