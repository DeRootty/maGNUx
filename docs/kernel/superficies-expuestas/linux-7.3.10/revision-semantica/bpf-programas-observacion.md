# BPF: observación de programas, enlaces y ejecución de prueba

> [Índice semántico](README.md) · [Evidencia lote 022](lote-022.json) · [Lote 008: tracing](bpf-tracing.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L022-H — Consulta de instrucciones traducidas: credenciales del fd y del lector

En bpf_prog_get_info_by_fd se conserva el control general bpf_capable() que puede suprimir longitudes, contadores y datos de instrucciones. Superado éste, base omitía las instrucciones traducidas si prog->blinded y bpf_dump_raw_ok(file->f_cred) falso, terminando anticipadamente la construcción de info. Destino solo copia si bpf_dump_raw_ok con credenciales del archivo o (!blinded && perfmon_capable()); si no, pone xlated_prog_insns=0 y prosigue la construcción de la respuesta por las demás ramas. Conservar diferencia entre credenciales asociadas al descriptor y las actuales, y longitud publicada frente a bytes efectivamente copiados. No afirmar que todos los datos adicionales sean visibles ni que las consultas den siempre éxito. Copia limitada por longitud suministrada; EFAULT/ENOMEM siguen posibles.


## L022-I — Representación de pseudo-llamadas en volcado xlated

bpf_insn_prepare_dump añade prepare_dump_pseudo_call a instrucciones CALL/CALL_ARGS con BPF_PSEUDO_CALL. Normaliza imm a desplazamiento del intérprete o índice de subprograma JIT según modalidad; off recibe el desplazamiento relativo original solo cuando cabe en s16, si no cero, evitando publicar un offset truncado. El camino de intérprete convierte CALL_ARGS al código CALL. Se mantienen las sanitizaciones posteriores de esta función y condiciones de visibilidad del contrato H. El volcado no es una copia byte a byte del programa cargado ni una imagen ejecutable JIT; reconstrucción exacta de destinos no se garantiza por cada campo aislado.


## L022-J — Adjunto EXT a programa destino: compatibilidad de efectos

En el camino de adjunto EXT el destino añade dos rechazos EINVAL: si el programa de extensión tiene kprobe_override pero el programa sustituido no; y si extension requiere cb_access pero el destino de SOCKET_FILTER, CGROUP_SKB o de los LWT seleccionados no tiene cb_access. La justificación local es que protección de override de retorno y salvado/limpieza del cb se deciden según el destino. No cambia por sí sola la autoridad para cargar/adjuntar ni se extrapola a todos los tipos de programa. Contrastar la guarda tras resolver los objetos y las restricciones preexistentes.


## L022-K — Raw tracepoint sleepable: punto de adjunto y prueba por CPU

En creación del link raw tracepoint, destino rechaza EINVAL si programa sleepable y tracepoint_is_faultable falso. En bpf_prog_test_run_raw_tp se añade rechazo EINVAL de BPF_F_TEST_RUN_ON_CPU para programa sleepable; se evita el camino smp_call_function_single, y usa RCU tasks trace más exclusión de migración en el camino sleepable. Para no-sleepable mantiene el camino por CPU y ENXIO si CPU solicitada no disponible. El camino de test añade protección de recursión, contabiliza miss cuando no obtiene contexto y no ejecuta el programa en esa rama; inicializa retval=0 (no equivale a devolución ejecutada del programa). La posibilidad de crear un programa sleepable sigue dependiendo de verificador, configuración y tipo. No acreditar resultado de un tracepoint real a partir de test_run.


## L022-L — TEST_RUN con salida fragmentada y longitud insuficiente

bpf_test_finish en base calculaba longitud de copia de cabecera como copy_size-frag_size cuando sinfo presente y salía por ENOSPC si negativa. Destino calcula head_len=size-frag_size y copia min(copy_size,head_len), completando con prefijo de fragmentos hasta el límite; intenta devolver data_size_out (tamaño total), retval y duration aunque exista truncamiento ENOSPC. El caso concreto de salida menor que frag_size podía no copiar cabecera ni resultados en base; destino evita esa salida temprana. No promete ausencia de efectos parciales ante EFAULT ni convierte ENOSPC en éxito. data_size_out cero conserva el criterio de copiar tamaño completo cuando hay puntero de salida, no significa necesariamente buffer de cero bytes.

**Ensayos y límites:** Ensayar dump con credenciales de apertura/lectura diferentes, blinded y no blinded; offsets de subprograma límites; adjunto EXT con contratos de target compatibles/incompatibles; raw TP faultable y no faultable, compare miss/retval; TEST_RUN con salida fragmentada y tamaños menores/iguales/mayores a cabecera y total. No ejecutar en producción.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/bpf.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/bpf.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/bpf.h) |
| `include/uapi/linux/bpf.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/bpf.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bpf.h) |
| `kernel/bpf/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/core.c) |
| `kernel/bpf/syscall.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/syscall.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/syscall.c) |
| `net/bpf/test_run.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bpf/test_run.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bpf/test_run.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
