# NFSD: exportaciones y configuración

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 071](lote-071.json) · [Cruce man-pages](man-pages-lote-071.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado; sin ejecución del kernel, solicitudes Netlink, NFS, compilación ni revisión textual integral. Acreditaciones previas sólo contextuales.

## L071-H — Ampliación de familia NFSD y política

**Clasificación:** ampliación de UAPI conservando IDs previos.

Los nueve comandos previos permanecen numerados; se añaden IDs 10–19 para notificación, GET/SET export y expkey, flush, tres unlock y estadísticas. Políticas generadas distinguen tamaños, anidación, flags de operaciones; estadísticas y RPC GET no llevan admin-perm aquí, sin concluir acceso universal. No se sustituye la interfaz proc por la familia netlink.

**Evidencia:** [nfsd.yaml · 6.18.66 · L1-L224](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/nfsd.yaml#L1-L224) · [nfsd.yaml · 7.3.10 · L1-L636](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/nfsd.yaml#L1-L636) · [nfsd_netlink.h · 6.18.66 · L1-L96](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nfsd_netlink.h#L1-L96) · [nfsd_netlink.h · 7.3.10 · L1-L291](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nfsd_netlink.h#L1-L291) · [netlink.c · 7.3.10 · L1-L250](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/netlink.c#L1-L250).

**Verificación pendiente:** Cotejar generación, privilegios y disponibilidad; probar solicitudes, ABI, compat, y consumidores previos.

## L071-I — Configuración de servidor, min_threads y fh_key

**Clasificación:** extensión administrativa y restricciones.

SET añade min_threads y fh_key; la clave exige 16 bytes conforme a política, se extrae en dos mitades little-endian y sólo se cambia con servidor detenido bajo mutex. No se devuelve la clave en GET; sp_nrthrmax por pool no es necesariamente número instantáneo de hilos en ejecución. Actualizaciones de configuración pueden preceder a error posterior; no se presupone rollback transaccional.

**Evidencia:** [nfsctl.c · 6.18.66 · L1647-L1720](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/nfsd/nfsctl.c#L1647-L1720) · [nfsctl.c · 7.3.10 · L1649-L1777](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L1649-L1777) · [nfsctl.c · 7.3.10 · L1786-L1845](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L1786-L1845).

**Verificación pendiente:** Probar estado parado/en marcha, valores límite, endian, concurrencia, errores tardíos, lectura y autoridad; no exponer material de claves.

## L071-J — Caché expkey

**Clasificación:** nueva operación administrativa de exportación.

GET emite entradas y cursor; SET valida dominio, tipo y longitud FSID, expiración, entrada negativa o ruta, y procede al update y cache_flush según recorrido. Bucle admite actualizaciones parciales antes de un error posterior; seqno del volcado no es identidad de actualización demostrada. No asumir efectividad de autorización NFS por el mero éxito de SET.

**Evidencia:** [export.c · 7.3.10 · L334-L428](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/export.c#L334-L428) · [export.c · 7.3.10 · L440-L539](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/export.c#L440-L539) · [export.c · 7.3.10 · L551-L579](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/export.c#L551-L579).

**Verificación pendiente:** Ensayar resoluciones, FSID, rutas, expiración, caducidad, actualizaciones parciales, namespace y autorización efectiva.

## L071-K — Caché svc_export

**Clasificación:** nueva operación y discrepancia de alcance.

GET vuelca entradas de exportación; SET valida dominio/ruta/expiry, IDs anónimos, UUID, secinfo, fslocations, flags y xprtsec. Tras check_export exitoso, una entrada positiva ya expirada puede seguir la limpieza sin actualización y devolver 0: incertidumbre estática, no fallo reproducido. El conjunto requerido y actualización no garantizan por sí solos atomicidad; no se atribuyen derechos de acceso.

**Evidencia:** [export.c · 7.3.10 · L660-L760](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/export.c#L660-L760) · [export.c · 7.3.10 · L840-L1035](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/export.c#L840-L1035) · [export.c · 7.3.10 · L1047-L1075](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/export.c#L1047-L1075).

**Verificación pendiente:** Verificar intención del caso expirado, mapeos, máscaras xprtsec, rollback, durabilidad y efectos de exportación en ejecución.
