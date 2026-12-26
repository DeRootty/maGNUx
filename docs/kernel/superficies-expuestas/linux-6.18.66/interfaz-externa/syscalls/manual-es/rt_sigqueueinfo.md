# rt_sigqueueinfo(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/rt_sigqueueinfo.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-029.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2002-2011, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/rt_sigqueueinfo.2`; SHA-256 `08786f2de4375790bdf0b940c14cc379b20feed7cdf28d9248a038344e06f0ae`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`rt_sigqueueinfo`, `rt_tgsigqueueinfo` — poner en cola una señal junto con datos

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

**Nota.** glibc no proporciona funciones envoltorio para estas llamadas al sistema. Véase el apartado de notas.

## Descripción

Las llamadas al sistema `rt_sigqueueinfo()` y `rt_tgsigqueueinfo()` son interfaces de bajo nivel para enviar una señal junto con datos a un proceso o hilo. El receptor puede obtener los datos adjuntos si instala un manejador de señales mediante `sigaction(2)` con el indicador `SA_SIGINFO`.

Estas llamadas se proporcionan para implementar `sigqueue(3)` y `pthread_sigqueue(3)`. No están pensadas para que las aplicaciones las utilicen directamente.

`rt_sigqueueinfo()` envía la señal `sig` al grupo de hilos identificado por `tgid`. Aquí «grupo de hilos» equivale a «proceso» y `tgid` corresponde al identificador de proceso tradicional de UNIX. La señal se entrega a uno cualquiera de los hilos del grupo que en ese momento no la tengan bloqueada.

El argumento `info` especifica los datos que acompañan a la señal. Apunta a una estructura de tipo `siginfo_t`, descrita en `sigaction(2)`. El original indica que su definición se obtiene incluyendo `<sigaction.h>`.

> **Nota de cotejo.** En el entorno local de comprobación, GCC no encontró `<sigaction.h>`. Con `<signal.h>` aceptó la declaración `siginfo_t info;`.

Quien llama debe rellenar los siguientes campos.

- `si_code`. Uno de los códigos `SI_*` del archivo `include/asm-generic/siginfo.h` del código fuente del núcleo de Linux. Si el destinatario es un proceso distinto del que llama, se aplican dos restricciones.
  - El código debe ser negativo. En particular, quedan excluidos `SI_USER`, con el que el núcleo identifica una señal enviada mediante `kill(2)`, y `SI_KERNEL`, que indica una señal generada por el núcleo.
  - Desde Linux 2.6.39 también queda excluido `SI_TKILL`, con el que el núcleo identifica una señal enviada mediante `tgkill(2)`.
- `si_pid`. Un identificador de proceso, normalmente el del emisor.
- `si_uid`. Un identificador de usuario, normalmente el identificador de usuario real del emisor.
- `si_value`. Los datos de usuario que acompañan a la señal. Véase la descripción del último argumento de `sigqueue(3)`, de tipo `union sigval`.

El núcleo asigna internamente a `si_signo` el valor de `sig`, de modo que el receptor también puede obtener el número de señal a través de ese campo.

`rt_tgsigqueueinfo()` funciona como `rt_sigqueueinfo()`, pero dirige la señal y los datos a un único hilo. `tgid` identifica el grupo y `tid` identifica al hilo dentro de ese grupo.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EAGAIN`. Se alcanzó el límite de señales que se pueden poner en cola. Véase `signal(7)`.
- `EINVAL`. El valor de `sig`, `tgid` o `tid` no es válido.
- `EPERM`. El proceso que llama carece de permiso para enviar la señal al destinatario. Véase `kill(2)` para conocer los permisos necesarios.
- `EPERM`. `tgid` identifica un proceso distinto del que llama y `info->si_code` no es válido.
- `ESRCH`. Para `rt_sigqueueinfo()`, no se encontró ningún grupo de hilos con el identificador `tgid`. Para `rt_tgsigqueueinfo()`, no se encontró ningún hilo que correspondiera a la combinación de `tgid` y `tid`.

## Estándares

Linux.

## Historia

- `rt_sigqueueinfo()`. Linux 2.2.
- `rt_tgsigqueueinfo()`. Linux 2.6.31.

## Notas

Dado que estas llamadas no se diseñaron para el uso directo desde aplicaciones, glibc no ofrece funciones envoltorio para ellas. Si excepcionalmente se necesita invocarlas directamente, se utiliza `syscall(2)`.

Al igual que con `kill(2)`, se puede utilizar la señal nula (0) para comprobar si existe el proceso o hilo indicado.

## Véase también

`kill(2)`, `pidfd_send_signal(2)`, `sigaction(2)`, `sigprocmask(2)`, `tgkill(2)`, `pthread_sigqueue(3)`, `sigqueue(3)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
