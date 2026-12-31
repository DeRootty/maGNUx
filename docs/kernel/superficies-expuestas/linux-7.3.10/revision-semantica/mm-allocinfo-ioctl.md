# Allocinfo: interfaz binaria, observación y cursor

**Lote 051 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-051.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-051.md).

No expresa acreditación experimental ni adjudica autoridad o competencia maGNUx.

## L051-A — Admisión y transición de allocinfo textual a interfaz binaria

**Clasificación:** ampliacion-de-superficie.

En la base, `lib/alloc_tag.c` registra `/proc/allocinfo` mediante `proc_create_seq_private` con modo 0400 y salida textual que anuncia versión 2.0. En destino la implementación se integra desde `mm/Makefile`, conserva 0400 y `seq_read_iter`/`seq_lseek`, pero registra `proc_ops` con tres ioctls de familia 0xA6. La cabecera UAPI añadida no crea una syscall. El perfil `CONFIG_MEM_ALLOC_PROFILING` y el parámetro `sysctl.vm.mem_profiling` condicionan disponibilidad; si no hay soporte, no se registra el nodo, y una avería de inicialización puede retirar el fichero. `mem_profiling_compressed` informa configuración de compresión, no garantiza contabilidad completa; el modo never impide habilitación posterior. La autorización observable de entrada es el nodo procfs 0400, no un permiso maGNUx deducido.

**Evidencia:**
- `lib/alloc_tag.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/alloc_tag.c)
- `mm/alloc_tag.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/alloc_tag.c)
- `lib/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/Makefile)
- `mm/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/Makefile)
- `include/uapi/linux/alloc_tag.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/alloc_tag.h)
- `Documentation/mm/allocation-profiling.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/mm/allocation-profiling.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/mm/allocation-profiling.rst)

**Verificación pendiente:** Contrastar configuración, montaje procfs, credenciales, namespaces/LSM, cambio de sysctl, habilitación fallida, perf y lectura con los dos extremos; no confundir inferencia de permiso con acreditación.

## L051-B — Identidad de composición frente a consistencia de contadores

**Clasificación:** nuevo-ioctl-y-observabilidad.

`ALLOCINFO_IOC_CONTENT_ID` obtiene un u64 de la composición de etiquetas y responde con copia al usuario (-EFAULT si falla). El valor interno `content_id` es unsigned long, incrementado bajo mod_lock en la carga de rangos no vacíos (antes de que termine el alta) y en retirada de módulo encontrado. No es identidad persistente de la máquina ni de un recurso, ni hash criptográfico ni snapshot de bytes/llamadas; no acredita unicidad indefinida, y la anchura nativa puede variar. El identificador puede permitir detección de cambio de disposición entre consultas; los contadores per-CPU se leen separadamente.

**Evidencia:**
- `include/uapi/linux/alloc_tag.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/alloc_tag.h)
- `mm/alloc_tag.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/alloc_tag.c)
- `lib/codetag.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/codetag.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/codetag.c)
- `include/linux/codetag.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/codetag.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/codetag.h)

**Verificación pendiente:** Verificar ID con carga/retirada fallida y concurrente de módulos, reuso/wrap en 32/64 bits, y modificación de contadores sin cambio del ID.

## L051-C — Posicionamiento filtrado y lectura siguiente

**Clasificación:** nuevo-contrato-de-estado.

`ALLOCINFO_IOC_GET_AT` recibe posición de base cero y filtro, rechaza máscara desconocida o mínimo superior al máximo (-EINVAL), puntero no legible (-EFAULT) y posición superior al recuento o sin coincidencia (-ENOENT). La posición se cuenta sobre coincidencias al recorrer las etiquetas, no bytes del fichero textual. Guarda filtro y cursor privado en el descriptor abierto. `GET_NEXT` usa ese filtro y cursor, inicia recorrido si todavía no está posicionado; al agotarse retorna -ENOENT y borra positioned, por lo que la consulta subsiguiente puede reiniciar el recorrido con el filtro conservado. Se usa mutex de ioctl y bloqueo de lista para cada recorrido, y el cursor textual es separado; no hay instantánea entre llamadas. Los desplazamientos y actualización de filtro ocurren antes de copia de salida: un -EFAULT no garantiza que nada haya cambiado. Si GET_AT no encuentra coincidencia, el cursor/filtro pueden haber cambiado; no se presupone rollback.

**Evidencia:**
- `include/uapi/linux/alloc_tag.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/alloc_tag.h)
- `mm/alloc_tag.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/alloc_tag.c)
- `lib/codetag.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/codetag.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/codetag.c)

**Verificación pendiente:** Probar primera/última posición, filtro vacío, recorrido agotado y reinicio, GET_AT fallido y GET_NEXT posterior, lseek/lectura textual, descriptor duplicado, carga/retirada de módulos y copia a usuario fallida.

## L051-D — Representación de etiqueta, filtro y exactitud

**Clasificación:** nueva-representacion-uapi.

`allocinfo_tag` usa tres campos char[64] y línea u64; los nombres se recortan por inicio conservando hasta 63 caracteres más terminador. El módulo incorporado se representa como cadena vacía; la máscara combina módulo, función, fichero, línea, inexactitud booleana y límites inclusivos de bytes. `allocinfo_tag_data` incluye bytes/calls u64, indicador `accurate` u8, siete bytes pad y alineación de contador 8. `GET_AT` es _IOWR; CONTENT_ID y GET_NEXT _IOR. La ruta compat explícita convierte el puntero con compat_ptr. El filtro por inexactitud consulta CODETAG_FLAG_INACCURATE; ni accurate ni los contadores convierten los datos en medida global instantánea. El recorte admite colisiones y no debe usarse como identidad fuerte de origen, ejecución o autoridad. Los campos de salida de GET_AT se copian desde la estructura de entrada previa; no se garantiza que todo padding/campo no empleado se normalice, frente a GET_NEXT que inicializa a cero.

**Evidencia:**
- `include/uapi/linux/alloc_tag.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/alloc_tag.h)
- `mm/alloc_tag.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/alloc_tag.c)
- `Documentation/mm/allocation-profiling.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/mm/allocation-profiling.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/mm/allocation-profiling.rst)

**Verificación pendiente:** Medir sizeof/offsetof y números ioctl en perfiles i386/x86-64/x32, cadenas largas/colisiones, bytes/calls/accurate, filtro por módulo incorporado, límites y variación concurrente; contrastar exposición de texto y binario.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
