# PR_SET_PDEATHSIG(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_PDEATHSIG.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1998, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2002-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_PDEATHSIG.2const`; SHA-256 `efcad797991a95433dc7e9297fa732c193a238d1db56d27ba3a31abb2e0f0190`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_PDEATHSIG` - establecer la señal de muerte de los padres del proceso invocante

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

Establecer la señal de muerte de los padres del proceso invocante a `sig` (ya sea un valor de señal en el rango [`1`, `NSIG - 1`], o `0` para aclarar). Esta es la señal de que el proceso invocante se conseguirá cuando su padre muera.

La señal de muerte de los padres se envía después de la terminación del hilo padre y también al término de cada proceso de subreaper (ver `PR_SET_CHILD_SUBREAPER(2const)`) a la que el callador es posteriormente reparentado. Si el hilo padre y todos los subreapers de antepasado ya han terminado por el momento de la operación `PR_SET_PDEATHSIG`, entonces no se envía señal de muerte de padre al destinatario.

La señal de muerte de los padres está dirigida por procesos (véase `signal(7)`) y, si el niño instala un manejador utilizando el indicador `sigaction(2)` `SA_SIGINFO`, el campo `si_pid` del argumento `siginfo_t` del manejador contiene el `PID` del proceso de terminación de los padres.

El ajuste de señal de muerte de padres se aclara para el niño de un `fork(2)`. También es (desde que Linux 2.4.36 / 2.6.23) aclarado al ejecutar un binario de set-user-ID o set-group-ID, o un binario que tiene capacidades asociadas (ver `capabilities(7)`); de lo contrario, este valor se conserva en `execve(2)`. La configuración de señal de muerte de padres también se aclara a partir de cambios en cualquiera de las siguientes credenciales de hilo: ID de usuario eficaz, ID de grupo eficaz, ID de usuario del sistema de archivos o ID de grupo de sistemas de archivos.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `sig` no es un número de señal válido.

## Estándares

Linux.

## Historia

Linux 2.1.57.

## Advertencias

El "padre" en este caso se considera el `thread` que creó este proceso. En otras palabras, la señal será enviada cuando el hilo se rescinda (a través, por ejemplo, `pthread_exit(3)`), en lugar de después de que todos los hilos en el proceso padre terminen.

## Véase también

`prctl(2)`, `PR_GET_PDEATHSIG(2const)`
