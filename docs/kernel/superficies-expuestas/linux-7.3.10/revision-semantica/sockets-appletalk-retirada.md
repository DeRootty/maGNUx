# AppleTalk: retirada de DDP/AARP y controles

> [Índice semántico](README.md) · [Manifiesto lote 034](lote-034.json) · [Cruce man-pages](man-pages-lote-034.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventario de proveedor antiguo completo (seis archivos) y fronteras seleccionadas; no afirmación de ejecución. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L034-A — Retirada de construcción y de registro PF_APPLETALK

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base CONFIG_ATALK seleccionaba LLC, Makefile componía appletalk.o de aarp.o/ddp.o, con proc/sysctl por configuración. atalk_init registra proto DDP y familia PF_APPLETALK, alias de módulo, cliente SNAP DDP, manejadores LocalTalk y PPP, notifier de dispositivo y controles; rollback por etapas. Destino retira source net/appletalk/Kconfig, entrada CONFIG_ATALK y directorio completo; 404 corroborado por listado net sin appletalk. Los seis blobs base se verifican; no atribuir éxito de registro a todas las configuraciones base ni reemplazo externo. Pendiente perfil, módulo, hardware, compat y ejecución.

Fuentes: `net/appletalk/Kconfig`, `net/appletalk/Makefile`, `net/appletalk/ddp.c`, `net/Kconfig`, `net/Makefile`, `net/socket.c`.

## L034-B — Creación, dirección, bind y connect DDP

**Estado:** retirada-de-frontera-especifica-confirmada.

Base atalk_create restringe init_net, SOCK_DGRAM/RAW y CAP_NET_RAW para raw de usuario; no tiene validación explícita de protocol en esa función. Bind exige SOCK_ZAPPED, tamaño exacto de sockaddr_at y familia AF_APPLETALK; selecciona dirección primaria si ANYNET o comprueba interfaz, usa puerto automático o inserta explícito. Connect restablece estado antes de validar dirección, comprueba ruta y autobind; su caso broadcast sin SO_BROADCAST avisa (la rama EACCES está desactivada), no establece transporte fiable con par. Destino no tiene proveedor. La estructura sockaddr_at sobrevive en UAPI atalk.h. Pendiente dirección, puertos, autorización, precedencia, compat y pruebas históricas/migración.

Fuentes: `net/appletalk/ddp.c`, `include/uapi/linux/atalk.h`, `include/linux/atalk.h`.

## L034-C — Emisión, recepción y contrato broadcast

**Estado:** retirada-de-frontera-especifica-confirmada.

Base atalk_sendmsg acepta MSG_DONTWAIT/MSG_CMSG_COMPAT y limita por DDP_MAXSZ; destino explícito requiere tamaño suficiente y familia; autobind puede preceder a error de dirección. Si destino explícito es broadcast sin SO_BROADCAST retorna EPERM (distinto de aviso en connect); sin destino explícito exige estado conectado. Selección de ruta y manejo loopback/gateway, retorno len si no error. Recepción raw incluye cabecera DDP y datagrama ordinario la omite; copia limitada a tamaño, marca MSG_TRUNC y retorna bytes copiados, con dirección origen si se solicita. Desaparece implementación, no deducir entrega fiable de los retornos históricos. Pendiente buffers, errores/copyout, broadcast, compat/HW.

Fuentes: `net/appletalk/ddp.c`, `include/linux/atalk.h`, `include/uapi/linux/atalk.h`.

## L034-D — Ioctl nativo, compat y autoridad por operación

**Estado:** retirada-con-incertidumbre-localizada-en-base.

Base atalk_ioctl atiende colas, SIOCADDRT/SIOCDELRT bajo CAP_NET_ADMIN y operaciones de interfaz/proxy AARP mediante atif_ioctl bajo RTNL; esta última comprueba CAP_NET_ADMIN para mutaciones seleccionadas y no impone ese chequeo explícito a cada consulta. Ruta compat seleccionada llama atalk_compat_routing_ioctl y traduce compat_rtentry hacia atrtr_ioctl_addrt/atrtr_delete sin repetir la misma comprobación local de capacidad; compat_sock_ioctl llama al callback primero. Esto es una diferencia de comprobación en el código antiguo, no prueba de acceso efectivo ni diagnóstico de vulnerabilidad: faltan mediaciones generales/LSM, perfil y prueba autorizada. SIOCATALKDIFADDR se redirige a nativo. Retirada del proveedor en destino deja pendientes de revisión humana histórica; no reabre ni cierra ioctl de otras familias.

Fuentes: `net/appletalk/ddp.c`, `net/socket.c`, `include/uapi/linux/atalk.h`, `include/linux/socket.h`.

## L034-E — AARP, SNAP y proveedor de resolución

**Estado:** retirada-y-equivalencia-localizada-de-soporte.

Base AARP registra cliente SNAP, timer de expiración y notifier; DDP registra cliente separado y receptores ETH_P_LOCALTALK/PPPTALK. Desaparecen aarp.c y ddp.c y header interno atalk.h. net/802/Makefile quita CONFIG_ATALK += psnap.o pero conserva CONFIG_LLC += psnap.o; net/802/psnap.c mantiene altas/bajas de clientes y cambia kmalloc(sizeof(*proto), GFP_ATOMIC) a kmalloc_obj(*proto, GFP_ATOMIC), con mismo tamaño y fallo local. Cabeceras datalink.h/psnap.h idénticas. No confundir AARP con ARP IP ni concluir retirada general de LLC/SNAP. Pendiente consumidores SNAP, concurrencia, asignación, estado y HW.

Fuentes: `net/appletalk/aarp.c`, `net/appletalk/ddp.c`, `net/802/Makefile`, `net/802/psnap.c`, `include/net/datalink.h`, `include/net/psnap.h`, `include/linux/slab.h`, `include/linux/atalk.h`, `net/ipv4/arp.c`.

## L034-F — Proc y sysctl AppleTalk retirados

**Estado:** retirada-de-superficie-administrativa-confirmada.

Base atalk_proc_init crea en init_net atalk/interface, route, socket y arp (0444); sysctl_net_atalk registra net/appletalk, cuatro controles aarp-expiry-time, aarp-tick-time, aarp-retransmit-limit y aarp-resolve-time (0644, conversión jiffies salvo límite). Ambos dependen de configuración y registro; no garantizar autoridad por modo únicamente. Destino elimina sus fuentes junto con la familia. Pendiente revisar herramientas que esperan esas rutas, configuración, permisos, namespaces y documentación de unidades/estado.

Fuentes: `net/appletalk/atalk_proc.c`, `net/appletalk/sysctl_net_atalk.c`, `net/appletalk/Makefile`, `net/appletalk/ddp.c`.

## L034-G — Cabecera AppleTalk versus soporte Ethernet Apple

**Estado:** diferencia-de-disponibilidad-confirmada-con-limites.

En destino UAPI atalk.h conserva constantes y estructuras; AF/PF_APPLETALK=5, SOL_ATALK=258, tipos ETH_P_ATALK/AARP/LOCALTalk/PPPTALK y ARPHRD_LOCALTLK permanecen; el header interno linux/atalk.h falta (consulta específica 404). El directorio independiente drivers/net/ethernet/apple tiene el mismo SHA de árbol y siete entradas de igual SHA; Kconfig y Makefile conservan MACE/BMAC/MACMACE (Ethernet, perfiles PPC/MAC). No confundir marca de hardware con pila AppleTalk ni declarar que todo Ethernet Apple se ha probado. La compilación de consumidores del header público no acredita registro PF_APPLETALK. Pendiente headers exportados/libc y módulos ajenos, hardware y aplicaciones.

Fuentes: `include/uapi/linux/atalk.h`, `include/linux/atalk.h`, `include/linux/socket.h`, `include/uapi/linux/if_arp.h`, `include/uapi/linux/if_ether.h`, `drivers/net/ethernet/apple/Kconfig`, `drivers/net/ethernet/apple/Makefile`, `net/socket.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/ethernet/apple/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ethernet/apple/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ethernet/apple/Kconfig) |
| `drivers/net/ethernet/apple/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ethernet/apple/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ethernet/apple/Makefile) |
| `include/linux/atalk.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/atalk.h) | Ausente según inventario de directorio o consulta específica |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/linux/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/socket.h) |
| `include/net/datalink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/datalink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/datalink.h) |
| `include/net/psnap.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/psnap.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/psnap.h) |
| `include/uapi/linux/atalk.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atalk.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atalk.h) |
| `include/uapi/linux/if_arp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_arp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_arp.h) |
| `include/uapi/linux/if_ether.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_ether.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_ether.h) |
| `net/802/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/802/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/802/Makefile) |
| `net/802/psnap.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/802/psnap.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/802/psnap.c) |
| `net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/Kconfig) |
| `net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/Makefile) |
| `net/appletalk/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/appletalk/Kconfig) | Ausente según inventario de directorio o consulta específica |
| `net/appletalk/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/appletalk/Makefile) | Ausente según inventario de directorio o consulta específica |
| `net/appletalk/aarp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/appletalk/aarp.c) | Ausente según inventario de directorio o consulta específica |
| `net/appletalk/atalk_proc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/appletalk/atalk_proc.c) | Ausente según inventario de directorio o consulta específica |
| `net/appletalk/ddp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/appletalk/ddp.c) | Ausente según inventario de directorio o consulta específica |
| `net/appletalk/sysctl_net_atalk.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/appletalk/sysctl_net_atalk.c) | Ausente según inventario de directorio o consulta específica |
| `net/ipv4/arp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/arp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/arp.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
