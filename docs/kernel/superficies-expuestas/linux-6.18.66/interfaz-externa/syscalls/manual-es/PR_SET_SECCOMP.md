# PR_SET_SECCOMP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_SECCOMP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_SECCOMP.2const`; SHA-256 `6eca307097b4a0684fb43affcf0320a9bf16a8746b9d7ee5d7e35b4a4f54bab8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_SECCOMP` - establecer el modo de computación seguro

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
[[deprecated]]
int prctl(PR_SET_SECCOMP, long mode, ...);
```

```
[[deprecated]]
int prctl(PR_SET_SECCOMP, SECCOMP_MODE_STRICT);
[[deprecated]]
int prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER,
          struct sock_fprog *filter);
```

## Descripción

Establecer el modo de computación segura (seccomp) para el hilo invocante, para limitar las llamadas al sistema disponibles. La llamada más reciente del sistema `seccomp(2)` proporciona un superset de la funcionalidad de `PR_SET_SECCOMP`, y es la interfaz preferida para nuevas aplicaciones.

El modo seccomp se selecciona a través de `mode`. Las constantes seccomp se definen en `<linux/seccomp.h>`. Se pueden especificar los siguientes valores:

`SECCOMP_MODE_STRICT` (desde Linux 2.6.23)

: Vea la descripción de `SECCOMP_SET_MODE_STRICT` en `seccomp(2)`.

: Esta operación está disponible sólo si el núcleo está configurado con `CONFIG_SECCOMP` habilitado.

`SECCOMP_MODE_FILTER` (desde Linux 3.5)

: Las llamadas al sistema permitido se definen por un puntero a un filtro de paquete Berkeley pasado en `filter`. Se puede diseñar para filtrar llamadas al sistema arbitrarios y argumentos de llamada al sistema. Ver la descripción de `SECCOMP_SET_MODE_FILTER` en `seccomp(2)`.

: Esta operación está disponible sólo si el núcleo está configurado con `CONFIG_SECCOMP_FILTER` habilitado.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: `mode` es `SECCOMP_MODE_FILTER`, pero el proceso no tiene la capacidad `CAP_SYS_ADMIN` o no ha establecido el atributo `no_new_privs` (ver `PR_SET_NO_NEW_PRIVS(2const)`).

`EFAULT`

: `mode` es `SECCOMP_MODE_FILTER`, y `filter` es una dirección inválida.

`EINVAL`

: `mode` no es un valor válido.

`EINVAL`

: El núcleo no se configuraba con `CONFIG_SECCOMP`.

`EINVAL`

: `mode` es `SECCOMP_MODE_FILTER`, y el kernel no fue configurado con `CONFIG_SECCOMP_FILTER`.

## Estándares

Linux.

## Historia

Linux 2.6.23.

## Véase también

`prctl(2)`, `PR_GET_SECCOMP(2const)`, `seccomp(2)`
