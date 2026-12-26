# IP_MTU_DISCOVER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_MTU_DISCOVER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_MTU_DISCOVER.2const`; SHA-256 `0a1282c91d8e29e8ea13990bade691e1f99751fcebf765c8bbf0bd7b0397a815`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`IP_MTU_DISCOVER` - descubrimiento del tamaño de la unidad máxima de transferencia de la ruta (PMTU)

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_MTU_DISCOVER,
               const int *val, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_MTU_DISCOVER,
               int *val, sizeof(int));
```

## Descripción

Establece o consulta la configuración de descubrimiento de la MTU de ruta (Path MTU Discovery) para un socket.

Cuando está habilitado, Linux realiza el descubrimiento de la MTU de ruta según RFC 1191 en sockets `SOCK_STREAM`.

Para sockets que no sean `SOCK_STREAM`, `IP_PMTUDISC_DO` obliga a establecer el indicador de no fragmentación (DF, Don't Fragment) en todos los paquetes salientes. El usuario es responsable de dividir los datos en paquetes cuyo tamaño se ajuste a la MTU y de efectuar las retransmisiones cuando sean necesarias. El núcleo rechaza con `EMSGSIZE` los datagramas mayores que la MTU conocida de la ruta. `IP_PMTUDISC_WANT` fragmenta un datagrama si es necesario conforme a la MTU de la ruta; de lo contrario, establece el indicador de no fragmentación.

La opción predeterminada para todo el sistema puede alternarse entre `IP_PMTUDISC_WANT` e `IP_PMTUDISC_DONT` escribiendo respectivamente un valor cero o distinto de cero en `/proc/sys/net/ipv4/ip_no_pmtu_disc`.

| Valor de descubrimiento de la MTU de ruta | Significado |
| --- | --- |
| `IP_PMTUDISC_WANT` | Usa la configuración de cada ruta. |
| `IP_PMTUDISC_DONT` | No realiza nunca el descubrimiento de la MTU de ruta. |
| `IP_PMTUDISC_DO` | Realiza siempre el descubrimiento de la MTU de ruta. |
| `IP_PMTUDISC_PROBE` | Establece DF pero ignora la MTU de ruta. |

Cuando el descubrimiento de la PMTU está habilitado, el núcleo mantiene automáticamente un registro de la MTU de ruta por cada host de destino. Cuando el socket está conectado a un interlocutor específico mediante `connect(2)`, se puede consultar fácilmente la MTU de ruta conocida en ese momento mediante la opción de socket `IP_MTU(2const)` (por ejemplo, tras un error `EMSGSIZE`). La MTU de la ruta puede variar con el tiempo. En sockets sin conexión y con muchos destinos, también puede consultarse la nueva MTU para un destino determinado mediante la cola de errores (véase `IP_RECVERR(2const)`). Se encola un nuevo error por cada actualización de MTU recibida.

Mientras se está descubriendo la MTU, pueden descartarse los paquetes iniciales de sockets de datagramas. Las aplicaciones UDP deben tenerlo presente y no tomarlo en cuenta para su estrategia de retransmisión de paquetes.

Para iniciar el descubrimiento de la MTU de ruta en sockets no conectados, se puede comenzar con un datagrama de gran tamaño (el original dice «cabeceras de hasta 64 kilobytes de longitud») y dejar que se reduzca su tamaño conforme lleguen las actualizaciones de la MTU de ruta.

Para obtener una estimación inicial de la MTU de la ruta, se conecta un socket de datagramas a la dirección de destino con `connect(2)` y se consulta la MTU llamando a `getsockopt(2)` con la opción `IP_MTU(2const)`.

Es posible implementar la exploración de MTU descrita en RFC 4821 en sockets `SOCK_DGRAM` o `SOCK_RAW` estableciendo el valor `IP_PMTUDISC_PROBE`. Resulta especialmente útil para herramientas de diagnóstico como `tracepath(8)` que quieran enviar deliberadamente paquetes de prueba mayores que la MTU de ruta observada.

> **Reserva de cotejo:** se conserva la referencia del original a «cabeceras» de hasta 64 kilobytes, sin interpretar esa expresión como un límite de tamaño de la cabecera IPv4.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.2.

`IP_PMTUDISC_PROBE`

: Linux 2.6.22.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
