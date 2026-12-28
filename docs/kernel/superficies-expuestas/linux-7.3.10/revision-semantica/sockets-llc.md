# AF_LLC: conexión, consultas de opciones y límites

> [Índice semántico](README.md) · [Evidencia lote 028](lote-028.json) · [Despacho común, lote 018](sockets-despacho.md)

**Alcance:** comparación estática de proveedores específicos; no se ejecutó código. El manifiesto fija huellas; un cambio de hash por comentarios o firma interna no implica delta de ABI.

## L028-G — LLC: conexión pendiente y retorno EINPROGRESS

Tras llc_establish_connection con rc=0, si el estado sigue TCP_SYN_SENT, base salía con rc sin cambiar cuando el tiempo de espera era cero o llc_ui_wait_for_conn retornaba falso. Destino asigna -EINPROGRESS antes de salir en esa rama. La espera devuelve el timeout remanente; la condición cubre ausencia inicial de espera y agotamiento, no todas las interrupciones ni todos los estados finales. SS_CONNECTING mantiene la comprobación previa -EALREADY, y las otras rutas de error permanecen. Se confirma la corrección estática de un retorno del proveedor de connect, no que la conexión se complete ni el preciso estado observable bajo carrera. Ensayar no bloqueante, plazo agotado, evento de finalización, poll/SO_ERROR e interrupción.

## L028-H — LLC: getsockopt de tamaño exacto y precedencia de escritura

El proveedor sigue exigiendo level SOL_LLC y len exactamente sizeof(int), no admite un buffer mayor; las opciones y valores del switch conservan su estructura. Base lee longitud bajo lock, escribe primero optlen y luego optval. Destino usa getsockopt_iter, obtiene optlen ya validado por el núcleo, escribe valor con copy_to_iter y el núcleo intenta publicar longitud incluso en error; un fallo de escritura de optlen devuelve -EFAULT. Así cambia el orden de efectos parciales y el momento de validación de la longitud; no se atribuye un resultado universal con BPF/LSM ni en buffers solapados. Comparar errno y bytes visibles con longitudes negativa, 0, 3, 4 y 8, permisos de ambos buffers y compat. Véase contrato general ya documentado en lote 018.

## L028-I — LLC: identidad UAPI y ventana de secuencia

El diferencial de llc.h retira un bloque histórico de comentario de licencia; las declaraciones y macros no cambian (no es dictamen de licencia). La constante LLC_2_SEQ_NBR_MODULO sigue siendo (u8)128: (u8)~128 = 127, igual a 128-1. En llc_c_ac.c las saturaciones de npta y k sustituyen la expresión por módulo menos uno; equivalencia aritmética para esa constante, no certificación del autómata o del valor a cada instante. llc_c_st.c solo cambia comentarios de licencia en el diff leído; otros archivos muestran cambios editoriales y el alloc de llc_core usa kzalloc_obj. Los cambios de sockaddr_unsized en bind/connect son de interfaz interna. No deducir equivalencia integral: quedan proveedores, config, timers, pérdidas y concurrencia.

**Pendientes:** ensayos de LLC2, errores y observación de conexión, efectos de copia, temporización, configuración, compatibilidad y autoridad; no se declara revisión exhaustiva.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/net/llc_pdu.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/llc_pdu.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/llc_pdu.h) |
| `include/uapi/linux/llc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/llc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/llc.h) |
| `net/llc/af_llc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/llc/af_llc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/llc/af_llc.c) |
| `net/llc/llc_c_ac.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/llc/llc_c_ac.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/llc/llc_c_ac.c) |
| `net/llc/llc_c_st.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/llc/llc_c_st.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/llc/llc_c_st.c) |
| `net/llc/llc_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/llc/llc_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/llc/llc_core.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
