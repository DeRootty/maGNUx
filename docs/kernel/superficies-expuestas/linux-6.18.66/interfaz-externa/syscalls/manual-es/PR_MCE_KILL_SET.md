# PR_MCE_KILL_SET(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_MCE_KILL_SET.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2010, Andi Kleen <andi@firstfloor.org>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_MCE_KILL_SET.2const`; SHA-256 `01f43e689e54c85fb86840c062acd22c6c6eb1266ff4885880b3d8c90e072e36`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_MCE_KILL_SET` - establecer la máquina de verificación de la memoria política de corrupción de la memoria

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_MCE_KILL, PR_MCE_KILL_SET, long pol, 0L, 0L);
```

## Descripción

Usar una política de corrupción de memoria específica para hilos.

`pol` define si la política es de muerte anticipada (`PR_MCE_KILL_EARLY`), de muerte tardía (`PR_MCE_KILL_LATE`), o de predeterminación a nivel de todo el sistema (`PR_MCE_KILL_DEFAULT`).

La muerte temprana significa que el hilo recibe una señal `SIGBUS` tan pronto como se detecta la corrupción de memoria de hardware dentro de su espacio de dirección.

En modo de matar tarde, el proceso se mata sólo cuando accede a una página corrupta. Vea `sigaction(2)` para más información sobre la señal `SIGBUS`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `pol` no es un valor válido.

## Estándares

Linux.

## Historia

Linux 2.6.32.

## Véase también

`prctl(2)`, `PR_MCE_KILL(2const)`
