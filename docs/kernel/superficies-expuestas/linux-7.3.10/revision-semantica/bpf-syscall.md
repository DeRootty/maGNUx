# BPF: firma de syscall, atributos comunes y asociación STRUCT_OPS

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencia lote 007](lote-007.json)

**Comparación:** Linux vanilla 6.18.66 → 7.3.10, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados; no prueba de ejecución ni certificación de seguridad. Las API internas son evidencia, no superficie pública.

## 1. Ampliación compatible de la firma

| Versión | Argumentos de la frontera syscall |
|---|---|
| 6.18.66 | cmd, uattr, size |
| 7.3.10 | cmd, uattr, size, uattr_common, size_common |

No cambia la fila numérica de bpf en x86. Sí cambia su definición de SYSCALL_DEFINE3 a SYSCALL_DEFINE5. No es una nueva denominación de syscall ni un cambio de prototipo de libc demostrado.

- Sin el bit `BPF_COMMON_ATTRS = 1 << 16` en cmd, la entrada nueva pone size_common a cero e ignora la pareja añadida. La llamada de tres argumentos conserva su contrato de acceso a atributos. No implica identidad semántica de todos los comandos.
- Con el bit activo, se comprueba que la cola de atributos comunes que excede el último campo conocido sea cero, se limita la copia al tamaño admitido y se rellenan con cero los bytes ausentes. Un puntero inaccesible puede dar EFAULT; una cola no nula o un tamaño superior a PAGE_SIZE puede dar E2BIG. La copia de atributos específicos se valida separadamente.
- El bit se elimina **después** de esas comprobaciones y **antes** de security_bpf y del despacho por comando. Los hooks observados reciben el comando base y los atributos específicos; no reciben la nueva estructura como argumento de ese hook. No se altera por ello la exigencia de autorización propia de cada comando.
- Un filtro seccomp anterior a la invocación ve el valor original de cmd, y puede distinguir llamadas con y sin el bit; véase [seccomp](seccomp.md).

### Atributos comunes de registro diagnóstico

| Campo | Tipo UAPI | Desplazamiento |
|---|---|---:|
| log_buf | __aligned_u64 | 0 |
| log_size | __u32 | 8 |
| log_level | __u32 | 12 |
| log_true_size | __u32 | 16 |

Último byte significativo: 19 (longitud 20); tamaño C derivado con alineación 8: 24 bytes, incluyendo padding. No se ha medido con compilación para cada ABI.

- BPF_MAP_CREATE incorpora registro diagnóstico a través del atributo común, con inicialización/finalización y devolución del tamaño real cuando es accesible el campo correspondiente.
- BPF_PROG_LOAD y BPF_BTF_LOAD conservan los campos específicos preexistentes y admiten los comunes. Ambos conjuntos se validan; si se indican ambos buffers no nulos, deben coincidir dirección, tamaño y nivel o se obtiene EINVAL. Si solo se usa el común, el tamaño real se devuelve allí cuando size_common alcanza log_true_size. Si está presente el buffer específico, se mantiene esa vía.
- La escritura de resultados puede fallar con EFAULT. El registro no garantiza éxito de carga. La entrega de diagnósticos modifica el conjunto de entradas/salidas del contrato; no constituye un permiso nuevo.
- En el switch hay comandos que no consumen atributos comunes; su mera aceptación en el despacho no demuestra que utilicen el registro. No se ha revisado exhaustivamente la interfaz de diagnóstico de cada tipo de mapa.

## 2. BPF_PROG_ASSOC_STRUCT_OPS

Nuevo comando, no nueva syscall. Recibe `prog_assoc_struct_ops.{prog_fd,map_fd,flags}`. Flags deben ser cero; se validan cola de atributos, descriptores y tipos. Rechaza programas de tipo STRUCT_OPS y exige mapa BPF_MAP_TYPE_STRUCT_OPS. Con los mismos objetos, repetir devuelve éxito; asociar ese programa no-STRUCT_OPS a otro mapa mientras conserva su asociación da EBUSY. Se retiene una referencia del mapa desde el programa; se libera al desasociar/destruir según su ciclo de vida.

La asociación no equivale por sí sola a adjuntar, inicializar o registrar el mapa. El handler no añade un chequeo propio explícito CAP_BPF; subsisten la autorización de obtención de fds, los tipos, el hook security_bpf y los requisitos de operaciones de creación/carga/registro. Disponibilidad dependiente de configuración de BPF y STRUCT_OPS. No inferir elevación de privilegios ni asignar competencias de maGNUx.

## 3. Autoridad y compatibilidad

- CONFIG_BPF_SYSCALL y el soporte de tipos de programa, mapa y JIT condicionan el contrato realizable; si la syscall no está implementada, ENOSYS.
- Las capacidades, el control sysctl de BPF no privilegiado, BPF token, LSM y permisos por descriptor son controles diferentes; la ampliación de firma no los sustituye. Token no equivale a autorización universal.
- Las nuevas operaciones de tracing de sesión y múltiple (FSESSION, FENTRY_MULTI, FEXIT_MULTI, FSESSION_MULTI, link TRACING_MULTI), el parámetro por fd para uprobe múltiple y los nuevos helpers se cotejan en el lote 008: [tracing](bpf-tracing.md) y [helpers](bpf-helpers.md); siguen pendientes la matriz completa de autorización, cobertura por arquitectura y pruebas. No se da por cerrada bpf(2).

## 4. Pruebas posteriores

Invocar una operación estable con tres argumentos y con cinco sin bit; contrastar alternativas de registro, dos buffers incompatibles, cola no cero, tamaños 0/19/20/24 y puntero inválido con bit activado. Comparar permisos de creación/carga y resultados de LSM y seccomp; probar asociación repetida, distinto mapa, descriptor incorrecto y ciclo de vida. Repetir en las ABI habilitadas; no probar con cargas privilegiadas en producción.

## Fuentes primarias fijadas

- [include/uapi/linux/bpf.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/bpf.h) · [include/uapi/linux/bpf.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bpf.h)
- [kernel/bpf/syscall.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/syscall.c) · [kernel/bpf/syscall.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/syscall.c)
- [kernel/bpf/log.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/log.c) · [kernel/bpf/log.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/log.c)
- [kernel/bpf/bpf_struct_ops.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/bpf_struct_ops.c) · [kernel/bpf/bpf_struct_ops.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/bpf_struct_ops.c)
- [kernel/bpf/token.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/token.c) · [kernel/bpf/token.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/token.c)
- [kernel/bpf/Kconfig (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/Kconfig) · [kernel/bpf/Kconfig (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/Kconfig)
- [include/linux/syscalls.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h) · [include/linux/syscalls.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/syscalls.h)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
