# Inventario diferencial de la interfaz externa — 6.18.66 → 7.3.10

> [Índice diferencial](README.md) · [Manifiesto de rutas y blobs](inventario.json)

Comparación reproducible de los árboles Git de las revisiones fijadas. Se cuentan únicamente objetos blob (incluidos enlaces simbólicos si los hubiera); se compara la ruta relativa, el SHA de objeto y el modo. Ambos árboles se obtuvieron por subárbol, con `truncated=false`. Se desglosan las entradas de ABI por familia para preservar su clasificación; se cuenta también el archivo README de ABI, que explica la clasificación.

**T-005 (26-12-2026):** 198 rutas de la revisión de destino afectadas por HTTP 429 se volvieron a verificar por objeto Git exacto, incluidos los documentos diferenciales. [Evidencia por ruta](../../../notas/t005-linux-7.3.10-20261226.json). El resultado no certifica disponibilidad web, contrato semántico ni ejecución.

| Subárbol | Base | Destino | Añadidos | Retirados de ruta | Modificados | Idénticos |
|---|---:|---:|---:|---:|---:|---:|
| `Documentation/ABI` | 660 | 699 | 40 | 1 | 62 | 597 |
| `Documentation/userspace-api` | 479 | 486 | 7 | 0 | 160 | 319 |
| `include/uapi` | 963 | 960 | 23 | 26 | 186 | 751 |
| `arch/x86/include/uapi` | 50 | 50 | 0 | 0 | 7 | 43 |
| `arch/x86/entry/syscalls` | 3 | 3 | 0 | 0 | 2 | 1 |

### Registros ABI por categoría

| Categoría | Base | Destino | Nuevos | Retirados de ruta | Modificados | Idénticos |
|---|---:|---:|---:|---:|---:|---:|
| stable | 49 | 52 | 3 | 0 | 5 | 44 |
| testing | 569 | 603 | 35 | 1 | 55 | 513 |
| obsolete | 24 | 26 | 2 | 0 | 1 | 23 |
| removed | 17 | 17 | 0 | 0 | 0 | 17 |
| README | 1 | 1 | 0 | 0 | 1 | 0 |

El inventario anterior de 659 registros ABI excluía README; aquí hay 660 blobs de base y 699 de destino. Una entrada nueva puede estar en la categoría obsolete; no implica una nueva capacidad. Una ruta eliminada (por ejemplo `testing/sysfs-kernel-dmabuf-buffers`) exige investigar el contrato, no concluir que desapareció la interfaz. Se preservan en el manifiesto los nombres y los blobs de cada cambio, incluso las cabeceras públicas de drivers y archivos que no pertenezcan a la ABI x86.

## Nuevas rutas de documentación UAPI

- [`fwctl/bnxt_fwctl.rst`](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/fwctl/bnxt_fwctl.rst)
- [`liveupdate.rst`](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/liveupdate.rst)
- [`media/drivers/mali-c55.rst`](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/drivers/mali-c55.rst)
- [`media/v4l/metafmt-arm-mali-c55.rst`](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/metafmt-arm-mali-c55.rst)
- [`media/v4l/metafmt-rppx1.rst`](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/metafmt-rppx1.rst)
- [`media/v4l/v4l2-isp.rst`](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/v4l2-isp.rst)
- [`rseq.rst`](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/rseq.rst)

## Priorización documental

- KSE-01/KSE-09: tablas x86, cabeceras genéricas y modos de RSEQ; detalles de las tres incorporaciones en [syscalls](syscalls.md).
- KSE-15: credenciales, Landlock, seccomp, `prctl`, pidfd y variantes de clone. Comparar constantes **y** reglas de autorización.
- KSE-04/05/06/12/13: montaje, atributos VFS, interfaces por archivos, ioctl y Netlink. Comparar estructuras, comandos, registros `What:`, comportamiento y disponibilidad, no solo el nombre del archivo.
- KSE-10/11/14/16/17/18: memoria, cgroups, IPC, módulos, energía y observabilidad; seguir las rutas cambiadas del manifiesto y verificar cambios efectivos fuera de estos subárboles.

**Límites:** los cinco subárboles no incluyen las implementaciones completas, Kconfig ni todas las cabeceras específicas de otras arquitecturas; no son el universo de entradas a userland. No se declara seguridad, compatibilidad binaria total o estabilidad por coincidencia de blob.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
