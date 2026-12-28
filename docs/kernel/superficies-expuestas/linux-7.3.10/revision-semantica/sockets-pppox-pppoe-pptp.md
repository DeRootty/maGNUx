# AF_PPPOX: registro, retirada PPPoE relay, offload y PPTP

> [Índice semántico](README.md) · [Manifiesto lote 035](lote-035.json) · [Cruce man-pages](man-pages-lote-035.md)

**Corte:** Linux 6.18.66 → 7.3.10. PPPoE, PPPoX y PPTP seleccionados de drivers/net/ppp; no es inventario completo de PPP ni revisión de todos los proveedores y hardware. Cotejo estático focalizado; sin ejecución, certificación de compat, autoridad efectiva ni hardware.

## L035-P — Construcción PPPoX y retirada de reenvío PPPoE de socket a socket

**Estado:** retirada-de-operacion-y-cambio-de-construccion-confirmados.

En el menú if PPP, destino añade CONFIG_PPPOX (tristate oculto) seleccionado por PPPOE, PPTP y PPPOL2TP; Makefile construye pppox.o por ese símbolo, ya no repetido bajo cada consumidor. Dependencias PPP redundantes de las opciones dentro de if PPP desaparecen, sin concluir disponibilidad sin PPP. Registro pppox_create conserva selección de protocolo y módulo. En base PPPOEIOCSFWD (número de ioctl dependiente de size_t; compat PPPOEIOCSFWD32 se traduce) requiere socket conectado no BOUND/DEAD, copia sockaddr_pppox, verifica familia/protocolo y existencia del socket de destino en netns; activa PPPOX_RELAY. PPPOEIOCDFWD lo desactiva o EALREADY. Destino quita ambas macros UAPI, macro compat, campo relay y estado interno, los casos ioctl y rama de reenvío en pppoe_rcv_core. Si se alcanza pppoe_ioctl con esos números antiguos ahora cae en ENOTTY; otros ioctls como PPPIOCGCHAN y camino normal PPP subsisten, no garantizar errno universal antes de despacho. Pendiente herramientas que usan forwarding, nativo/compat, estado, alternativas fuera de proveedor, Kconfig/linkage y ensayos.

Fuentes: `drivers/net/ppp/Kconfig`, `drivers/net/ppp/Makefile`, `drivers/net/ppp/pppox.c`, `drivers/net/ppp/pppoe.c`, `include/linux/if_pppox.h`, `include/uapi/linux/if_pppox.h`.

## L035-Q — PPPoE: GRO/GSO, longitud y representación de cabecera

**Estado:** incorporacion-de-proveedor-y-cambio-semantico-localizados.

Destino añade packet_offload ETH_P_PPP_SES si CONFIG_INET, con GRO receive/complete y GSO segment, retirada al salir. GRO exige cabecera sesión ver/tipo 1 código 0, longitud igual a skb sin padding, PPP_IP o PPP_IPV6 (IPv6 configurado) y offload del protocolo interior; compara SID y protocolo para same_flow. Complete limita campo length a 0xffff, GSO actualiza longitud por segmento y restaura protocolo/cabecera; pppoe_rcv mantiene comprobación skb->len >= length y rechazo de protocolo comprimido, omite trim_rcsum si skb_is_gso. UAPI tag_data[] y tag[] permanecen para !__KERNEL__, el kernel usa aritmética tras sizeof(*ph); no demostrar cambio de layout userspace por el guard. Hash usa XOR de tres u16 de MAC y SID en vez de bytes; no inferir estabilidad de buckets/orden ni garantías de alineación en toda arquitectura. Pendiente pruebas tamaños/GRO/GSO, checksums, fragmentación, PFC, HW, IPv4/IPv6, flags/configuración y compat.

Fuentes: `drivers/net/ppp/pppoe.c`, `include/uapi/linux/if_pppox.h`, `include/linux/if_pppox.h`, `include/net/gro.h`, `drivers/net/ppp/Kconfig`.

## L035-R — PPTP: recepción previa a conexión y cola

**Estado:** cambio-semantico-confirmado-en-codigo.

pptp_rcv_core antes en socket no PPPOX_CONNECTED podía encolar skb por sock_queue_rcv_skb y devolver NET_RX_SUCCESS; destino salta a drop, libera skb y retorna NET_RX_DROP. Se retira el purge de sk_receive_queue del destructor correspondiente; no afirmar que usuarios pudieran leer esa cola por recvmsg: las proto_ops seleccionadas usan sock_no_recvmsg y sock_no_sendmsg en ambos cortes. Sigue recepción GRE conectada hacia ppp_input, bind/connect con sockaddr_unsized y po->sk en sustitución de helper sk_pppox retirado (container_of en inverso). Pendiente ventanas de conexión, paquetes, contabilización, concurrencia, GRE/PPP, compat y ejecución.

Fuentes: `drivers/net/ppp/pptp.c`, `drivers/net/ppp/pppox.c`, `include/linux/if_pppox.h`, `include/uapi/linux/if_pppox.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/ppp/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/Kconfig) |
| `drivers/net/ppp/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/Makefile) |
| `drivers/net/ppp/pppoe.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/pppoe.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/pppoe.c) |
| `drivers/net/ppp/pppox.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/pppox.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/pppox.c) |
| `drivers/net/ppp/pptp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/pptp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/pptp.c) |
| `include/linux/if_pppox.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/if_pppox.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/if_pppox.h) |
| `include/net/gro.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/gro.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/gro.h) |
| `include/uapi/linux/if_pppox.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_pppox.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_pppox.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
