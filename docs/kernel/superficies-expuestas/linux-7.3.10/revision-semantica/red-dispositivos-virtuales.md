# Dispositivos virtuales: TUN/TAP, netkit y Geneve

> [Índice semántico](README.md) · [Evidencia lote 019](lote-019.json)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L019-Q — IFF_BACKPRESSURE y TUNGETFEATURES

IFF_BACKPRESSURE=0x0080 entra en TUN_FEATURES y se anuncia por TUNGETFEATURES; se configura vía TUNSETIFF en creación o en la ruta de actualización admisible (en multiqueue con otras colas adjuntas se retorna antes de reinicializar features). En destino tun_net_xmit frena subcola cuando ring no admite más y hay qdisc no noqueue, reactivándola al consumir hasta la mitad de capacidad o vaciar ring, sujeto a dispositivo en marcha y propietario actual del slot. Base no ofrecía ese control; ring lleno implicaba descarte en ese punto. Incluso con flag puede haber descarte por carrera y el driver explica por qué no retorna NETDEV_TX_BUSY tras modificar skb. No es garantía de entrega, ni convierte write en espera de extremo a extremo. La creación exige ns_capable CAP_NET_ADMIN en propietario del netns y hook security_tun_dev_create; la asociación a existente pasa tun_permitted y hook LSM. No confundir flag soportado con permiso o configuración efectiva.


## L019-R — TUNATTACHFILTER: filtro clásico y colas NAPI

Base adjuntaba filtro clásico a cada socket activo, desadjuntando los anteriores si fallaba la operación en una cola. Destino crea programa desde sock_fprog de usuario, reemplaza cbpf_prog común con __tun_set_ebpf y restaura nofilter=false en colas activas; en transmisión se ejecuta salvo cola asociada IFF_NOFILTER, cero descarta, resultado no cero recorta si procede. TUNDETACHFILTER sustituye por NULL; TUNGETFILTER copia cabecera fprog, no prueba identidad física del programa activo tras detach. Las tres siguen restringidas a TAP (si no EINVAL), copia inválida da EFAULT en las rutas pertinentes. Se añade límite lockless de sk_write_queue en IFF_NAPI respecto de net_hotdata.max_backlog (mayor que umbral), con descarte y planificación NAPI incluso si el emisor todavía no ha causado programación; el poll no extrae más que presupuesto. No prometer umbral exacto bajo varios escritores ni que se propague un error uniforme a toda variante de entrada; son cambios de entrega y recursos, no de numeración de ioctl.


## L019-S — Netkit: modo individual y cesión de colas

IFLA_NETKIT_PAIRING u32 permite NETKIT_DEVICE_PAIR=0 (por defecto, equivalente topológico al previo) o NETKIT_DEVICE_SINGLE=1. SINGLE no crea peer; rechaza EOPNOTSUPP si se proporciona configuración de peer, atributo scrub o política primaria distinta de PASS. La dirección MAC sigue limitada al modo L2. El modo se devuelve en fill_info. El proveedor permite en SINGLE crear colas cedidas y anuncia NETDEV_XDP_ACT_XSK; en PAIR solo el no primario puede crear leased queues; configuración XSK pool no soportada en PAIR. En SINGLE exige índice válido, lease y callbacks de física, y el proveedor puede rechazar EOPNOTSUPP, EINVAL o EBUSY según caso; número real inicial de colas rx/tx 1, límites de asignación RX 1024/TX 1. No toda cola ni todo dispositivo físico admite AF_XDP; el nuevo proveedor es dependiente de configuración, y los contratos de Netdev Genl/BPF y offload quedan para cotejo específico posterior.


## L019-T — Geneve: dirección local y GRO_HINT

IFLA_GENEVE_LOCAL (be32) y LOCAL6 (in6_addr) permiten establecer extremo local de familia correspondiente al crear. Combinación de atributos locales/remotos IPv4 e IPv6 a la vez devuelve EINVAL; rechaza local IPv4 multicast y local6 link-local/multicast; LOCAL6 exige soporte compilado de IPv6 (EPFNOSUPPORT si falta). Configurar explícitamente local desactiva dualstack en esa rama. Changelink no permite cambiar familia ni dirección local existente (EOPNOTSUPP), pero admitir el mismo valor no es cambiarlo. GRO_HINT es NLA_FLAG, se admite en creación y se rechaza al cambiar por esa rama. Habilita tratamiento de hint de GRO con validaciones de tipo, offsets, longitudes y checksum según camino; el receptor no acepta ciegamente cualquier hint. Los atributos se reflejan en fill_info según los valores efectivos. No se acredita rendimiento ni interoperabilidad de red, ni se afirma soporte del cliente/iproute2 sin verificar. No confundir dirección explícita con autorización de cualquier paquete.

**Ensayos y límites:** Probar TUN/TAP con capacidad/política de usuario, flag sondeado, qdisc/noqueue, colas persistentes y filtros; netkit PAIR/SINGLE, peer, lease, AF_XDP y errores; Geneve local4/local6 mezclados, cambio y hint en extremos controlados. La revisión de otros drivers y EtherTypes permanece abierta.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/geneve.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/geneve.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/geneve.c) |
| `drivers/net/netkit.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netkit.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netkit.c) |
| `drivers/net/tun.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/tun.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/tun.c) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `include/uapi/linux/if_tun.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_tun.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_tun.h) |
| `net/core/rtnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/rtnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/rtnetlink.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
