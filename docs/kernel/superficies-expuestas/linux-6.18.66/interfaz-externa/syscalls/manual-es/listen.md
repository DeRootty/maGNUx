# listen(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/listen.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/listen.2`; SHA-256 `e8039207f16b2507b2873a714054329920042b4cee407aaef6fafa88c5d17cab`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`listen` - escuchar conexiones en socket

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

`listen()` marca el socket referido por `sockfd` como un pasivo socket, es decir, como socket que se utilizará para aceptar solicitudes de conexión entrantes utilizando `accept(2)`.

El argumento `sockfd` es un descriptor de archivos que se refiere a un socket de tipo `SOCK_STREAM` o `SOCK_SEQPACKET`.

El argumento `backlog` define la longitud máxima a la que puede crecer la cola de conexiones pendientes para `sockfd`. Si una solicitud de conexión llega cuando la cola está llena, el cliente puede recibir un error con una indicación de `ECONNREFUSED` o, si el protocolo subyacente admite la retransmisión, la solicitud puede ser ignorada para que un reinttttimiento posterior a la conexión tenga éxito.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EADDRINUSE`

: Otro socket ya está escuchando en el mismo puerto.

`EADDRINUSE`

: (Internet domain sockets) El socket referido por `sockfd` no había sido previamente atado a una dirección y, al intentar atarla a un puerto efímero, se determinó que todos los números de puerto en la gama de puertos efímeros están actualmente en uso. Ver la discusión de `/proc/sys/net/ipv4/ip_local_port_range` en `ip(7)`.

`EBADF`

: El argumento `sockfd` no es un descriptor de archivos válido.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a socket.

`EOPNOTSUPP`

: El socket no es de un tipo que soporta la operación `listen()`.

## Estándares

`POSIX.1`-2024.

## Historia

4.2BSD, `POSIX.1`-2001.

## Notas

Para aceptar conexiones, se realizan los siguientes pasos:

(1)

: A socket se crea con `socket(2)`.

(2)

: El socket está destinado a una dirección local utilizando `bind(2)`, para que otro sockets pueda ser `connect(2)`ed a ella.

(3)

: Se especifica la disposición de aceptar conexiones entrantes y un límite de cola para las conexiones entrantes con `listen()`.

(4)

: Se aceptan conexiones con `accept(2)`.

El comportamiento del `backlog` argumentación sobre `TCP` sockets cambiado con Linux 2.2. Ahora especifica la longitud de la cola para `completely` establecido sockets espera para ser aceptada, en lugar del número de solicitudes de conexión incompletas. La longitud máxima de la cola para incompleta sockets se puede configurar utilizando `/proc/sys/net/ipv4/tcp_max_syn_backlog`. Cuando los sincookies están habilitados no hay una longitud máxima lógica y este ajuste es ignorado. `tcp(7)` para más información.

Si el argumento `backlog` es mayor que el valor en `/proc/sys/net/core/somaxconn`, entonces se cifra silenciosamente a ese valor. Desde Linux 5.4, el valor predeterminado en este archivo es 4096; en kernels anteriores, el valor predeterminado es 128. Antes de Linux 2.4.25, este límite era un valor codificado duro, `SOMAXCONN`, con el valor 128.

## Ejemplos

Vea `bind(2)`.

## Véase también

`accept(2)`, `bind(2)`, `connect(2)`, `socket(2)`, `socket(7)`
