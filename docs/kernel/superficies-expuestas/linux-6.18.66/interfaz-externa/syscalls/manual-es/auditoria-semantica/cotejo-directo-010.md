# CD-20261218-010 — Operaciones de prctl, ioctl, futex, cuotas y sockets

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-010.json)

**18-12-2026.** 30 páginas canónicas nuevas; 176 de 501 acumuladas (35,13 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/e6caacbc285ff7b8bbc9d832ae9b262a26680522). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los nueve lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas e historia. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se comprueba el número de secciones (246 en total) y la conservación exacta de los 75 bloques literales de la traducción anterior tras inspección directa del roff. No se ha ejecutado un formateador roff. Las páginas de constantes son páginas canónicas del inventario y se cuentan una sola vez, no como llamadas independientes.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-010-01 | [IPV6_UNICAST_HOPS](../IPV6_UNICAST_HOPS.md) / [roff](../original/IPV6_UNICAST_HOPS.2const) | Hop se tradujo como manguera y default como defecto. | Se recupera límite de saltos, valor especial -1 y rango inclusivo 0–255. | 7 / 2 |
| CD-20261218-010-02 | [IPV6_ROUTER_ALERT](../IPV6_ROUTER_ALERT.md) / [roff](../original/IPV6_ROUTER_ALERT.2const) | Interceptación y reenvío confundidos; tapped sin traducir. | Se aclaran entrega, ausencia de reenvío por kernel, obligación de reenvío del usuario y condiciones positiva/negativa sin inventar caso cero. | 6 / 2 |
| CD-20261218-010-03 | [IPV6_MULTICAST_HOPS](../IPV6_MULTICAST_HOPS.md) / [roff](../original/IPV6_MULTICAST_HOPS.2const) | Hop como púas/manguera. | Se restituye límite de saltos y rango con valor especial -1. Se señala la diferencia del argumento final de getsockopt con su firma general. | 7 / 2 |
| CD-20261218-010-04 | [IPV6_MTU](../IPV6_MTU.md) / [roff](../original/IPV6_MTU.2const) | Consulta confundida con retirada; límites MTU y condición discovery deformados. | Se separan efectos de getsockopt y setsockopt y se precisa el límite de dispositivo o ruta. Se señala la diferencia del argumento final de getsockopt con su firma general. | 6 / 2 |
| CD-20261218-010-05 | [IPV6_ADDRFORM](../IPV6_ADDRFORM.md) / [roff](../original/IPV6_ADDRFORM.2const) | Familia y dirección v4-mapped-on-v6 poco claras. | Se recupera transformación AF_INET6 a AF_INET, precondiciones y motivo de compatibilidad. | 6 / 2 |
| CD-20261218-010-06 | [TIOCSSOFTCAR](../TIOCSSOFTCAR.md) / [roff](../original/TIOCSSOFTCAR.2const) | DCD y dereferencia *argp deformadas; última oración omitida. | Se recuperan estado CLOCAL, bloqueo de open salvo O_NONBLOCK y convención de dispositivos locales frente a módems. | 6 / 2 |
| CD-20261218-010-07 | [Q_SYNC](../Q_SYNC.md) / [roff](../original/Q_SYNC.2const) | On-disk sin traducir y quota usages poco natural. | Se aclara persistencia en disco y se conserva diferencia de alcance quotactl con special NULL frente a quotactl_fd. | 9 / 4 |
| CD-20261218-010-08 | [Q_QUOTAOFF](../Q_QUOTAOFF.md) / [roff](../original/Q_QUOTAOFF.2const) | Apaga cuotas impreciso. | Se precisa desactivación de cuotas y capacidad exigida. | 9 / 4 |
| CD-20261218-010-09 | [Q_GETFMT](../Q_GETFMT.md) / [roff](../original/Q_GETFMT.2const) | Búfer expresado en anglicismo. | Se confirma dirección de salida y tamaño exacto de 4 bytes. | 9 / 4 |
| CD-20261218-010-10 | [PR_SET_TSC](../PR_SET_TSC.md) / [roff](../original/PR_SET_TSC.2const) | Timestamp counter reducido a contador genérico. | Se identifica TSC y se preservan ambas opciones y restricción x86. | 9 / 2 |
| CD-20261218-010-11 | [PR_SET_FPEMU](../PR_SET_FPEMU.md) / [roff](../original/PR_SET_FPEMU.2const) | Set confundido con conjunto y bits de control deformados. | Se restituye modificación del control de emulación y comportamiento de las dos alternativas, solo ia64. | 9 / 2 |
| CD-20261218-010-12 | [PR_SET_ENDIAN](../PR_SET_ENDIAN.md) / [roff](../original/PR_SET_ENDIAN.2const) | Endian sin traducción y pseudo little-endian deformado. | Se recupera significado de orden de bytes, opciones y restricción PowerPC. | 9 / 2 |
| CD-20261218-010-13 | [PR_MCE_KILL_CLEAR](../PR_MCE_KILL_CLEAR.md) / [roff](../original/PR_MCE_KILL_CLEAR.2const) | La oración sobre política y corrupción de memoria era ininteligible. | Se restaura supresión de la política del hilo y recurso a predeterminada global. | 9 / 2 |
| CD-20261218-010-14 | [PR_GET_UNALIGN](../PR_GET_UNALIGN.md) / [roff](../original/PR_GET_UNALIGN.2const) | Unaligned se confundió con no deseado. | Se recupera alineación de accesos, destino apuntado y EFAULT. | 9 / 2 |
| CD-20261218-010-15 | [PR_GET_TSC](../PR_GET_TSC.md) / [roff](../original/PR_GET_TSC.2const) | Timestamp counter convertido en contador de horarios. | Se restituye consulta de permiso de lectura y destino por puntero, solo x86. | 9 / 2 |
| CD-20261218-010-16 | [PR_GET_PDEATHSIG](../PR_GET_PDEATHSIG.md) / [roff](../original/PR_GET_PDEATHSIG.2const) | Padre en plural y retorno por puntero poco claro. | Se recupera sentido de parent-death signal y ubicación de salida. | 9 / 2 |
| CD-20261218-010-17 | [PR_GET_NO_NEW_PRIVS](../PR_GET_NO_NEW_PRIVS.md) / [roff](../original/PR_GET_NO_NEW_PRIVS.2const) | Ámbito de atributo ausente en título; condicional de execve y ruta fragmentados. | Se explicita ámbito por hilo, efectos de 0/1 y campo NoNewPrivs desde 4.10. | 9 / 2 |
| CD-20261218-010-18 | [PR_GET_FPEXC](../PR_GET_FPEXC.md) / [roff](../original/PR_GET_FPEXC.2const) | Retorno sin verbo y terminología poco natural. | Se aclara escritura del modo mediante puntero y limitación PowerPC. | 9 / 2 |
| CD-20261218-010-19 | [PR_GET_FPEMU](../PR_GET_FPEMU.md) / [roff](../original/PR_GET_FPEMU.2const) | Orden de bits, control y emulación ininteligible. | Se restaura consulta, destino por puntero y restricción ia64. | 9 / 2 |
| CD-20261218-010-20 | [PR_GET_ENDIAN](../PR_GET_ENDIAN.md) / [roff](../original/PR_GET_ENDIAN.2const) | Endianness sin traducción. | Se aclara orden de bytes y destino por puntero, solo PowerPC. | 9 / 2 |
| CD-20261218-010-21 | [PR_GET_CHILD_SUBREAPER](../PR_GET_CHILD_SUBREAPER.md) / [roff](../original/PR_GET_CHILD_SUBREAPER.2const) | Subreaper niño/callador pierden el sentido de procesos. | Se restituye atributo por proceso y destino; nota contextual sustentada por PR_SET_CHILD_SUBREAPER. | 9 / 2 |
| CD-20261218-010-22 | [PR_FUTEX_HASH_GET_SLOTS](../PR_FUTEX_HASH_GET_SLOTS.md) / [roff](../original/PR_FUTEX_HASH_GET_SLOTS.2const) | Hash irreconocible y operador &gt;0 convertido en raíz cuadrada. | Se recupera significado de tabla hash privada frente a global y los tres casos de retorno. | 8 / 2 |
| CD-20261218-010-23 | [IP_RECVORIGDSTADDR](../IP_RECVORIGDSTADDR.md) / [roff](../original/IP_RECVORIGDSTADDR.2const) | Ancillary y datagram deformados. | Se restituye mensaje auxiliar de recvmsg, destino original y formato sockaddr_in. | 8 / 2 |
| CD-20261218-010-24 | [IP_FREEBIND](../IP_FREEBIND.md) / [roff](../original/IP_FREEBIND.2const) | Not yet como a la vez; up convertido en al día. | Se restaura precondición no necesaria al vincular y equivalencia por socket de ip_nonlocal_bind. | 8 / 2 |
| CD-20261218-010-25 | [IPV6_MULTICAST_IF](../IPV6_MULTICAST_IF.md) / [roff](../original/IPV6_MULTICAST_IF.2const) | Tipo del argumento e inclusión de índices confusos. | Se precisa entero apuntado e índice, dirección saliente y tipos de socket. Se señala discrepancia de la sinopsis literal. | 7 / 2 |
| CD-20261218-010-26 | [FUTEX_LOCK_PI2](../FUTEX_LOCK_PI2.md) / [roff](../original/FUTEX_LOCK_PI2.2const) | Herencia de prioridad expresión deformada; timeout traducido solo como tiempo. | Se restaura herencia de prioridad, carácter absoluto y reloj seleccionable con predeterminado monotónico. | 9 / 2 |
| CD-20261218-010-27 | [TIOCSWINSZ](../TIOCSWINSZ.md) / [roff](../original/TIOCSWINSZ.2const) | Fuente y grupo de procesos vagos. | Se recupera fuente tipográfica y envío de SIGWINCH al grupo en primer plano; se conserva excepción de consola virtual. | 6 / 4 |
| CD-20261218-010-28 | [Q_XSETQLIM](../Q_XSETQLIM.md) / [roff](../original/Q_XSETQLIM.2const) | Sin desviación relevante; id y privilegio poco naturales. | Se precisa usuario identificado, puntero fs_disk_quota y CAP_SYS_ADMIN. | 9 / 4 |
| CD-20261218-010-29 | [Q_XQUOTAON](../Q_XQUOTAON.md) / [roff](../original/Q_XQUOTAON.2const) | Bitwise como poco a poco; unsigned y enforcement deformados. | Se restituye combinación bit a bit de seis indicadores, entero sin signo y distinción contabilización/aplicación de límites. | 9 / 5 |
| CD-20261218-010-30 | [Q_XQUOTAOFF](../Q_XQUOTAOFF.md) / [roff](../original/Q_XQUOTAOFF.2const) | Unsigned y enforcement mal traducidos. | Se precisa puntero, posibilidad de desactivar una o ambas funciones y reutilización de indicadores. | 9 / 4 |

## Límites y discrepancias de fuente

- Tres páginas de opciones de sockets presentan `sizeof(...)` como último argumento de `getsockopt()`. Se conserva su sinopsis literal, con nota que remite a la firma general en [getsockopt(2)](../getsockopt.md) y su [original fijado](../original/getsockopt.2). Se mantiene la alerta del lote anterior.
- Para la nota sobre child subreaper se cotejó el apartado DESCRIPTION de [PR_SET_CHILD_SUBREAPER original](../original/PR_SET_CHILD_SUBREAPER.2const). No se contabiliza esa página adicional hasta efectuar su cotejo íntegro.
- No se atribuye aprobación al autor ni se modifican postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
