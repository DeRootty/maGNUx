# rt_sigqueueinfo(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/rt_sigqueueinfo.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002-2011, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/rt_sigqueueinfo.2`; SHA-256 `08786f2de4375790bdf0b940c14cc379b20feed7cdf28d9248a038344e06f0ae`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`rt_sigqueueinfo, rt_tgsigqueueinfo` - colar una señal y datos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/signal.h>     /* Definition of SI_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_rt_sigqueueinfo, pid_t tgid,
            int sig, siginfo_t *info);
int syscall(SYS_rt_tgsigqueueinfo, pid_t tgid, pid_t tid,
            int sig, siginfo_t *info);
```

`Note`: No hay envolturas de glibc para estas llamadas al sistema; ver `NOTES`.

## Descripción

Las llamadas `rt_sigqueueinfo()` y `rt_tgsigqueueinfo()` son las interfaces de bajo nivel utilizadas para enviar una señal más datos a un proceso o hilo. El receptor de la señal puede obtener los datos que acompañan estableciendo un controlador de señal con el indicador `sigaction(2)` `SA_SIGINFO`.

Estas llamadas al sistema no están destinadas a uso directo de la aplicación; se les proporciona para permitir la implementación de `sigqueue(3)` y `pthread_sigqueue(3)`.

La llamada al sistema `rt_sigqueueinfo()` envía la señal `sig` al grupo de hilos con el ID `tgid`. (El término "grupo de hilo" es sinónimo de "proceso", y `tgid` corresponde al ID de proceso tradicional `UNIX`.) La señal será entregada a un miembro arbitrario del grupo de hilos (es decir, uno de los hilos que actualmente no está bloqueando la señal).

El argumento `info` especifica los datos para acompañar la señal. Este argumento es un puntero a una estructura del tipo `siginfo_t`, descrita en `sigaction(2)` (y definida por `<sigaction.h>`). El callador debe establecer los siguientes campos en esta estructura:

`si_code`

: Esto debe ser uno de los códigos `SI_`* en el archivo fuente del kernel de Linux `include/asm-generic/siginfo.h`. Si la señal se envía a cualquier proceso que no sea el propio callador, se aplican las siguientes restricciones:

•

: El código no puede ser un valor mayor o igual a cero. En particular, no puede ser `SI_USER`, que es utilizado por el núcleo para indicar una señal enviada por `kill(2)`, y tampoco puede ser `SI_KERNEL`, que se utiliza para indicar una señal generada por el núcleo.

•

: El código no puede (ya que Linux 2.6.39) ser `SI_TKILL`, que es utilizado por el núcleo para indicar una señal enviada utilizando `tgkill(2)`.

`si_pid`

: Esto debe establecerse en un ID de proceso, típicamente el ID de proceso del remitente.

`si_uid`

: Esto debe configurarse en un ID de usuario, típicamente el ID de usuario real del remitente.

`si_value`

: Este campo contiene los datos del usuario para acompañar la señal. Para más información, consulte la descripción del último (unión sigval) argumento de `sigqueue(3)`.

Internamente, el núcleo establece el campo `si_signo` al valor especificado en `sig`, para que el receptor de la señal también pueda obtener el número de señal a través de ese campo.

La llamada al sistema `rt_tgsigqueueinfo()` es como `rt_sigqueueinfo()`, pero envía la señal y los datos al hilo único especificado por la combinación de `tgid`, un grupo de hilo ID, y `tid`, un hilo en ese grupo de hilos.

## Valor de retorno

En caso de éxito, estos sistemas llaman a devolver 0. En caso de error, vuelven -1 y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: Se ha alcanzado el límite de señales que pueden ser consultadas. (Para más información, consulte `signal(7)`).

`EINVAL`

: `sig`, `tgid`, o `tid` fue inválido.

`EPERM`

: El callador no tiene permiso para enviar la señal al objetivo. Para los permisos requeridos, consulte `kill(2)`.

`EPERM`

: `tgid` especifica un proceso que no sea el callador y `info->si_code` es inválido.

`ESRCH`

: `rt_sigqueueinfo()`: No hay grupo de hilos que coincida con `tgid` fue encontrado.

`rt_tgsigqueinfo()`: No hay hilo que coincida con `tgid` y `tid` fue encontrada.

## Estándares

Linux.

## Historia

`rt_sigqueueinfo()`

: Linux 2.2.

`rt_tgsigqueueinfo()`

: Linux 2.6.31.

## Notas

Dado que estas llamadas al sistema no están destinadas a uso de aplicaciones, no hay funciones de envoltura glibc; use `syscall(2)` en el caso improbable que desea llamarlas directamente.

Como con `kill(2)`, la señal null (0) se puede utilizar para comprobar si el proceso o el hilo especificado existe.

## Véase también

`kill(2)`, `pidfd_send_signal(2)`, `sigaction(2)`, `sigprocmask(2)`, `tgkill(2)`, `pthread_sigqueue(3)`, `sigqueue(3)`, `signal(7)`
