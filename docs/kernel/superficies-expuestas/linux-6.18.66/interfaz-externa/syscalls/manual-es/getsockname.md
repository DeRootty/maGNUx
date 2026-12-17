# getsockname(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getsockname.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/getsockname.2`; SHA-256 `a0edb6539150033b8e665bab175c5ef624ff5028aa00b1ed5646890cabcf7f32`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getsockname` - conseguir socket nombre

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int getsockname(int sockfd, struct sockaddr *restrict addr,
                socklen_t *restrict addrlen);
```

## Descripción

`getsockname()` devuelve la dirección actual a la que se ata la socket `sockfd`, en el búfer apuntado por `addr`. El argumento `addrlen` debe ser inicializado para indicar la cantidad de espacio (en bytes) apuntado por `addr`. A su regreso contiene el tamaño real de la dirección socket.

La dirección devuelta se trunca si el búfer proporcionado es demasiado pequeño; en este caso, `addrlen` devolverá un valor mayor que el que se proporcionó a la llamada.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: El argumento `sockfd` no es un descriptor de archivos válido.

`EFAULT`

: El argumento `addr` apunta a la memoria no en una parte válida del espacio de dirección de proceso.

`EINVAL`

: `addrlen` es inválido (por ejemplo, es negativo).

`ENOBUFS`

: En el sistema se disponía de recursos insuficientes para realizar la operación.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a socket.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.2BSD.

## Véase también

`bind(2)`, `socket(2)`, `getifaddrs(3)`, `ip(7)`, `socket(7)`, `unix(7)`
