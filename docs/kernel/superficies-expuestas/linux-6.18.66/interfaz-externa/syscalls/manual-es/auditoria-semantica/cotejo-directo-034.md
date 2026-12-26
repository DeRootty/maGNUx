# CD-20261218-034 — Política NUMA, sincronización de archivos, sockets y cuotas de disco

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-034.json) · [Base](https://github.com/DeRootty/maGNUx/commit/6764218391ab275ab5f32ade00ae07360dd02f05)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 398 de 501 (79,44 %). Quedan 103 pendientes.

Se cotejaron todas las secciones con el roff de Linux man-pages 6.20. Se conservaron licencias y bloques literales. Se verificaron SHA-256 y blobs de originales y borradores y se descartaron duplicados con los 33 manifiestos previos. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-034-01 | [set_mempolicy](../set_mempolicy.md) · [roff](../original/set_mempolicy.2) | El borrador excluía de la asignación los nodos señalados por MPOL_BIND e inutilizaba la expresión sizeof(unsigned long). | Se restituye la restricción a los nodos incluidos, el tamaño de la máscara y las condiciones de asignación local. | 10 / 2 |
| CD-20261218-034-02 | [sync_file_range](../sync_file_range.md) · [roff](../original/sync_file_range.2) | Se perdían ambos sentidos del redondeo y la advertencia sobre copia en escritura quedaba truncada. | Se recuperan los límites de página, la distinción entre iniciar y esperar escrituras y las limitaciones de persistencia. | 11 / 3 |
| CD-20261218-034-03 | [bind](../bind.md) · [roff](../original/bind.2) | Se traducía la conversión de tipo como «fundar» el puntero y se confundía una cadena terminada en nulo con una cadena nula. | Se aclaran la conversión del puntero, la terminación de sun_path y los errores específicos de AF_UNIX. | 12 / 4 |
| CD-20261218-034-04 | [fs_disk_quota](../fs_disk_quota.md) · [roff](../original/fs_disk_quota.2type) | El borrador traducía los inodos asignados como «dedos asignados» y dejaba en inglés el recuento de avisos de bloques RT. | Se identifican los 22 campos, los límites absolutos y preferentes y la unidad de 512 bytes. | 7 / 4 |

## Observaciones

Se verificaron los nombres y el orden de los 22 campos de fs_disk_quota. GCC aceptó el ejemplo completo de bind y la comprobación de la firma de sync_file_range con sus macros de la sinopsis mediante `-Wall -Wextra -Werror -fsyntax-only`. No se ejecutaron los programas. En set_mempolicy se mantienen los casos de máscara vacía descritos para MPOL_PREFERRED y MPOL_LOCAL junto a la regla general del manual.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
