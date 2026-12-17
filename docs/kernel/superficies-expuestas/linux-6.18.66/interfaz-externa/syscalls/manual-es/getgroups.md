# getgroups(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getgroups.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getgroups.2`; SHA-256 `5729fdd18fa1bf8e809bbdd4272710cb65842bcc9bd6aa3a3b26c2c3ba6fc5a4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getgroups, setgroups` - lista de identificación de grupo suplementario

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int getgroups(int size, gid_t list[_Nullable size]);
```

```
#include <grp.h>
```

```
int setgroups(size_t size, const gid_t list[size]);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`setgroups()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    glibc 2.19 and earlier:

        _BSD_SOURCE
```

## Descripción

`getgroups()` devuelve los IDs de grupo suplementarios del proceso de convocatoria en `list`. El argumento `size` debe ser fijado al número máximo de elementos que se pueden almacenar en el buffer apuntado por `list`. Si el proceso invocante es un miembro de más de `size` grupos suplementarios, entonces un resultado de error.

No se especifica si el ID de grupo efectivo del proceso de convocatoria está incluido en la lista devuelta. (Así, una solicitud también debe llamar a `getegid(2)` y añadir o eliminar el valor resultante.)

Si `size` es cero, `list` no se modifica, pero el número total de IDs de grupo suplementarios para el proceso es devuelto. Esto permite al callador determinar el tamaño de una asignación dinámica `list` para ser utilizado en una llamada adicional a `getgroups()`.

`setgroups()` establece los IDs de grupo suplementarios para el proceso de convocatoria. Se requieren privilegios apropiados (ver la descripción del error `EPERM`, abajo).El argumento `size` especifica el número de IDs de grupo suplementarios en el búfer apuntado por `list`. Un proceso puede dejar caer todos sus grupos suplementarios con la llamada:

```
setgroups(0, (gid_t [0]){});
```

## Valor de retorno

En caso de éxito, `getgroups()` devuelve el número de IDs de grupo suplementarios. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `setgroups()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `list` tiene una dirección inválida.

`getgroups()` puede fallar adicionalmente con el siguiente error:

`EINVAL`

: `size` es menos que el número de IDs de grupo suplementarios, pero no es cero.

`setgroups()` puede fallar adicionalmente con los siguientes errores:

`EINVAL`

: `size` es mayor que `NGROUPS_MAX` (32 antes de Linux 2.6.4; 65536 desde Linux 2.6.4).

`ENOMEM`

: Fuera de memoria.

`EPERM`

: El proceso de convocatoria no tiene privilegios suficientes (el callador no tiene la capacidad `CAP_SETGID` en el espacio de nombres de usuario en el que reside).

`EPERM` (desde Linux 3.19)

: El uso de `setgroups()` se niega en este espacio de nombres de usuario. Ver la descripción de `/proc/`pid`/setgroups` en `user_namespaces(7)`.

## Versiones

### Diferencias de biblioteca/canal C

A nivel del núcleo, los IDs de usuario y los IDs de grupo son un atributo per-thread. Sin embargo, `POSIX` requiere que todos los hilos en un proceso compartan las mismas credenciales. La implementación `NPTL` de hilo maneja los requisitos `POSIX` proporcionando funciones de envolver para las diversas llamadas al sistema que cambian el proceso UIDs y GIDs. Estas funciones de envolturación (incluyendo la de `setgroups()`) emplean una técnica de hilo de ros de señal para asegurar que cambian las credenciales Para más información, consulte `nptl(7)`.

## Estándares

`getgroups()`

: `POSIX.1`-2024.

`setgroups()`

: Ninguno.

## Historia

`getgroups()`

: 4.3BSD, SVr4, `POSIX.1`-1988.

`setgroups()`

: SVr4, 4.3BSD. Dado que `setgroups()` requiere privilegio, no está cubierto por `POSIX.1`.

La llamada original del sistema Linux `getgroups()` solo soportaba 16-bit IDs de grupo. Posteriormente, Linux 2.4 agregó `getgroups32()`, soportando 32-bit IDs. La función glibc `getgroups()` wrapper se ocupa de manera transparente de la variación entre versiones del kernel.

## Notas

Un proceso puede tener hasta `NGROUPS_MAX` IDs de grupo suplementarios además del ID de grupo eficaz. La constante `NGROUPS_MAX` se define en `<limits.h>`. El conjunto de IDs de grupo suplementarios se hereda del proceso de los padres, y se conserva a través de un `execve(2)`.

El número máximo de IDs de grupo suplementarios se puede encontrar en tiempo de ejecución utilizando `sysconf(3)`:

```
long ngroups_max;
ngroups_max = sysconf(_SC_NGROUPS_MAX);
```

El valor máximo de retorno de `getgroups()` no puede ser mayor que uno más que este valor. Desde Linux 2.6.4, el número máximo de IDs de grupo suplementarios también se expone a través del archivo de sólo lectura específico de Linux, `/proc/sys/kernel/ngroups_max`.

## Ejemplos

```
#include <err.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <unistd.h>
#define MALLOC(n, T)  ((T *) reallocarray(NULL, n, sizeof(T)))
static gid_t *agetgroups(size_t *ngids);
int
main(void)
{

    gid_t   *gids;

    size_t  n;

    gids = agetgroups(&n);

    if (gids == NULL)

        err(EXIT_FAILURE, "agetgroups");

    if (n != 0) {

        printf("%jd", (intmax_t) gids[0]);

        for (size_t i = 1; i < n; i++)

            printf(" %jd", (intmax_t) gids[i]);

    }

    puts("");

    free(gids);

    exit(EXIT_SUCCESS);
}
static gid_t *
agetgroups(size_t *ngids)
{

    int    n;

    gid_t  *gids;

    n = getgroups(0, NULL);

    if (n == -1)

        return NULL;

    gids = MALLOC(n, gid_t);

    if (gids == NULL)

        return NULL;

    n = getgroups(n, gids);

    if (n == -1) {

        free(gids);

        return NULL;

    }

    *ngids = n;

    return gids;
}
```

## Véase también

`getgid(2)`, `setgid(2)`, `getgrouplist(3)`, `group_member(3)`, `initgroups(3)`, `capabilities(7)`, `credentials(7)`
