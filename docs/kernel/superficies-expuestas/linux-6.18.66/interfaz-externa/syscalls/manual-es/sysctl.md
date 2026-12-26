# sysctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sysctl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sysctl.2`; SHA-256 `66dbe39ddd5713eec49fd0ceaf75d7f56b2209248e9f2f9a903d925dcf53f5e8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sysctl` - leer/escribir parámetros del sistema

## Sinopsis

```
#include <unistd.h>
#include <linux/sysctl.h>
```

```
[[deprecated]] int _sysctl(struct __sysctl_args *args);
```

## Descripción

¡Esta llamada al sistema ya no existe en los kernels actuales! Véase Notas.

La llamada `_sysctl()` lee y/o escribe parámetros del kernel. Por ejemplo, el nombre de host o el número máximo de archivos abiertos. El argumento tiene la siguiente forma:

```
struct __sysctl_args {

    int    *name;    /* integer vector describing variable */

    int     nlen;    /* number of elements of this vector */

    void   *oldval;  /* 0 or address where to store old value */

    size_t *oldlenp; /* available room for old value,

                        overwritten by actual size of old value */

    void   *newval;  /* 0 or address of new value */

    size_t  newlen;  /* size of new value */
};
```

La llamada busca en una estructura de árbol, posiblemente similar a un árbol de directorios bajo `/proc/sys`; si encuentra el elemento solicitado, invoca la rutina correspondiente para leer o modificar su valor.

## Valor de retorno

Si termina correctamente, `_sysctl()` devuelve 0. En caso contrario, devuelve -1 y establece `errno` para indicar el error.

## Errores

`EACCES`

`EPERM`

: Falta permiso de búsqueda para uno de los «directorios» encontrados, permiso de lectura si `oldval` no era cero, o permiso de escritura si `newval` no era cero.

`EFAULT`

: La invocación solicitó el valor anterior estableciendo `oldval` a un valor distinto de `NULL`, pero indicó espacio disponible de cero mediante `oldlenp`.

`ENOTDIR`

: No se encontró `name`.

## Estándares

Linux.

## Historia

4.4BSD, Linux 1.3.57. Eliminada en Linux 5.5 y glibc 2.32.

Sólo Linux tiene el espejo `/proc/sys`, y los esquemas de nombres de objetos difieren entre Linux y 4.4BSD, pero la declaración de la función `sysctl()` es la misma en ambos.

## Notas

El uso de esta llamada al sistema fue desalentado por mucho tiempo: desde Linux 2.6.24, los usos de esta llamada al sistema resultan en advertencias en el registro del kernel, y en Linux 5.5, la llamada al sistema fue finalmente eliminada. Utilice en su lugar la interfaz `/proc/sys`.

Tenga en cuenta que en los núcleos antiguos donde esta llamada al sistema todavía existe, está disponible sólo si el kernel fue configurado con la opción `CONFIG_SYSCTL_SYSCALL`. Además, glibc no proporciona un envoltorio para esta llamada al sistema, que requiere el uso de `syscall(2)`.

## Fallos

Los nombres de objetos varían entre versiones del kernel, lo cual hace que esta llamada al sistema no resulte útil para las aplicaciones.

No todos los objetos disponibles están debidamente documentados.

Aún no es posible cambiar el sistema operativo escribiendo a `/proc/sys/kernel/ostype`.

## Ejemplos

```
#define _GNU_SOURCE
#include <stdcountof.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/syscall.h>
#include <unistd.h>
#include <linux/sysctl.h>
int _sysctl(struct __sysctl_args *args);
#define OSNAMESZ 100
int
main(void)
{

    int                   name[] = { CTL_KERN, KERN_OSTYPE };

    char                  osname[OSNAMESZ];

    size_t                osnamelth;

    struct __sysctl_args  args;

    memset(&args, 0, sizeof(args));

    args.name = name;

    args.nlen = countof(name);

    args.oldval = osname;

    args.oldlenp = &osnamelth;

    osnamelth = sizeof(osname);

    if (syscall(SYS__sysctl, &args) == -1) {

        perror("_sysctl");

        exit(EXIT_FAILURE);

    }

    printf("This machine is running %*s\n", (int) osnamelth, osname);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`proc(5)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
