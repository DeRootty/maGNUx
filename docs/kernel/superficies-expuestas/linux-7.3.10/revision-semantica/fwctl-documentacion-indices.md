# FWCTL: documentación y navegación original

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 069](lote-069.json) · [Cruce man-pages](man-pages-lote-069.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, sin ejecución de ioctl, firmware, kernel, Sphinx ni revisión textual integral. HSI completo y llamantes restantes no cotejados.

## L069-M — Cambios de navegación original

**Clasificación:** cambio editorial y documento proveedor nuevo.

fwctl.rst añade kernel-doc de bnxt.h, índice FWCTL añade documento BNXT; el índice general añade rseq y liveupdate y elimina bloque genindex limitado a subproyecto HTML. No implica retiro de interfaces ni cobertura semántica de rseq/liveupdate. Sphinx no ejecutado; conservar rutas y referencias al origen.

**Evidencia:** [index.rst · 6.18.66 · L1-L14](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/fwctl/index.rst#L1-L14) · [index.rst · 7.3.10 · L1-L15](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/fwctl/index.rst#L1-L15) · [fwctl.rst · 6.18.66 · L148-L156](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/fwctl/fwctl.rst#L148-L156) · [fwctl.rst · 7.3.10 · L148-L157](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/fwctl/fwctl.rst#L148-L157) · [index.rst · 6.18.66 · L1-L76](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/index.rst#L1-L76) · [index.rst · 7.3.10 · L1-L71](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/index.rst#L1-L71) · [bnxt_fwctl.rst · 7.3.10 · L1-L74](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/fwctl/bnxt_fwctl.rst#L1-L74).

**Verificación pendiente:** Compilar Sphinx, revisar enlaces kernel-doc y navegación; analizar rseq y liveupdate en sus ámbitos, no adelantar su cierre.
