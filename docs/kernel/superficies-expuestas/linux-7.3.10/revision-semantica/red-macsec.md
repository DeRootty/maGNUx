# MACsec: configuración, referencias, efectos y observación

> [Índice semántico](README.md) · [Manifiesto lote 042](lote-042.json) · [Cruce man-pages](man-pages-lote-042.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L042-F — Retirada diferida de asociaciones seguras TX/RX

**Estado:** cambio-de-ciclo-de-vida-confirmado.

Última referencia de SA RX/TX en put encola destroy_work con queue_rcu_work sobre nueva workqueue macsec_wq WQ_UNBOUND (antes call_rcu). INIT_RCU_WORK en creación y callback con libera crypto AEAD, estadísticas per-CPU y SA en contexto de trabajo después del periodo RCU; no se afirma borrado criptográfico ni cambio de cipher. Init reserva workqueue con -ENOMEM antes de notifier/rtnl/genl, desenrolla registros si fallan y ejecuta rcu_barrier antes de destroy_workqueue; exit también. Distinguir SA de SC y momento de invalidez lógica de liberación física. Pendientes descarga de módulo, última referencia, carga y perfiles crypto/RCU, fallos parciales.

Fuentes: `drivers/net/macsec.c`, `include/net/macsec.h`.

## L042-G — Ventana de replay XPN y publicación parcial de configuración

**Estado:** cambio-de-validacion-confirmado-estaticamente.

En procesamiento de IFLA_MACSEC_ENCODING_SA se captura encoding_sa local y publica WRITE_ONCE antes de buscar SA; encrypt/protect/send_sci/end_station/scb/replay_protect/validate_frames, key_len y xpn también se escriben una vez. Para IFLA_MACSEC_WINDOW compara valor local con MACSEC_XPN_MAX_REPLAY_WINDOW si xpn antes de WRITE_ONCE; en base sobreescribía secy->replay_window antes de -EINVAL. El helper macsec_changelink_common puede haber publicado otros campos antes del error; sin embargo macsec_changelink (enlace existente) rechaza cambiar cipher/ICV/SCI/port y, en cleanup, restaura las copias previas de tx_sc y secy mediante memcpy en ambos cortes. macsec_newlink llama al helper antes de register_netdevice y retorna su error. Distinguir estado final software restaurado de visibilidad transitoria a lectores y rollback de efectos externos; no certificar transacción global ni coherencia simultánea de cipher y ventana, nuevo algoritmo o conformidad IEEE. Pendientes límites, atributos combinados, restauración, permisos y cambios bajo tráfico.

Fuentes: `drivers/net/macsec.c`, `include/net/macsec.h`, `include/uapi/linux/if_macsec.h`, `include/uapi/linux/if_link.h`.

## L042-H — Observación de configuración, offload y contadores

**Estado:** cambio-de-observacion-confirmado-estaticamente.

macsec_fill_info usa READ_ONCE para atributos modificables, conserva construcción Netlink y error de espacio; las escrituras relevantes usan WRITE_ONCE. Cambio de offload publica valor y restaura anterior al fallar, también con WRITE_ONCE; no rollback universal de efectos externos. Estadísticas reemplazan memcpy por u64_stats_copy dentro de los bucles begin/retry existentes; no afirmar aumento de anchura, atomía global ni snapshot coherente entre contadores. if_macsec.h idéntico; diez entradas Generic Netlink mantienen GENL_ADMIN_PERM en ambos cortes, no se acredita nuevo número de comando. Pendientes autoridad efectiva Generic Netlink/RTNL, límites del proveedor, filtros VLAN, recursos de PHY/MAC, sincronía del dump y hardware.

Fuentes: `drivers/net/macsec.c`, `include/net/macsec.h`, `include/uapi/linux/if_macsec.h`, `include/uapi/linux/if_link.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/macsec.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/macsec.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/drivers/net/macsec.c) |
| `include/net/macsec.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/macsec.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/include/net/macsec.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `include/uapi/linux/if_macsec.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_macsec.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/include/uapi/linux/if_macsec.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
