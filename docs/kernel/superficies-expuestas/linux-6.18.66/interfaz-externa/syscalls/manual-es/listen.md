# listen(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/listen.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/listen.2`; SHA-256 `e8039207f16b2507b2873a714054329920042b4cee407aaef6fafa88c5d17cab`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`listen` — escuchar conexiones en un socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int listen(int sockfd, int backlog);
```

## Descripción

`listen()` marca el socket al que hace referencia `sockfd` como socket pasivo, es decir, un socket que se utilizará para aceptar solicitudes de conexión entrantes mediante `accept(2)`.

El argumento `sockfd` es un descriptor de archivo que hace referencia a un socket de tipo `SOCK_STREAM` o `SOCK_SEQPACKET`.

El argumento `backlog` define la longitud máxima que puede alcanzar la cola de conexiones pendientes de `sockfd`. Si llega una solicitud de conexión cuando la cola está llena, el cliente puede recibir un error con la indicación `ECONNREFUSED` o, si el protocolo subyacente admite retransmisiones, se puede ignorar la solicitud para que un nuevo intento de conexión posterior tenga éxito.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EADDRINUSE`

: Otro socket ya está escuchando en el mismo puerto.

`EADDRINUSE`

: (Sockets del dominio de Internet) El socket al que hace referencia `sockfd` no se había asociado previamente a una dirección y, al intentar asociarlo a un puerto efímero, se determinó que todos los números de puerto del intervalo de puertos efímeros están actualmente en uso. Véase la explicación de `/proc/sys/net/ipv4/ip_local_port_range` en `ip(7)`.

`EBADF`

: El argumento `sockfd` no es un descriptor de archivo válido.

`ENOTSOCK`

: El descriptor de archivo `sockfd` no hace referencia a un socket.

`EOPNOTSUPP`

: El socket no es de un tipo que admita la operación `listen()`.

## Estándares

`POSIX.1`-2024.

## Historia

4.2BSD, `POSIX.1`-2001.

## Notas

Para aceptar conexiones se realizan los siguientes pasos:

1. Se crea un socket con `socket(2)`.
2. Se asocia el socket a una dirección local mediante `bind(2)`, para que otros sockets puedan conectarse a él mediante `connect(2)`.
3. Se especifica mediante `listen()` la disposición a aceptar conexiones entrantes y un límite para la cola de conexiones entrantes.
4. Se aceptan las conexiones con `accept(2)`.

El comportamiento del argumento `backlog` en sockets TCP cambió con Linux 2.2. Ahora especifica la longitud de la cola de sockets con conexión completamente establecida que esperan ser aceptados, en lugar del número de solicitudes de conexión incompletas. La longitud máxima de la cola de sockets con conexión incompleta se puede configurar mediante `/proc/sys/net/ipv4/tcp_max_syn_backlog`. Cuando están habilitadas las SYN cookies (syncookies), no hay una longitud máxima lógica y se ignora ese ajuste. Véase `tcp(7)` para más información.

Si el argumento `backlog` supera el valor de `/proc/sys/net/core/somaxconn`, se limita silenciosamente a dicho valor. Desde Linux 5.4, el valor predeterminado de este archivo es 4096; en núcleos anteriores, es 128. Antes de Linux 2.4.25, este límite era un valor fijado en el código, `SOMAXCONN`, de 128.

## Ejemplos

Vea `bind(2)`.

## Véase también

`accept(2)`, `bind(2)`, `connect(2)`, `socket(2)`, `socket(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
