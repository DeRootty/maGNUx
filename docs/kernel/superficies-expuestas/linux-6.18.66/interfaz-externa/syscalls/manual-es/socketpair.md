# socketpair(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/socketpair.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/socketpair.2`; SHA-256 `b180e7907329cf451ed4f8f2460542ca1beb26099f63cab279b12f4731ff8254`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`socketpair` - crear un par de conectados sockets

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int socketpair(int domain, int type, int protocol, int sv[2]);
```

## Descripción

La llamada `socketpair()` crea un par sin nombre de conectado sockets en el `domain` especificado, de la especificada `type`, y utilizando el `protocol` opcionalmente especificado. Para más detalles de estos argumentos, consulte `socket(2)`.

Los descriptores de archivo utilizados en referencia al nuevo sockets son devueltos en `sv[0]` y `sv[1]`. Los dos sockets son indistinguibles.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, `errno` se establece para indicar el error, y `sv` se deja sin cambios

En Linux (y otros sistemas), `socketpair()` no modifica `sv` en fallo. Se agregó un requisito de estandarización de este comportamiento en `POSIX.1`2008 `TC2`.

## Errores

`EAFNOSUPPORT`

: La familia de dirección especificada no está soportada en esta máquina.

`EFAULT`

: La dirección `sv` no especifica una parte válida del espacio de dirección de proceso.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`EOPNOTSUPP`

: El protocolo especificado no admite la creación de pares socket.

`EPROTONOSUPPORT`

: El protocolo especificado no es compatible con esta máquina.

## Versiones

En Linux, los únicos dominios soportados para esta llamada son `AF_UNIX` (o sinónimo, `AF_LOCAL`) y `AF_TIPC` (desde Linux 4.12).

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, 4.2BSD.

Es generalmente portátil a / desde sistemas no-`BSD` que apoyan clones de la capa `BSD` socket (incluyendo variantes del sistema V).

`SOCK_CLOEXEC`

`SOCK_NONBLOCK`

: `POSIX.1`-2024; Linux 2.6.27. (Ver `socket(2)`.)

## Véase también

`pipe(2)`, `read(2)`, `socket(2)`, `write(2)`, `socket(7)`, `unix(7)`
