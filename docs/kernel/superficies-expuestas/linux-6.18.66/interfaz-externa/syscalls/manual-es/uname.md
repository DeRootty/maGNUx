# uname(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/uname.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2001, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/uname.2`; SHA-256 `cbb73e41a1c953a31cf2a36e409793009a9dae21cf4441f2bfd8bd8b76926f01`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`uname` - obtener nombre e información sobre el kernel actual

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/utsname.h>
```

```
int uname(struct utsname *buf);
```

## Descripción

`uname()` devuelve la información del sistema en la estructura señalada por `buf`. La estructura `utsname` se define en `<sys/utsname.h>`:

```
struct utsname {

    char sysname[];    /* Operating system name (e.g., "Linux") */

    char nodename[];   /* Name within communications network

                          to which the node is attached, if any */

    char release[];    /* Operating system release

                          (e.g., "2.6.28") */

    char version[];    /* Operating system version */

    char machine[];    /* Hardware type identifier */
#ifdef _GNU_SOURCE

    char domainname[]; /* NIS or YP domain name */
#endif
};
```

La longitud de las matrices de `struct utsname` no está especificada (véanse Versiones e Historia); los campos terminan en un byte nulo (`'\0'`).

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `buf` no es válido.

## Versiones

El miembro `domainname` (el nombre de dominio `NIS` o YP) es una extensión `GNU`.

La longitud de los campos de la estructura varía. Algunos sistemas operativos o bibliotecas utilizan valores fijos de 9, 33, 65 o 257. Otros utilizan `SYS_NMLN`, `_SYS_NMLN`, `UTSLEN` o `_UTSNAME_LENGTH`. Evidentemente, no conviene utilizar ninguna de estas constantes; utilice simplemente `sizeof(...)`. SVr4 utiliza 257 para admitir nombres de host de Internet; es el mayor valor que probablemente se encontrará en la práctica.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.4BSD.

### Diferencias entre la biblioteca C y el kernel

Con el tiempo, los aumentos del tamaño de la estructura `utsname` han dado lugar a tres versiones sucesivas de `uname()`: `sys_olduname()` (entrada `__NR_oldolduname`), `sys_uname()` (entrada `__NR_olduname`) y `sys_newuname()` (entrada `__NR_uname`). La primera utilizaba longitud 9 en todos los campos; la segunda, 65; la tercera también utiliza 65, pero añade el campo `domainname`. La función envoltorio `uname()` de glibc oculta estos detalles a las aplicaciones, invocando la versión más reciente de la llamada al sistema que ofrece el kernel.

## Notas

El kernel lleva incorporados el nombre, la edición (release), la versión y el tipo de máquina admitido. En cambio, el administrador configura el campo `nodename` para que coincida con la red; es lo que BSD denomina históricamente «nombre de host» y se establece mediante `sethostname(2)`. De igual manera, el campo `domainname` se establece a través de `setdomainname(2)`.

Parte de la información de `utsname` también es accesible a través de `/proc/sys/kernel/`{`ostype`, `hostname`, `osrelease`, `version`, `domainname`}.

## Véase también

`uname(1)`, `getdomainname(2)`, `gethostname(2)`, `uts_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
