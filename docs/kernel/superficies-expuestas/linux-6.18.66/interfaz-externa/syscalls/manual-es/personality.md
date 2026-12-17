# personality(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/personality.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Thomas K. Dyas <tdyas@eden.rutgers.edu>; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/personality.2`; SHA-256 `b092c9344f9950b6793ee4f20f6a4c35367a81616cbc4c2a68d52b482294ab53`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`personality` - establecer el dominio de ejecución de procesos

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

Linux soporta diferentes dominios de ejecución, o personalidades, para cada proceso. Entre otras cosas, los dominios de ejecución le dicen a Linux cómo mapear números de señal en acciones de señalización.El sistema de dominio de ejecución permite a Linux proporcionar soporte limitado para binarios compilados bajo otros sistemas operativos similares a `UNIX`.

Si `persona` no es 0xffffffff, entonces `personality()` establece el dominio de ejecución del callador al valor especificado por `persona`. Especificar `persona` como 0xffffffff proporciona una manera de recuperar el personaje actual sin cambiarlo.

Una lista de los dominios de ejecución disponibles se puede encontrar en `<sys/personality.h>`. El dominio de ejecución es un valor 32-bit en el que se desvían los tres bytes superiores para indicadores que hacen que el núcleo modifique el comportamiento de ciertas llamadas al sistema para emular quirks históricos o arquitectónicos. El byte menos significativo es un valor que define la personalidad que debe asumir el núcleo. Los valores de el indicador son los siguientes:

`ADDR_COMPAT_LAYOUT` (desde Linux 2.6.9)

: Con este conjunto de indicadores, proporcionar diseño de espacio de direcciones virtuales legado.

`ADDR_NO_RANDOMIZE` (desde Linux 2.6.12)

: Con este conjunto de indicadores, deshabilitar dirección-espacio-función aleatorización.

`ADDR_LIMIT_32BIT` (desde Linux 2.2)

: Limite el espacio de dirección a 32 bits.

`ADDR_LIMIT_3GB` (desde Linux 2.4.0)

: Con este conjunto de indicadores, utilice `0xc0000000` como el offset en el que buscar un trozo de memoria virtual en `mmap(2)`; de otro modo utilice `0xffffe000`. Aplica a 32-bit x86 procesos solamente.

`FDPIC_FUNCPTRS` (desde Linux 2.6.11)

: Los punteros de función de usuario-espacio para los manipuladores de señal apuntan a los descriptores. Se aplica solamente a `ARM` si `BINFMT_ELF_FDPIC` y SuperH.

`MMAP_PAGE_ZERO` (desde Linux 2.4.0)

: Mapa 0 como sólo lectura (para apoyar binarios que dependen de este comportamiento SVr4).

`READ_IMPLIES_EXEC` (desde Linux 2.6.8)

: Con este set de indicador, `PROT_READ` implica `PROT_EXEC` para `mmap(2)`.

`SHORT_INODE` (desde Linux 2.4.0)

: No hay efecto.

`STICKY_TIMEOUTS` (desde Linux 1.2.0)

: Con este set de indicador, `select(2)`, `pselect(2)`, y `ppoll(2)` no modifican el argumento de timeout devuelto cuando se interrumpe por un manipulador de señal.

`UNAME26` (desde Linux 3.1)

: Tenga `uname(2)` reportar un número de versión 2.6.(40+x) en lugar de un número de versión `MAJOR`.x. Añadido como medida de stopgap para soportar aplicaciones rotas que no pudieran manejar el conmutador de numeración de versiones del kernel desde Linux 2.6.x a Linux 3.x.

`WHOLE_SECONDS` (desde Linux 1.2.0)

: No hay efecto.

Los dominios de ejecución disponibles son:

`PER_BSD` (desde Linux 1.2.0)

: `BSD`. (Sin efectos.)

`PER_HPUX` (desde Linux 2.4)

: Soporte para 32-bit HP/UX. Este soporte nunca fue completo, y fue eliminado de modo que desde Linux 4.0, este valor no tiene efecto.

`PER_IRIX32` (desde Linux 2.2)

: `IRIX` 5 32-bit. Nunca completamente funcional; soporte reducido en Linux 2.6.27. Implies `STICKY_TIMEOUTS`.

`PER_IRIX64` (desde Linux 2.2)

: `IRIX` 6 64-bit. Implica `STICKY_TIMEOUTS`; de lo contrario no tiene efecto.

`PER_IRIXN32` (desde Linux 2.2)

: `IRIX` 6 nuevo 32-bit. Implica `STICKY_TIMEOUTS`; de lo contrario no tiene efecto.

`PER_ISCR4` (desde Linux 1.2.0)

: Implica `STICKY_TIMEOUTS`; de lo contrario no tiene efecto.

`PER_LINUX` (desde Linux 1.2.0)

: Linux.

`PER_LINUX32` (desde Linux 2.2)

: `uname(2)` devuelve el nombre de la arquitectura 32-bit en el campo `machine` ("i686" en lugar de "`x86_64`", &c.).

: Bajo ia64 (Itanium), los procesos con esta personalidad no tienen el indicador `O_LARGEFILE` `open(2)` forzada.

: Bajo 64-bit `ARM`, se prohíbe la configuración de esta personalidad si `execve(2)`ing a 32-bit proceso también se prohibiese (cf. el parámetro `allow_mismatched_32bit_el0` kernel y `Documentation/arm64/asymmetric-32bit.rst`).

`PER_LINUX32_3GB` (desde Linux 2.4)

: Igual que `PER_LINUX32`, pero implica `ADDR_LIMIT_3GB`.

`PER_LINUX_32BIT` (desde Linux 2.0)

: Igual que `PER_LINUX`, pero implica `ADDR_LIMIT_32BIT`.

`PER_LINUX_FDPIC` (desde Linux 2.6.11)

: Igual que `PER_LINUX`, pero implica `FDPIC_FUNCPTRS`.

`PER_OSF4` (desde Linux 2.4)

: `OSF`/1 v4. No hay efecto desde Linux 6.1, que eliminó el soporte binario. Antes, en alpha, se aclararía el top 32 bits de `iov_len` en el búfer del usuario para compatibilidad con versiones antiguas de `OSF`/1 donde se definió `iov_len`. `int`.

`PER_OSR5` (desde Linux 2.4)

: `SCO` OpenServer 5. Implica `STICKY_TIMEOUTS` y `WHOLE_SECONDS`; de lo contrario no tiene efecto.

`PER_RISCOS` (desde Linux 2.3.7; macro desde Linux 2.3.13)

: Acorn `RISC` OS/Arthur (`MIPS`). No hay efecto. Hasta Linux 4.0, establecería la emulación altroot a `/usr/gnemul/riscos` (cf. `PER_SUNOS`, abajo). Antes de entonces, hasta Linux 2.6.3, simplemente Arthur emulation.

`PER_SCOSVR3` (desde Linux 1.2.0)

: `SCO` `UNIX` Sistema V Release 3. Lo mismo que `PER_OSR5`, pero también implica `SHORT_INODE`.

`PER_SOLARIS` (desde Linux 2.4)

: Solaris. Implica `STICKY_TIMEOUTS`; de lo contrario no tiene efecto.

`PER_SUNOS` (desde Linux 2.4.0)

: Sol OS. Igual que `PER_BSD`, pero implica `STICKY_TIMEOUTS`. Antes de Linux 2.6.26, la biblioteca desviada y las búsquedas de enlace dinámicos a `/usr/gnemul`. Buggy, en gran parte no se mantiene, y casi totalmente no se utiliza.

`PER_SVR3` (desde Linux 1.2.0)

: AT Pult `UNIX` System V Release 3. Implica `STICKY_TIMEOUTS` y `SHORT_INODE`; de lo contrario no tiene efecto.

`PER_SVR4` (desde Linux 1.2.0)

: AT Pult `UNIX` System V Release 4. Implica `STICKY_TIMEOUTS` y `MMAP_PAGE_ZERO`; de lo contrario no tiene efecto.

`PER_UW7` (desde Linux 2.4)

: UnixWare 7. Implica `STICKY_TIMEOUTS` y `MMAP_PAGE_ZERO`; de lo contrario no tiene efecto.

`PER_WYSEV386` (desde Linux 1.2.0)

: `WYSE` `UNIX` System V/386. Implica `STICKY_TIMEOUTS` y `SHORT_INODE`; de lo contrario no tiene efecto.

`PER_XENIX` (desde Linux 1.2.0)

: `XENIX`. Implica `STICKY_TIMEOUTS` y `SHORT_INODE`; de lo contrario no tiene efecto.

## Valor de retorno

En caso de éxito, se devuelve el anterior `persona`. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: El núcleo no pudo cambiar la personalidad.

## Estándares

Linux.

## Historia

Linux 1.1.20, glibc 2.3.

## Véase también

`setarch(8)`
