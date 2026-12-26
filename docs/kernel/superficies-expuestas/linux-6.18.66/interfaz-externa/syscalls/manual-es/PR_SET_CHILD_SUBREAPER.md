# PR_SET_CHILD_SUBREAPER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_CHILD_SUBREAPER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_CHILD_SUBREAPER.2const`; SHA-256 `ffb28ca2a04ef08fc00550c6dd073a5adefe9bf7fe2eac9fcf1808399bd15ea6`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`PR_SET_CHILD_SUBREAPER` - activar o desactivar el atributo de subrecolector de procesos hijos (child subreaper) del proceso llamante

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

Si `set` es distinto de cero, activa el atributo «child subreaper» del proceso llamante; si `set` es cero, desactiva el atributo.

Un subreaper cumple el papel de `init(1)` para sus procesos descendientes. Cuando un proceso queda huérfano (es decir, termina su padre inmediato), se le reasigna como padre el subreaper antecesor vivo más cercano. A partir de entonces, las llamadas a `getppid(2)` desde el proceso huérfano devolverán el `PID` del subreaper; cuando termine el huérfano, será el subreaper el que reciba la señal `SIGCHLD` y pueda llamar a `wait(2)` sobre el proceso para conocer su estado de terminación.

La configuración del atributo «child subreaper» no se hereda en los procesos hijos creados mediante `fork(2)` y `clone(2)`. Se conserva a través de `execve(2)`.

Establecer un proceso subreaper resulta útil en entornos de gestión de sesiones donde este administra un grupo jerárquico de procesos y necesita saber cuándo termina uno de ellos —por ejemplo, un demonio creado mediante un doble fork—, quizá para reiniciarlo. Algunos entornos de `init(1)` (por ejemplo, `systemd(1)`) emplean un proceso subreaper por motivos similares.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Estándares

Linux.

## Historia

Linux 3.4.

## Véase también

`prctl(2)`, `PR_GET_CHILD_SUBREAPER(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
