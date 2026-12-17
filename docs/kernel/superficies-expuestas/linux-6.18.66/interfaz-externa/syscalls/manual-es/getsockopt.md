# getsockopt(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getsockopt.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/getsockopt.2`; SHA-256 `14a25b55a4b98e08908042ac026e2885d30c5ccc7a072dbf19fd1d154b217b77`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`getsockopt, setsockopt` - conseguir y establecer opciones en sockets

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

`getsockopt()` y `setsockopt()` manipular opciones para el socket a que se refiere el descriptor de fichero `sockfd`. Las opciones pueden existir a múltiples niveles de protocolo; siempre están presentes en la parte superior socket nivel.

Cuando manipulan socket opciones, el nivel en el que reside la opción y el nombre de la opción debe ser especificado. sockets `API` nivel, `level` se especifica como `SOL_SOCKET`. Para manipular opciones a cualquier otro nivel se suministra el número de protocolo del protocolo apropiado que controla la opción. Por ejemplo, para indicar que una opción debe ser interpretada por el `TCP` protocolo, `level` debe establecerse en el número de protocolo `TCP`; véase `getprotoent(3)`.

Los argumentos `optval` y `optlen` se utilizan para acceder a valores de opción para `setsockopt()`. Para `getsockopt()` identifican un búfer en el que se devolverá el valor de la opción(s) solicitada. `getsockopt()`, `optlen` es un argumento de valor-resultado, que contiene inicialmente el tamaño del búfer apuntado por `optval`, y modificado a su regreso para indicar el tamaño real del valor de retorno. Si no hay valor de opción que se debe suministrar o devolver, `optval` puede ser `NULL`.

`Optname` y cualquier opción especificada se pasan sin interpretar al módulo de protocolo adecuado para interpretación. El archivo `<sys/socket.h>` contiene definiciones para socket opciones de nivel, descritas a continuación. Opciones a otros niveles de protocolo varían en formato y nombre; consultar las entradas apropiadas en la sección 4 del manual.

La mayoría socket-level options utiliza un argumento `int` para `optval`. Para `setsockopt()`, el argumento debe ser no cero para permitir una opción booleana, o cero si la opción es ser deshabilitada.

Para una descripción de las opciones disponibles socket ver `socket(7)` y las páginas de los hombres del protocolo correspondientes.

## Valor de retorno

En caso de éxito, se devuelve cero para las opciones estándar. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

Netfilter permite al programador definir opciones personalizadas socket con los manipuladores asociados; para tales opciones, el valor de retorno sobre el éxito es el valor de retorno por el manejador.

## Errores

`EBADF`

: El argumento `sockfd` no es un descriptor de archivos válido.

`EFAULT`

: La dirección señalada por `optval` no está en una parte válida del espacio de dirección de proceso. Para `getsockopt()`, este error también puede ser devuelto si `optlen` no está en una parte válida del espacio de dirección de proceso.

`EINVAL`

: `optlen` invalid in `setsockopt()`. En algunos casos este error también puede ocurrir por un valor inválido en `optval` (por ejemplo, para la opción `IP_ADD_MEMBERSHIP` descrita en `ip(7)`).

`ENOPROTOOPT`

: La opción se desconoce en el nivel indicado.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a socket.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.4BSD (primero aparecido en 4.2BSD).

## Fallos

Varias de las opciones socket deben manejarse a niveles inferiores del sistema.

## Véase también

`ioctl(2)`, `socket(2)`, `getprotoent(3)`, `protocols(5)`, `ip(7)`, `packet(7)`, `socket(7)`, `tcp(7)`, `udp(7)`, `unix(7)`
