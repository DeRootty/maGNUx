# socketpair(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/socketpair.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/socketpair.2`; SHA-256 `b180e7907329cf451ed4f8f2460542ca1beb26099f63cab279b12f4731ff8254`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`socketpair` - crear un par de sockets conectados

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

La llamada `socketpair()` crea un par de sockets conectados y sin nombre, en el dominio `domain` y del tipo `type` especificados, utilizando el protocolo `protocol` indicado opcionalmente. Para más detalles de estos argumentos, consulte `socket(2)`.

Los descriptores de archivo que hacen referencia a los nuevos sockets se devuelven en `sv[0]` y `sv[1]`. Los dos sockets son indistinguibles.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, `errno` se establece para indicar el error, y `sv` queda sin cambios.

En Linux (y otros sistemas), `socketpair()` no modifica `sv` si falla. POSIX.1-2008 TC2 añadió un requisito que normaliza este comportamiento.

## Errores

`EAFNOSUPPORT`

: La familia de direcciones especificada no está soportada en esta máquina.

`EFAULT`

: La dirección `sv` no especifica una parte válida del espacio de direcciones del proceso.

`EMFILE`

: Se ha alcanzado el límite por proceso del número de descriptores de archivo abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`EOPNOTSUPP`

: El protocolo especificado no admite la creación de pares de sockets.

`EPROTONOSUPPORT`

: El protocolo especificado no es compatible con esta máquina.

## Versiones

En Linux, los únicos dominios soportados para esta llamada son `AF_UNIX` (o sinónimo, `AF_LOCAL`) y `AF_TIPC` (desde Linux 4.12).

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, 4.2BSD.

Generalmente es portable desde y hacia sistemas no BSD que ofrecen implementaciones compatibles de la capa de sockets de BSD (incluidas las variantes de System V).

`SOCK_CLOEXEC`

`SOCK_NONBLOCK`

: `POSIX.1`-2024; Linux 2.6.27. (Ver `socket(2)`.)

## Véase también

`pipe(2)`, `read(2)`, `socket(2)`, `write(2)`, `socket(7)`, `unix(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
