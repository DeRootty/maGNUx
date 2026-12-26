# PR_SET_PDEATHSIG(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_PDEATHSIG.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1998, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2002-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_PDEATHSIG.2const`; SHA-256 `efcad797991a95433dc7e9297fa732c193a238d1db56d27ba3a31abb2e0f0190`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_PDEATHSIG` - establecer la señal por muerte del padre del proceso llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_PDEATHSIG, long sig);
```

## Descripción

Establece la señal por muerte del padre del proceso llamante al valor `sig` (un número de señal del intervalo [`1`, `NSIG - 1`], o `0` para desactivarla). Es la señal que recibirá el proceso llamante cuando termine su padre.

La señal por muerte del padre se envía cuando posteriormente termina el hilo padre y también cuando termina cada proceso subreaper (véase `PR_SET_CHILD_SUBREAPER(2const)`) que se reasigne como padre del llamante. Si el hilo padre y todos los subreapers antecesores ya han terminado en el momento de la operación `PR_SET_PDEATHSIG`, no se envía al llamante ninguna señal por muerte del padre.

La señal por muerte del padre está dirigida al proceso (véase `signal(7)`). Si el hijo instala un manejador mediante `sigaction(2)` con el indicador `SA_SIGINFO`, el campo `si_pid` del argumento `siginfo_t` del manejador contiene el `PID` del proceso padre que termina.

La configuración de la señal por muerte del padre se desactiva en el proceso hijo de `fork(2)`. También se desactiva (desde Linux 2.4.36 / 2.6.23) al ejecutar un binario set-user-ID o set-group-ID, o un binario con capacidades asociadas (véase `capabilities(7)`); de lo contrario, se conserva a través de `execve(2)`. También se desactiva si cambia cualquiera de las siguientes credenciales del hilo: ID efectivo de usuario, ID efectivo de grupo, ID de usuario del sistema de archivos o ID de grupo del sistema de archivos.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `sig` no es un número de señal válido.

## Estándares

Linux.

## Historia

Linux 2.1.57.

## Advertencias

En este caso, se considera «padre» al hilo que creó este proceso. En otras palabras, la señal se envía cuando termina ese hilo (por ejemplo, mediante `pthread_exit(3)`), y no cuando hayan terminado todos los hilos del proceso padre.

## Véase también

`prctl(2)`, `PR_GET_PDEATHSIG(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
