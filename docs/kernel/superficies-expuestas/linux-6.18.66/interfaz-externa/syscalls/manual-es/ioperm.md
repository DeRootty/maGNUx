# ioperm(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioperm.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ioperm.2`; SHA-256 `10514df194d575b1586a7e20b1903c392e18d35c0cc412d777522b63d5a9ba00`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`ioperm` - establecer permisos para puertos de E/S

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/io.h>
```

```
int ioperm(unsigned long from, unsigned long num, int turn_on);
```

## Descripción

`ioperm()` establece el permiso de acceso del hilo invocante para `num` puertos a partir de la dirección de puerto `from`. Si `turn_on` es distinto de cero, se habilita el permiso para los puertos especificados; de lo contrario, se deshabilita. Si `turn_on` no es cero, el hilo invocante debe disponer de privilegios (`CAP_SYS_RAWIO`).

Antes de Linux 2.6.8, solo se podían especificar de este modo los primeros `0x3ff` puertos de E/S. Para más puertos era necesario utilizar la llamada al sistema `iopl(2)` con el argumento `level` igual a 3. Desde Linux 2.6.8 se pueden especificar 65536 puertos de E/S.

El proceso hijo creado mediante `fork(2)` hereda los permisos (pero véase Historia). Los permisos se conservan tras `execve(2)`, lo que permite conceder acceso a puertos a programas no privilegiados.

Esta llamada es principalmente para la arquitectura i386. En muchas otras arquitecturas no existe o siempre devuelve un error.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Valores inválidos para `from` o `num`.

`EIO`

: (en PowerPC) Esta llamada no está admitida.

`ENOMEM`

: Fuera de memoria.

`EPERM`

: El hilo invocante no tiene privilegios suficientes.

## Versiones

glibc tiene un prototipo `ioperm()` tanto en `<sys/io.h>` como en `<sys/perm.h>`. Evite este último, está disponible sólo en i386.

## Estándares

Linux.

## Historia

Antes de Linux 2.4, los procesos hijos creados mediante `fork(2)` no heredaban los permisos.

## Notas

El archivo `/proc/ioports` muestra los puertos de E/S actualmente asignados en el sistema.

## Véase también

`iopl(2)`, `outb(2)`, `capabilities(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
