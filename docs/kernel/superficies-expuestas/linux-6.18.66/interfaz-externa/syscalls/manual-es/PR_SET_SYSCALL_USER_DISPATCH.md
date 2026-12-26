# PR_SET_SYSCALL_USER_DISPATCH(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_SYSCALL_USER_DISPATCH.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-024.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2021, Gabriel Krisman Bertazi <krisman@collabora.com>; Copyright 2021, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_SYSCALL_USER_DISPATCH.2const`; SHA-256 `68cfdac36ccbb3844ea15e9b984b3fad917ae115785da48f96a10dd110070070`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`PR_SET_SYSCALL_USER_DISPATCH` — configurar para el hilo invocante el despacho de llamadas al sistema en el espacio de usuario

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

Configura el mecanismo Syscall User Dispatch para el hilo invocante. Permite que una aplicación intercepte selectivamente llamadas al sistema para gestionarlas ella misma. La interceptación consiste en entregar una señal `SIGSYS` dirigida al hilo que realiza la llamada. Cuando se intercepta una llamada, el núcleo no la ejecuta.

### PR_SYS_DISPATCH_ON

Activa el mecanismo. A partir de ese momento, las llamadas al sistema se interceptan selectivamente en función de una variable de control proporcionada por el espacio de usuario. Los argumentos `off` y `size` indican, respectivamente, el desplazamiento y el tamaño de una única región contigua de memoria dentro del espacio de direcciones del proceso. Siempre se permite ejecutar las llamadas al sistema realizadas desde esa región, independientemente de la variable de control. Normalmente, la región incluye la zona de memoria que contiene la biblioteca C.

`switch` apunta a una variable que permite autorizar o bloquear rápidamente la ejecución de llamadas al sistema sin el coste de efectuar otra llamada para reconfigurar Syscall User Dispatch. Se puede asignar a la variable `SYSCALL_DISPATCH_FILTER_BLOCK` para bloquear la ejecución o `SYSCALL_DISPATCH_FILTER_ALLOW` para permitirla temporalmente. El núcleo comprueba el valor a la entrada de cada llamada al sistema. Cualquier valor inesperado provoca en ese momento una señal `SIGSYS` que no se puede capturar y que termina la aplicación.

Cuando se intercepta una llamada al sistema, el núcleo envía `SIGSYS` al hilo que la originó. La estructura `siginfo_t` asociada a la señal (véase `sigaction(2)`) contiene los siguientes datos.

- `si_signo` contiene `SIGSYS`.
- `si_call_addr` indica la dirección de la instrucción de llamada al sistema.
- `si_syscall` y `si_arch` indican qué llamada al sistema se intentó efectuar.
- `si_code` contiene `SYS_USER_DISPATCH`.
- `si_errno` vale 0.

El contador de programa queda como si la llamada se hubiera efectuado. Por tanto, ya no apunta a la instrucción de llamada al sistema.

Cuando el manejador de la señal devuelve el control al núcleo, la llamada finaliza de inmediato y el control vuelve al hilo invocante sin que la llamada se haya ejecutado. Si es necesario, como al emular la llamada en el espacio de usuario, el manejador debería fijar un valor de retorno adecuado modificando el contexto de registros almacenado en su argumento `ucontext`. Véanse `sigaction(2)`, `sigreturn(2)` y `getcontext(3)`.

### PR_SYS_DISPATCH_OFF

Desactiva Syscall User Dispatch para ese hilo.

La configuración de este mecanismo no se conserva tras `fork(2)`, `clone(2)` ni `execve(2)`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EFAULT`. `switch` es una dirección inválida.
- `EINVAL`. `op` vale `PR_SYS_DISPATCH_ON` y el intervalo de memoria especificado queda fuera del espacio de direcciones del proceso.
- `EINVAL`. El valor de `op` no es válido.

## Estándares

Linux. x86 solamente.

## Historia

Linux 5.11 (x86).

## Véase también

`prctl(2)`

Para más información, consulte el archivo fuente del núcleo `Documentation/admin-guide/syscall-user-dispatch.rst`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
