# listmount(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/listmount.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/listmount.2`; SHA-256 `56f9e8a4f1cb8f5b86e12f10ee67a81d1826c960f39e925d18b34dd4224ec0cc`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`listmount` - obtener una lista de identificadores de montaje

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/mount.h>  /* Definition of struct mnt_id_req constants */
#include <unistd.h>
```

```
int syscall(size_t n;
            SYS_listmount, struct mnt_id_req *req,
            uint64_t mnt_ids[n], size_t n,
            unsigned long flags);
```

```
#include <linux/mount.h>
```

```
struct mnt_id_req {
    __u32  size;    /* sizeof(struct mnt_id_req) */
    __u64  mnt_id;  /* The parent mnt_id being searched */
    __u64  param;   /* The next mnt_id we want to find */
};
```

Nota: glibc no proporciona una función envoltorio para `listmount()`, por lo que debe utilizarse `syscall(2)`.

## Descripción

Para acceder a los montajes en su espacio de nombres, debe tener `CAP_SYS_ADMIN` en el espacio de nombres de usuario.

Esta función devuelve una lista de IDs de montaje bajo `req.mnt_id`. Está destinada a utilizarse junto con `statmount(2)` para recorrer y descubrir los sistemas de archivos montados.

### La estructura `mnt_id_req`

El kernel usa `req.size` para determinar qué estructura `mnt_id_req` se le pasa; debe establecerse siempre en `sizeof(struct mnt_id_req)`.

`req.mnt_id` es el identificador de montaje padre desde el cual se enumera. Puede ser `LSMT_ROOT`, que representa el montaje raíz del espacio de nombres de montaje actual, o un identificador obtenido mediante `statx(2)` con `STATX_MNT_ID_UNIQUE` o mediante `listmount(2)`.

`req.param` indica al kernel el identificador de montaje a partir del cual inicia la lista. Es útil cuando se requieren varias llamadas a `listmount(2)`. Puede establecerse al último identificador de montaje devuelto para continuar desde un punto anterior de la lista.

## Valor de retorno

En caso de éxito, se devuelve el número de entradas rellenadas en `mnt_ids`, o 0 si no quedan más montajes. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EPERM`

: El invocante no tiene `CAP_SYS_ADMIN` en el espacio de nombres de usuario.

`EFAULT`

: `req` o `mnt_ids` apunta a una ubicación fuera del espacio de direcciones accesible del proceso.

`EINVAL`

: Se especificó un indicador no válido en `flags`.

`EINVAL`

: `req` es de tamaño insuficiente para ser utilizado.

`E2BIG`

: `req` es demasiado grande, el límite es el tamaño de página de la arquitectura.

`ENOENT`

: El `req.mnt_id` especificado no existe.

`ENOMEM`

: Fuera de memoria (es decir, memoria del núcleo).

## Estándares

Linux.

## Véase también

`statmount(2)`, `statx(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
