# pidfd — semántica de ciclo de vida e información

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencias del lote 002](lote-002.json)

**Revisiones:** Linux vanilla v6.18.66 (`2c7bb1d0212c23234a9f85123eb7a36eecc76776`) → v7.3.10 (`ea5adf2e9e933a41805de530979d773340ee0cc0`). Cotejo estático de contratos seleccionados, no auditoría integral ni prueba ejecutada.

## 1. CLONE_PIDFD_AUTOKILL

El nuevo flag de clone3 exige CLONE_PIDFD, CLONE_AUTOREAP y ausencia de CLONE_THREAD. Se aplica asimismo la validación de AUTOREAP (sin CLONE_PARENT y exit_signal=0). Las combinaciones inválidas producen EINVAL. Sin CLONE_NNP, la creación requiere CAP_SYS_ADMIN en el user namespace **actual del invocante** (no simplemente que el hijo vaya a pertenecer a otro user namespace); de lo contrario EPERM. Con CLONE_NNP se supera esta comprobación específica sin dicha capacidad, pero no se eluden las demás restricciones de creación.

En destino, el pidfd de creación lleva el flag interno PIDFD_AUTOKILL (O_TRUNC). **No es un flag público nuevo de pidfd_open.** Está definido bajo __KERNEL__ en la cabecera; pidfd_open sigue admitiendo PIDFD_NONBLOCK y PIDFD_THREAD. La apertura por handle tampoco puede otorgar AUTOKILL. F_SETFL no lo puede activar ni borrar: la máscara de flags modificables no incluye O_TRUNC. F_GETFL devuelve los flags del objeto de archivo.

### Efecto observable en close y en la gestión de referencias

- La nueva operación `release` de pidfs comprueba el flag al liberarse el objeto de archivo. Si el grupo de hilos asociado sigue presente, envía SIGKILL a ese grupo. Si ya no existe, no actúa. La vía excluye kthreads y user workers.
- No se ejecuta por cerrar cualquier número de descriptor que refiera al PID: depende de liberar **el objeto de archivo específico** marcado. Las referencias adicionales al mismo objeto (por ejemplo, duplicados) pueden retrasar la liberación; un pidfd abierto independientemente mediante pidfd_open no es ese mismo objeto marcado y no prolonga su vida por sí solo.
- Al desaparecer la última referencia al objeto, la liberación puede procesarse diferidamente por fput. El éxito de close no certifica que el proceso ya haya terminado ni que su estado de salida esté listo para consultar; observar la terminación es otra operación.
- La señal se inicia por la autoridad constituida en la creación y vinculada al objeto, no por una nueva llamada pidfd_send_signal del último cerrador. El helper de liberación no reevalúa las comprobaciones ordinarias de permisos de pidfd_send_signal. No se deduce que desaparezcan todos los controles de acceso a descriptores.

Es un cambio opt-in del significado del recurso. La base no tiene este flag de creación ni este release en pidfs; no se afirma que cerrar cualquier pidfd en destino mate al proceso.

Fuentes: [validación](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c#L2082-L2115), [creación del descriptor](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c#L2349-L2367), [definición interna](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/pidfd.h#L10-L17), [pidfd_open](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/pid.c#L684-L716), [release](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/pidfs.c#L735-L765), [apertura por handle](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/pidfs.c#L1012-L1043), [F_SETFL](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fcntl.c#L35-L85), [fput](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/file_table.c#L587-L607). [Prueba upstream de apertura separada](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/pidfd/pidfd_autoreap_test.c#L769-L827).

## 2. PIDFD_GET_INFO: ABI extensible y semántica de evidencia

| Campo / capacidad | 6.18.66 | 7.3.10 |
|---|---|---|
| Tamaños publicados (bytes) | VER0=64, VER1=72 | VER0=64, VER1=72, VER2=80, VER3=88 |
| coredump_mask | desplazamiento 64, disponible desde VER1 | igual |
| Desplazamiento 68 | __spare1 reservado | coredump_signal (32 bits) |
| Desplazamiento 72 | — | coredump_code (32 bits) |
| Desplazamiento 76 | — | coredump_pad (32 bits) |
| Desplazamiento 80 | — | supported_mask (64 bits) |
| Flags de información nuevos | — | SUPPORTED_MASK bit 5, COREDUMP_SIGNAL bit 6, COREDUMP_CODE bit 7 |

La macro de ioctl PIDFD_GET_INFO usa el tamaño de estructura. Aunque conserva magic y número de operación, la codificación completa del comando cambia con el tamaño. El validador de ioctl extensible conserva compatibilidad con los tamaños previamente publicados; el mínimo continúa siendo VER0 y la respuesta solo anuncia campos que caben. Un binario antiguo no debe interpretar el campo reservado de la base como un valor garantizado de cero perpetuamente: destino lo utiliza para la señal, sin alterar los offsets de los campos conocidos.

- Pedir SUPPORTED_MASK devuelve la máscara de extensiones soportadas si cabe (VER3). Dicha máscara representa capacidad del kernel, no que todos los datos estén presentes para el proceso consultado. El campo mask de retorno indica qué datos se devolvieron; los bits no reconocidos de petición se ignoran.
- COREDUMP_SIGNAL y COREDUMP_CODE se pueden devolver cuando se solicita COREDUMP y existe evidencia registrada del coredump. No basta que el kernel anuncie que comprende los bits. Las señales/códigos corresponden al siginfo registrado en la vía de coredump. No son un contador ni una garantía de que se haya escrito un fichero de volcado.
- Cuando no hubo coredump registrado y la tarea sigue disponible, el destino puede devolver el estado dumpable con COREDUMP, sin señalar COREDUMP_SIGNAL ni COREDUMP_CODE. Cuando la tarea ya fue recolectada y no tiene registro de coredump, **cambia una respuesta posible con la misma petición antigua**: la base marcaba COREDUMP por el hecho de solicitarlo (incluso máscara de datos cero), destino no lo marca sin información disponible. Para una consulta post-recolección se requiere solicitar EXIT (si no, ESRCH, en ambas).
- Sigue siendo imprescindible comprobar la máscara devuelta, la visibilidad en la jerarquía del PID namespace del invocante (EREMOTE fuera de ella) y la disponibilidad de los campos. Los IDs de credenciales se convierten al user namespace del invocante. EINVAL para argumento nulo o tamaño inferior a 64, EFAULT cuando falla copia a/desde usuario. No se declara exhaustividad de todos los errores ni auditoría de toda la lógica de autorización de pidfs.
- Identidad del objeto pidfd no equivale a actualidad indefinida del dato: un proceso puede terminar o cambiar credenciales tras la observación.

Fuentes: cabecera ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/pidfd.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/pidfd.h)); consulta y recorte ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/pidfs.c#L301-L455) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/pidfs.c#L373-L558)); [registro del coredump](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/pidfs.c#L854-L862); [pruebas de supported_mask](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/pidfd/pidfd_info_test.c#L693-L761).

## 3. Pruebas y adenda

Operaciones relacionadas: clone3, close, dup, fcntl, poll, wait, pidfd_open, pidfd_send_signal, ioctl. Los nuevos comportamientos pueden asociarse a recursos sin cambiar el número ni la firma de las syscalls que los consumen. El presente documento es una adenda de fuente kernel, no una traducción íntegra de man-pages 6.21.

Pendiente: comprobar duplicación/transferencia y cierre de la última referencia, cierre por exec/terminación y liberación diferida, autoridad con y sin NNP, apertura separada, estados de salida y tamaños de ioctl 64/72/80/88 con datos disponibles y no disponibles, y la matriz de namespaces. No se han ejecutado selftests.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
