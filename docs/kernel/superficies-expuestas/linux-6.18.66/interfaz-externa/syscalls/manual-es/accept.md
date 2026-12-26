# accept(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/accept.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-040.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/accept.2`; SHA-256 `3d139d1c47692d99278f7d206001bb6da4d0b9b5814a32be3dc143f10eaf8f42`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 4.

## Nombre

`accept, accept4` - aceptar una conexión en un socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int accept(int sockfd, struct sockaddr *_Nullable restrict addr,
           socklen_t *_Nullable restrict addrlen);
```

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <sys/socket.h>
```

```
int accept4(int sockfd, struct sockaddr *_Nullable restrict addr,
           socklen_t *_Nullable restrict addrlen, int flags);
```

## Descripción

La llamada al sistema `accept()` se utiliza con sockets orientados a conexión (`SOCK_STREAM`, `SOCK_SEQPACKET`). Extrae la primera solicitud de la cola de conexiones pendientes del socket de escucha `sockfd`, crea un nuevo socket conectado y devuelve un nuevo descriptor de fichero que hace referencia a este último. El socket recién creado no está en estado de escucha. La llamada deja intacto el socket original `sockfd`.

El argumento `sockfd` identifica un socket creado mediante `socket(2)`, vinculado a una dirección local con `bind(2)` y puesto a la escucha de conexiones mediante `listen(2)`.

El argumento `addr` apunta a una estructura `sockaddr`. En ella se escribe la dirección del socket del otro extremo tal como la conoce la capa de comunicaciones. La familia de direcciones del socket determina el formato exacto de la dirección devuelta en `addr` (véanse `socket(2)` y las páginas de manual de los protocolos correspondientes). Si `addr` es `NULL`, no se rellena ninguna estructura. En ese caso `addrlen` no se utiliza y también debería ser `NULL`.

`addrlen` es un argumento de entrada y salida. El invocante debe inicializar el valor al que apunta con el tamaño en bytes de la estructura indicada por `addr`. Al regresar de la llamada, ese valor será el tamaño real de la dirección del otro extremo.

Si el búfer proporcionado es demasiado pequeño, la dirección devuelta se trunca. En tal caso, el valor devuelto a través de `addrlen` será mayor que el suministrado al llamar.

Si la cola está vacía y el socket no está marcado como no bloqueante, `accept()` bloquea al invocante hasta que haya una conexión. Si el socket está en modo no bloqueante y no hay conexiones pendientes en la cola, `accept()` falla con `EAGAIN` o `EWOULDBLOCK`.

Para recibir avisos de conexiones entrantes en un socket se puede usar `select(2)`, `poll(2)` o `epoll(7)`. Un intento de conexión genera un evento de disponibilidad para lectura. Entonces se puede llamar a `accept()` para obtener un socket para esa conexión. También se puede configurar el socket para que envíe `SIGIO` cuando se produzca actividad en él. Véase `socket(7)` para más detalles.

Si `flags` vale 0, `accept4()` equivale a `accept()`. Para modificar su comportamiento se pueden combinar los siguientes valores en `flags` mediante OR bit a bit.

- `SOCK_NONBLOCK`. Activa el indicador de estado de fichero `O_NONBLOCK` en la descripción de fichero abierto (véase `open(2)`) a la que hace referencia el nuevo descriptor. Así se evitan llamadas adicionales a `fcntl(2)` para conseguir el mismo efecto.
- `SOCK_CLOEXEC`. Activa en el nuevo descriptor el indicador de cierre al ejecutar un nuevo programa (`FD_CLOEXEC`). Véase la descripción de `O_CLOEXEC` en `open(2)` para conocer su utilidad.

## Valor de retorno

En caso de éxito, ambas llamadas devuelven un descriptor de fichero para el socket aceptado (un entero no negativo). En caso de error, devuelven -1, establecen `errno` para indicar el error y dejan `addrlen` sin cambios.

### Tratamiento de errores

En Linux, `accept()` y `accept4()` comunican los errores de red que ya estaban pendientes en el nuevo socket como códigos de error de la propia llamada de aceptación. Este comportamiento difiere del de otras implementaciones de sockets BSD. Para funcionar de forma fiable, la aplicación debería detectar tras `accept()` los errores de red definidos para el protocolo y tratarlos como `EAGAIN`, reintentando la operación. En TCP/IP son `ENETDOWN`, `EPROTO`, `ENOPROTOOPT`, `EHOSTDOWN`, `ENONET`, `EHOSTUNREACH`, `EOPNOTSUPP` y `ENETUNREACH`.

## Errores

- `EAGAIN` o `EWOULDBLOCK`. El socket está en modo no bloqueante y no hay conexiones que aceptar. POSIX.1-2001 y POSIX.1-2008 permiten devolver cualquiera de los dos errores y no exigen que ambas constantes tengan el mismo valor. Una aplicación portable debería comprobar ambas posibilidades.
- `EBADF`. `sockfd` no es un descriptor de fichero abierto.
- `ECONNABORTED`. Se ha abortado una conexión.
- `EFAULT`. `addr` no apunta a una zona del espacio de direcciones de usuario en la que se pueda escribir.
- `EINTR`. Una señal capturada antes de que llegase una conexión válida interrumpió la llamada al sistema. Véase `signal(7)`.
- `EINVAL`. El socket no está a la escucha de conexiones o `addrlen` tiene un valor inválido, por ejemplo, negativo.
- `EINVAL`. En `accept4()`, el valor de `flags` es inválido.
- `EMFILE`. Se ha alcanzado el límite por proceso de descriptores de fichero abiertos.
- `ENFILE`. Se ha alcanzado el límite global del sistema para el número total de ficheros abiertos.
- `ENOBUFS` o `ENOMEM`. No hay suficiente memoria libre. A menudo esto indica que la asignación está restringida por los límites de los búferes de los sockets y no por la memoria del sistema.
- `ENOTSOCK`. El descriptor `sockfd` no hace referencia a un socket.
- `EOPNOTSUPP`. El socket indicado no es de tipo `SOCK_STREAM`.
- `EPERM`. Las reglas del cortafuegos prohíben la conexión.
- `EPROTO`. Error de protocolo.

También pueden devolverse los errores de red definidos por el protocolo para el nuevo socket. Distintas versiones del núcleo Linux pueden devolver otros errores como `ENOSR`, `ESOCKTNOSUPPORT`, `EPROTONOSUPPORT` o `ETIMEDOUT`. Durante una traza puede observarse el valor `ERESTARTSYS`.

## Versiones

En Linux, el nuevo socket que devuelve `accept()` no hereda del socket de escucha los indicadores de estado de fichero como `O_NONBLOCK` y `O_ASYNC`. Este comportamiento difiere del de la implementación canónica de sockets BSD. Los programas portables deberían evitar suposiciones sobre si se heredan o no estos indicadores y establecer siempre de forma explícita todos los que necesiten en el socket devuelto por `accept()`.

## Estándares

`POSIX.1`-2024.

## Historia

`accept()`

: `POSIX.1`-2001, SVr4, 4.4BSD (`accept()` apareció por primera vez en 4.2BSD).

`accept4()`

: `POSIX.1`-2024. Linux 2.6.28, glibc 2.10.

## Notas

Tras recibir `SIGIO` o un evento de disponibilidad para lectura de `select(2)`, `poll(2)` o `epoll(7)`, puede que ya no quede ninguna conexión pendiente. Un error de red asíncrono u otro hilo podrían haberla retirado de la cola antes de la llamada a `accept()`. En ese caso, la llamada se bloqueará hasta que llegue la siguiente conexión. Para garantizar que `accept()` nunca se bloquee, el socket `sockfd` que se pasa a la llamada debe tener activado `O_NONBLOCK` (véase `socket(7)`).

En ciertos protocolos que requieren confirmación explícita, como DECnet, puede entenderse que `accept()` se limita a extraer de la cola la siguiente solicitud de conexión sin confirmarla. Una lectura o escritura ordinaria sobre el nuevo descriptor puede implicar la confirmación y el cierre del nuevo socket puede implicar el rechazo. Actualmente, solo DECnet tiene esta semántica en Linux.

### El tipo `socklen_t`

En la implementación original de sockets BSD y en otros sistemas antiguos, el tercer argumento de `accept()` se declaraba como `int *`. Un borrador de POSIX.1g propuso cambiarlo a `size_t *`. Las normas POSIX posteriores y glibc 2.x utilizan `socklen_t *`.

## Ejemplos

Vea `bind(2)`.

## Véase también

`bind(2)`, `connect(2)`, `listen(2)`, `select(2)`, `socket(2)`, `socket(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
