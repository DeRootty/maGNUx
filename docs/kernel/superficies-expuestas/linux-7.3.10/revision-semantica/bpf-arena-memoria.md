# BPF arena: mapeo, fallos de página y ciclo de reserva

> [Índice semántico](README.md) · [Evidencia lote 022](lote-022.json) · [Lote 007: mapas](bpf-mapas.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L022-M — Longitud de mmap y posición fija para arena

arena_get_unmapped_area: pgoff no cero continúa rechazado EINVAL; len mayor que max_entries * PAGE_SIZE E2BIG. Destino añade len menor como EINVAL sin condicionar a que se hubiera fijado user_vm_start: requiere representar todas las páginas del árbol de rangos. Si user_vm_start existe, addr debe coincidir. Para MAP_FIXED solicita al gestor el tamaño real (no doble) y rechaza EINVAL si cruza frontera de 4 GiB; sin MAP_FIXED conserva búsqueda de doble longitud y alineación a frontera si necesario. El tamaño indicado al kernel puede estar redondeado por la capa mmap; no afirmar errno final si otra guarda previa falla. No confundir rango virtual completo con páginas físicamente asignadas ni garantía de poder reservar esa VA.


## L022-N — Fallos mmap en arena: SIGSEGV frente a SIGBUS

En base arena_vm_fault devolvía VM_FAULT_SIGSEGV ante BPF_F_SEGV_ON_FAULT en página ausente y también tras ciertos fallos de rango/asignación/mapeo. Destino conserva SIGSEGV con esa bandera para página no disponible; si página scratch, devuelve SIGSEGV con bandera o SIGBUS sin ella. Sin bandera, zona reservada o en liberación, fallo de bloqueo, falta de página o fallo de instalarla pueden producir VM_FAULT_SIGBUS por las ramas descritas. En camino de página real toma referencia, bloquea y revalida el mapeo; si ha desaparecido devuelve VM_FAULT_NOPAGE, o HWPOISON en caso correspondiente. Son resultados de vm_fault_t; transformación exacta a señal de proceso/si_code/concurrencia se debe corroborar en VM. La carga perezosa no garantiza memoria, y una página scratch no se publica como página normal al usuario.


## L022-O — Kfuncs de arena y reserva sin garantía de materialización

Base registra alloc/free/reserve con KF_SLEEPABLE y KF_TRUSTED_ARGS (véase tabla de registro de arena); destino registra las tres con KF_SPINLOCK_SAFE y sin KF_SLEEPABLE, incluye variantes internas de alloc/free no-sleepable y un camino de liberación diferida. La disponibilidad real en los contextos BPF requiere estudiar el verificador/JIT, no solo el bit. arena_reserve_pages mantiene rango ocupado EBUSY, fuera de rango EINVAL y devuelve 0 si dirección desalineada sin reservar (ya ocurría en base); destino también puede devolver EBUSY si no consigue el bloqueo resiliente. La liberación conserva el rango ocupado durante retirada de mapeos kernel y VMA usuario; en la rama diferida se agenda trabajo. No confundir retorno void/0 de la operación con reserva efectiva, retirada sincrónica o memoria materializada. No extrapolar cambios de arena a mmap de archivos normales.

**Ensayos y límites:** Ensayar arena con longitud completa/corta/larga, offset y MAP_FIXED dentro/cruzando frontera; observar señales y protección para rangos reservados y sin página, liberar con mapeos en varios procesos, concurrencia controlada y modos sleepable/non-sleepable admitidos. No se ha compilado ni ejecutado el mapa.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/bpf.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/bpf.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/bpf.h) |
| `include/linux/btf.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/btf.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/btf.h) |
| `include/uapi/linux/bpf.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/bpf.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bpf.h) |
| `kernel/bpf/arena.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/arena.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/arena.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
