# CD-20261220-071 — Traslado e incorporación de montajes

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-071.json) · [Base](https://github.com/DeRootty/maGNUx/commit/92027f000aefa1d03dc7616aac0d9361af2e8864)

20-12-2026. Se incorpora una página. El acumulado alcanza 450 de 501 (89,82 %). Quedan 51 pendientes.

## CD-20261220-071-01 — [move_mount(2)](../move_mount.md) · [Original roff](../original/move_mount.2)

El borrador desfiguraba los argumentos de ruta vacía, traducía la resolución del enlace simbólico como «desdénlo» y confundía actualizar un árbol con acelerarlo. Se precisaron el papel de cada descriptor, el seguimiento de enlaces, la modificación del destino con MOVE_MOUNT_SET_GROUP y las nueve reglas de MOVE_MOUNT_BENEATH.

Se cotejaron 10 apartados y se conservaron los bloques literales (9).

Se verificó el orden de los ocho indicadores y las diecisiete entradas de error. Se compararon los siete ejemplos con el roff, normalizando espacios y escapes de presentación.

### Diferencia entre el manual y Linux 6.18.66

| Extremo | Nombre que emplea el manual para evitar el automontaje | Indicador que activa LOOKUP_AUTOMOUNT en el núcleo |
| --- | --- | --- |
| Origen | MOVE_MOUNT_F_NO_AUTOMOUNT | MOVE_MOUNT_F_AUTOMOUNTS (0x02) |
| Destino | MOVE_MOUNT_T_NO_AUTOMOUNT | MOVE_MOUNT_T_AUTOMOUNTS (0x20) |

La [cabecera UAPI](https://github.com/gregkh/linux/blob/v6.18.66/include/uapi/linux/mount.h) y la [implementación de move_mount](https://github.com/gregkh/linux/blob/v6.18.66/fs/namespace.c#L4529) muestran que los indicadores de la última columna solicitan el seguimiento de automontajes. Los nombres de la columna central no figuran en esa cabecera. Sustituir solo el nombre invertiría el sentido. La traducción conserva ambas entradas originales con una advertencia explícita. El código también rechaza con EINVAL la combinación de MOVE_MOUNT_BENEATH y MOVE_MOUNT_SET_GROUP tras la comprobación de permisos.

### Prueba de los ejemplos

En Linux 6.18.64 x86_64 se compilaron los siete fragmentos dentro de un programa de prueba con GCC, -Wall y -Werror. Se sustituyeron las funciones de montaje por funciones simuladas que verificaron los argumentos. Se comprobaron los seis usos de move_mount(), la reutilización del mismo descriptor para tres destinos consecutivos, la configuración de ext4, la clonación con OPEN_TREE_CLONE y las tres llamadas equivalentes a mount(). Se comprobó con nm que el ejecutable no importaba funciones de montaje.

No se accedió a los dispositivos del ejemplo ni se modificaron montajes. La inspección del código de Linux 6.18.66 no demuestra el comportamiento en ejecución.

Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
