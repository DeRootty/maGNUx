# BPF: mapas per-CPU, INSN_ARRAY, RHASH y ring buffer

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencia lote 007](lote-007.json)

**Comparación:** Linux vanilla 6.18.66 → 7.3.10, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados; no prueba de ejecución ni certificación de seguridad. Las API internas son evidencia, no superficie pública.

## 1. Valores por CPU: modificación del contrato de copia

En 6.18.66, los mapas per-CPU de la rama de tamaño en bpf_map_value_size transfieren un vector con stride round_up(value_size, 8) multiplicado por num_possible_cpus(). En 7.3.10 se añaden BPF_F_CPU=8 y BPF_F_ALL_CPUS=16, y el tamaño de copia con uno de ellos es **value_size**.

| Modo 7.3.10 | Consulta | Actualización |
|---|---|---|
| Sin flags nuevos | Vector de valores por CPU | Vector de valores por CPU |
| BPF_F_CPU | Un valor de CPU elegida | Un valor de CPU elegida |
| BPF_F_ALL_CPUS | No es flag admitido para lookup | Un único valor replicado en CPUs posibles |

La CPU se codifica en los 32 bits superiores de flags cuando está activo BPF_F_CPU. El validador rechaza bits superiores sin ese flag, combinación de ambos flags y tipos que no son per-CPU (EINVAL); CPU fuera del rango o no posible: ERANGE. No confundir CPUs posibles con CPUs online. Se conserva el control BPF_F_LOCK asociado a los campos de spin lock. La lista reconocida por el validador incluye PERCPU_ARRAY, PERCPU_HASH, LRU_PERCPU_HASH y PERCPU_CGROUP_STORAGE; el soporte final depende de la operación concreta del mapa. En hashtab, al insertar nueva clave con CPU individual se inicializan las demás a cero; al modificar una ya existente se cambia la posición seleccionada. No se presupone que los cuatro tipos y todos los caminos soporten cada flag por igual.

En las operaciones genéricas batch se comprueban elem_flags y se modifica de igual modo el tamaño individual; hashtab añade soporte específico de búsqueda por CPU sin borrado. No extrapolar a lookup-and-delete batch. La nueva longitud de buffer es un cambio semántico de una operación preexistente. Validar que el mediador distingue el flag antes de inferir el tamaño, no solo el tipo de mapa.

## 2. Nuevo BPF_MAP_TYPE_INSN_ARRAY

- Clave de 4 bytes, valor de **16 bytes** (orig_off, xlated_off, jitted_off de 32 bits y 32 bits de padding explícito), max_entries mayor que cero y map_flags de creación cero. El mapa se expone a programas BPF como solo lectura; el kernel conserva los destinos de salto internamente y no los devuelve por esta estructura.
- Antes de usarlo, espacio usuario carga los offsets originales de instrucciones. Actualización rechaza xlated_off o jitted_off no nulos (EINVAL), BPF_NOEXIST (EEXIST), índice fuera de rango (E2BIG); delete no permitido (EINVAL).
- Para integrar el mapa en una carga de programa, se exige congelación, offsets válidos y un solo programa usuario simultáneo; EINVAL si no congelado o inválido, EBUSY si ocupado. El verificador reajusta xlated_off y el JIT completa jitted_off; una instrucción eliminada queda con xlated_off igual a (u32)-1. La carga comprueba los destinos no eliminados. No confundir esos offsets con punteros de kernel.
- En la creación se comprueba bpf_token_capable(token, CAP_BPF), además de controles generales. Disponibilidad efectiva de la modalidad de salto dependiente de verificador/JIT y arquitectura. No se ha ejecutado la prueba.

## 3. Nuevo BPF_MAP_TYPE_RHASH

Hash redimensionable con rhashtable, reducción automática y límite max_entries. El hint inicial está en la parte baja de map_extra: cero usa el valor por defecto, no puede exceder U16_MAX ni max_entries. Parte alta reservada y obligatoriamente cero. Requiere BPF_F_NO_PREALLOC y rechaza BPF_F_ZERO_SEED (EINVAL). key_size superior a U16_MAX, hint superior a U16_MAX o max_entries superior a 2^31 producen E2BIG por estas comprobaciones; hint superior a max_entries produce EINVAL. También se aplican los chequeos comunes del hash. El tipo se incluye en el grupo de creación de mapas sin comprobación adicional de CAP_BPF específica del tipo; siguen vigentes sysctl, BPF token, LSM y otros controles generales. No significa creación sin privilegios incondicional.

## 4. Ring buffer sobrescribible: posible pérdida de eventos

| Propiedad | 6.18.66 | 7.3.10 |
|---|---|---|
| BPF_F_RB_OVERWRITE (1U << 19) | Ausente | Optativo, solo BPF_MAP_TYPE_RINGBUF (no USER_RINGBUF) |
| Si no cabe una reserva | No se sobrescriben registros no consumidos | Sin flag, conserva modo clásico; con flag, puede adelantar overwrite_pos |
| Consulta BPF_RB_OVERWRITE_POS | Ausente | Valor 4 del selector de consulta |

En modo sobrescritura, el productor avanza overwrite_pos con límites de registros; el control previo de espacio impide pasar por encima de registros aún pendientes de productor. La reserva sigue pudiendo fallar, y el consumidor puede perder registros no leídos. overwrite_pos se incorpora a la página de productor; su publicación precede a la publicación de producer_pos. La cantidad disponible se calcula como el mínimo de la distancia al consumidor y la distancia a la posición de sobrescritura; es una instantánea, no una garantía de consumo. El contrato de mmap requiere distinguir las palabras tamaño unsigned long de la ABI y la modalidad habilitada. No se certifica el comportamiento de una versión de libbpf ni se ofrece aún un lector concurrente verificado.

**Relevancia documental:** no asumir que éxito de emisión significa persistencia hasta consumo. El modo nuevo no es el comportamiento por defecto. Una evidencia que dependa de observar todos los eventos requiere analizar pérdidas, sincronización y política de consumo; no se afirma que el modo anterior garantice ausencia de pérdidas de otra clase.

## 5. Pruebas pendientes

Comparar longitud de copia con guardas de buffer, CPUs posibles/inválidas y flags mutuamente excluyentes; comparar inserción y actualización, batch por tipo, protección por fd. Validar tamaño y padding INSN_ARRAY con compilación y offsets tras verificación, congelación y exclusividad; RHASH con hint/flags límite. Saturar un ringbuffer en una VM con productor y consumidor controlados, distinguir reserva denegada de pérdida por sobrescritura y verificar el formato de la página de productor.

## Fuentes primarias fijadas

- [include/uapi/linux/bpf.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/bpf.h) · [include/uapi/linux/bpf.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bpf.h)
- [include/linux/bpf.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/bpf.h) · [include/linux/bpf.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/bpf.h)
- [include/linux/bpf_types.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/bpf_types.h) · [include/linux/bpf_types.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/bpf_types.h)
- [kernel/bpf/syscall.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/syscall.c) · [kernel/bpf/syscall.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/syscall.c)
- [kernel/bpf/hashtab.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/hashtab.c) · [kernel/bpf/hashtab.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/hashtab.c)
- [kernel/bpf/arraymap.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/arraymap.c) · [kernel/bpf/arraymap.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/arraymap.c)
- `kernel/bpf/bpf_insn_array.c`: ausente en [el directorio de 6.18.66](https://github.com/gregkh/linux/tree/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf) · [kernel/bpf/bpf_insn_array.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/bpf_insn_array.c)
- [kernel/bpf/ringbuf.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/ringbuf.c) · [kernel/bpf/ringbuf.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/ringbuf.c)
- [kernel/bpf/verifier.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/verifier.c) · [kernel/bpf/verifier.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/verifier.c)
- [kernel/bpf/Makefile (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/Makefile) · [kernel/bpf/Makefile (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/Makefile)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
