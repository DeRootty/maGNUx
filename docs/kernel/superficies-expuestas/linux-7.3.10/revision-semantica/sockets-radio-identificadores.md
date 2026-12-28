# Radio: drivers, identificadores y disponibilidad real

> [Índice semántico](README.md) · [Manifiesto lote 033](lote-033.json) · [Cruce man-pages](man-pages-lote-033.md)

**Corte:** Linux 6.18.66 → 7.3.10. Contraste de proveedores retirados frente a nombres numéricos conservados. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L033-R — Drivers hamradio y disciplinas TTY

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base menú de drivers HAMRADIO/AX25 incluye MKISS, 6PACK, BPQETHER, SCC, Baycom y YAM. mkiss y 6pack registran tty_ldisc_ops N_AX25 y N_6PACK (y alias de módulo); bpqether registra dispositivos de red y proc bpqether; hdlcdrv era proveedor de apoyo. Destino falta drivers/net/hamradio y sus Makefiles/selección; las cabeceras linux/hdlcdrv.h y UAPI linux/hdlcdrv.h faltan (consulta específica confirma la primera pese a listado truncado). N_AX25 y N_6PACK conservan sus números, no prueban registro TTY. No se afirma que otras implementaciones HDLC/TTY/packet socket sean retiradas. Pendiente autoridad TIOCSETD, módulo, hardware, compat y posibles proveedores ajenos al árbol.

Fuentes: `drivers/net/hamradio/Kconfig`, `drivers/net/hamradio/Makefile`, `drivers/net/hamradio/mkiss.c`, `drivers/net/hamradio/6pack.c`, `drivers/net/hamradio/bpqether.c`, `drivers/net/hamradio/hdlcdrv.c`, `include/uapi/linux/tty.h`, `include/linux/hdlcdrv.h`, `include/uapi/linux/hdlcdrv.h`.

## L033-S — Identificadores conservados frente a familia registrada

**Estado:** diferencia-de-disponibilidad-confirmada-con-limites.

En destino include/linux/socket.h conserva AF/PF_AX25=3, NETROM=6, ROSE=11 y SOL_AX25/NETROM/ROSE; ARPHRD y ETH_P_AX25 permanecen, al igual que UAPI ax25.h, y include/net/ax25.h queda en AX25_ADDR_LEN/AX25_P_IP más include UAPI. En cambio ROSE y NETROM pierden cabeceras UAPI seleccionadas; ax25.rst falta y el índice retira entradas ax25 y 6pack. El dispatcher __sock_create ya acreditado conserva intento de cargar net-pf-N si módulos y retorna EAFNOSUPPORT si no hay pf registrado (tras decisiones de seguridad/asignación previas). La conservación de números o compilabilidad de una aplicación no prueba disponibilidad de las familias retiradas; no afirmar error universal ni reciclado de números. Pendiente prueba de socket en ambos perfiles, módulos externos, exportación headers, libc y documentación/programas, revisión humana; otras retiradas appletalk/caif detectadas en construcción quedan sin cotejar.

Fuentes: `include/linux/socket.h`, `net/socket.c`, `include/net/ax25.h`, `include/uapi/linux/ax25.h`, `include/uapi/linux/if_arp.h`, `include/uapi/linux/if_ether.h`, `include/uapi/linux/rose.h`, `include/uapi/linux/netrom.h`, `Documentation/networking/ax25.rst`, `Documentation/networking/index.rst`, `net/Kconfig`, `net/Makefile`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/ax25.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/ax25.rst) | Ausente según inventario de directorio o consulta específica |
| `Documentation/networking/index.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/index.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/index.rst) |
| `drivers/net/hamradio/6pack.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/6pack.c) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/hamradio/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/Kconfig) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/hamradio/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/Makefile) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/hamradio/bpqether.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/bpqether.c) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/hamradio/hdlcdrv.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/hdlcdrv.c) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/hamradio/mkiss.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/mkiss.c) | Ausente según inventario de directorio o consulta específica |
| `include/linux/hdlcdrv.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/hdlcdrv.h) | Ausente según inventario de directorio o consulta específica |
| `include/linux/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/socket.h) |
| `include/net/ax25.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ax25.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ax25.h) |
| `include/uapi/linux/ax25.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ax25.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ax25.h) |
| `include/uapi/linux/hdlcdrv.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/hdlcdrv.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/if_arp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_arp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_arp.h) |
| `include/uapi/linux/if_ether.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_ether.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_ether.h) |
| `include/uapi/linux/netrom.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netrom.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/rose.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rose.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/tty.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tty.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tty.h) |
| `net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/Kconfig) |
| `net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/Makefile) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
