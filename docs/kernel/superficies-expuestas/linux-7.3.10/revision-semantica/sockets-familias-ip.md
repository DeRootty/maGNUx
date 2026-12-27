# AF_INET/AF_INET6: disponibilidad, opciones retiradas y familias

> [Índice semántico](README.md) · [Evidencia lote 018](lote-018.json)

## L018-I — UDP-Lite: retirada de registro estándar y persistencia de identificador

En base udplite4_register registra el protocolo y protosw de datagramas IPv4; udplitev6_init hace lo propio en IPv6. Destino retira ambos archivos (ausencia confirmada por los árboles no truncados net/ipv4 y net/ipv6, identificados en el manifiesto), sus objetos de Makefile y llamadas de alta desde los inicializadores. Se eliminan las ramas de checksum parcial UDP-Lite de udp.c y sus estadísticas específicas de inicialización. IPPROTO_UDPLITE=136 permanece en linux/in.h idéntica por blob; linux/udp.h marca las opciones UDPLITE_SEND_CSCOV 10 y UDPLITE_RECV_CSCOV 11 como reservadas/obsoletas. En el registro estándar examinado no queda proveedor datagrama para el protocolo: selección sin coincidencia tras intentos de carga da EPROTONOSUPPORT (si existe entrada del tipo pero no protocolo), sujeto a familia, configuración y módulos. No se afirma que cualquier raw socket con ese número esté prohibido ni se certifican implementaciones externas. Es retirada funcional pese a persistencia nominal. La documentación udplite.7 persiste en ambos tarballs, fuera del corpus de 501, y su diff directo solo cambia fecha y referencia a documentación: mantiene la creación de socket datagrama UDP-Lite y sus opciones, discrepantes con el proveedor estándar de destino; véase [cruce](man-pages-lote-018.md).

## L018-J — IPV6_ADDRFORM: opción conservada nominalmente, implementación retirada

El número IPV6_ADDRFORM=1 de linux/in6.h es idéntico por blob. Base tiene caso setsockopt: permitido tras las guardas de protocolo, estado establecido, dirección v4 mapeada y no ipv6-only; convierte protocolo/familia, callbacks y estado asociado; consulta getsockopt exige TCP/UDP/UDPLITE y estado establecido. En destino se eliminan ambos casos y la guarda específica de conversión concurrente; ya no hay conversión por esa opción en los adaptadores estándar. Para SOL_IPV6 y argumentos accesibles el default es ENOPROTOOPT (setsockopt retv inicial, getsockopt default), sin perjuicio de LSM/BPF, copia, flags o fallback Netfilter que pueden cambiar el resultado; no confundir el estado de familia con IPV6_V6ONLY, que permanece. No extrapolar a IPv4-mapped ordinario. La página IPV6_ADDRFORM.2const de 6.21 **es idéntica a la de 6.20 y continúa describiendo la conversión**: discrepancia origen manual/código de destino demostrada, no error demostrado de la traducción histórica. [Contraste directo](man-pages-lote-018.md).

## L018-K — IPv6 incorporado o ausente, y otras familias retiradas del árbol net

CONFIG_IPV6 pasa de tristate a bool y el inicializador pasa de module_init a device_initcall; se retira el alias de carga modular PF_INET6. No implica que IPv6 deba estar habilitado en todo perfil: Y o N siguen posibles, y sus parámetros de desactivación permanecen en la fuente examinada. IPV6_SIT cambia default de y a m en Kconfig; no se afirma el valor final de una configuración. En el árbol net destino no existen los subárboles appletalk, ax25, netrom, rose y caif presentes en base (comparación de árbol no truncado, IDs en manifiesto); net/Makefile retira los cinco objetos y net/Kconfig las inclusiones indicadas. AF_APPLETALK, AF_AX25, AF_NETROM, AF_ROSE y AF_CAIF mantienen sus números en include/linux/socket.h. La ruta genérica __sock_create sigue comprobando disponibilidad de familia y cuando no se encuentra devuelve EAFNOSUPPORT tras intento de carga si procede. Consta pérdida de los proveedores in-tree, no exclusión de módulos externos ni revisión de todas las familias o drivers. No convertir la lista en inventario exhaustivo de retirada de UAPI.

**Ensayos y límites:** Matriz de socket AF_INET/AF_INET6 SOCK_DGRAM con IPPROTO_UDP/IPPROTO_UDPLITE, IPv6 y raw según configuración, V4-mapped TCP/UDP con get/set IPV6_ADDRFORM y V6ONLY, perfiles CONFIG_IPV6 y módulo externo descartado; verificar errores reales en los dos kernels. Familias de red restantes se dejan para el siguiente bloque.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/socket.h) |
| `include/uapi/linux/in.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/in.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/in.h) |
| `include/uapi/linux/in6.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/in6.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/in6.h) |
| `include/uapi/linux/udp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/udp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/udp.h) |
| `net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/Kconfig) |
| `net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/Makefile) |
| `net/ipv4/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/Makefile) |
| `net/ipv4/af_inet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/af_inet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/af_inet.c) |
| `net/ipv4/udp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/udp.c) |
| `net/ipv4/udplite.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udplite.c) | No recuperado |
| `net/ipv6/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/Kconfig) |
| `net/ipv6/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/Makefile) |
| `net/ipv6/af_inet6.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/af_inet6.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/af_inet6.c) |
| `net/ipv6/ipv6_sockglue.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ipv6_sockglue.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ipv6_sockglue.c) |
| `net/ipv6/udp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/udp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/udp.c) |
| `net/ipv6/udplite.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/udplite.c) | No recuperado |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
