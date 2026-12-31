# nullfs y failfs: confirmaciones de identidad del filesystem

**Lote 056 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-056.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-056.md).

Cotejo complementario de la relación declarativa con proveedor y statfs; los contratos de raíz y fchroot pertenecen al lote 003. El archivo registra dos entradas contextuales, no nuevas superficies ni dos nuevos contratos independientes.

## L056-M — nullfs: identidad declarada y proveedor efectivo

**Clasificación:** ampliación contextual del lote 003; no nuevo contrato de VFS.

El [lote 003](raiz-vfs.md) ya acredita root interno, montaje vacío e inmutabilidad, lectura EOF y descarte en archivo nulo. Aquí se confirma el proveedor concreto de NULL_FS_MAGIC: s_magic, s_op y simple_statfs, que escribe f_type con s_magic. La ruta genérica statfs_by_dentry aplica security_sb_statfs antes del callback. Una referencia previa a la cabecera no era suficiente para acreditar esa relación; no se cuenta otra vez la operación raíz ni CLONE_EMPTY_MNTNS. No es un tipo montable libremente desde user space.

**Evidencia fijada:** [7.3.10 fs/nullfs.c:11–12](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nullfs.c#L11-L12) · [7.3.10 fs/nullfs.c:130–185](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nullfs.c#L130-L185) · [7.3.10 fs/libfs.c:43–53](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/libfs.c#L43-L53) · [7.3.10 fs/statfs.c:55–70](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/statfs.c#L55-L70) · [7.3.10 include/uapi/linux/magic.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/magic.h).

**Pendiente L056-M:** Conservar pruebas L003: permisos, raíz, namespace, accesibilidad efectiva y statfs/fstatfs en objetos alcanzables.

## L056-N — failfs: diferencia entre número de tipo y operación statfs

**Clasificación:** confirmación contextual del lote 003; no nuevo contrato de fchroot.

El [lote 003](raiz-vfs.md) ya documenta fchdir/fchroot, FD_FAILFS_ROOT, prohibición de lookup y statfs. Aunque FAIL_FS_MAGIC esté en la cabecera y asignado al superblock, el callback devuelve EOPNOTSUPP: el número no constituye por sí solo un f_type recuperable. La documentación aclara que los fd de directorio explícitos siguen siendo anclajes; no equivale a revocarlos. El camino VFS puede denegar antes del callback; no se afirma un errno final universal. La entrada y salida, getcwd y la syscall fchroot no se recontabilizan.

**Evidencia fijada:** [7.3.10 fs/failfs.c:25–83](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/failfs.c#L25-L83) · [7.3.10 fs/failfs.c:85–137](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/failfs.c#L85-L137) · [7.3.10 fs/statfs.c:55–70](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/statfs.c#L55-L70) · [7.3.10 Documentation/filesystems/failfs.rst:7–73](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/filesystems/failfs.rst#L7-L73) · [7.3.10 fs/open.c:571–665](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/open.c#L571-L665) · [7.3.10 include/uapi/linux/magic.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/magic.h).

**Pendiente L056-N:** Conservar pruebas L003 de anclajes, credenciales, LSM, getcwd y errores reales; no cerrar pendientes previos por esta confirmación.

**Límite:** no se han probado ABI, permisos, concurrencia, hardware o ejecución; no se ha cotejado íntegramente el código auxiliar. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
