# Cruce con man-pages 6.20 → 6.21 — lote 003

> [Índice](README.md) · [Cotejo global de man-pages](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Manifiesto del lote 003](lote-003.json)

La documentación kernel y el corpus de manuales evolucionan de forma independiente. Se reutilizan las comparaciones de archivo del primer corte, sin certificar todavía traducciones de 6.21.

| Página | Resultado del cotejo del corpus | Adenda del kernel |
|---|---|---|
| chdir(2) | Idéntica byte a byte | [Ficha](raiz-vfs.md) |
| fcntl(2) | Revisión textual pendiente | [Ficha](delegaciones.md) |
| fsconfig(2) | Idéntica byte a byte | [Ficha](montajes.md) |
| fsmount(2) | Idéntica byte a byte | [Ficha](montajes.md) |
| fsopen(2) | Idéntica byte a byte | [Ficha](montajes.md) |
| ioctl(2) | Idéntica byte a byte | [Ficha](montajes.md) |
| listmount(2) | Igual tras normalización del primer corte | [Ficha](montajes.md) |
| mkdir(2) | Idéntica byte a byte | [Ficha](delegaciones.md) |
| mount(2) | Revisión textual pendiente | [Ficha](montajes.md) |
| open(2) | Igual tras normalización del primer corte | [Ficha](apertura.md) |
| open_tree(2) | Idéntica byte a byte | [Ficha](montajes.md) |
| openat2(2) | Idéntica byte a byte | [Ficha](apertura.md) |
| pivot_root(2) | Igual tras normalización del primer corte | [Ficha](raiz-vfs.md) |
| rename(2) | Revisión textual pendiente | [Ficha](delegaciones.md) |
| setns(2) | Igual tras normalización del primer corte | [Ficha](montajes.md) |
| statfs(2) | Idéntica byte a byte | [Ficha](raiz-vfs.md) |
| statmount(2) | Idéntica byte a byte | [Ficha](montajes.md) |
| umount(2) | Idéntica byte a byte | [Ficha](raiz-vfs.md) |
| unlink(2) | Idéntica byte a byte | [Ficha](delegaciones.md) |

**Desfase confirmado:** open_tree(2), fsmount(2), statmount(2), openat2(2), mkdir(2), unlink(2) y chdir(2) permanecen idénticas en las dos ediciones del corpus aunque los contratos del kernel asociados se amplían o cambian (chdir(2) incluye fchdir). El cribado de pivot_root(2) no detectó diferencia textual residual. No se infiere que el manual tenga una afirmación errónea específica sin leer la cláusula correspondiente: se constata la necesidad de adendas vinculadas a la fuente del kernel. Fcntl, mount y rename conservan la revisión textual y de equivalencia inglés-castellano pendiente.

Se mantiene el corpus español histórico. Este documento no sustituye las traducciones ni una revisión directa de cada nueva edición.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
