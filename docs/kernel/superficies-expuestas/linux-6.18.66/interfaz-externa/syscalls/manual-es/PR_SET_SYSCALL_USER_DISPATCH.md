# PR_SET_SYSCALL_USER_DISPATCH(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_SYSCALL_USER_DISPATCH.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2021, Gabriel Krisman Bertazi <krisman@collabora.com>; Copyright 2021, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_SYSCALL_USER_DISPATCH.2const`; SHA-256 `68cfdac36ccbb3844ea15e9b984b3fad917ae115785da48f96a10dd110070070`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`PR_SET_SYSCALL_USER_DISPATCH` - establecer el mecanismo de envío de usuarios de llamadas de sistema para el hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_SYSCALL_USER_DISPATCH, long op, ...);
```

```
int prctl(PR_SET_SYSCALL_USER_DISPATCH, PR_SYS_DISPATCH_ON,
          unsigned long off, unsigned long size, int8_t *switch);
int prctl(PR_SET_SYSCALL_USER_DISPATCH, PR_SYS_DISPATCH_OFF, 0L, 0L, 0L);
```

## Descripción

Configurar el mecanismo de despachado de usuarios de Syscall para el hilo invocante. Este mecanismo permite una aplicación para interceptar de forma selectiva las llamadas al sistema para que puedan ser manejadas dentro de la aplicación misma. La interceptación toma la forma de una señal `SIGSYS` dirigida por hilos que se entrega al hilo cuando hace una llamada al sistema. Si se intercepta, la llamada al sistema no es ejecutada por el núcleo.

`PR_SYS_DISPATCH_ON`

: Permite este mecanismo.

: Una vez habilitado, se interceptarán más llamadas al sistema, dependiendo de una variable de control proporcionada por el espacio de usuario. En este caso, `off` y `size` respectivamente identifican el offset y tamaño de una única región de memoria contigua en el espacio de dirección de proceso desde donde se permiten llamadas al sistema siempre ejecutarse, independientemente de la variable de control. (En teoría, esta área incluiría el área de memoria que contiene la biblioteca C.)

: `switch` apunta a una variable que es un interruptor rápido para permitir / bloquear la ejecución de llamadas al sistema sin la cabeza de hacer otra llamada al sistema para volver a configurar el despatch de usuario de Syscall. `SYSCALL_DISPATCH_FILTER_BLOCK` para bloquear llamadas al sistema desde la ejecución o `SYSCALL_DISPATCH_FILTER_ALLOW` para permitirles ejecutarlos temporalmente. Este valor es revisado por el núcleo en cada entrada de llamada al sistema, y cualquier valor inesperado elevará un valor inestable `SIGSYS` en ese momento, matando la solicitud.

: Cuando se intercepta una llamada de sistema, el núcleo envía una señal `SIGSYS` dirigida por hilos al hilo de activación. Se establecerán varios campos en la estructura `siginfo_t` (ver `sigaction(2)`) asociada a la señal:

•

: `si_signo` contendrá `SIGSYS`.

•

: `si_call_addr` mostrará la dirección de la instrucción de llamada al sistema.

•

: `si_syscall` y `si_arch` indicarán qué llamada al sistema fue intentado.

•

: `si_code` contendrá `SYS_USER_DISPATCH`.

•

: `si_errno` se establecerá a 0.

: El contador del programa será como si la llamada al sistema hubiera ocurrido (es decir, el contador del programa no apuntará a la instrucción de llamadas al sistema).

: Cuando el manipulador de señal regrese al núcleo, la llamada al sistema completa inmediatamente y vuelve al hilo invocante, sin ser ejecutado. Si es necesario (es decir, al emular el sistema llama al espacio de usuario)., el manipulador de la señal debe establecer el valor de retorno de llamada al sistema a un valor de cuerda, modificando el contexto de registro almacenado en el espacio de usuario. `ucontext` argumentación del manipulador de señal. `sigaction(2)`, `sigreturn(2)`, y `getcontext(3)` para más información.

`PR_SYS_DISPATCH_OFF`

: El despachador de usuario de Syscall está desactivado para ese hilo.

El ajuste no se conserva a través de `fork(2)`, `clone(2)`, o `execve(2)`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `switch` es una dirección inválida.

`EINVAL`

: `op` es `PR_SYS_DISPATCH_ON` y el rango de memoria especificado está fuera del espacio de dirección del proceso.

`EINVAL`

: `op` es inválido.

## Estándares

Linux. x86 solamente.

## Historia

Linux 5.11 (x86).

## Véase también

`prctl(2)`

Para más información, consulte el archivo fuente del núcleo `Documentation/admin-guide/syscall-user-dispatch.rst`
