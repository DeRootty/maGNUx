# shutdown(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/shutdown.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/shutdown.2`; SHA-256 `4f119617fd5e3b2d734189fc977baba4f289f74a19ae8031712311ff9d011dfa`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`shutdown` - cerrar parte de una conexión de dúplex completo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int shutdown(int sockfd, int how);
```

## Descripción

La llamada `shutdown()` hace que todo o parte de una conexión de dúplex completo en la socket asociada a `sockfd` sea apagado. Si `how` es `SHUT_RD`, se desahuciarán más recepciones. Si `how` es `SHUT_WR`, se desahuyentarán otras transmisiones. Si `how` es `SHUT_RDWR`, se desahuyentarán más recepciones y transmisiones.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `sockfd` no es un descriptor de archivos válido.

`EINVAL`

: Se especificó un valor inválido en `how` (pero véase `BUGS`).

`ENOTCONN`

: El socket especificado no está conectado.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a socket.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, 4.4BSD (primero aparecido en 4.2BSD).

## Notas

Las constantes `SHUT_RD`, `SHUT_WR`, `SHUT_RDWR` tienen el valor 0, 1, 2, respectivamente, y se definen en `<sys/socket.h>` desde glibc-2.1.91.

## Fallos

Los cheques de validez de `how` se realizan en código específico de dominios, y antes de Linux 3.7 no todos los dominios realizaron estos cheques. Sobre todo, `UNIX` dominio sockets simplemente ignoran valores inválidos. Este problema se fijó para `UNIX` dominio sockets en Linux 3.7.

## Véase también

`close(2)`, `connect(2)`, `socket(2)`, `socket(7)`
