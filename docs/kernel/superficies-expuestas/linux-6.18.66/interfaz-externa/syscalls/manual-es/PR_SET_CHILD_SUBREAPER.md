# PR_SET_CHILD_SUBREAPER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_CHILD_SUBREAPER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_CHILD_SUBREAPER.2const`; SHA-256 `ffb28ca2a04ef08fc00550c6dd073a5adefe9bf7fe2eac9fcf1808399bd15ea6`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`PR_SET_CHILD_SUBREAPER` - establecer/desconfigurar el atributo "subreaper niño" del proceso invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_CHILD_SUBREAPER, long set);
```

## Descripción

Si `set` es nozero, establece el atributo "subreaper niño" del proceso invocante; si `set` es cero, desactivado el atributo.

Un subreaper cumple el papel de `init(1)` Cuando un proceso se humilló (es decir, su padre inmediato termina), entonces ese proceso será repercutido al subreaper del ancestro vivo más cercano. Posteriormente, llama a `getppid(2)` en el proceso huérfano ahora devolverá el `PID` del proceso subreaper, y cuando el huérfano termina, es el proceso subreaper el que recibirá un `SIGCHLD` señal y será capaz de `wait(2)` en el proceso para descubrir su estado de terminación.

La configuración del atributo "subreaper niño" no es heredada por los niños creados por `fork(2)` y `clone(2)`. El ajuste se conserva a través de `execve(2)`.

Establecer un proceso subreaper es útil en los marcos de gestión de sesiones donde un grupo jerárquico de procesos se gestiona mediante un proceso subreaper que debe ser informado cuando uno de los procesos —por ejemplo, un daemon doble-permitido—terminatos (tal vez para que pueda reiniciar ese proceso). Algunos marcos `init(1)` (por ejemplo, `systemd(1)`) emplean un proceso subreaper por razones similares.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux.

## Historia

Linux 3.4.

## Véase también

`prctl(2)`, `PR_GET_CHILD_SUBREAPER(2const)`
