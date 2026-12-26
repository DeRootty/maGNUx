# BPF: tracing de funciones, asociaciones múltiples e iteración

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencia lote 008](lote-008.json)

**Comparación:** Linux vanilla 6.18.66 → 7.3.10, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados; no prueba de ejecución, certificación de seguridad ni revisión exhaustiva de todas las arquitecturas. Las API internas se citan como evidencia y no se catalogan como API pública por sí solas.

Complemento del [lote 007](bpf-syscall.md). Se mantienen las operaciones BPF_PROG_LOAD, BPF_LINK_CREATE y BPF_OBJ_GET_INFO_BY_FD, pero aparecen variedades nuevas de attach y objetos de link.

## 1. Modalidades de tracing

| Attach type nuevo | Contrato |
|---|---|
| BPF_TRACE_FSESSION | Una sesión de entrada/salida de función, con el mismo programa de tracing en ambos puntos |
| BPF_TRACE_FENTRY_MULTI | Entrada a múltiples funciones |
| BPF_TRACE_FEXIT_MULTI | Salida de múltiples funciones |
| BPF_TRACE_FSESSION_MULTI | Sesiones de entrada/salida para múltiples funciones |

El tipo de programa es BPF_PROG_TYPE_TRACING. En las sesiones se inicializan nodos de entrada y salida; el filtrado de kfuncs amplía los tipos de sesión aceptados por bpf_session_is_return y bpf_session_cookie. Es distinto el cookie de asociación de un link del almacenamiento de contexto de sesión. El JIT debe soportar las sesiones; el código verifica soporte y puede dar EOPNOTSUPP. No se presupone que todo kernel compilado para amd64 habilite esas opciones. La disponibilidad de kfuncs y el contrato de acceso a argumentos de una función no equivalen a una ABI estable del código interno del kernel.

## 2. BPF_LINK_CREATE (tracing_multi)

En BPF_PROG_LOAD para modalidades múltiples se requiere BTF del kernel y attach_btf_id cero (BTF de vmlinux por defecto si corresponde, o BTF de kernel por fd). Los destinos se especifican al crear el link:

| Campo link_create.tracing_multi | Tipo |
|---|---|
| ids | __aligned_u64, puntero a array de u32 de IDs BTF |
| cookies | __aligned_u64, puntero optativo a array de u64 |
| cnt | __u32, cantidad de destinos |

cnt no cero, ids no nulo, límite 2^20 (E2BIG si excede); el handler rechaza link_create.flags o target_fd no cero, los IDs duplicados (EINVAL), y fallos de lectura de memoria (EFAULT). Ordena IDs y cookies conjuntamente; no deducir orden de salida igual al de petición. Cada destino se coteja con BTF, listas de rechazo, tipo/prototipo y posibilidad de instrumentación. Un objetivo sin dirección/localización ftrace produce ENOENT; para modalidades con retorno se rechazan ciertos objetivos noreturn y tamaños de retorno incompatibles con el trampoline. Se comprueba también el uso sleepable. Los fallos tienen rutas de reversión de los recursos y registros; atomicidad observable y concurrencia quedan por ensayar.

El código de attach múltiple requiere CONFIG_DYNAMIC_FTRACE_WITH_DIRECT_CALLS y CONFIG_HAVE_SINGLE_FTRACE_DIRECT_OPS; alternativa compilada devuelve EOPNOTSUPP. Además rigen la configuración de BPF/JIT, BTF, ftrace y compatibilidad del tipo de programa.

### Consulta y ciclo de vida

Nuevo BPF_LINK_TYPE_TRACING_MULTI=15. La consulta bpf_link_info.tracing_multi expone attach_type, count (entrada/salida), btf_obj_id y arrays optativos ids, addrs y cookies. Si se piden arrays con count cero, EINVAL; si la capacidad es menor que nodes_cnt, se escribe el prefijo admisible y el handler devuelve ENOSPC. El camino bpf_link_get_info_by_fd retorna inmediatamente ese error antes de la copia de la estructura de respuesta (incluido count): no garantiza que el recuento real quede escrito en el objeto del usuario cuando da ENOSPC. Una consulta sin punteros de array permite obtener count primero; la posterior con buffers suficientes obtiene los arrays. En caso de error pueden haberse escrito elementos antes de retornar. Si direcciones no autorizadas por kallsyms_show_value(current_cred()), se devuelven ceros en addrs; no equivale a autorización para acceder a la memoria de kernel. La liberación del link ejecuta la desconexión múltiple.

## 3. Uprobe múltiple vía descriptor

En link_create.uprobe_multi la UAPI incorpora path_fd (__u32) como campo propio, después de pid. BPF_F_UPROBE_MULTI_PATH_FD=(1U << 1).

- Sin flag: path no nulo, path_fd cero; resolución de ruta con LOOKUP_FOLLOW respecto al cwd o ruta absoluta.
- Con flag: path nulo, path_fd identifica descriptor existente (incluye fd 0 si válido); se toma una referencia a su f_path. EBADF si fd inválido o si el objeto no es un archivo regular.
- Se conservan offsets y cnt obligatorios, pid no negativo, pid inexistente ESRCH, opciones cookies y ref_ctr_offsets; el handler rechaza arquitecturas con puntero nativo de 32 bits (EOPNOTSUPP). No deducir compatibilidad x32 de esa comprobación.
- El nuevo camino identifica el objeto por descriptor en lugar de repetir resolución de una cadena. No equivale por sí mismo a permiso sobre cualquier proceso; subsisten permisos del programa, controles de archivo/attach y configuración UPROBES. No se afirma eliminación de carreras en todos los caminos.

## 4. Autoridad

En la carga BPF de los tipos TRACING y KPROBE se observan comprobaciones de bpf_token_capable para CAP_BPF y CAP_PERFMON, además del control global de BPF no privilegiado y de los hooks LSM. No atribuir privilegios solo por disponer de una UAPI o confundir un fd con una autorización incondicional. La consulta de información y el descubrimiento de direcciones tienen controles diferentes.

## 5. Iterador de cgroups

Nuevo orden BPF_CGROUP_ITER_CHILDREN: recorre los hijos inmediatos sin incluir el cgroup de partida ni todos sus descendientes. Implementación usa css_next_child y omite elementos muertos. Se acepta dicho orden en attach del iterador; fd e id son mutuamente excluyentes, ambos cero seleccionan raíz según el camino observado. fdinfo muestra order: children; link info devuelve orden e ID del cgroup inicial. No se trata de una nueva syscall de enumeración general.

## Pruebas posteriores

Matriz por tipo de attach; IDs válidos, repetidos, ausentes y alias; cookies asociados, tamaño de arrays y ENOSPC, visibilidad de addrs, fallos de rollback, salida de sesión y cierre del fd; probar uprobe por nombre y fd, errores y ciclo de vida del archivo; verificar árbol cgroup de al menos tres niveles y ausencia del padre. Validar en configuración de laboratorio sin asumir que todos los símbolos son instrumentables.

## Fuentes primarias fijadas

- [include/uapi/linux/bpf.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/bpf.h) · [include/uapi/linux/bpf.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bpf.h)
- [kernel/bpf/syscall.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/syscall.c) · [kernel/bpf/syscall.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/syscall.c)
- [kernel/bpf/trampoline.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/trampoline.c) · [kernel/bpf/trampoline.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/trampoline.c)
- [kernel/bpf/verifier.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/verifier.c) · [kernel/bpf/verifier.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/verifier.c)
- [kernel/trace/bpf_trace.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/trace/bpf_trace.c) · [kernel/trace/bpf_trace.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/trace/bpf_trace.c)
- [kernel/bpf/cgroup_iter.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/cgroup_iter.c) · [kernel/bpf/cgroup_iter.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/cgroup_iter.c)
- [include/linux/bpf.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/bpf.h) · [include/linux/bpf.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/bpf.h)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
