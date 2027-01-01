# NFSD y LOCKD: desbloqueos, estadísticas y alcance

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 071](lote-071.json) · [Cruce man-pages](man-pages-lote-071.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado; sin ejecución del kernel, solicitudes Netlink, NFS, compilación ni revisión textual integral. Acreditaciones previas sólo contextuales.

## L071-L — Vaciado y desbloqueos, alcance material

**Clasificación:** nuevas operaciones administrativas.

Flush usa máscara 1/2 y cachés del namespace bajo lock; notificación comparte patrón de solicitudes de caché. Unlock por IP valida longitud según familia; el comentario indica efecto entre namespaces por lockd global (no corroboración integral). Unlock filesystem resuelve ruta y desbloquea por superblock antes de comprobar NFSD_NET_UP para revocación NFSv4: posible efecto previo a EINVAL. Unlock export afecta ruta/exportación y exige NFSD_NET_UP, no equivale a todo superblock. Separar permiso de despacho, namespace y alcance material.

**Evidencia:** [nfsctl.c · 7.3.10 · L2409-L2431](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L2409-L2431) · [nfsctl.c · 7.3.10 · L2682-L2746](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L2682-L2746) · [nfsctl.c · 7.3.10 · L2755-L2787](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L2755-L2787) · [nfsctl.c · 7.3.10 · L2805-L2833](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L2805-L2833).

**Verificación pendiente:** Probar autoridad, efectos entre namespaces, configuración, rutas, locks por IP/superblock/export y efectos parciales antes de error.

## L071-M — Estadísticas servidor y ABI procfs DRC

**Clasificación:** nueva consulta netlink y documento de interfaz preexistente.

Volcado netlink emite escalares una vez y secciones por versión/índice en multipart; contadores u64 y u32 según campo, sin garantía de instante atómico. La nueva entrada ABI de /proc/fs/nfsd/reply_cache_stats fecha marzo 2013, KernelVersion 3.10; registro read-only y emisión de diez campos ya existían en base. Etiquetas, no posiciones, identifican campos; contadores per-CPU no acreditan snapshot o reset. Sólo solapamiento parcial de hits/misses/nocache con consulta netlink; no crear nueva interfaz por nueva documentación.

**Evidencia:** [procfs-nfsd-reply_cache_stats · 7.3.10 · L1-L38](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/procfs-nfsd-reply_cache_stats#L1-L38) · [nfscache.c · 6.18.66 · L644-L666](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/nfsd/nfscache.c#L644-L666) · [nfscache.c · 7.3.10 · L647-L669](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfscache.c#L647-L669) · [nfsctl.c · 6.18.66 · L1310-L1311](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/nfsd/nfsctl.c#L1310-L1311) · [nfsctl.c · 7.3.10 · L1319-L1320](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L1319-L1320) · [nfsctl.c · 7.3.10 · L2452-L2494](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L2452-L2494) · [nfsctl.c · 7.3.10 · L2590-L2680](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L2590-L2680).

**Verificación pendiente:** Contrastar permisos proc, tamaños/overflow, sumas concurrentes, documentación histórica, multipart, compat y consumidores.

## L071-N — LOCKD: regeneración sin nueva operación

**Clasificación:** primera referencia literal; contrato focal preservado.

YAML idéntico; cabecera y netlink.c cambian comentario de regeneración sin nuevo comando. Cuerpos GET/SET de grace examinados son iguales; SET requiere atributo y admin-perm, GET no tiene ese flag. Estado por namespace y actualización de valores globales para init_net. No se concluye identidad de svc.c completo ni alcance global a partir de la cabecera.

**Evidencia:** [lockd.yaml · 6.18.66 · L1-L45](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/lockd.yaml#L1-L45) · [lockd.yaml · 7.3.10 · L1-L45](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/lockd.yaml#L1-L45) · [lockd_netlink.h · 6.18.66 · L1-L29](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/lockd_netlink.h#L1-L29) · [lockd_netlink.h · 7.3.10 · L1-L30](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/lockd_netlink.h#L1-L30) · [netlink.c · 6.18.66 · L1-L44](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/lockd/netlink.c#L1-L44) · [netlink.c · 7.3.10 · L1-L45](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/lockd/netlink.c#L1-L45) · [svc.c · 6.18.66 · L738-L817](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/lockd/svc.c#L738-L817) · [svc.c · 7.3.10 · L712-L791](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/lockd/svc.c#L712-L791).

**Verificación pendiente:** Probar configuración, alcance de cambios globales/init_net, lectura, privilegios, concurrencia y demás cambios de svc.c.
