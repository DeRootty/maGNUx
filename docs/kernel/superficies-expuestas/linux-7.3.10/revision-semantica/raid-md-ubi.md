# RAID MD y UBI: metadatos y políticas de bloques

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 074](lote-074.json) · [Cruce man-pages](man-pages-lote-074.md)

**02-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado, comparación de identificadores DRBD y microensayo C de layout, sin ejecutar kernel, netlink, ioctl, sysfs, I/O físico ni comandos de dispositivo. Acreditaciones previas sólo contextuales.

## L074-E — MD superblock v1: tamaño lógico persistente

**Clasificación:** reutilización de padding; incompatibilidad hacia atrás focal.

Se añade logical_block_size little endian u32 en antiguo pad3, reduciendo padding cuatro bytes; microensayo mantiene mdp_superblock_1 256/8, checksum en offset 216, max_dev 220 y dev_roles 256. Nuevo campo offset 224, padding restante 228. Destino lee si valor interno no establecido y escribe al generar superblock; base 6.18.66 comprueba que todo pad3 sea cero y rechaza con EINVAL si no. Por tanto metadato nuevo no cero puede impedir ensamblar en base; preservar restricción y no recomendar eludir la comprobación. Layout idéntico no implica formato compatible ni I/O durable.

**Evidencia:** [md_p.h · 6.18.66 · L289-L303](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/raid/md_p.h#L289-L303) · [md_p.h · 7.3.10 · L289-L304](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/raid/md_p.h#L289-L304) · [md.c · 6.18.66 · L1870-L1879](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/md/md.c#L1870-L1879) · [md.c · 7.3.10 · L1870-L1885](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/md/md.c#L1870-L1885) · [md.c · 7.3.10 · L2041-L2056](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/md/md.c#L2041-L2056) · [md.c · 7.3.10 · L2240-L2250](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/md/md.c#L2240-L2250) · [md.h · 7.3.10 · L445-L454](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/md/md.h#L445-L454) · [md.rst · 7.3.10 · L241-L249](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/md.rst#L241-L249).

**Verificación pendiente:** Revisar todos los formatos 1.x y 0.90, checksum, múltiples miembros, ensamblaje/reversión, herramientas y compatibilidad en imágenes descartables; no aplicar cambios a discos.

## L074-F — Control lógico de bloque MD y autoridad

**Clasificación:** nuevo sysfs con estados y restricciones.

logical_block_size RW 0644, md_attr_store exige CAP_SYS_ADMIN. Sólo metadata 1.x, store parsea u32 decimal; array activo con LBS persistente devuelve EBUSY, si antiguo sin LBS permite fijar únicamente valor actual. Inactivo: rechaza igual o menor que el límite de cola, actualiza queue limits y marca MD_SB_CHANGE_DEVS. La escritura a metadatos se difiere según estado del array; no prueba de persistencia inmediata. Documentación advierte pérdida potencial de datos y retorno a kernel anterior; no tratarlo como ajuste de rendimiento inocuo.

**Evidencia:** [md.rst · 7.3.10 · L241-L249](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/md.rst#L241-L249) · [md.c · 7.3.10 · L6006-L6086](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/md/md.c#L6006-L6086) · [md.c · 7.3.10 · L6100-L6110](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/md/md.c#L6100-L6110) · [md.c · 7.3.10 · L6159-L6181](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/md/md.c#L6159-L6181).

**Verificación pendiente:** Validar cola y tamaño permitido, carreras (incluido camino activo), momento de escritura, errores, seguridad y herramientas; no ejecutar modificación.

## L074-G — Apilamiento de límites en RAID

**Clasificación:** cambio de implementación y compatibilidad de miembros.

RAID1 y RAID5 inicializan lim.logical_block_size desde mddev y apilan límites de dispositivos; en helper se comprueba PAGE_SIZE (antes de soporte folio) y se fija por defecto para arrays nuevos (events=0); para antiguos preserva cero hasta habilitación. Nuevo miembro con LBS mayor al de la cola se rechaza; otros límites y perfiles de integridad tienen controles separados. RAID5 invoca helper sin comprobar aquí un retorno como el de RAID1: conservar diferencia, analizar todos los llamantes y errores reales. No extrapolar a todas las personalidades ni garantizar integridad de datos.

**Evidencia:** [md.c · 7.3.10 · L6225-L6297](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/md/md.c#L6225-L6297) · [raid1.c · 7.3.10 · L3167-L3195](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/md/raid1.c#L3167-L3195) · [raid5.c · 7.3.10 · L7981-L8010](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/md/raid5.c#L7981-L8010).

**Verificación pendiente:** Contrastar todas las personalidades, propagación de error RAID5, nivel lógico vs físico, validación de cola, reconfiguración y compatibilidad.

## L074-H — UBI attach: reutilización del campo reservado

**Clasificación:** ampliación semántica con número ioctl conservado.

wl_threshold s32 ocupa cuatro bytes de padding anterior, y padding baja de 8 a 4. Microensayo: ubi_attach_req 24/4, need_resv_pool offset 15, antiguo padding 16, nuevo wl_threshold 16 y padding 20, UBI_IOCATT idéntico (1075343168). El contrato base exige padding cero; antiguo consumidor conforme suministra cero y destino usa su default. Bytes reservados no inicializados podrían producir valor inesperado o EINVAL. ctrl_cdev exige CAP_SYS_RESOURCE, copia estructura, valida identificadores y serializa attach; put_user del número tras attach exitoso puede fallar sin acreditar reversión. No deducir compatibilidad universal porque el ioctl conserva codificación.

**Evidencia:** [ubi-user.h · 6.18.66 · L245-L258](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/mtd/ubi-user.h#L245-L258) · [ubi-user.h · 7.3.10 · L245-L258](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/mtd/ubi-user.h#L245-L258) · [ubi-user.h · 6.18.66 · L289-L302](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/mtd/ubi-user.h#L289-L302) · [ubi-user.h · 7.3.10 · L289-L309](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/mtd/ubi-user.h#L289-L309) · [cdev.c · 7.3.10 · L1073-L1124](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/mtd/ubi/cdev.c#L1073-L1124) · [build.c · 7.3.10 · L853-L873](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/mtd/ubi/build.c#L853-L873).

**Verificación pendiente:** Contrastar consumidores y cero inicializado, compat32, defaults, attach/error de copia y efectos durables en MTD virtual; no emitir ioctl.

## L074-I — Umbral de wear leveling por dispositivo

**Clasificación:** política ajustable; umbral no es garantía de desgaste.

Base usa CONFIG_MTD_UBI_WL_THRESHOLD y 2*umbral global. Destino valida 2..65536 inclusive tras convertir cero a default; cada dispositivo almacena wl_threshold y wl_free_max_diff doble; parámetro de módulo mtd acepta campo opcional. Rutas fastmap, worker y programación usan comparación >=, mientras comentario habla de superar/mayor que; compara PEB usado de menor contador con PEB libre elegido, no extremos universales de todo medio. Distinción de condición de programación, acción efectiva y resistencia del flash; scrubbing y fastmap tienen rutas propias.

**Evidencia:** [wl.c · 6.18.66 · L100-L117](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/mtd/ubi/wl.c#L100-L117) · [wl.c · 6.18.66 · L738-L754](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/mtd/ubi/wl.c#L738-L754) · [build.c · 7.3.10 · L853-L873](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/mtd/ubi/build.c#L853-L873) · [build.c · 7.3.10 · L956-L962](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/mtd/ubi/build.c#L956-L962) · [build.c · 7.3.10 · L1587-L1607](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/mtd/ubi/build.c#L1587-L1607) · [ubi.h · 7.3.10 · L519-L523](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/mtd/ubi/ubi.h#L519-L523) · [ubi.h · 7.3.10 · L640-L643](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/mtd/ubi/ubi.h#L640-L643) · [wl.c · 7.3.10 · L687-L735](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/mtd/ubi/wl.c#L687-L735) · [wl.c · 7.3.10 · L1029-L1057](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/mtd/ubi/wl.c#L1029-L1057).

**Verificación pendiente:** Verificar defaults Kconfig, límites/equidad, selección libre, fastmap, scrubbing, carga y errores; no prometer vida útil ni ejecutar desgaste.
