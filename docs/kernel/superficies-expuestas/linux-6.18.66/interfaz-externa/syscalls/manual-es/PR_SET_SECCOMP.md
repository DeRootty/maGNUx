# PR_SET_SECCOMP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_SECCOMP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_SECCOMP.2const`; SHA-256 `6eca307097b4a0684fb43affcf0320a9bf16a8746b9d7ee5d7e35b4a4f54bab8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_SECCOMP` - establecer el modo de computación segura (seccomp)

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

Establecer el modo de computación segura (seccomp) para el hilo invocante, para limitar las llamadas al sistema disponibles. La llamada al sistema más reciente, `seccomp(2)`, ofrece toda la funcionalidad de `PR_SET_SECCOMP` y otras adicionales, y es la interfaz preferida para aplicaciones nuevas.

El modo seccomp se selecciona a través de `mode`. Las constantes seccomp se definen en `<linux/seccomp.h>`. Se pueden especificar los siguientes valores:

`SECCOMP_MODE_STRICT` (desde Linux 2.6.23)

: Vea la descripción de `SECCOMP_SET_MODE_STRICT` en `seccomp(2)`.

: Esta operación está disponible sólo si el núcleo está configurado con `CONFIG_SECCOMP` habilitado.

`SECCOMP_MODE_FILTER` (desde Linux 3.5)

: Las llamadas al sistema permitidas se definen mediante un puntero a un filtro de paquetes Berkeley (BPF), pasado en `filter`. Puede diseñarse para filtrar llamadas al sistema arbitrarias y sus argumentos. Ver la descripción de `SECCOMP_SET_MODE_FILTER` en `seccomp(2)`.

: Esta operación está disponible sólo si el núcleo está configurado con `CONFIG_SECCOMP_FILTER` habilitado.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EACCES`

: `mode` es `SECCOMP_MODE_FILTER`, pero el proceso no tiene la capacidad `CAP_SYS_ADMIN` o no ha establecido el atributo `no_new_privs` (véase `PR_SET_NO_NEW_PRIVS(2const)`). Así figura en el apartado de errores del original.

> Nota de cotejo: la descripción de [seccomp(2)](seccomp.md), en el original roff fijado, expresa las condiciones positivas como alternativas: disponer de `CAP_SYS_ADMIN` en el espacio de nombres de usuario del hilo, o tener establecido `no_new_privs`. La redacción negativa anterior, también presente en el apartado de errores del original de seccomp(2), resulta lógicamente ambigua; no debe interpretarse como exigencia simultánea de ambos requisitos.

`EFAULT`

: `mode` es `SECCOMP_MODE_FILTER`, y `filter` es una dirección inválida.

`EINVAL`

: `mode` no es un valor válido.

`EINVAL`

: El kernel no se configuró con `CONFIG_SECCOMP`.

`EINVAL`

: `mode` es `SECCOMP_MODE_FILTER`, y el kernel no fue configurado con `CONFIG_SECCOMP_FILTER`.

## Estándares

Linux.

## Historia

Linux 2.6.23.

## Véase también

`prctl(2)`, `PR_GET_SECCOMP(2const)`, `seccomp(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
