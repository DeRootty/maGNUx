# CD-20261218-027 — Arrendamientos, delegaciones, futex y Landlock

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-027.json) · [Base](https://github.com/DeRootty/maGNUx/commit/8572455cfccc47ab859d7bfc28f49e23b60fba14)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 370 de 501 (73,85 %). Quedan 131 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los veintiséis manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-027-01 | [F_GETLEASE](../F_GETLEASE.md) · [roff](../original/F_GETLEASE.2const) | El borrador confundía el inicio de la ruptura con el del arrendamiento y atribuía al titular la llamada que se reanuda. | Se identifican ambos procesos, el tipo de destino durante la ruptura y la continuidad del trámite tras una interrupción. | 9 / 2 |
| CD-20261218-027-02 | [F_GETDELEG](../F_GETDELEG.md) · [roff](../original/F_GETDELEG.2const) | El borrador confundía los cambios de entradas de directorio con nombres de usuario y la liberación con la publicación. | Se distinguen los eventos de archivo y directorio, el retorno cero y el tipo comunicado por deleg->d_type. | 10 / 3 |
| CD-20261218-027-03 | [FUTEX_WAIT_BITSET](../FUTEX_WAIT_BITSET.md) · [roff](../original/FUTEX_WAIT_BITSET.2const) | El texto convertía los hilos en espera en «camareros» y confundía la alineación de una dirección con su tamaño. | Se aclaran la selección mediante AND, el plazo absoluto, la máscara universal y la alineación de cuatro bytes. | 9 / 3 |
| CD-20261218-027-04 | [landlock_restrict_self](../landlock_restrict_self.md) · [roff](../original/landlock_restrict_self.2) | Se confundían las reglas individuales con los conjuntos de reglas, el registro con la «tala» y la aplicación atómica con «atópicamente». | Se precisan el límite de conjuntos, la auditoría por dominio y ejecutable, y el alcance de TSYNC sobre los demás hilos. | 10 / 3 |

## Reservas sobre la fuente

La fuente sitúa F_GETDELEG en Linux 6.19, posterior al 6.18.66 del catálogo. En FUTEX_WAIT_BITSET se conserva uaddr2 en EINVAL aunque las dos firmas muestran NULL en esa posición. En landlock_restrict_self la descripción presenta CAP_SYS_ADMIN y no_new_privs como alternativas, pero EPERM enumera por separado la ausencia de cada una. Se conserva la redacción de ambos apartados y queda pendiente comprobar esa diferencia antes de deducir una condición de autorización.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
