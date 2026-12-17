# FUTEX_FD(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_FD.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_FD.2const`; SHA-256 `1138f6edc73b9194f91317bb5065dcdc78523827ff2809a7793b409aa97e9e93`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_FD` - crear un descriptor de archivos asociado con a futex

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
[[deprecated]]
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_FD, uint32_t val);
```

## Descripción

Esta operación crea un descriptor de archivos asociado con el futex a `uaddr`. El callador debe cerrar el descriptor de archivos devuelto después de su uso.

Cuando otro proceso o hilo realiza un `FUTEX_WAKE(2const)` en la palabra futex, el descriptor del archivo indica que se puede leer con `select(2)`, `poll(2)`, y `epoll(7)`

El descriptor de archivos se puede utilizar para obtener notificaciones asincrónicas: si `val` es nonzero, entonces, cuando otro proceso o hilo ejecuta a `FUTEX_WAKE(2const)`, el callador recibirá el número de señal que fue pasado en `val`.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_FD` Devuelve el nuevo descriptor de archivos asociado con el futex.

## Errores

Vea `futex(2)`.

`EINVAL`

: El número de señal suministrado en `val` es inválido.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

## Estándares

Linux.

## Historia

Desde Linux 2.6.0 hasta e incluyendo Linux 2.6.25.

Debido a que era inherentemente racy, `FUTEX_FD` ha sido eliminado de Linux 2.6.26 en adelante.

## Véase también

`futex(2)`
