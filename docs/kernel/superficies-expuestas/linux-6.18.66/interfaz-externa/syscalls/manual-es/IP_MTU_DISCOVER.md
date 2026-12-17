# IP_MTU_DISCOVER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_MTU_DISCOVER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_MTU_DISCOVER.2const`; SHA-256 `0a1282c91d8e29e8ea13990bade691e1f99751fcebf765c8bbf0bd7b0397a815`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`IP_MTU_DISCOVER` - ruta de máxima transferencia de tamaño de unidad descubrimiento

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

Establecer o recibir el Patio `MTU` Discovery para un socket.

Cuando esté habilitado, Linux realizará Path `MTU` Discovery según se define en `RFC` 1191 en `SOCK_STREAM` sockets.

Para no-`SOCK_STREAM` sockets, `IP_PMTUDISC_DO` obliga a el indicador de don't-fragment a ser puesta en todos los paquetes salientes. Es responsabilidad del usuario empaquetar los datos en los trozos `MTU` tamaño y hacer los retransmisores si es necesario. El núcleo rechazará (con `EMSGSIZE`) los datagramas que son más grandes que la ruta conocida `MTU`. `IP_PMTUDISC_WANT` fragmentará un datagram si es necesario según el camino `MTU`, o establecerá el indicador de don't-fragment de otra manera.

El predeterminado de todo el sistema puede ser removido entre `IP_PMTUDISC_WANT` y `IP_PMTUDISC_DONT` por escrito (respectivamente, valores cero y no cero) al archivo `/proc/sys/net/ipv4/ip_no_pmtu_disc`.

|  |  |
| --- | --- |
| Path `MTU` valor de descubrimiento | Significado |
| `IP_PMTUDISC_WANT` | Utilice la configuración de ruta por ruta. |
| `IP_PMTUDISC_DONT` | Nunca haga Sendero `MTU` Discovery. |
| `IP_PMTUDISC_DO` | Siempre haga Sendero `MTU` Discovery. |
| `IP_PMTUDISC_PROBE` | Establecer DF pero ignorar Path `MTU`. |

Cuando `PMTU` El descubrimiento está habilitado, el núcleo automáticamente mantiene el seguimiento de la ruta `MTU` por host de destino. Cuando está conectado a un par específico con `connect(2)`, el camino actualmente conocido `MTU` puede ser recuperado convenientemente utilizando el `IP_MTU(2const)` socket opción (por ejemplo, después de una `EMSGSIZE` error ocurrido). El camino `MTU` puede cambiar con el tiempo. Para sin conexión sockets con muchos destinos, el nuevo `MTU` para un destino dado también puede ser accedido a través de la cola de error (ver `IP_RECVERR(2const)`).Se solicitará un nuevo error para cada actualización `MTU`.

Mientras `MTU` descubrimiento está en marcha, se pueden retirar paquetes iniciales de datagram sockets. Las aplicaciones que utilizan `UDP` deben estar al tanto de esto y no tenerlo en cuenta para su estrategia de retransmisión de paquetes.

Para arrancar el camino `MTU` proceso de descubrimiento en unconnected sockets, es posible comenzar con un tamaño de datagram grande (cabezas hasta 64 kilobytes largo) y dejar que se encoge por actualizaciones del camino `MTU`.

Para obtener una estimación inicial de la ruta `MTU`, conecte un datagram socket a la dirección de destino utilizando `connect(2)` y recupere el `MTU` llamando a `getsockopt(2)` con la opción `IP_MTU(2const)`.

Es posible implementar `RFC` 4821 `MTU` probing con `SOCK_DGRAM` o `SOCK_RAW` sockets estableciendo un valor de `IP_PMTUDISC_PROBE`. Esto también es particularmente útil para herramientas de diagnóstico como `tracepath(8)` que desean enviar deliberadamente paquetes de sonda más grandes que el Sendero observado `MTU`.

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
