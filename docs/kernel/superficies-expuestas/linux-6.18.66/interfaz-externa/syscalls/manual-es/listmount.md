# listmount(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/listmount.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/listmount.2`; SHA-256 `56f9e8a4f1cb8f5b86e12f10ee67a81d1826c960f39e925d18b34dd4224ec0cc`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`listmount` - obtener una lista de ID de montaje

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

`Note`: glibc no proporciona envoltura para `listmount()`, necesitando el uso de `syscall(2)`.

## Descripción

Para acceder a los montajes en su espacio de nombres, debe tener `CAP_SYS_ADMIN` en el espacio de nombres de usuario.

Esta función devuelve una lista de IDs de montaje bajo `req.mnt_id`. Esto se supone que se utilizará en conjucción con `statmount(2)` para proporcionar una manera de iterar y descubrir sistemas de archivos montados.

### La estructura `mnt_id_req`

`req.size` es utilizado por el kernel para determinar qué struct `mnt_id_req` está siendo aprobado, siempre debe ser fijado a `sizeof(struct mnt_id_req)`.

`req.mnt_id` es el padre `mnt_id` que vamos a enumerar de, que puede ser `LSMT_ROOT` que significa el montaje de la raíz del espacio de nombres del montaje actual, o un ID de montaje obtenido de cualquiera `statx(2)` utilizando `STATX_MNT_ID_UNIQUE` o desde `listmount(2)``.`

`req.param` se utiliza para decirle al núcleo de qué ID de montaje para iniciar la lista. Esto es útil si se requieren múltiples llamadas a `listmount(2)`. Esto se puede configurar en el último ID de montaje devuelto para reanudar de un punto anterior en la lista.

## Valor de retorno

En caso de éxito, se devuelve el número de entradas llenadas en `mnt_ids`; 0 si no quedan más monturas. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: El callador no tiene `CAP_SYS_ADMIN` en el espacio de nombres de usuario.

`EFAULT`

: `req` o `mnt_ids` apunta a una ubicación fuera del espacio de dirección accesible del proceso.

`EINVAL`

: Bandera inválida especificada en `flags`.

`EINVAL`

: `req` es de tamaño insuficiente para ser utilizado.

`E2BIG`

: `req` es demasiado grande, el límite es el tamaño de página de arquitecturas.

`ENOENT`

: El `req.mnt_id` especificado no existe.

`ENOMEM`

: Fuera de memoria (es decir, memoria del núcleo).

## Estándares

Linux.

## Véase también

`statmount(2)`, `statx(2)`
