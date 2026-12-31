# EFS: retirada del proveedor nativo de lectura y persistencia de identificadores

**Lote 055 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-055.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-055.md).

El EFS histórico de IRIX examinado no equivale a eCryptfs, XFS ni otros sistemas de nombres parecidos. Se retira el proveedor nativo, no las operaciones genéricas VFS ni el formato de medios ya existentes.

## L055-I — Retirada de EFS nativo y sus declaraciones en disco

**Clasificación:** retirada de proveedor específico.

En base, `CONFIG_EFS_FS` es tristate de lectura, requiere BLOCK y selecciona BUFFER_HEAD; se incluye en fs/Kconfig y fs/Makefile. El tipo se registra como `efs`, módulo con alias, `FS_REQUIRES_DEV`; se inicializa caché de inodos antes de publicar, se desregistra en retirada. En destino no existe `fs/efs/`, ni sus entradas de configuración y construcción ni `include/uapi/linux/efs_fs_sb.h`; `include/linux/efs_vh.h` también está ausente, corroborado mediante árbol Git completo sin truncar. El registro MAINTAINERS del proveedor EFS de base (orphan) tampoco aparece en destino. No confundir formato de disco con ABI de syscall ni concluir que se pierden datos o que herramientas de usuario ajenas no puedan interpretarlos.

**Evidencia fijada:** [6.18.66 fs/efs/Kconfig:1–16](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/Kconfig#L1-L16) · [6.18.66 fs/efs/Makefile](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/Makefile) · [6.18.66 fs/Kconfig:312–321](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/Kconfig#L312-L321) · [7.3.10 fs/Kconfig:312–321](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/Kconfig#L312-L321) · [6.18.66 fs/Makefile:90–100](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/Makefile#L90-L100) · [7.3.10 fs/Makefile:90–100](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/Makefile#L90-L100) · [6.18.66 fs/efs/super.c:54–61](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/super.c#L54-L61) · [6.18.66 fs/efs/super.c:120–142](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/super.c#L120-L142) · [6.18.66 MAINTAINERS:9103–9107](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/MAINTAINERS#L9103-L9107) · [7.3.10 MAINTAINERS](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/MAINTAINERS) · [6.18.66 include/uapi/linux/efs_fs_sb.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/efs_fs_sb.h) · [6.18.66 include/linux/efs_vh.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/efs_vh.h).

**Pendiente L055-I:** Verificar configuración y módulos externos, presencia real de registro y montaje; comprobar exposición de la antigua cabecera en headers_install, libros, usuarios y migración sin destruir soportes.

## L055-J — Selección del proveedor y autoridad de montaje

**Clasificación:** retirada nativa con interfaz genérica conservada.

En ambos extremos `get_fs_type` busca registro, intenta cargar `fs-<tipo>` al faltar, vuelve a buscar y obtiene referencia del módulo; la búsqueda cambia de read_lock a RCU en el destino. `fsopen` comprueba may_mount antes de flags/nombre; falta de tipo tras búsqueda retorna `-ENODEV`, no prueba que exista un dispositivo material; un contexto creado aún no es montaje. El camino de mount legado `do_new_mount` también retorna `-ENODEV` si falta el tipo. Por tanto, en 7.3.10 sin proveedor alternativo registrado y con admisión superada, `efs` no será resuelto por el proveedor nativo retirado. No se promete un único errno all-paths: permisos, flags, nombre, medio, módulos y política pueden impedir llegar a esa etapa. El cambio genérico de registro/RCU no se agota aquí.

**Evidencia fijada:** [6.18.66 fs/filesystems.c:265–298](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/filesystems.c#L265-L298) · [7.3.10 fs/filesystems.c:382–413](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/filesystems.c#L382-L413) · [6.18.66 fs/fsopen.c:120–158](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fsopen.c#L120-L158) · [7.3.10 fs/fsopen.c:120–158](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fsopen.c#L120-L158) · [6.18.66 fs/namespace.c:3748–3784](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namespace.c#L3748-L3784) · [7.3.10 fs/namespace.c:3952–3988](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L3952-L3988) · [6.18.66 fs/efs/super.c:54–61](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/super.c#L54-L61).

**Pendiente L055-J:** Reproducir fsopen y mount con distinto privilegio/namespace y configuración; examinar autoload, acceso a bloque, LSM, vida del contexto y delta genérico de registro RCU en lote separado.

## L055-K — Formato de medio, validación y montaje read-only

**Clasificación:** retirada de análisis nativo del medio.

EFS_SUPER=1 y raíz inode 2; dos magics de disco big-endian (`0x072959`, `0x07295a`) frente al magic público de VFS. `efs_vh.h` define header SGI y particiones EFS/SYSV; el antiguo `efs_validate_vh` lee magic, checksum y escoge desplazamiento de la última partición coincidente en el bucle, retorna cero para falta de etiqueta válida (también checksum impropio), con búsqueda posterior de superblock. El superblock convierte magic y campos geométricos/free a CPU; no se observa validación exhaustiva de todos los campos (p.ej. checksum de superblock no se comprueba por esta función). El camino exige bloques de 512 bytes, lee header y superblock, devuelve `-EIO` por lectura fallida o `-EINVAL` por superblock inválido, fuerza SB_RDONLY, obtiene raíz inode y dentry; reconfigure sincroniza y fuerza RO. No inferir integridad del formato por simple identificación ni protección de todas las operaciones ajenas al medio. En destino no hay este parser nativo.

**Evidencia fijada:** [6.18.66 include/uapi/linux/efs_fs_sb.h:16–60](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/efs_fs_sb.h#L16-L60) · [6.18.66 include/linux/efs_vh.h:13–46](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/efs_vh.h#L13-L46) · [6.18.66 fs/efs/efs.h:20–29](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/efs.h#L20-L29) · [6.18.66 fs/efs/super.c:144–238](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/super.c#L144-L238) · [6.18.66 fs/efs/super.c:240–346](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/super.c#L240-L346).

**Pendiente L055-K:** Ejecutar sobre imágenes no destructivas y casos truncados/corruptos, verificar alineación/endianness, fallos y tratamiento exacto de checksum/particiones; no deducir vulnerabilidad ni comparar con otros parsers.

## L055-L — Lectura de inodos, datos y enlace simbólico

**Clasificación:** retirada de operaciones entregadas por el proveedor.

`efs_iget` traduce metadatos de disco: modo, uid/gid, tamaño, tiempos, extents y codificación de dispositivo. Selecciona generic_ro_fops para regulares, operaciones de dir y enlaces, y reconoce inodos especiales; fallo de lectura/validación retorna `-EIO` por el camino indicado. `efs_get_block` retorna `-EROFS` al crear, si bloque excede tamaño retorna 0 sin mapear, si hay mapeo relaciona bloque material; folio de lectura usa block_read_full_folio. Los enlaces leen hasta dos bloques y terminan con NUL; `-ENAMETOOLONG` para tamaño mayor, error de lectura `-EIO`. Solo lectura de datos EFS no implica que todo nodo especial sea inoperante: su apertura/autoridad se rige además por VFS, montaje (nodev etc.), LSM y proveedor. En destino se retiran esas operaciones de EFS, no las llamadas genéricas de archivo.

**Evidencia fijada:** [6.18.66 fs/efs/inode.c:17–30](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/inode.c#L17-L30) · [6.18.66 fs/efs/inode.c:93–176](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/inode.c#L93-L176) · [6.18.66 fs/efs/inode.c:179–220](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/inode.c#L179-L220) · [6.18.66 fs/efs/file.c:13–28](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/file.c#L13-L28) · [6.18.66 fs/efs/symlink.c:15–50](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/symlink.c#L15-L50).

**Pendiente L055-L:** Verificación humana de mapeo indirecto, tamaño y lectura; probar imagen dañada y límites, metadatos, special nodes y autoridad de apertura por separado. Sin equivalencia garantizada con lector externo.

## L055-M — Nombres, iteración y exportación de identificadores

**Clasificación:** retirada de operaciones entregadas por el proveedor.

`efs_readdir` convierte posición en bloque/slot, lee y verifica magic, omite entradas vacías y verifica límites de nombre, emite inode/nombre con DT_UNKNOWN; si no cabe mantiene posición, y en ciertos fallos de lectura/magic interrumpe bucle devolviendo 0 desde este handler. `efs_lookup` busca el nombre y crea alias; el buscador retorna 0 también ante error de lectura/magic, además de no encontrado. No deducir errno final de getdents/lookup por un retorno intermedio ni confundir inexistencia con falta de observación. El tipo registra export_ops; `efs_nfs_get_inode` rechaza inode cero y generación no coincidente cuando se especifica (`-ESTALE`); helpers fh_to_dentry/fh_to_parent usan éste. La retirada hace desaparecer dicho proveedor, no elimina genéricos getdents, readlink o handles de otros FS.

**Evidencia fijada:** [6.18.66 fs/efs/dir.c:13–103](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/dir.c#L13-L103) · [6.18.66 fs/efs/namei.c:16–108](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/namei.c#L16-L108) · [6.18.66 fs/efs/super.c:107–118](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/super.c#L107-L118).

**Pendiente L055-M:** Pruebas de directorio truncado, buffers, avance de cursor, errores VFS y generación, exportación NFS y name_to_handle/open_by_handle bajo autoridad. No certificar integridad o ausencia por resultado vacío.

## L055-N — statfs, constantes persistentes y clasificación de magic.h

**Clasificación:** retirada del proveedor con identidad declarativa persistente; adiciones ajenas pendientes.

`efs_statfs` devuelve f_type `EFS_SUPER_MAGIC` 0x414A53, bloque 512, deriva bloques/inodos de geometría, expone contadores leídos y fsid desde bd_dev; los magics de disco son otros. La constante `EFS_SUPER_MAGIC` permanece idéntica en la UAPI de destino; no prueba que un volumen se monte ni que exista operación EFS statfs. Además el delta de líneas en magic.h es aditivo: `CONFIGFS_MAGIC`, `GUEST_MEMFD_MAGIC`, `NULL_FS_MAGIC` y `FAIL_FS_MAGIC`; no se ha contrastado la operación de los proveedores respectivos, reservar para lote posterior. Ni constante ni número de magic basta para identidad del recurso, vida, autoridad o validez del contenido. Las syscalls statfs/fstatfs genéricas no se declaran retiradas.

**Evidencia fijada:** [6.18.66 fs/efs/super.c:348–367](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/super.c#L348-L367) · [6.18.66 fs/efs/efs.h:20–29](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/efs/efs.h#L20-L29) · [6.18.66 include/uapi/linux/efs_fs_sb.h:16–23](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/efs_fs_sb.h#L16-L23) · [6.18.66 include/uapi/linux/magic.h:18–26](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/magic.h#L18-L26) · [7.3.10 include/uapi/linux/magic.h:18–27](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/magic.h#L18-L27) · [6.18.66 include/uapi/linux/magic.h:98–107](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/magic.h#L98-L107) · [7.3.10 include/uapi/linux/magic.h:99–111](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/magic.h#L99-L111) · [7.3.10 include/uapi/linux/magic.h:5–15](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/magic.h#L5-L15).

**Pendiente L055-N:** Contrastar statfs/fstatfs, compat, desbordamientos de geometría y fsid sobre imágenes válidas/anómalas; luego examinar los cuatro proveedores nuevos de magic.h sin descontar su cobertura por mera referencia de ruta.

**Límite:** no se han montado imágenes, construido kernels, ejecutado pruebas de ABI/compat o ensayos del almacenamiento; no se ha examinado exhaustivamente el cambio genérico VFS ni otros proveedores. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
