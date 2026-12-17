# ioperm(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioperm.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ioperm.2`; SHA-256 `10514df194d575b1586a7e20b1903c392e18d35c0cc412d777522b63d5a9ba00`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`ioperm` - establecer permisos de puerto I/O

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

`ioperm()` establece el permiso de acceso de llamada para los puertos `num` desde la dirección de puerto `from`. Si `turn_on` es nozero, entonces se habilita el permiso para los puertos especificados; de lo contrario es deshabilitado. Si `turn_on` es nozero, el hilo invocante debe ser privilegiado (`CAP_SYS_RAWIO`).

Antes de Linux 2.6.8, sólo se podrían especificar los primeros puertos `0x3ff` I/O de esta manera. Para más puertos, la llamada `iopl(2)` sistema tuvo que ser utilizada (con un argumento `level` de 3). Desde Linux 2.6.8, 65,536 puertos I/O se pueden especificar.

Las permisos son heredadas por el niño creado por `fork(2)` (pero véase `HISTORY`). Las permisos se conservan a través de `execve(2)`; esto es útil para dar permisos de acceso portuario a programas no privilegiados.

Esta llamada es principalmente para la arquitectura i386. En muchas otras arquitecturas no existe o siempre volverá un error.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Valores inválidos para `from` o `num`.

`EIO`

: (en PowerPC) Esta llamada no es compatible.

`ENOMEM`

: Fuera de memoria.

`EPERM`

: El hilo invocante no tiene privilegios suficientes.

## Versiones

glibc tiene un prototipo `ioperm()` tanto en `<sys/io.h>` como en `<sys/perm.h>`. Evite este último, está disponible sólo en i386.

## Estándares

Linux.

## Historia

Antes de Linux 2.4, los permisos no fueron heredados por un niño creado por `fork(2)`.

## Notas

El archivo `/proc/ioports` muestra los puertos I/O que actualmente se asignan en el sistema.

## Véase también

`iopl(2)`, `outb(2)`, `capabilities(7)`
