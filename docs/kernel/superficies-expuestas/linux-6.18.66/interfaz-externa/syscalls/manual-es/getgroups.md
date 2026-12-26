# getgroups(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getgroups.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getgroups.2`; SHA-256 `5729fdd18fa1bf8e809bbdd4272710cb65842bcc9bd6aa3a3b26c2c3ba6fc5a4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getgroups, setgroups` - obtener/establecer la lista de identificadores de grupos suplementarios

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

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`setgroups()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    glibc 2.19 and earlier:

        _BSD_SOURCE
```

## Descripción

`getgroups()` devuelve los identificadores de grupos suplementarios del proceso invocante en `list`. El argumento `size` debe indicar el número máximo de elementos que caben en el búfer apuntado por `list`. Si el proceso invocante pertenece a más de `size` grupos suplementarios, se produce un error.

No se especifica si el ID de grupo efectivo del proceso invocante está incluido en la lista devuelta. (Así, una aplicación también debe llamar a `getegid(2)` y añadir o eliminar el valor resultante.)

Si `size` es cero, `list` no se modifica, pero el número total de IDs de grupo suplementarios para el proceso es devuelto. Esto permite al invocante determinar el tamaño de `list`, asignado dinámicamente, para una llamada posterior a `getgroups()`.

`setgroups()` establece los IDs de grupo suplementarios para el proceso invocante. Se requieren los privilegios adecuados (véase la descripción de `EPERM` más abajo). El argumento `size` especifica el número de IDs de grupo suplementarios en el búfer apuntado por `list`. Un proceso puede desprenderse de todos sus grupos suplementarios con la llamada:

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

: El proceso invocante no tiene privilegios suficientes (el invocante carece de la capacidad `CAP_SETGID` en el espacio de nombres de usuario en el que reside).

`EPERM` (desde Linux 3.19)

: El uso de `setgroups()` se niega en este espacio de nombres de usuario. Ver la descripción de `/proc/pid/setgroups` en `user_namespaces(7)`.

## Versiones

### Diferencias entre la biblioteca C y el kernel

En el kernel, los identificadores de usuario y de grupo son atributos de cada hilo. Sin embargo, POSIX exige que todos los hilos de un proceso compartan las mismas credenciales. La implementación de hilos NPTL satisface estos requisitos mediante funciones envoltorio de las llamadas al sistema que cambian los UID y GID de un proceso. Estas funciones (incluida la de `setgroups()`) emplean una técnica basada en señales para asegurar que, cuando un hilo cambia sus credenciales, todos los demás hilos del proceso también cambien las suyas. Para más detalles, véase `nptl(7)`.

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

La llamada original del sistema Linux `getgroups()` solo admitía identificadores de grupo de 16 bits. Posteriormente, Linux 2.4 agregó `getgroups32()`, que admite identificadores de 32 bits. La función envoltorio `getgroups()` de glibc se ocupa de manera transparente de la variación entre versiones del kernel.

## Notas

Un proceso puede tener hasta `NGROUPS_MAX` IDs de grupo suplementarios además del ID de grupo efectivo. La constante `NGROUPS_MAX` se define en `<limits.h>`. El conjunto de IDs de grupo suplementarios se hereda del proceso padre y se conserva tras `execve(2)`.

El número máximo de IDs de grupo suplementarios se puede encontrar en tiempo de ejecución utilizando `sysconf(3)`:

```
long ngroups_max;
ngroups_max = sysconf(_SC_NGROUPS_MAX);
```

El valor máximo de retorno de `getgroups()` no puede ser mayor que este valor más uno. Desde Linux 2.6.4, el número máximo de IDs de grupo suplementarios también se expone a través del archivo de sólo lectura específico de Linux, `/proc/sys/kernel/ngroups_max`.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
