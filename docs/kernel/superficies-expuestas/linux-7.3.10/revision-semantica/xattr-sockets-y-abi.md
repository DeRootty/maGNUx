# Atributos extendidos: sockets y ABI

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 072](lote-072.json) · [Cruce man-pages](man-pages-lote-072.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, sin ejecutar kernel, NFS, ioctl, sysfs, discos o diagnósticos. Acreditaciones previas sólo contextuales.

## L072-D — xattr_args y entrega de puntero

**Clasificación:** rectificación de anotación UAPI; layout focal preservado.

Suprimir anotación __user de valor entero alineado no cambia la declaración de tamaño binario. Microensayo GNU11 x86-64: size 16, align 8, offsets 0/8/12 en ambas. setxattrat/getxattrat conservan copia estructurada, comprobación mínima y PAGE_SIZE, conversión u64_to_user_ptr y flags cero para GET. No convierte el entero en puntero nativo ni autoriza acceso directo; L013 contextual, sin nuevo número de syscall.

**Evidencia:** [xattr.h · 6.18.66 · L17-L30](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/xattr.h#L17-L30) · [xattr.h · 7.3.10 · L17-L30](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/xattr.h#L17-L30) · [xattr.c · 6.18.66 · L719-L741](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xattr.c#L719-L741) · [xattr.c · 7.3.10 · L740-L762](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xattr.c#L740-L762) · [xattr.c · 6.18.66 · L863-L886](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xattr.c#L863-L886) · [xattr.c · 7.3.10 · L880-L903](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xattr.c#L880-L903).

**Verificación pendiente:** Contrastar compat x32/i386 y otras ABI, encabezados instalados, tamaños, flags, copy y errores reales.

## L072-E — Espacio user.* y sockets

**Clasificación:** ampliación funcional VFS y sockfs.

Base restringía user.* a ficheros regulares/directorios; destino añade sockets y exige propietario o capacidad para escritura en sockets y directorios sticky, además de inode_permission. trusted.* conserva CAP_SYS_ADMIN y diferencia EPERM de ENODATA; security/system quedan a filesystem/LSM. Sockfs incorpora almacenamiento por inode y handlers user.* GET/SET con límites, listado incluye nombre de protocolo ya existente; inicializa y libera almacenamiento. No confundir socket de sockfs con cualquier tipo de fd ni ampliar autonomía de usuario de forma indiscriminada. Helper sock_read_xattr interno comprueba que el fichero represente ese socket; no es syscall.

**Evidencia:** [xattr.c · 6.18.66 · L113-L157](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xattr.c#L113-L157) · [xattr.c · 7.3.10 · L114-L179](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xattr.c#L114-L179) · [socket.c · 6.18.66 · L420-L426](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c#L420-L426) · [socket.c · 7.3.10 · L313-L355](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c#L313-L355) · [socket.c · 7.3.10 · L439-L498](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c#L439-L498) · [socket.c · 7.3.10 · L646-L671](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c#L646-L671).

**Verificación pendiente:** Probar propietarios, idmap, permisos y LSM en sockets de distintos proveedores, fd/path, tipos y ciclo de vida; no afirmar cobertura de sockets de otros filesystem.

## L072-F — Límites y listado xattr

**Clasificación:** cambio de almacenamiento y recorrido de listado.

SET limitado contabiliza especulativamente contador y tamaño por inode, revierte carga ante fallo y descuenta anterior tras reemplazo/eliminación; puede devolver ENOSPC antes de sustituir un valor cuando se alcanza límite. Fallback de vfs_listxattr usa remaining modificado por security_inode_listsecurity en vez de comparar retorno con tamaño; no se ha contrastado cada LSM. No asegurar atomicidad de múltiples operaciones ni equivalencia de errores, ni asignar cifras no revalidadas de límites.

**Evidencia:** [xattr.c · 7.3.10 · L1507-L1571](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xattr.c#L1507-L1571) · [xattr.c · 7.3.10 · L508-L527](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xattr.c#L508-L527) · [xattr.c · 6.18.66 · L485-L507](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xattr.c#L485-L507).

**Verificación pendiente:** Cotejar constantes de límites, hash/RCU, LSM, carrera y reemplazo al límite; ensayar listado por tamaño y errores.
