# getsockopt(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getsockopt.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/getsockopt.2`; SHA-256 `14a25b55a4b98e08908042ac026e2885d30c5ccc7a072dbf19fd1d154b217b77`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`getsockopt, setsockopt` - obtener y establecer opciones de sockets

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int getsockopt(socklen_t *restrict optlen;
               int sockfd, int level, int optname,
               void optval[_Nullable restrict *optlen],
               socklen_t *restrict optlen);
int setsockopt(socklen_t optlen;
               int sockfd, int level, int optname,
               const void optval[optlen],
               socklen_t optlen);
```

## Descripción

`getsockopt()` y `setsockopt()` manipulan opciones del socket al que se refiere el descriptor de archivo `sockfd`. Pueden existir opciones en varios niveles del protocolo y siempre están presentes en el nivel superior del socket.

Al manipular opciones de sockets deben especificarse el nivel al que pertenece la opción y su nombre. Para opciones del nivel de la API de sockets, se especifica `SOL_SOCKET` en `level`. Para cualquier otro nivel se proporciona el número del protocolo que controla la opción. Por ejemplo, para que interprete una opción el protocolo TCP, `level` debe ser el número de protocolo de TCP; véase `getprotoent(3)`.

Los argumentos `optval` y `optlen` permiten acceder a los valores de opciones para `setsockopt()`. Para `getsockopt()` identifican el búfer en el que se devolverán los valores solicitados. En `getsockopt()`, `optlen` es un argumento de entrada y salida: inicialmente contiene el tamaño del búfer al que apunta `optval`, y al retornar se modifica para indicar el tamaño real del valor devuelto. Si no debe suministrarse ni devolverse un valor de opción, `optval` puede ser `NULL`.

`optname` y cualquier opción especificada se pasan sin interpretar al módulo de protocolo correspondiente para que las interprete. El archivo de cabecera `<sys/socket.h>` contiene las definiciones de las opciones de nivel de socket, descritas más adelante. Las opciones de otros niveles de protocolo varían en formato y nombre; consúltense las entradas pertinentes de la sección 4 del manual.

La mayoría de las opciones de nivel de socket usan un argumento `int` para `optval`. En `setsockopt()`, para activar una opción booleana se indica un valor distinto de cero; para desactivarla, cero.

Para una descripción de las opciones disponibles de sockets, véanse `socket(7)` y las páginas de manual de los protocolos correspondientes.

## Valor de retorno

En caso de éxito, se devuelve cero para las opciones estándar. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

Netfilter permite definir opciones de socket personalizadas con manejadores asociados; para esas opciones, el valor que se devuelve en caso de éxito es el que devuelve el manejador.

## Errores

`EBADF`

: El argumento `sockfd` no es un descriptor de archivos válido.

`EFAULT`

: La dirección señalada por `optval` no está en una parte válida del espacio de direcciones del proceso. Para `getsockopt()`, este error también puede ser devuelto si `optlen` no está en una parte válida del espacio de direcciones del proceso.

`EINVAL`

: `optlen` no es válido en `setsockopt()`. En algunos casos este error también puede ocurrir por un valor inválido en `optval` (por ejemplo, para la opción `IP_ADD_MEMBERSHIP` descrita en `ip(7)`).

`ENOPROTOOPT`

: La opción se desconoce en el nivel indicado.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a un socket.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.4BSD (primero aparecido en 4.2BSD).

## Fallos

Varias opciones de socket deberían gestionarse a niveles inferiores del sistema.

## Véase también

`ioctl(2)`, `socket(2)`, `getprotoent(3)`, `protocols(5)`, `ip(7)`, `packet(7)`, `socket(7)`, `tcp(7)`, `udp(7)`, `unix(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
