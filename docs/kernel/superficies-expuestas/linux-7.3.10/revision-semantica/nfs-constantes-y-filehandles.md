# NFS: constantes y filehandles

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 072](lote-072.json) · [Cruce man-pages](man-pages-lote-072.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, sin ejecutar kernel, NFS, ioctl, sysfs, discos o diagnósticos. Acreditaciones previas sólo contextuales.

## L072-A — Constantes NFSv4 retiradas de UAPI

**Clasificación:** cambio de exposición de C; valores internos preservados.

La UAPI deja de declarar NFS4_VERIFIER_SIZE y NFS4_FHSIZE como macros; en destino la cabecera generada interna nfs4_1.h las define como constantes enum 8 y 128, incluida por linux/nfs4.h. El tamaño interno de nfs_fh conserva NFS_MAXFHSIZE 128; no concluir que las dos macros sobrevivan para consumidores de usuario o que se reduzca el protocolo. Microensayo de ambas cabeceras públicas: macros 8/128 en base, ausentes en destino. También se traslada enum nfsstat4 a la cabecera generada; no se ha cotejado íntegramente el código generado ni interoperabilidad XDR.

**Evidencia:** [nfs4.h · 6.18.66 · L17-L28](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nfs4.h#L17-L28) · [nfs4.h · 7.3.10 · L17-L26](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nfs4.h#L17-L26) · [nfs4.h · 6.18.66 · L14-L20](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/nfs4.h#L14-L20) · [nfs4.h · 7.3.10 · L14-L20](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/nfs4.h#L14-L20) · [nfs4.h · 6.18.66 · L171-L297](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/nfs4.h#L171-L297) · [nfs4_1.h · 7.3.10 · L20-L140](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/sunrpc/xdrgen/nfs4_1.h#L20-L140) · [nfs4.h · 7.3.10 · L55-L66](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/nfs4.h#L55-L66) · [nfs.h · 6.18.66 · L1-L69](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/nfs.h#L1-L69) · [nfs.h · 7.3.10 · L1-L69](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/nfs.h#L1-L69).

**Verificación pendiente:** Contrastar consumidores de cabeceras y preprocesador, definición generada completa, protocolo y compatibilidad cliente/servidor.

## L072-B — Bandera de exportación y clave por servidor

**Clasificación:** ampliación de UAPI; contexto L071-I.

NFSEXP_SIGN_FH ocupa el bit previamente sin asignar 0x0100; ALLFLAGS pasa de 0x3feff a 0x3ffff, SECINFO_FLAGS conserva sus cuatro bits (la firma no varía por seguridad flavor a través de esta máscara). Exportación mostrada como sign_fh, no se presume configuración automática. Relación con fh_key configurada por Netlink en servidor detenido ya contrastada en L071-I; la mera disponibilidad de bandera no prueba configuración válida.

**Evidencia:** [export.h · 6.18.66 · L29-L63](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nfsd/export.h#L29-L63) · [export.h · 7.3.10 · L29-L63](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nfsd/export.h#L29-L63) · [export.c · 7.3.10 · L2045-L2075](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/export.c#L2045-L2075) · [export.c · 7.3.10 · L969-L975](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/export.c#L969-L975) · [nfsctl.c · 7.3.10 · L1649-L1684](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L1649-L1684) · [nfsctl.c · 7.3.10 · L1754-L1772](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsctl.c#L1754-L1772).

**Verificación pendiente:** Contrastar herramientas de exportación, configuración inicial, rotación y coexistencia con otras políticas; no duplicar L071-I.

## L072-C — Generación y verificación de filehandles

**Clasificación:** nuevo mecanismo de integridad focal.

En exportaciones con bandera SIGN_FH, filehandles que identifican ficheros incorporan etiqueta MAC de ocho bytes según clave del namespace de servidor y SipHash; la raíz de exportación queda excluida explícitamente. Falta de clave o espacio en generación invalida filehandle, y fh_compose/fh_update retornan STALE si queda inválido; verificación fallida retorna STALE antes de decodificar fichero. La comparación usa crypto_memneq. La declaración de helper y refactor de fsid_source_fh no son nueva syscall. No es cifrado de datos ni autenticación de sesión, no sustituye controles existentes ni se garantiza resistencia global; quedan sin evaluar todos los llamantes y validaciones.

**Evidencia:** [nfsfh.c · 7.3.10 · L141-L192](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsfh.c#L141-L192) · [nfsfh.c · 7.3.10 · L287-L328](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsfh.c#L287-L328) · [nfsfh.c · 7.3.10 · L551-L574](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsfh.c#L551-L574) · [nfsfh.c · 7.3.10 · L704-L748](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsfh.c#L704-L748) · [nfsfh.c · 7.3.10 · L899-L931](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsfh.c#L899-L931) · [nfsfh.h · 7.3.10 · L131-L137](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsfh.h#L131-L137) · [nfsfh.h · 7.3.10 · L227-L235](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nfsd/nfsfh.h#L227-L235).

**Verificación pendiente:** Ensayar compatibilidad de handles legítimos y migración de configuración en entorno aislado, ciclo de clave, longitudes y validación de todos los llamantes; no se afirma vulnerabilidad ni prueba criptográfica.
