# Configfs: identificación pública y configuración efectiva

**Lote 056 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-056.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-056.md).

Se contrasta la incorporación de CONFIGFS_MAGIC sin contabilizar de nuevo magic.h del lote 055; se examinan el proveedor preexistente y casos focalizados de operación y ciclo de vida.

## L056-A — CONFIGFS_MAGIC: de constante privada a declaración UAPI

**Clasificación:** delta declarativo; proveedor anterior persistente.

En 6.18.66 el valor 0x62656570 ya se define en mount.c y asigna a s_magic; 7.3.10 mueve la definición a include/uapi/linux/magic.h, sin cambiar valor ni camino de simple_statfs, que expone s_magic como f_type y deriva fsid de s_dev. No aparece un FS nuevo por la declaración. El tipo configfs, alias y registro se conservan; se crea un punto de montaje sysfs y se registra el tipo tras crear su caché. El directorio anunciado, el tipo registrado, el montaje y la existencia de un subsistema de configuración son testigos diferentes. No confundir el magic con autorización.

**Evidencia fijada:** [6.18.66 fs/configfs/mount.c:19–41](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/mount.c#L19-L41) · [7.3.10 fs/configfs/mount.c:12–39](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/mount.c#L12-L39) · [6.18.66 fs/configfs/mount.c:63–133](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/mount.c#L63-L133) · [7.3.10 fs/configfs/mount.c:61–131](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/mount.c#L61-L131) · [6.18.66 fs/configfs/mount.c:136–171](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/mount.c#L136-L171) · [7.3.10 fs/configfs/mount.c:134–169](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/mount.c#L134-L169) · [6.18.66 include/uapi/linux/magic.h:5–15](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/magic.h#L5-L15) · [7.3.10 include/uapi/linux/magic.h:5–15](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/magic.h#L5-L15) · [6.18.66 fs/libfs.c:43–53](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/libfs.c#L43-L53) · [7.3.10 fs/libfs.c:43–53](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/libfs.c#L43-L53) · [6.18.66 fs/configfs/Kconfig](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/Kconfig) · [7.3.10 fs/configfs/Kconfig](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/Kconfig).

**Pendiente L056-A:** Ensayar configuración built-in/módulo, montaje, statfs/fstatfs y permisos; separación entre identificador declarativo y disponibilidad efectiva.

## L056-B — Publicación de objeto y liberación de superblock/dentry

**Clasificación:** delta interno con incidencia de ciclo de vida.

Configfs mantiene get_tree_single, root e identificación; cambia kill_sb de kill_litter_super (en base realiza d_genocide antes de kill_anon_super) a kill_anon_super directo. Se acompaña de uso de d_make_persistent en creación de dentries en dir.c, frente a d_instantiate; el código de detach y referencias también cambia. No inferir fuga ni equivalencia de limpieza solo por la firma del hook. El cambio no altera por sí solo el valor statfs ni los permisos del cliente; la comprobación de ciclo de vida pertenece al proveedor efectivo.

**Evidencia fijada:** [6.18.66 fs/configfs/mount.c:100–133](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/mount.c#L100-L133) · [7.3.10 fs/configfs/mount.c:98–131](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/mount.c#L98-L131) · [6.18.66 fs/super.c:1295–1310](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/super.c#L1295-L1310) · [7.3.10 fs/super.c:1312–1319](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/super.c#L1312-L1319) · [6.18.66 fs/configfs/dir.c:296–329](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/dir.c#L296-L329) · [7.3.10 fs/configfs/dir.c:297–330](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/dir.c#L297-L330) · [6.18.66 fs/configfs/dir.c:365–398](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/dir.c#L365-L398) · [7.3.10 fs/configfs/dir.c:366–399](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/dir.c#L366-L399).

**Pendiente L056-B:** Cotejar todo delta dcache y persistencia de dentries, desregistro con referencias, fallos de mount y desmontaje; no extrapolar a VFS completo.

## L056-C — Creación, dependencias y retirada de configuración

**Clasificación:** contexto focalizado y cambios de nombres/referencias.

El mkdir no es simple almacenamiento: el padre debe estar listo, admitir creación y exponer make_group/make_item; se toma referencia de módulos, se invoca callback y se enlaza objeto antes de publicar ready, con rollback de los pasos registrados si falla. Destino usa snapshot de nombre de dentry; la base y destino conservan admisión y flujo de publicación. Rmdir rechaza grupos por defecto, dependencias (-EBUSY), coordina symlink/detach y marca frag_dead tras adquirir semáforo killable; contempla rollback por -EINTR. Symlink requiere allow_link del proveedor, resuelve objetivo, revalida permiso tras liberar y readquirir lock, y puede llamar drop_link si crear falla. La identidad visible del objeto y la reacción del callback no son idénticas.

**Evidencia fijada:** [6.18.66 fs/configfs/dir.c:1318–1498](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/dir.c#L1318-L1498) · [7.3.10 fs/configfs/dir.c:1298–1476](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/dir.c#L1298-L1476) · [6.18.66 fs/configfs/dir.c:1502–1609](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/dir.c#L1502-L1609) · [7.3.10 fs/configfs/dir.c:1478–1585](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/dir.c#L1478-L1585) · [6.18.66 fs/configfs/symlink.c:149–227](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/symlink.c#L149-L227) · [7.3.10 fs/configfs/symlink.c:149–227](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/symlink.c#L149-L227) · [7.3.10 Documentation/filesystems/configfs.rst:458–474](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/filesystems/configfs.rst#L458-L474).

**Pendiente L056-C:** Probar callbacks de subsistemas concretos, dependencias, rollback, concurrencia, autoridad y persistencia post-rmdir; no suponer que todo callback es atómico.

## L056-D — Admisión de atributos y semántica de texto

**Clasificación:** contexto focalizado; proveedor persistente.

Open del atributo comprueba fragmento vivo, objeto y atributo, referencia al módulo y modo de inode/callback disponible (errores ENOENT, EINVAL, ENODEV, EACCES según etapa). La lectura invoca show bajo semáforo cuando necesita llenar buffer; el buffer se puede llenar antes de copiar a usuario y avance se basa en lo copiado. Escritura copia hasta SIMPLE_ATTR_SIZE-1, termina NUL, marca necesidad de refresco e invoca store con longitud copiada; retorno del callback gobierna resultado, y pos avanza si positivo. El formato y efectos son del subsistema, no del magic. No equiparar un fd válido a un objeto permanentemente vivo, ni error de copia a ausencia de efectos del show.

**Evidencia fijada:** [6.18.66 fs/configfs/file.c:56–104](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/file.c#L56-L104) · [7.3.10 fs/configfs/file.c:56–104](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/file.c#L56-L104) · [6.18.66 fs/configfs/file.c:180–234](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/file.c#L180-L234) · [7.3.10 fs/configfs/file.c:180–234](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/file.c#L180-L234) · [6.18.66 fs/configfs/file.c:290–378](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/file.c#L290-L378) · [7.3.10 fs/configfs/file.c:290–377](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/file.c#L290-L377).

**Pendiente L056-D:** Probar transferencia parcial, buffer, callbacks erróneos, desaparición del fragmento, modo, LSM y autoridad del subsistema; diferenciar VFS de callback.

## L056-E — Atributos binarios: consumo y confirmación de cierre

**Clasificación:** contexto persistente; discrepancia documental.

Las escrituras binarias se acumulan en buffer, no admiten conmutar desde lectura, comprueban límite configurado y crecimiento, pueden devolver ETXTBSY/EFBIG/ENOMEM/EFAULT. Al release, si hubo intención de escritura y el fragmento vive, se invoca bin_attr->write con buffer/tamaño y se ignora su retorno; release devuelve 0 y libera. La documentación de ambos extremos dice comprobar el retorno de close para verificar finalización: el callback ignorado muestra que no acredita la reacción efectiva de esa vía. No afirmar que close nunca falla ni que el usuario puede observar el resultado del callback por esa ruta; tampoco acreditar que dato materializado coincide con bytes aceptados.

**Evidencia fijada:** [6.18.66 fs/configfs/file.c:236–288](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/file.c#L236-L288) · [7.3.10 fs/configfs/file.c:236–288](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/file.c#L236-L288) · [6.18.66 fs/configfs/file.c:401–438](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/configfs/file.c#L401-L438) · [7.3.10 fs/configfs/file.c:400–437](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/configfs/file.c#L400-L437) · [6.18.66 Documentation/filesystems/configfs.rst:54–78](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/filesystems/configfs.rst#L54-L78) · [7.3.10 Documentation/filesystems/configfs.rst:54–78](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/filesystems/configfs.rst#L54-L78).

**Pendiente L056-E:** Cotejar código genérico close y callback de consumidores; confirmar con ensayo de callback fallido, duplicación de fd, cierre final y retirada concurrente. Mantener discrepancia documentación/código.

**Límite:** no se han probado ABI, permisos, concurrencia, hardware o ejecución; no se ha cotejado íntegramente el código auxiliar. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
