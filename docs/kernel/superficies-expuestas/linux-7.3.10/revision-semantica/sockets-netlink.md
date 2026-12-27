# Netlink: pertenencia, diagnóstico y validación de mensajes

> [Índice semántico](README.md) · [Evidencia lote 018](lote-018.json)

## L018-P — Multicast de Generic Netlink: grupos sin propietario

genl_bind en base inicia ret=0 incluso si no encuentra familia propietaria; destino inicia ENOENT y solo cambia a 0 al hallar el grupo (conserva comprobaciones de capacidades GENL_MCAST_CAP_NET_ADMIN/SYS_ADMIN y namespace). NETLINK_ADD_MEMBERSHIP llama al callback y devuelve su error antes de actualizar la membresía, en ambos; por ello un grupo dentro del rango pero sin propietario deja de poder añadirse por esa vía estándar. bind con máscara nl_groups cambia: al recibir ENOENT del callback para un grupo lo borra de la máscara y continúa con los otros; en otros errores deshace los previos con netlink_undo_bind y retorna el error. Distinguir éxito parcial intencionado de bind y ENOENT de ADD_MEMBERSHIP; no asumir que todo grupo no válido es ENOENT (fuera de rango EINVAL, permiso EPERM). Las comprobaciones de autoridad de grupo/familia no quedan sustituidas por la posesión del socket.

## L018-Q — Crecimiento del bitmap de grupos, /proc y diag

Base amplía grupos con krealloc y publica puntero/tamaño bajo el lock de tabla; lectores de diagnóstico o proc podían operar sin ese lock. Destino asigna buffer cero, copia el tamaño anterior, publica puntero y luego tamaño con store_release; libera el anterior tras RCU. El dump de diag lee tamaño con acquire antes del puntero, y /proc/net/netlink obtiene el puntero con READ_ONCE dentro de la ventana RCU descrita. Se evita mezclar tamaño nuevo con buffer antiguo de menor capacidad en la ruta examinada. El helper sk_diag_fill recibe ahora u64 para inode y /proc imprime con %llu; la cabecera netlink_diag.h permanece idéntica, nl diag conserva el campo de 32 bits ndiag_ino. No afirmar extensión de ese campo ni snapshot global consistente de membresías. NETLINK_LIST_MEMBERSHIPS sigue usando lock de tabla y tamaño completo (L018-B).

## L018-R — Generic Netlink: política reject-all y atributos

Antes genl_op_fill_in_reject_policy instalaba política por defecto de dos entradas y forzaba maxattr=1 en operaciones sin política a partir de resv_start_op. Destino reduce tabla a una entrada y deja maxattr sin ese forzado; aplica también fill_in_reject_policy_split al seleccionar split_ops y en genl_family_rcv_msg_attrs no omite análisis solo por maxattr=0: comprueba ops->policy y llama a __nlmsg_parse aun con attrbuf NULL. Para operación sujeta a política reject-all, maxattr=0 y validación estricta, atributos con identificador mayor que cero son rechazados por el parser, en lugar de aparentar admisión por falta de análisis. El parser lib/nlattr.c conserva blob; la diferencia es política/llamador. No generalizar a comandos legacy, relajación de validación, política definida por familia o todos los flags. La respuesta debe identificar modo concreto antes de atribuir errno/extack. Además, genlmsg_multicast_allns y genl_notify liberan skb si grupo relativo inválido (ruta de kernel, no un nuevo contrato syscall).

**Ensayos y límites:** Probar membresías válidas protegidas, grupo sin dueño, fuera de rango, mezcla en máscara, lista de membresía y cambios simultáneos de tamaño con diag/proc; comandos split/legacy con atributos/campos inválidos y flags estrictos. No se certifican las familias Generic Netlink, RTNL ni capacidad de notificación fiable en presencia de pérdidas.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/uapi/linux/netlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netlink.h) |
| `include/uapi/linux/netlink_diag.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netlink_diag.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netlink_diag.h) |
| `lib/nlattr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/nlattr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/nlattr.c) |
| `net/core/sock_diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/sock_diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/sock_diag.c) |
| `net/netlink/af_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/af_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/af_netlink.c) |
| `net/netlink/diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/diag.c) |
| `net/netlink/genetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/genetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
