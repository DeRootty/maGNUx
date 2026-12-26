# MADVISE y process_madvise: validación, alcance y resultado parcial

> [Índice semántico](README.md) · [Diferencial general](../README.md) · [Evidencia lote 015](lote-015.json) · [Memoria y UFFD](memoria.md) · [Consejo io_uring del lote 013](io-uring-es-archivo.md)

**Corte:** 26-12-2026. Linux 6.18.66 → 7.3.10, revisión estática focalizada de las dos revisiones fijadas en el índice. Argumentos de los puntos de entrada no cambian en las rutas examinadas; la cabecera asm-generic/mman-common.h es idéntica por blob. Esto no es una certificación de todas las arquitecturas ni de cada implementación.

## L015-A — Validación antes de recorrer el vector

En 6.18.66, do_madvise() y vector_madvise() llaman a madvise_should_skip(), que comprueba el consejo, el alineamiento a página y el rango redondeado sin desbordamiento. Si el consejo es válido y la longitud es cero se omite la acción con retorno cero. En 7.3.10, do_madvise() comprueba el consejo antes de check_input_range(); se mantienen estas condiciones en la ruta directa.

process_madvise() importa el iovec y obtiene tarea y mm mediante pidfd y mm_access(PTRACE_MODE_READ_FSCREDS) en ambos extremos. En destino incorpora madvise_behavior_valid() **antes** de comprobar la lista remota y antes de vector_madvise(). Dentro del bucle queda solo la comprobación de cada rango. La lista general y sus opciones condicionales (KSM, THP y recuperación de errores de memoria) se mantienen en el cotejo local.

**Cambio observable condicionado:** con pidfd resoluble al mm propio, flags cero, importación correcta y vector de longitud total cero, un consejo no reconocido podía omitir la validación en 6.18.66 (el bucle no entraba; si el bloqueo inicial tenía éxito, retornaba cero). En 7.3.10 se devuelve EINVAL antes del bucle. Con vector no vacío, la validación pasa de cada iteración a antes del bloqueo de la operación; puede cambiar la precedencia de EINVAL frente a un fallo de bloqueo. No se afirma que un pidfd inválido o un vector inaccesible lleguen a esta nueva comprobación.

## L015-B — Autoridad y alcance local/remoto

El conjunto remoto admitido por process_madvise_remote_valid() es COLD, PAGEOUT, WILLNEED y COLLAPSE en ambos cortes. Se exige además consejo disponible en la configuración efectiva (ahora al entrar), mm_access y, para mm distinto de current->mm, CAP_SYS_NICE. En un mm compartido con el invocante no se aplican esos dos controles específicos de mm remoto; la autorización por acceso a la tarea no se suprime. No se equiparan pidfd válido, autorización a observar y autorización a influir en memoria.

El retorno vectorial mantiene el número de bytes del prefijo de iovec consumido, en presencia de un fallo después de un prefijo. No demuestra que todos los bytes hayan estado residentes ni que se haya efectuado la recomendación sobre cada página. Si madvise_walk_vmas() encuentra un hueco, puede seguir actuando sobre las demás VMAs y retornar ENOMEM. No interpretar ese código como invariancia del estado ni atribuir atomicidad al vector o rollback. En ambos extremos se trata ERESTARTNOINTR internamente, se sueltan/reponen bloqueos y se reintenta el tramo; una señal fatal puede provocar EINTR.

## L015-C — MADV_DOFORK sobre mapeos especiales

La restauración de herencia mediante MADV_DOFORK rechazaba VM_IO; ahora rechaza VM_SPECIAL. El conjunto en include/linux/mm.h comprende IO, DONTEXPAND, PFNMAP y MIXEDMAP en ambas revisiones (nueva representación en vma_flags_t). Para una VMA que alcance el caso DOFORK y tenga alguna de esas marcas adicionales sin IO, la ruta nueva devuelve EINVAL donde la antigua comprobación específica no lo hacía. No se asegura el éxito previo de una VMA concreta: pueden operar sellos, validaciones de la VMA y fallos de división. DONTFORK conserva su ruta separada. No asumir que una bandera UAPI intacta implica idéntico dominio de argumentos.

## L015-D — Mismos adaptadores de io_uring, dependencias cambiantes

io_uring/advise.c es idéntico por blob. IORING_OP_MADVISE toma dirección de addr, longitud de off o len si off es cero, consejo de fadvise_advice; rechaza buf_index/splice_fd_in no nulos, exige CONFIG_ADVISE_SYSCALLS y CONFIG_MMU y fuerza emisión asíncrona. El ejecutor llama do_madvise(current->mm, ...), comunica el resultado en CQE.res. No implementa process_madvise ni delega su pidfd; hereda las validaciones y efectos de do_madvise (incluido DOFORK), no el cambio de validación del vector remoto.

## Matriz de verificación pendiente

| Caso controlado | Evidencia esperada |
|---|---|
| pidfd del propio mm, vlen=0, consejo inválido/válido | 0 previo condicionado frente a EINVAL nuevo para inválido; precedencia de errores con pidfd incorrecto |
| vector de dos rangos, segundo inválido y hueco entre VMAs | bytes consumidos, retorno y efectos independientes en los rangos |
| perfil con/sin THP y mm remoto autorizado | lista de consejos, EINVAL/EPERM según validación y autoridad; sin asumir acceso por pidfd |
| DOFORK en VMA ordinaria y VMA especial sin IO | diferencia de admisión y estado de herencia tras fork; controles de sello |
| syscall directa e IORING_OP_MADVISE | retorno normalizado (errno/CQE.res), estado de la VMA; no identidad temporal |

No se ejecutaron ensayos ni se fijan nuevas competencias maGNUx.

## Fuentes primarias

- include/linux/mm.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/mm.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/mm.h).
- include/uapi/asm-generic/mman-common.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/mman-common.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/mman-common.h).
- io_uring/advise.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/advise.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/advise.c).
- mm/madvise.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/madvise.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/madvise.c).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
