# epoll_wait(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/epoll_wait.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-031.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2003, Davide Libenzi <davidel@xmailserver.org>; Copyright 2007-2018, Michael Kerrisk <tk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/epoll_wait.2`; SHA-256 `60f3ef8c85a711c54667f0ed21acfc5e00c1595588db966ce7b279aef4ccb95e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`epoll_wait`, `epoll_pwait`, `epoll_pwait2` — esperar un evento de E/S en un descriptor de archivo de epoll

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/epoll.h>
```

```
int epoll_wait(int n;
               int epfd, struct epoll_event events[n], int n,
               int timeout);
int epoll_pwait(int n;
               int epfd, struct epoll_event events[n], int n,
               int timeout,
               const sigset_t *_Nullable sigmask);
int epoll_pwait2(int n;
               int epfd, struct epoll_event events[n], int n,
               const struct timespec *_Nullable timeout,
               const sigset_t *_Nullable sigmask);
```

## Descripción

La llamada al sistema `epoll_wait()` espera eventos en la instancia de `epoll(7)` identificada por el descriptor de archivo `epfd`. La lista de interés contiene los descriptores vigilados. De la lista de descriptores preparados se obtiene la información sobre aquellos que tienen eventos disponibles. `epoll_wait()` deposita esa información en el búfer al que apunta `events` y devuelve como máximo `n` entradas. El argumento `n` debe ser mayor que cero.

`timeout` indica cuántos milisegundos puede permanecer bloqueada la llamada. El tiempo se mide con el reloj `CLOCK_MONOTONIC`.

La espera termina cuando ocurre cualquiera de los siguientes sucesos.

- Un descriptor de archivo genera un evento.
- Un manejador de señales interrumpe la llamada.
- Vence el plazo.

El intervalo de `timeout` se redondea hacia arriba según la resolución del reloj del sistema. Los retrasos de planificación del núcleo pueden prolongar ligeramente la espera. Con `timeout` igual a -1, la espera es indefinida. Con 0, `epoll_wait()` retorna inmediatamente, aunque no haya eventos disponibles.

`epoll_event(3type)` describe la estructura `struct epoll_event`.

El campo `data` de cada estructura `epoll_event` devuelta contiene los datos especificados en la llamada más reciente a `epoll_ctl(2)` con `EPOLL_CTL_ADD` o `EPOLL_CTL_MOD` para el descriptor de archivo abierto correspondiente.

El campo `events` es una máscara de bits que identifica los eventos ocurridos para la descripción de archivo abierto correspondiente. En `epoll_ctl(2)` se enumeran los bits que pueden aparecer en esta máscara.

### epoll_pwait()

La relación entre `epoll_wait()` y `epoll_pwait()` es análoga a la que existe entre `select(2)` y `pselect(2)`. Al igual que `pselect(2)`, `epoll_pwait()` permite a una aplicación esperar de forma segura hasta que un descriptor esté preparado o se capture una señal.

La llamada siguiente a `epoll_pwait()`

```
ready = epoll_pwait(epfd, &events, n, timeout, &sigmask);
```

equivale a ejecutar de forma atómica esta secuencia de llamadas.

```
sigset_t origmask;
pthread_sigmask(SIG_SETMASK, &sigmask, &origmask);
ready = epoll_wait(epfd, &events, n, timeout);
pthread_sigmask(SIG_SETMASK, &origmask, NULL);
```

Si se pasa `NULL` en `sigmask`, `epoll_pwait()` equivale a `epoll_wait()`.

### epoll_pwait2()

`epoll_pwait2()` equivale a `epoll_pwait()` salvo por el argumento `timeout`. Este apunta a una estructura `timespec` que permite especificar un plazo con resolución de nanosegundos y funciona igual que en `pselect(2)` y `ppoll(2)`. Si `timeout` es `NULL`, `epoll_pwait2()` puede quedar bloqueada indefinidamente.

## Valor de retorno

En caso de éxito, `epoll_wait()` devuelve el número de descriptores de archivo preparados para la operación de E/S solicitada, o 0 si ninguno quedó preparado durante los `timeout` milisegundos de espera. En caso de error devuelve -1 y establece `errno` para indicar el error.

## Errores

- `EBADF`. `epfd` no es un descriptor de archivo válido.
- `EFAULT`. No se dispone de permiso de escritura en la zona de memoria a la que apunta `events`.
- `EINTR`. Un manejador de señales interrumpió la llamada antes de que ocurriera alguno de los eventos solicitados o venciera el plazo de `timeout`. Véase `signal(7)`.
- `EINVAL`. `epfd` no es un descriptor de archivo de `epoll` o `n` es menor o igual que cero.

## Estándares

Linux.

## Historia

`epoll_wait()`

: Linux 2.6, glibc 2.3.2.

`epoll_pwait()`

: Linux 2.6.19, glibc 2.6.

`epoll_pwait2()`

: Linux 5.11.

## Notas

Mientras un hilo permanece bloqueado en `epoll_wait()`, otro puede añadir un descriptor a la instancia de `epoll` en la que espera el primero. Si el nuevo descriptor queda preparado, la llamada a `epoll_wait()` se desbloquea.

Si al llamar a `epoll_wait()` hay más de `n` descriptores preparados, las llamadas sucesivas los recorren por turnos cíclicos (*round-robin*). Así se evita que un proceso atienda siempre a los mismos descriptores y deje indefinidamente sin atender otros que también están preparados.

Se puede llamar a `epoll_wait()` aunque la lista de interés de la instancia esté vacía. También puede quedar vacía si otro hilo cierra los descriptores o los retira de la lista. En ese caso, la llamada puede permanecer bloqueada hasta que otro hilo añada un descriptor a la lista y ese descriptor quede preparado.

### Diferencias entre la biblioteca de C y el núcleo

Las llamadas directas al sistema `epoll_pwait()` y `epoll_pwait2()` tienen un sexto argumento, `size_t sigsetsize`, que especifica el tamaño en bytes de `sigmask`. La función envoltorio `epoll_pwait()` de glibc pasa un valor fijo para este argumento, igual a `sizeof(sigset_t)`.

## Fallos

Antes de Linux 2.6.37, los valores de `timeout` superiores a aproximadamente `LONG_MAX / HZ` milisegundos se interpretaban como -1, es decir, una espera indefinida. Por ejemplo, en un sistema donde `sizeof(long)` vale 4 y `HZ` vale 1000 en el núcleo, los plazos superiores a 35,79 minutos se trataban como esperas indefinidas.

## Véase también

`epoll_create(2)`, `epoll_ctl(2)`, `epoll(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
