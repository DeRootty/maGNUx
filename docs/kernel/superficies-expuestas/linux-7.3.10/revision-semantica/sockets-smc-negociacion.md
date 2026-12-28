# AF_SMC: negociación, política BPF y error asíncrono

> [Índice semántico](README.md) · [Manifiesto lote 032](lote-032.json) · [Cruce man-pages](man-pages-lote-032.md)

**Corte:** Linux 6.18.66 → 7.3.10. Nuevos contratos de SMC handshake (no repetir cotejo general BPF ni TCP de lotes anteriores). La UAPI smc.h y smc_diag.h seleccionadas son idénticas. Los dos archivos smc_hs_bpf son nuevas rutas según inventario. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L032-A — Disponibilidad del control de handshake BPF

**Estado:** incorporacion-condicionada-confirmada.

Destino incorpora CONFIG_SMC_HS_CTRL_BPF, booleano con dependencia SMC, BPF_JIT y BPF_SYSCALL y valor por defecto y, y añade smc_hs_bpf.o bajo esa opción. smc_init llama bpf_smc_hs_ctrl_init después de smc_inet_init y aborta con desmontaje de smc_inet si falla, antes de habilitar tcp_have_smc. Con la opción deshabilitada el helper devuelve cero sin registro. La presencia de tipo/archivo no equivale a disponer de un perfil cargable en todo kernel. Pendiente matriz Kconfig/BTF/JIT, configuración y error de inicialización.

Fuentes: `net/smc/Kconfig`, `net/smc/Makefile`, `net/smc/af_smc.c`, `net/smc/smc_hs_bpf.c`, `net/smc/smc_hs_bpf.h`, `include/net/smc.h`.

## L032-B — SMC struct_ops: nombre, flags, registro y retirada

**Estado:** nueva-admision-y-ciclo-de-vida-confirmados.

El tipo smc_hs_ctrl ofrece nombre de hasta 16 bytes de almacenamiento (incluido terminador), flags y callbacks syn_option/synack_option. init_member exige éxito positivo de bpf_obj_name_cpy y rechaza bits ajenos a SMC_HS_CTRL_FLAG_INHERITABLE (EINVAL). El registro rechaza duplicado de nombre (EEXIST) y la vía .reg con link no nulo retorna EOPNOTSUPP: no equiparar a todos los struct_ops instalados mediante bpf_link. La lista se modifica bajo spinlock con operaciones RCU, la retirada espera synchronize_rcu. Verificador delega bpf_base_func_proto y bpf_tracing_btf_ctx_access, no implica acceso universal a memoria/helpers. Pendiente autoridad BPF concreta, BTF, callbacks ausentes, referencias, pruebas del verificador, registro/retirada concurrentes.

Fuentes: `include/net/smc.h`, `net/smc/smc_hs_bpf.c`, `net/smc/smc_hs_bpf.h`.

## L032-C — Selección de perfil hs_ctrl en namespace

**Estado:** nuevo-contrato-sysctl-confirmado.

net/smc/hs_ctrl aparece solo con SMC_HS_CTRL_BPF, modo 0644; se obtiene el nombre mediante lectura RCU del perfil actual y proc_dostring (límite SMC_HS_CTRL_NAME_MAX). La escritura de un nombre desconocido retorna EINVAL; si coincide con el seleccionado no cambia nada; fallo bpf_try_module_get retorna EBUSY. Nombre vacío pide limpiar la selección. Se intercambia puntero del namespace con xchg y se hace put de referencia previa. El fichero de selección no carga el objeto BPF por sí mismo; distinguir registro, selección y posible ejecución. Pendiente autoridad real de sysctl, BPF, escritura parcial/posición, referencias y visibilidad entre namespaces.

Fuentes: `net/smc/smc_sysctl.c`, `net/smc/smc_hs_bpf.c`, `include/net/smc.h`, `include/net/netns/smc.h`, `Documentation/networking/smc-sysctl.rst`.

## L032-D — Herencia explícita y desconexión de perfil

**Estado:** nueva-regla-de-herencia-confirmada.

Al inicializar net diferente de init_net se consulta bajo RCU el perfil de init_net; solo se hereda si porta flag INHERITABLE y se puede tomar referencia. La tabla sysctl se duplica ajustando los punteros data al namespace. Ante fallo de asignación/registro y al salir del namespace se limpia la selección con smc_net_replace_smc_hs_ctrl(net,NULL), liberando referencia anterior. La herencia es una instantánea inicial, el código seleccionado no establece propagación automática de la selección posterior. Pendiente creación/destrucción concurrente, cambio del perfil inicial, retirada del programa y autoridad.

Fuentes: `net/smc/smc_sysctl.c`, `include/net/netns/smc.h`, `include/net/smc.h`, `net/smc/smc_hs_bpf.c`.

## L032-E — Efecto sobre SYN y SYN-ACK

**Estado:** cambio-de-admision-de-opcion-confirmado.

En net/ipv4/tcp_output.c base añadía OPTION_SMC si tcp_have_smc y syn_smc eran verdaderos y quedaba espacio, además de smc_ok del request para SYN-ACK. Destino llama al perfil bajo RCU con valor inicial 1; guarda el booleano de la devolución en tp->syn_smc para SYN y en ireq->smc_ok para SYN-ACK, y revalida el campo antes de reservar el espacio de opción. Cero veta el anuncio; cualquier no cero lo permite solo si las condiciones anteriores y el espacio son suficientes. Sin perfil/callback o Kconfig devuelve valor inicial. Los campos modificados son estado, no solo una consulta, y no probarán establecimiento de SMC, disponibilidad RDMA, éxito del par ni garantía temporal. Pendiente transmisión/retransmisión, fallback, captura de opciones y matriz de perfiles. tcp_output del 018 se reutiliza sin volver a contar el contrato TCP anterior.

Fuentes: `net/ipv4/tcp_output.c`, `include/net/smc.h`, `net/smc/smc_hs_bpf.c`, `net/smc/af_smc.c`.

## L032-F — Conexión asíncrona: preservación y propagación del error

**Estado:** cambio-de-error-observable-confirmado.

En smc_connect_work, tras esperar conexión del socket CLC o copiar su sk_err, base cerraba ante rc o sk_err, normalizaba EPIPE/EAGAIN a EPIPE, ECONNREFUSED a sí mismo o recalculaba error de señal. Destino cierra y solo si sk_err aún es cero asigna EPIPE para -EAGAIN y -rc en los restantes casos: no sobreescribe error previamente fijado. Conserva notificación de cambio de estado si existe error y de espacio de escritura si no, y trata -EPIPE con TCP ya ESTABLISHED/CLOSE_WAIT como rc cero antes de este bloque. No equivale a garantizar una secuencia exacta de observación de SO_ERROR/poll. Pendiente timeout/señal, error simultáneo CLC, fallback, conexión no bloqueante y estado observado.

Fuentes: `net/smc/af_smc.c`, `net/smc/smc.h`, `include/uapi/linux/smc.h`.

## L032-G — Límite de negociación preexistente frente a nueva documentación

**Estado:** equivalencia-localizada-y-documentacion.

limit_smc_hs (sysctl booleano, valor inicial cero) existía en base, al igual que consultas/habilitación netlink y opción SMC_LIMIT_HS. El socket copia el valor de namespace al crear y smc_listen instala smc_hs_congested si limit_smc_hs está activo. La opción por socket admite int en set con tamaño mínimo y normaliza a booleano; get limita longitud a sizeof(int) y sigue usando callback antiguo. La nueva sección de smc-sysctl.rst documenta el control, no lo incorpora como operación nueva. Diferenciar congestión previa y el nuevo perfil hs_ctrl. Pendiente autoridad efectiva de los controles netlink/sysctl, precedencia, longitud/compat y pruebas de carga; no afirmar que el estado de todos los sockets cambia al escribir sysctl.

Fuentes: `net/smc/af_smc.c`, `net/smc/smc_sysctl.c`, `net/smc/smc_netlink.c`, `include/uapi/linux/smc.h`, `Documentation/networking/smc-sysctl.rst`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/smc-sysctl.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/smc-sysctl.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/smc-sysctl.rst) |
| `include/net/netns/smc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netns/smc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netns/smc.h) |
| `include/net/smc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/smc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/smc.h) |
| `include/uapi/linux/smc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/smc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/smc.h) |
| `net/ipv4/tcp_output.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/tcp_output.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/tcp_output.c) |
| `net/smc/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/Kconfig) |
| `net/smc/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/Makefile) |
| `net/smc/af_smc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/af_smc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/af_smc.c) |
| `net/smc/smc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc.h) |
| `net/smc/smc_hs_bpf.c` | Ausente según inventario de directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_hs_bpf.c) |
| `net/smc/smc_hs_bpf.h` | Ausente según inventario de directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_hs_bpf.h) |
| `net/smc/smc_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_netlink.c) |
| `net/smc/smc_sysctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_sysctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_sysctl.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
