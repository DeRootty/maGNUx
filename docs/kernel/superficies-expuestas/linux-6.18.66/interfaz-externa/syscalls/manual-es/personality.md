# personality(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/personality.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-078.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 1995, Thomas K. Dyas <tdyas@eden.rutgers.edu>; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/personality.2`; SHA-256 `b092c9344f9950b6793ee4f20f6a4c35367a81616cbc4c2a68d52b482294ab53`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`personality` - establecer el dominio de ejecución del proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/personality.h>
```

```
int personality(unsigned long persona);
```

## Descripción

Linux admite distintos dominios de ejecución, o personalidades, para cada proceso. Entre otras cosas, los dominios de ejecución indican a Linux cómo asociar los números de señal a las acciones de señal. El sistema de dominios de ejecución permite que Linux ofrezca compatibilidad limitada con binarios compilados para otros sistemas operativos similares a UNIX.

Si `persona` es distinto de `0xffffffff`, `personality()` establece el dominio de ejecución del invocante en el valor especificado por `persona`. Especificar `0xffffffff` como `persona` permite obtener la personalidad actual sin modificarla.

En `<sys/personality.h>` se puede encontrar una lista de los dominios de ejecución disponibles. El dominio de ejecución es un valor de 32 bits cuyos tres bytes más significativos están reservados para indicadores que hacen que el núcleo modifique el comportamiento de determinadas llamadas al sistema con el fin de emular peculiaridades históricas o arquitectónicas. El byte menos significativo contiene un valor que define la personalidad que debe adoptar el núcleo. Los valores de los indicadores son los siguientes.

`ADDR_COMPAT_LAYOUT` (desde Linux 2.6.9)

: Con este indicador activado, se utiliza la disposición heredada del espacio de direcciones virtuales.

`ADDR_NO_RANDOMIZE` (desde Linux 2.6.12)

: Con este indicador activado, se deshabilita la aleatorización de la disposición del espacio de direcciones.

`ADDR_LIMIT_32BIT` (desde Linux 2.2)

: Limita el espacio de direcciones a 32 bits.

`ADDR_LIMIT_3GB` (desde Linux 2.4.0)

: Con este indicador activado, se utiliza `0xc0000000` como desplazamiento en el que buscar una región de memoria virtual en `mmap(2)`. En caso contrario, se utiliza `0xffffe000`. Solo se aplica a procesos x86 de 32 bits.

`FDPIC_FUNCPTRS` (desde Linux 2.6.11)

: Los punteros a funciones del espacio de usuario que designan manejadores de señales apuntan a descriptores. Solo se aplica a ARM si está habilitado `BINFMT_ELF_FDPIC` y a SuperH.

`MMAP_PAGE_ZERO` (desde Linux 2.4.0)

: Mapea la página 0 como de solo lectura (para dar soporte a binarios que dependen de este comportamiento de SVr4).

`READ_IMPLIES_EXEC` (desde Linux 2.6.8)

: Con este indicador activado, `PROT_READ` implica `PROT_EXEC` en `mmap(2)`.

`SHORT_INODE` (desde Linux 2.4.0)

: Sin efecto.

`STICKY_TIMEOUTS` (desde Linux 1.2.0)

: Con este indicador activado, `select(2)`, `pselect(2)` y `ppoll(2)` no modifican el argumento de tiempo de espera que devuelven cuando un manejador de señales las interrumpe.

`UNAME26` (desde Linux 3.1)

: Hace que `uname(2)` informe de un número de versión `2.6.(40+x)` en vez de `MAJOR.x`. Se añadió como medida provisional para dar soporte a aplicaciones defectuosas incapaces de gestionar el cambio de numeración de las versiones del núcleo de Linux 2.6.x a Linux 3.x.

`WHOLE_SECONDS` (desde Linux 1.2.0)

: Sin efecto.

Los dominios de ejecución disponibles son los siguientes.

`PER_BSD` (desde Linux 1.2.0)

: BSD. (Sin efectos.)

`PER_HPUX` (desde Linux 2.4)

: Compatibilidad con HP/UX de 32 bits. Esta compatibilidad nunca fue completa y se eliminó, por lo que, desde Linux 4.0, este valor no tiene efecto.

`PER_IRIX32` (desde Linux 2.2)

: IRIX 5 de 32 bits. Nunca fue plenamente funcional y se eliminó su compatibilidad en Linux 2.6.27. Implica `STICKY_TIMEOUTS`.

`PER_IRIX64` (desde Linux 2.2)

: IRIX 6 de 64 bits. Implica `STICKY_TIMEOUTS`. Por lo demás, no tiene efecto.

`PER_IRIXN32` (desde Linux 2.2)

: IRIX 6, nueva variante de 32 bits. Implica `STICKY_TIMEOUTS`. Por lo demás, no tiene efecto.

`PER_ISCR4` (desde Linux 1.2.0)

: Implica `STICKY_TIMEOUTS`. Por lo demás, no tiene efecto.

`PER_LINUX` (desde Linux 1.2.0)

: Linux.

`PER_LINUX32` (desde Linux 2.2)

: `uname(2)` devuelve el nombre de la arquitectura de 32 bits en el campo `machine` (por ejemplo, "i686" en vez de "x86_64").

: En ia64 (Itanium), a los procesos con esta personalidad no se les impone el indicador `O_LARGEFILE` de `open(2)`.

: En ARM de 64 bits, se prohíbe establecer esta personalidad si también estaría prohibido ejecutar un proceso de 32 bits mediante `execve(2)` (véanse el parámetro del núcleo `allow_mismatched_32bit_el0` y `Documentation/arm64/asymmetric-32bit.rst`).

`PER_LINUX32_3GB` (desde Linux 2.4)

: Igual que `PER_LINUX32`, pero implica `ADDR_LIMIT_3GB`.

`PER_LINUX_32BIT` (desde Linux 2.0)

: Igual que `PER_LINUX`, pero implica `ADDR_LIMIT_32BIT`.

`PER_LINUX_FDPIC` (desde Linux 2.6.11)

: Igual que `PER_LINUX`, pero implica `FDPIC_FUNCPTRS`.

`PER_OSF4` (desde Linux 2.4)

: OSF/1 v4. Sin efecto desde Linux 6.1, que eliminó la compatibilidad con binarios a.out. Anteriormente, en Alpha, ponía a cero los 32 bits más significativos de `iov_len` en el búfer del usuario para mantener la compatibilidad con versiones antiguas de OSF/1 en las que `iov_len` se definía como `int`.

`PER_OSR5` (desde Linux 2.4)

: SCO OpenServer 5. Implica `STICKY_TIMEOUTS` y `WHOLE_SECONDS`. Por lo demás, no tiene efecto.

`PER_RISCOS` (desde Linux 2.3.7, macro desde Linux 2.3.13)

: Acorn RISC OS/Arthur (MIPS). Sin efecto. Hasta Linux 4.0 establecía la raíz alternativa de emulación en `/usr/gnemul/riscos` (véase `PER_SUNOS` más adelante). Antes de ello, hasta Linux 2.6.3, solo emulaba Arthur.

`PER_SCOSVR3` (desde Linux 1.2.0)

: SCO UNIX System V Release 3. Igual que `PER_OSR5`, pero implica además `SHORT_INODE`.

`PER_SOLARIS` (desde Linux 2.4)

: Solaris. Implica `STICKY_TIMEOUTS`. Por lo demás, no tiene efecto.

`PER_SUNOS` (desde Linux 2.4.0)

: Sun OS. Igual que `PER_BSD`, pero implica `STICKY_TIMEOUTS`. Antes de Linux 2.6.26, redirigía las búsquedas de bibliotecas y del enlazador dinámico a `/usr/gnemul`. Contenía errores, apenas se mantenía y prácticamente no se utilizaba.

`PER_SVR3` (desde Linux 1.2.0)

: AT&T UNIX System V Release 3. Implica `STICKY_TIMEOUTS` y `SHORT_INODE`. Por lo demás, no tiene efecto.

`PER_SVR4` (desde Linux 1.2.0)

: AT&T UNIX System V Release 4. Implica `STICKY_TIMEOUTS` y `MMAP_PAGE_ZERO`. Por lo demás, no tiene efecto.

`PER_UW7` (desde Linux 2.4)

: UnixWare 7. Implica `STICKY_TIMEOUTS` y `MMAP_PAGE_ZERO`. Por lo demás, no tiene efecto.

`PER_WYSEV386` (desde Linux 1.2.0)

: WYSE UNIX System V/386. Implica `STICKY_TIMEOUTS` y `SHORT_INODE`. Por lo demás, no tiene efecto.

`PER_XENIX` (desde Linux 1.2.0)

: XENIX. Implica `STICKY_TIMEOUTS` y `SHORT_INODE`. Por lo demás, no tiene efecto.

## Valor de retorno

En caso de éxito se devuelve el valor anterior de `persona`. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: El núcleo no pudo cambiar la personalidad.

## Estándares

Linux.

## Historia

Linux 1.1.20, glibc 2.3.

## Véase también

`setarch(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
