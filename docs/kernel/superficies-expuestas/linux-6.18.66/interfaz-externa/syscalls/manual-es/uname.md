# uname(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/uname.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

`uname()` devuelve la información del sistema en la estructura señalada por `buf`. La `utsname` struct se define en `<sys/utsname.h>`:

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

La longitud de los arrays en un utsname struct no es especificada (ver `VERSIONS` y `HISTORY`); los campos son terminados por un byte null ('\0').

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `buf` no es válido.

## Versiones

El miembro `domainname` (el nombre de dominio `NIS` o YP) es una extensión `GNU`.

La longitud de los campos en la estructura varía. Algunos sistemas operativos o bibliotecas utilizan un código duro 9 o 33 o 65 o 257. Otros sistemas de utilización `SYS_NMLN` o `_SYS_NMLN` o `UTSLEN` o `_UTSNAME_LENGTH`. Claramente, es una mala idea utilizar cualquiera de estas constantes; simplemente usar el tamaño de(...). 257, "apoyo a los nombres de host" —este es el valor más grande que se puede encontrar en la naturaleza—.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.4BSD.

### Diferencias de biblioteca/canal C

Con el tiempo, aumenta el tamaño del `utsname` estructura han llevado a tres versiones sucesivas de `uname()`: `sys_olduname`() (slot `__NR_oldolduname`), `sys_uname`() (slot `__NR_olduname`), y `sys_newuname`() (slot `__NR_uname)`. La primera longitud usada 9 para todos los campos; el segundo utilizado 65; el tercero también utiliza 65 pero añade el `domainname` campo. La función glibc `uname()` wrapper esconde estos detalles de las aplicaciones, invocando la versión más reciente de la llamada al sistema proporcionada por el núcleo.

## Notas

El núcleo tiene el nombre, la versión y el tipo de máquina soportado incorporado. A la inversa, el campo `nodename` es configurado por el administrador para que coincida con la red (esto es lo que el `BSD` históricamente llama el "nombre de host", y se establece a través de `sethostname(2)`). De igual manera, el campo `domainname` se establece a través de `setdomainname(2)`.

Parte de la información de nombre de usuario también es accesible a través de `/proc/sys/kernel/`{`ostype`, `hostname`, `osrelease`, `version`, `domainname`}.

## Véase también

`uname(1)`, `getdomainname(2)`, `gethostname(2)`, `uts_namespaces(7)`
