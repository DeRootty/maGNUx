# F_GETSIG(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETSIG.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-108). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-108.md).

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETSIG.2const`; SHA-256 `676371bfbf2f5b7fb2bcff7dc7f48ddd1c4ce1c49b766b2134ded7a628a53eae`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 6.

## Nombre

`F_GETOWN, F_SETOWN, F_GETOWN_EX, F_SETOWN_EX, F_GETSIG, F_SETSIG` — gestión de señales

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int fcntl(int fd, F_GETOWN);
int fcntl(int fd, F_SETOWN, int arg);
```

```
#define _GNU_SOURCE
#include <fcntl.h>
```

```
int fcntl(int fd, F_GETOWN_EX, struct f_owner_ex *arg);
int fcntl(int fd, F_SETOWN_EX, const struct f_owner_ex *arg);
int fcntl(int fd, F_GETSIG);
int fcntl(int fd, F_SETSIG, int arg);
```

## Descripción

`F_GETOWN`, `F_SETOWN`, `F_GETOWN_EX`, `F_SETOWN_EX`, `F_GETSIG` y `F_SETSIG` se utilizan para gestionar las señales de disponibilidad de entrada/salida (E/S):

`F_GETOWN`

: Devuelve (como resultado de la función) el identificador de proceso o de grupo de procesos que actualmente recibe las señales `SIGIO` y `SIGURG` para los eventos del descriptor de archivo `fd`. Los identificadores de proceso se devuelven como valores positivos; los identificadores de grupo de procesos se devuelven como valores negativos (pero véase Fallos más adelante). Se ignora `arg`.

`F_SETOWN`

: Establece el identificador de proceso o de grupo de procesos que recibirá las señales `SIGIO` y `SIGURG` para los eventos del descriptor de archivo `fd`. El identificador del proceso o grupo de procesos destinatario se especifica en `arg`. Un identificador de proceso se especifica como valor positivo; un identificador de grupo de procesos se especifica como valor negativo. Lo más habitual es que el proceso llamante se especifique a sí mismo como propietario (es decir, que se especifique en `arg` el resultado de `getpid(2)`).

: Además de establecer el propietario del descriptor de archivo, también debe habilitarse la generación de señales en el descriptor de archivo. Esto se hace mediante la operación `F_SETFL(2const)` para establecer el indicador de estado de archivo `O_ASYNC` en el descriptor de archivo. Posteriormente, se envía una señal `SIGIO` cada vez que es posible realizar una entrada o salida en el descriptor de archivo. Puede utilizarse la operación `F_SETSIG` de `fcntl()` para obtener la entrega de una señal distinta de `SIGIO`.

: Enviar una señal al proceso (o grupo de procesos) propietario especificado por `F_SETOWN` está sujeto a las mismas comprobaciones de permisos que se describen en `kill(2)`, donde el proceso emisor es el que emplea `F_SETOWN` (pero véase Fallos más adelante). Si falla esta comprobación de permisos, se descarta la señal silenciosamente. **Nota:** la operación `F_SETOWN` registra las credenciales del llamante en el momento de la llamada a `fcntl()`, y son estas credenciales guardadas las que se utilizan para las comprobaciones de permisos.

: Si el descriptor de archivo `fd` hace referencia a un socket, `F_SETOWN` también selecciona el destinatario de las señales `SIGURG` que se entregan cuando llegan datos fuera de banda a ese socket. (`SIGURG` se envía en cualquier situación en la que `select(2)` indicaría que el socket presenta una «condición excepcional»).

: Lo siguiente era cierto en Linux 2.6.x hasta Linux 2.6.11 inclusive:

: Si se proporciona a `F_SETSIG` un valor distinto de cero en un proceso multihilo que se ejecuta con una biblioteca de hilos que admite grupos de hilos (por ejemplo, NPTL), un valor positivo dado a `F_SETOWN` tiene un significado diferente: en lugar de ser un identificador de proceso que identifica un proceso entero, es un identificador de hilo que identifica un hilo específico dentro de un proceso. Por tanto, puede ser necesario pasar a `F_SETOWN` el resultado de `gettid(2)` en lugar de `getpid(2)` para obtener resultados adecuados cuando se utiliza `F_SETSIG`. (En las implementaciones actuales de hilos de Linux, el identificador del hilo principal coincide con su identificador de proceso. Esto significa que un programa de un solo hilo puede usar indistintamente `gettid(2)` o `getpid(2)` en este escenario). Nótese, sin embargo, que las afirmaciones de este párrafo no son aplicables a la señal `SIGURG` generada por datos fuera de banda en un socket: esta señal siempre se envía a un proceso o a un grupo de procesos, según el valor proporcionado a `F_SETOWN`.

: El comportamiento anterior se eliminó accidentalmente en Linux 2.6.12 y no se restaurará. A partir de Linux 2.6.32, úsese `F_SETOWN_EX` para dirigir las señales `SIGIO` y `SIGURG` a un hilo concreto.

`F_GETOWN_EX`

: Devuelve la configuración actual del propietario del descriptor de archivo, definida mediante una operación `F_SETOWN_EX` previa. La información se devuelve en la estructura a la que apunta `arg`, que tiene la siguiente forma:

```
struct f_owner_ex {

    int   type;

    pid_t pid;
};
    
```

: El campo `type` tendrá uno de los valores `F_OWNER_TID`, `F_OWNER_PID` o `F_OWNER_PGRP`. El campo `pid` es un entero positivo que representa un identificador de hilo, de proceso o de grupo de procesos. Véase `F_SETOWN_EX` para más detalles.

`F_SETOWN_EX`

: Esta operación realiza una tarea similar a `F_SETOWN`. Permite al llamante dirigir las señales de disponibilidad de E/S a un hilo, proceso o grupo de procesos concreto. El llamante especifica el destinatario de las señales mediante `arg`, que es un puntero a una estructura `f_owner_ex`. El campo `type` tiene uno de los siguientes valores, que definen cómo se interpreta `pid`:

`F_OWNER_TID`

: Envía la señal al hilo cuyo identificador (el valor devuelto por una llamada a `clone(2)` o `gettid(2)`) se especifica en `pid`.

`F_OWNER_PID`

: Envía la señal al proceso cuyo identificador se especifica en `pid`.

`F_OWNER_PGRP`

: Envía la señal al grupo de procesos cuyo identificador se especifica en `pid`. (Nótese que, a diferencia de `F_SETOWN`, aquí el identificador del grupo de procesos se especifica como valor positivo).

`F_GETSIG`

: Devuelve (como resultado de la función) la señal enviada cuando es posible realizar una entrada o salida. Un valor de cero significa que se envía `SIGIO`. Cualquier otro valor (incluido `SIGIO`) es la señal que se envía en su lugar; en este caso, el manejador de señales dispone de información adicional si se instaló con `SA_SIGINFO`. Se ignora `arg`.

`F_SETSIG`

: Establece la señal que se envía cuando es posible realizar una entrada o salida al valor dado en `arg`. Un valor de cero significa que debe enviarse la señal predeterminada `SIGIO`. Cualquier otro valor (incluido `SIGIO`) es la señal que debe enviarse en su lugar; en este caso, el manejador de señales dispone de información adicional si se instaló con `SA_SIGINFO`.

: Al utilizar `F_SETSIG` con un valor distinto de cero y establecer `SA_SIGINFO` para el manejador de señales (véase `sigaction(2)`), se pasa información adicional sobre los eventos de E/S al manejador mediante una estructura `siginfo_t`. Si el campo `si_code` indica que el origen es `SI_SIGIO`, el campo `si_fd` proporciona el descriptor de archivo asociado al evento. De lo contrario, no hay indicación de qué descriptores de archivo tienen eventos pendientes, y deben utilizarse los mecanismos habituales (`select(2)`, `poll(2)`, `read(2)` con `O_NONBLOCK` establecido, etc.) para determinar qué descriptores de archivo están disponibles para E/S.

: Nótese que el descriptor de archivo proporcionado en `si_fd` es el que se especificó durante la operación `F_SETSIG`. Esto puede dar lugar a un caso límite poco habitual. Si se duplica el descriptor de archivo (`dup(2)` o similar) y se cierra el descriptor de archivo original, se seguirán generando eventos de E/S, pero el campo `si_fd` contendrá el número del descriptor de archivo que ya se ha cerrado.

: Al seleccionar una señal de tiempo real (valor >= `SIGRTMIN`), pueden ponerse en cola varios eventos de E/S utilizando el mismo número de señal. (La posibilidad de ponerlas en cola depende de la memoria disponible). Se dispone de información adicional si se establece `SA_SIGINFO` para el manejador de señales, como se ha indicado anteriormente.

: Nótese que Linux impone un límite al número de señales de tiempo real que pueden ponerse en cola para un proceso (véase `getrlimit(2)` y `signal(7)`); si se alcanza este límite, el núcleo vuelve a entregar `SIGIO`, y esta señal se entrega al proceso entero en lugar de a un hilo específico.

Mediante estos mecanismos, un programa puede implementar E/S totalmente asíncrona sin utilizar `select(2)` ni `poll(2)` la mayor parte del tiempo.

El uso de `O_ASYNC` es específico de BSD y Linux. El único uso de `F_GETOWN` y `F_SETOWN` especificado en POSIX.1 es en combinación con el uso de la señal `SIGURG` sobre sockets. (POSIX no especifica la señal `SIGIO`). `F_GETOWN_EX`, `F_SETOWN_EX`, `F_GETSIG` y `F_SETSIG` son específicos de Linux. POSIX dispone de E/S asíncrona y de la estructura `aio_sigevent` para conseguir efectos similares; también están disponibles en Linux como parte de la biblioteca C de GNU (glibc).

## Valor de retorno

Véase `fcntl(2)`.

`F_GETOWN`

: Valor del propietario del descriptor de archivo.

`F_GETSIG`

: Valor de la señal enviada cuando es posible leer o escribir, o cero para el comportamiento tradicional de `SIGIO`.

`F_SETOWN`

`F_GETOWN_EX`

`F_SETOWN_EX`

`F_SETSIG`

: Cero.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Véase `fcntl(2)`.

`EINVAL`

: `op` es `F_SETSIG` y `arg` no es un número de señal admitido.

## Estándares

`F_GETOWN`

`F_SETOWN`

`F_GETOWN_EX`

`F_SETOWN_EX`

: POSIX.1-2024.

`F_GETSIG`

`F_SETSIG`

: Linux. (Defínase la macro `_GNU_SOURCE` para obtener estas definiciones).

## Historia

`F_GETOWN`

`F_SETOWN`

: POSIX.1-2001. (Para obtener sus definiciones, defínase `_XOPEN_SOURCE` con el valor 500 o superior, o `_POSIX_C_SOURCE` con el valor 200809L o superior).

`F_GETOWN_EX`

`F_SETOWN_EX`

: POSIX.1-2024. Linux 2.6.32.

`F_GETSIG`

`F_SETSIG`

: Linux.

## Fallos

### `F_GETOWN`

Una limitación de las convenciones de llamadas al sistema de Linux en algunas arquitecturas (especialmente i386) significa que, si un identificador de grupo de procesos (negativo) que debe devolver `F_GETOWN` cae en el intervalo de -1 a -4095, glibc interpreta erróneamente el valor devuelto como un error en la llamada al sistema; es decir, el valor de retorno de `fcntl()` será -1 y `errno` contendrá el identificador (positivo) del grupo de procesos. La operación `F_GETOWN_EX`, específica de Linux, evita este problema. Desde glibc 2.11, glibc hace invisible el problema de `F_GETOWN` del núcleo implementando `F_GETOWN` mediante `F_GETOWN_EX`.

### `F_SETOWN`

En Linux 2.4 y anteriores, hay un fallo que puede producirse cuando un proceso sin privilegios utiliza `F_SETOWN` para especificar como propietario de un descriptor de archivo de socket un proceso (o grupo de procesos) distinto del llamante. En este caso, `fcntl()` puede devolver -1 con `errno` establecido a `EPERM`, incluso cuando el proceso (o grupo de procesos) propietario es uno al que el llamante tiene permiso para enviar señales. A pesar de este retorno de error, se establece el propietario del descriptor de archivo y se enviarán señales al propietario.

## Véase también

`fcntl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
