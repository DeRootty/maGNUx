# prctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/prctl.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-078.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 1998, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2002-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, Guillem Jover <guillem@hadrons.org>; Copyright 2010, Andi Kleen <andi@firstfloor.org>; Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2014, Dave Hansen <dave.hansen@linux.intel.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright 2018, Konrad Rzeszutek Wilk <konrad.wilk@oracle.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/prctl.2`; SHA-256 `9ecd0f7b12934aa7b415a6c784928efded5165ab1d444eefa3eb01bbe7b0683f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`prctl` - operaciones sobre un proceso o hilo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(int op, ...);
```

## Descripción

`prctl()` modifica diversos aspectos del comportamiento del hilo o proceso invocante.

El primer argumento de `prctl()` indica qué operación realizar, y el significado de los argumentos adicionales depende del primero. El primer argumento puede ser cualquiera de los enumerados a continuación.

`PR_CAP_AMBIENT`

`PR_CAPBSET_READ`

`PR_CAPBSET_DROP`

`PR_SET_CHILD_SUBREAPER`

`PR_GET_CHILD_SUBREAPER`

`PR_SET_DUMPABLE`

`PR_GET_DUMPABLE`

`PR_SET_ENDIAN`

`PR_GET_ENDIAN`

`PR_SET_FP_MODE`

`PR_GET_FP_MODE`

`PR_SET_FPEMU`

`PR_GET_FPEMU`

`PR_SET_FPEXC`

`PR_GET_FPEXC`

`PR_SET_IO_FLUSHER`

`PR_GET_IO_FLUSHER`

`PR_SET_KEEPCAPS`

`PR_GET_KEEPCAPS`

`PR_MCE_KILL`

`PR_MCE_KILL_GET`

`PR_SET_MM`

`PR_SET_VMA`

`PR_MPX_ENABLE_MANAGEMENT`

`PR_MPX_DISABLE_MANAGEMENT`

`PR_SET_NAME`

`PR_GET_NAME`

`PR_SET_NO_NEW_PRIVS`

`PR_GET_NO_NEW_PRIVS`

`PR_PAC_RESET_KEYS`

`PR_SET_PDEATHSIG`

`PR_GET_PDEATHSIG`

`PR_SET_PTRACER`

`PR_SET_SECCOMP`

`PR_GET_SECCOMP`

`PR_SET_SECUREBITS`

`PR_GET_SECUREBITS`

`PR_GET_SPECULATION_CTRL`

`PR_SET_SPECULATION_CTRL`

`PR_SVE_SET_VL`

`PR_SVE_GET_VL`

`PR_SET_SYSCALL_USER_DISPATCH`

`PR_SET_TAGGED_ADDR_CTRL`

`PR_GET_TAGGED_ADDR_CTRL`

`PR_TASK_PERF_EVENTS_DISABLE`

`PR_TASK_PERF_EVENTS_ENABLE`

`PR_SET_THP_DISABLE`

`PR_GET_THP_DISABLE`

`PR_GET_TID_ADDRESS`

`PR_SET_TIMERSLACK`

`PR_GET_TIMERSLACK`

`PR_SET_TIMING`

`PR_GET_TIMING`

`PR_SET_TSC`

`PR_GET_TSC`

`PR_SET_UNALIGN`

`PR_GET_UNALIGN`

`PR_GET_AUXV`

`PR_SET_MDWE`

`PR_GET_MDWE`

`PR_RISCV_SET_ICACHE_FLUSH_CTX`

`PR_FUTEX_HASH`

## Valor de retorno

En caso de éxito se devuelve un valor no negativo. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: El valor de `op` no se reconoce o no está admitido en este sistema.

`EINVAL`

: Un argumento que no se utiliza tiene un valor distinto de cero.

## Versiones

IRIX dispone de una llamada al sistema `prctl()` (introducida también en Linux 2.1.44 con el nombre `irix_prctl` en la arquitectura MIPS), con el siguiente prototipo.

```
ptrdiff_t prctl(int op, int arg2, int arg3);
```

Ofrece operaciones para obtener el número máximo de procesos por usuario, obtener el número máximo de procesadores que puede utilizar el proceso invocante, averiguar si un proceso dado está bloqueado en ese momento, obtener o establecer el tamaño máximo de la pila, entre otras.

## Estándares

Linux.

## Historia

Linux 2.1.57, glibc 2.0.6

## Advertencias

El prototipo de la función envoltorio de libc utiliza una lista de argumentos de longitud variable. Por ello, es necesario pasar cada argumento con la anchura correcta. Al pasar constantes numéricas como 0, se debe utilizar un sufijo, por ejemplo, `0L`.

El uso descuidado de algunas operaciones de `prctl()` puede perturbar el entorno de ejecución del espacio de usuario, por lo que deben emplearse con precaución.

## Véase también

`signal(2)`, `PR_CAP_AMBIENT(2const)`, `PR_CAPBSET_READ(2const)`, `PR_CAPBSET_DROP(2const)`, `PR_SET_CHILD_SUBREAPER(2const)`, `PR_GET_CHILD_SUBREAPER(2const)`, `PR_SET_DUMPABLE(2const)`, `PR_GET_DUMPABLE(2const)`, `PR_SET_ENDIAN(2const)`, `PR_GET_ENDIAN(2const)`, `PR_SET_FP_MODE(2const)`, `PR_GET_FP_MODE(2const)`, `PR_SET_FPEMU(2const)`, `PR_GET_FPEMU(2const)`, `PR_SET_FPEXC(2const)`, `PR_GET_FPEXC(2const)`, `PR_SET_IO_FLUSHER(2const)`, `PR_GET_IO_FLUSHER(2const)`, `PR_SET_KEEPCAPS(2const)`, `PR_GET_KEEPCAPS(2const)`, `PR_MCE_KILL(2const)`, `PR_MCE_KILL_GET(2const)`, `PR_SET_MM(2const)`, `PR_SET_VMA(2const)`, `PR_MPX_ENABLE_MANAGEMENT(2const)`, `PR_MPX_DISABLE_MANAGEMENT(2const)`, `PR_SET_NAME(2const)`, `PR_GET_NAME(2const)`, `PR_SET_NO_NEW_PRIVS(2const)`, `PR_GET_NO_NEW_PRIVS(2const)`, `PR_PAC_RESET_KEYS(2const)`, `PR_SET_PDEATHSIG(2const)`, `PR_GET_PDEATHSIG(2const)`, `PR_SET_PTRACER(2const)`, `PR_SET_SECCOMP(2const)`, `PR_GET_SECCOMP(2const)`, `PR_SET_SECUREBITS(2const)`, `PR_GET_SECUREBITS(2const)`, `PR_SET_SPECULATION_CTRL(2const)`, `PR_GET_SPECULATION_CTRL(2const)`, `PR_SVE_SET_VL(2const)`, `PR_SVE_GET_VL(2const)`, `PR_SET_SYSCALL_USER_DISPATCH(2const)`, `PR_SET_TAGGED_ADDR_CTRL(2const)`, `PR_GET_TAGGED_ADDR_CTRL(2const)`, `PR_TASK_PERF_EVENTS_DISABLE(2const)`, `PR_TASK_PERF_EVENTS_ENABLE(2const)`, `PR_SET_THP_DISABLE(2const)`, `PR_GET_THP_DISABLE(2const)`, `PR_GET_TID_ADDRESS(2const)`, `PR_SET_TIMERSLACK(2const)`, `PR_GET_TIMERSLACK(2const)`, `PR_SET_TIMING(2const)`, `PR_GET_TIMING(2const)`, `PR_SET_TSC(2const)`, `PR_GET_TSC(2const)`, `PR_SET_UNALIGN(2const)`, `PR_GET_UNALIGN(2const)`, `PR_GET_AUXV(2const)`, `PR_SET_MDWE(2const)`, `PR_GET_MDWE(2const)`, `PR_RISCV_SET_ICACHE_FLUSH_CTX(2const)`, `PR_FUTEX_HASH(2const)`, `core(5)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
