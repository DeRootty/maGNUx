# io_uring: regiones mapeadas, resize y fdinfo

> [Índice semántico](README.md) · [Lote 004: formatos y operaciones](io-uring.md) · [Evidencia lote 011](lote-011.json)

**Corte:** vanilla 6.18.66 → 7.3.10, 23-12-2026. Cotejo estático de las dos revisiones fijadas; no prueba de ejecución. Los errores de operación se expresan como valores negativos de `cqe.res`; los de las syscalls de registro o mapeo se expresan como errno (la envoltura libc puede devolver -1).

## 1. Mapeo y vida de regiones

- En MMU, `io_uring_get_unmapped_area` deja de colapsar a ENOMEM el error de `io_uring_validate_mmap_request`: ahora propaga PTR_ERR. Los casos de región inexistente, no instalada o provista por usuario retornan EINVAL en esa validación. Un hint no nulo sigue rechazado con EINVAL si llega a esta función; no extrapolar a todos los caminos de mmap del VFS.
- El parámetro size de la validación común desaparece, pero no era usado en la versión anterior; por sí mismo no demuestra relajación de límites de mmap. La operación MMU sigue validando y usando vm_insert_pages; para SQ/CQ existe el límite de páginas derivado del tamaño de la VMA.
- En configuración sin MMU, `io_uring_mmap` ya no acepta sólo por ser un mapeo compartido: exige región localizada, instalada, y longitud exactamente igual a nr_pages × PAGE_SIZE. Adquiere referencias de las páginas y las libera en el cierre de la VMA. No se promete mremap o unmap parcial en NOMMU. El cambio no se traslada a MMU por analogía.

## 2. Contabilidad y publicación de memoria

`io_mem_alloc_compound` redondea una reserva de páginas a potencia de dos. En la base sólo se contabilizaban las páginas expuestas por la región; en destino, si se aplica contabilidad de usuario, se cargan también las páginas adicionales de la reserva compuesta. Si el exceso no cabe en la cuota o no se logra la reserva compuesta, la ruta recurre a páginas separadas; si la reserva a granel es parcial, intenta completar página a página. La liberación de una región compuesta devuelve el cargo redondeado. Cambia la contabilidad y la estrategia de agotamiento, no el tamaño público solicitado. No se infiere que todos los ring buffers estén sujetos a RLIMIT_MEMLOCK: los mapeos SQ/CQ/SQEs y el anillo de buffers proporcionados pasan NULL como user en las rutas cotejadas; la región de parámetros usa ctx->user.

En `IORING_REGISTER_MEM_REGION`, el objeto se crea en una región temporal, se copia el descriptor de salida y sólo después se publica bajo mmap_lock. En 6.18.66 se publicaba durante la creación y una copia de salida fallida obligaba a retirarlo. El nuevo orden limita la visibilidad prematura por el camino de mmap. EFAULT de copia libera la región temporal; no se promete que una copia fallida no haya modificado parcialmente la memoria de usuario. Sigue exigiendo R_DISABLED cuando se solicita IORING_MEM_REGION_REG_WAIT_ARG y rechaza el segundo registro de región con EBUSY. Las reglas de representación se conservan en este punto.

## 3. IORING_REGISTER_RESIZE_RINGS

Se conserva la exigencia DEFER_TASKRUN y sólo se admiten CQSIZE y CLAMP en flags de entrada del resize. Se heredan NO_SQARRAY, SQE128, CQE32, NO_MMAP, CQE_MIXED y se añade SQE_MIXED (lote 004).

| Aspecto | 6.18.66 | 7.3.10 |
|---|---|---|
| SQ pendiente con array de índices | Copia lineal según head/tail y máscara, sin consultar el índice de origen del array. | Lee el índice de origen indicado por el array, copia la SQE al slot lógico del destino y actualiza el array del destino. |
| Índice SQ fuera de rango | Esa ruta de resize no preservaba explícitamente el índice inválido. | Escribe UINT_MAX en la entrada de destino y evita copiar un slot inválido. |
| SQE mixta de 128 B | No existe ese modo mixto. | La segunda mitad sigue físicamente a la primera, ignorando el índice del array para esa mitad. Si una SQE doble válida no cabe contigua en el destino, aborta con EOVERFLOW. |
| Ocupación superior a nueva capacidad | EOVERFLOW. | Se conserva EOVERFLOW, se restauran punteros anteriores. |

El nuevo algoritmo trata la posición lógica de la SQ y preserva su orden; una aplicación no debe interpretar el slot físico anterior como identidad persistente. El código copia parámetros de salida al usuario antes de migrar las entradas; una salida modificada no acredita resize exitoso, hay que comprobar el resultado. No se promete que las SQE ya inválidas se conviertan en válidas ni que un productor concurrente sin sincronización pueda modificar la SQ con seguridad. CQ mixto ya contemplaba el tratamiento de entradas dobles (no se clasifica como nueva capacidad en este lote).

## 4. Observabilidad: /proc/PID/fdinfo/FD

- En 6.18.66 se interrumpe el recorrido de SQ al encontrar NO_SQARRAY; en 7.3.10 se lista por índice directo. Se comprueba opcode y se reconocen SQE de 128 B tanto fijas como mixtas; para ciertas SQE dobles inválidas se informa la corrupción y se interrumpe el recorrido.
- En las líneas de CQ, la etiqueta **flag:** pasa a **flags:** y desaparece un salto de línea redundante para CQE de 32 B. El campo de longitud de buffers registrados se imprime con %zu en vez de %u.
- El PID de SQPOLL pasa del PID guardado por el hilo al PID de la tarea en el namespace del montaje procfs (task_pid_nr_ns); no identificarlo sin considerar ese namespace. No se declara nueva garantía de estabilidad del formato textual.

## 5. Pruebas pendientes

Mapeo válido, offset no registrado y región de usuario con addr cero en la ruta MMU; en una configuración NOMMU, comprobar tamaños y vida de VMA tras retirar región. Región de parámetros bajo límite y tamaños no potencia de dos, fallo de copia de descriptor y recuperación. Resize con array que reordena SQE válidas, sin array, entradas de 128 B en frontera y CQ mixta, comprobando resultados y estado anterior tras fallo. Leer fdinfo desde espacios de PID distintos; revisar herramientas que parseen flag/flags. No ejecutadas.

## Fuentes fijadas

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `io_uring/memmap.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/memmap.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/memmap.c).
- `io_uring/memmap.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/memmap.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/memmap.h).
- `io_uring/register.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/register.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/register.c).
- `io_uring/io_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.c).
- `io_uring/opdef.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/opdef.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/opdef.c).
- `io_uring/kbuf.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/kbuf.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/kbuf.c).
- `io_uring/fdinfo.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/fdinfo.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/fdinfo.c).
- `io_uring/sqpoll.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/sqpoll.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/sqpoll.c).
- `io_uring/rsrc.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rsrc.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rsrc.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
