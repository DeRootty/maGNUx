# Acciones y clasificadores TC: reenvío, tiempo y validación

> [Índice semántico](README.md) · [Evidencia lote 023](lote-023.json) · [Lote 021: Conntrack](netfilter-conntrack.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L023-R — Mirred: bucles y profundidad de reenvío

Base tenía contador de anidación de mirred por contexto (límite 4). Destino mantiene límite de anidación egress y añade tc_depth por skb para reenvío hacia ingress (rechaza si >= MIRRED_DEFER_LIMIT=3); incrementa tc_depth antes de netif_rx/netif_receive_skb. Rechaza también reenvío al mismo dispositivo y misma dirección de paso, y detecta repetición de destino egress en la pila de dispositivos de su contexto (por CPU o tarea con PREEMPT_RT); la rama blockcast egress usa entrada NULL para contar anidamiento. Las condiciones son de trayecto y contexto, no una prueba formal de ausencia de bucles a través de otros proveedores. Incluyen diagnóstico rate-limited o notice-once según caso.


## L023-S — Mirred: resultado de redirect sin destino efectivo

En base bloque ausente o sin puertos, dispositivo desaparecido y blockcast redirect sin puerto final retornaban retval configurado en las ramas contrastadas. Destino devuelve TC_ACT_SHOT cuando se trata de redirect en esos casos; en blockcast redirect conserva ese resultado si no realiza el redirect final. En mirror la ausencia del destino conserva el retval de la acción por las ramas descritas; las guardas globales de recursión pueden dar SHOT con independencia de la modalidad. Se conserva contabilidad de overlimits donde procede. Distinguir veredicto TC de errno de una llamada de administración, y retorno de acción de entrega del paquete.


## L023-T — Gate: rango temporal y reanudación tras vencer el cierre

gate_policy sustituye NLA_U64 sin rango explícito por NLA_POLICY_FULL_RANGE de 0 a KTIME_MAX para BASE_TIME y CYCLE_TIME (no para CYCLE_TIME_EXT). gate_get_start_time calcula el siguiente ciclo con resto y ktime_add_safe en vez del producto (n+1)*cycle; el temporizador también usa suma segura. Si ahora supera close_time, recalcula el siguiente comienzo, guarda current_close_time y vuelve a la primera entrada para la siguiente iteración. El valor cero sigue sujeto al camino de cálculo de ciclo desde entradas; no equivale a aceptar una programación arbitraria. Se cotejan política y transición, no error netlink final para todos los rangos ni garantías de tiempo real.


## L023-U — CSUM: longitud de capa no confiable y descarte

tcf_csum_skb_nextlayer comprueba antes de sumar offsets que ntkoff <= skb->len y ipl <= skb->len-ntkoff, con tipos unsigned. Base efectuaba suma previa para pskb_may_pull sin esas guardas. Si no pasa, retorna NULL; las ramas de cálculo dependientes devuelven fallo y tcf_csum_action por el camino drop contabiliza descarte y establece TC_ACT_SHOT. No generalizar a protocolos que no requieren ese helper ni equiparar esta protección con garantía integral de seguridad. Las llamadas UDP pasan de ntohs(udph->len) a udp_get_len_short; la definición de este helper queda fuera del contraste contractual de esta ficha.


## L023-V — Estado interno post-CT y selección de clasificador

post_ct, post_ct_snat y post_ct_dnat se desplazan a qdisc_skb_cb; act_ct, cls_api y dev ajustan sus lecturas o escrituras; la zona sigue en tc_skb_cb. En el clear observado act_ct sustituye nf_ct_put por nf_reset_ct y establece ct NULL/untracked. pkt_cls.h es idéntico por hash; en flower/u32 se observan cambios de asignación/copia de memoria que no se convierten sin más en una nueva clave o atributo público. Esto exige probar concatenaciones CT/NAT/clasificación y reforzar la prohibición de exponer representación skb interna como ABI; no se afirma equivalencia global, ni se ha completado inventario de offload, todas las acciones y clasificadores.

**Ensayos y límites:** Ensayar redirect/mirror por interfaz y bloque, vacío o desaparecido, ciclo inmediato y diferido dentro de VM aislada; gate con valores de rango, timer retrasado y clock válido; csum en paquetes válidos/malformados, concatenación CT/NAT/flower/u32. No se ejecutan escenarios; verificación de offload y autoridad pendiente.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/netdevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netdevice.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netdevice.h) |
| `include/linux/skbuff.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/skbuff.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/skbuff.h) |
| `include/net/pkt_cls.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/pkt_cls.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/pkt_cls.h) |
| `include/net/sch_generic.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/sch_generic.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/sch_generic.h) |
| `include/uapi/linux/pkt_cls.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/pkt_cls.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/pkt_cls.h) |
| `net/core/dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/dev.c) |
| `net/sched/act_csum.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/act_csum.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/act_csum.c) |
| `net/sched/act_ct.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/act_ct.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/act_ct.c) |
| `net/sched/act_gate.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/act_gate.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/act_gate.c) |
| `net/sched/act_mirred.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/act_mirred.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/act_mirred.c) |
| `net/sched/cls_api.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/cls_api.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/cls_api.c) |
| `net/sched/cls_flower.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/cls_flower.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/cls_flower.c) |
| `net/sched/cls_u32.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/cls_u32.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/cls_u32.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
