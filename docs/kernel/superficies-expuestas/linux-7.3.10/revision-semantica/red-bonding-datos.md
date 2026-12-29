# Bonding: monitor, BPF y recursos

> [Índice semántico](README.md) · [Manifiesto lote 041](lote-041.json) · [Cruce man-pages](man-pages-lote-041.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/039/040.

## L041-K — Monitor ARP, reintento de notificación y netpoll

**Estado:** cambio-de-programacion-y-contabilidad-confirmado.

bond_activebackup_arp_mon mueve rearmado al final; si se necesita notificar y rtnl_trylock falla ajusta delta_in_ticks a 1 y rearma si arp_interval no cero. El retorno anterior tras fallo de lock dejaba rearmado normal. send_peer_notif y recv_probe se publican mediante WRITE_ONCE en reset, decremento, open/close y setters relevantes; el callback ALB también usa WRITE_ONCE. netpoll_block_tx cambia contador atómico por static key referenciada, bloquea solo si rama activa y netpoll_tx_running; balance se comprueba al exit. No confundir un tick con plazo garantizado ni cambio de ABI; probar contención, close, cancelación, netpoll y perfiles.

Fuentes: `drivers/net/bonding/bond_main.c`, `drivers/net/bonding/bond_options.c`, `drivers/net/bonding/bond_alb.c`, `include/net/bonding.h`.

## L041-L — Sustitución XDP y recursos de esclavos

**Estado:** cambio-de-vida-de-recurso-confirmado-estaticamente.

bond_xdp_set ajusta bpf_master_redirect_enabled_key solamente en transición sin programa→programa o inversa, y bpf_prog_put(old_prog) para cualquier old_prog incluso al reemplazarlo por otro. En base, cada nuevo prog incrementaba y put se hacía solo al quitar. No afirmar equivalencia de rollback de errores de attach ni nueva operación BPF; ensayo de reemplazos, desasociación, refs, offload y fallos en esclavos. bond_update_slave_arr sustituye reserva struct_size por kzalloc_flex, mantiene fallos -ENOMEM; no acreditar garantías de compilador. Registro notifier de bonding devuelve fallo en vez de continuar; examinar rutas de limpieza del init por perfil.

Fuentes: `drivers/net/bonding/bond_main.c`, `include/net/bonding.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/bonding/bond_alb.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bonding/bond_alb.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/bonding/bond_alb.c) |
| `drivers/net/bonding/bond_main.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bonding/bond_main.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/bonding/bond_main.c) |
| `drivers/net/bonding/bond_options.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bonding/bond_options.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/bonding/bond_options.c) |
| `include/net/bonding.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bonding.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bonding.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
