# F_GETSIG(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETSIG.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETSIG.2const`; SHA-256 `676371bfbf2f5b7fb2bcff7dc7f48ddd1c4ce1c49b766b2134ded7a628a53eae`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 6.

## Nombre

`F_GETOWN, F_SETOWN, F_GETOWN_EX, F_SETOWN_EX, F_GETSIG, F_SETSIG` - Gestión de señales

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

`F_GETOWN`, `F_SETOWN`, `F_GETOWN_EX`, `F_SETOWN_EX`, `F_GETSIG`, y `F_SETSIG` son utilizados para gestionar las señales de disponibilidad de I/O:

`F_GETOWN`

: Retorno (como resultado de la función) el ID del grupo de proceso o ID del proceso que actualmente recibe `SIGIO` y `SIGURG` señales para eventos en el descriptor de archivos `fd`. Los IDs del proceso se devuelven como valores positivos; los IDs del grupo de proceso se devuelven como valores negativos (pero ver `BUGS` abajo). `arg` es ignorado.

`F_SETOWN`

: Establecer el ID del grupo de proceso o ID del grupo de proceso que recibirá `SIGIO` y `SIGURG` señales para eventos en el descriptor del archivo `fd`. El ID del grupo de proceso o proceso se especifica en `arg`. Se especifica un ID de proceso como valor positivo; un ID del grupo de proceso se especifica como un valor negativo. Más comúnmente, el proceso invocante se especifica como el propietario (es decir, `arg` se especifica como `getpid(2)`).

: Además de configurar el propietario del descriptor de archivos, también se debe habilitar la generación de señales en el descriptor de archivos. Esto se hace utilizando la operación `F_SETFL(2const)` para establecer el indicador de estado de archivo `O_ASYNC` en el descriptor de archivos. Posteriormente, se envía una señal `SIGIO` cuando la entrada o salida se hace posible en el descriptor de archivos. La operación `fcntl()` `F_SETSIG` se puede utilizar para obtener la entrega de una señal diferente a `SIGIO`.

: Enviar una señal al proceso del propietario (grupo) especificado por `F_SETOWN` está sujeto a los mismos permisos de verificación que se describen para `kill(2)`, donde el proceso de envío es el que emplea `F_SETOWN` (pero veamos) `BUGS` abajo). Si este cheque de permiso falla, entonces la señal se descarta silenciosamente. `Note`: El `F_SETOWN` la operación registra las credenciales del callador en el momento de la `fcntl()` Llamada, y son estas credenciales guardadas que se utilizan para los cheques de permiso.

: Si el descriptor de archivos `fd` se refiere a socket, `F_SETOWN` también selecciona el destinatario de `SIGURG` señales que se entregan cuando los datos de banda llegan a esa socket. (`SIGURG` se envía en cualquier situación donde `select(2)` reportaría el socket como una "condición excepcional".)

: Lo siguiente fue cierto en Linux 2.6.x hasta e incluyendo Linux 2.6.11:

: Si se da un valor no cero `F_SETSIG` en un proceso multitelecho que funciona con una biblioteca de hilo que soporta grupos de hilos (por ejemplo, `NPTL`), entonces un valor positivo dado a `F_SETOWN` tiene un significado diferente: en lugar de ser un ID de proceso que identifica todo un proceso, es un ID de hilo que identifica un hilo específico dentro de un proceso. `F_SETOWN` el resultado de `gettid(2)` en lugar de `getpid(2)` para obtener resultados sensibles cuando `F_SETSIG` se usa. (En las implementaciones actuales de hilo de Linux, la identificación de hilo principal es la misma que su ID de proceso. Esto significa que un programa de un solo hilo puede utilizar igualmente `gettid(2)` o `getpid(2)` en este escenario.) No obstante, que las declaraciones en este párrafo no se aplican a la `SIGURG` señal generada para datos fuera de banda en un socket: esta señal siempre se envía a un proceso o a un grupo de proceso, dependiendo del valor dado a `F_SETOWN`.

: El comportamiento anterior fue lanzado accidentalmente en Linux 2.6.12, y no será restaurado. Desde Linux 2.6.32 en adelante, utilice `F_SETOWN_EX` para apuntar a `SIGIO` y `SIGURG` señales a un hilo particular.

`F_GETOWN_EX`

: Devuelve la configuración actual del propietario del archivo descriptor definida por una operación anterior `F_SETOWN_EX`. La información se devuelve en la estructura señalada por `arg`, que tiene el siguiente formulario:

:

```
struct f_owner_ex {

    int   type;

    pid_t pid;
};
    
```

: El `type` campo tendrá uno de los valores `F_OWNER_TID`, `F_OWNER_PID`, o `F_OWNER_PGRP`. El `pid` campo es un entero positivo que representa un ID de hilo, ID de proceso o ID de grupo de proceso. `F_SETOWN_EX` para más detalles.

`F_SETOWN_EX`

: Esta operación realiza una tarea similar a `F_SETOWN`. Permite al callador dirigir señales de disponibilidad I/O a un grupo de hilos, procesos o procesos específicos. El callador especifica el objetivo de las señales a través de `arg`, que es un puntero a una estructura `f_owner_ex`. El campo `type` tiene uno de los siguientes valores, que definen cómo se interpreta `pid`:

`F_OWNER_TID`

: Envíe la señal al hilo cuyo ID de hilo (el valor de retorno por una llamada a `clone(2)` o `gettid(2)`) se especifica en `pid`.

`F_OWNER_PID`

: Enviar la señal al proceso cuyo ID se especifica en `pid`.

`F_OWNER_PGRP`

: Envíe la señal al grupo de proceso cuyo ID se especifica en `pid`. (Nota que, a diferencia de `F_SETOWN`, se especifica un ID de grupo de proceso como valor positivo aquí.)

`F_GETSIG`

: Regresar (como resultado de la función) la señal enviada cuando la entrada o salida se hace posible. Se envía un valor de cero medios `SIGIO`. Cualquier otro valor (incluyendo `SIGIO`) es la señal enviada en su lugar, y en este caso se puede obtener información adicional al controlador de señal si se instala con `SA_SIGINFO`. `arg` es ignorado.

`F_SETSIG`

: Establecer la señal enviada cuando la entrada o salida se hace posible al valor dado en `arg`. Un valor de cero medios para enviar la señal por defecto `SIGIO`. Cualquier otro valor (incluyendo `SIGIO`) es la señal para enviar en su lugar, y en este caso hay información adicional disponible para el controlador de señal si se instala con `SA_SIGINFO`.

: Al utilizar `F_SETSIG` con un valor no cero, y establecer `SA_SIGINFO` para el manipulador de señal (ver `sigaction(2)`), se transmite información adicional sobre eventos I/O al manejador en una estructura `siginfo_t`. Si el campo `si_code` indica la fuente es `SI_SIGIO`, el campo `si_fd` da el descriptor de archivos asociado al evento. De lo contrario, no hay indicación de qué descriptores de archivos están pendientes, y debe utilizar los mecanismos habituales (`select(2)`, `poll(2)`, `read(2)` con `O_NONBLOCK` set etc.) para determinar qué descriptores de archivos están disponibles para I/O.

: Tenga en cuenta que el descriptor de archivo proporcionado en `si_fd` es el que se especificó durante la operación `F_SETSIG`. Esto puede llevar a un caso de esquina inusual. Si el descriptor de archivo es duplicado (`dup(2)` o similar), y el descriptor de archivos original está cerrado, entonces los eventos I/O continuarán generando, pero el campo `si_fd` contendrá el número de la descriptor de archivo ahora cerrado.

: Al seleccionar una señal en tiempo real (valor √≥= `SIGRTMIN`), múltiples eventos I/O pueden ser consultados utilizando los mismos números de señal. (El contacto depende de la memoria disponible.) Se dispone de información adicional si `SA_SIGINFO` está establecido para el controlador de señal, como se ha indicado anteriormente.

: Tenga en cuenta que Linux impone un límite al número de señales en tiempo real que pueden ser consultadas a un proceso (véase `getrlimit(2)` y `signal(7)`) y si se alcanza este límite, el núcleo se revierte para entregar `SIGIO`, y esta señal se entrega a todo el proceso en lugar de a un hilo específico.

Utilizando estos mecanismos, un programa puede implementar I/O totalmente asincrónico sin utilizar `select(2)` o `poll(2)` la mayoría de las veces.

El uso de `O_ASYNC` es específico `BSD` y Linux. El único uso de `F_GETOWN` y `F_SETOWN` especificado en `POSIX.1` se encuentra en conjunción con el uso de la `SIGURG` señal en sockets. (`POSIX` no especifica el `SIGIO` señal.) `F_GETOWN_EX`, `F_SETOWN_EX`, `F_GETSIG`, y `F_SETSIG` son Linux-specific. `POSIX` tiene I/O asincrónico y `aio_sigevent` estructura para lograr cosas similares; también están disponibles en Linux como parte de la Biblioteca `GNU` C (glibc).

## Valor de retorno

Vea `fcntl(2)`.

`F_GETOWN`

: Valor del propietario del descriptor de archivos.

`F_GETSIG`

: El valor de la señal enviada cuando se lee o escribe se hace posible, o cero para el comportamiento tradicional `SIGIO`.

`F_SETOWN`

`F_GETOWN_EX`

`F_SETOWN_EX`

`F_SETSIG`

: Cero.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Vea `fcntl(2)`.

`EINVAL`

: `op` es `F_SETSIG` y `arg` no es un número de señal permitido.

## Estándares

`F_GETOWN`

`F_SETOWN`

`F_GETOWN_EX`

`F_SETOWN_EX`

: `POSIX.1`-2024.

`F_GETSIG`

`F_SETSIG`

: Linux. (Define el macro `_GNU_SOURCE` para obtener estas definiciones.)

## Historia

`F_GETOWN`

`F_SETOWN`

: `POSIX.1`-2001. (Para obtener sus definiciones, definir `_XOPEN_SOURCE` con el valor 500 o mayor, o `_POSIX_C_SOURCE` con el valor 200809L o mayor.)

`F_GETOWN_EX`

`F_SETOWN_EX`

: `POSIX.1`-2024. Linux 2.6.32.

`F_GETSIG`

`F_SETSIG`

: Linux.

## Fallos

### `F_GETOWN`

Una limitación del sistema Linux llama a convenciones sobre algunas arquitecturas (en particular i386) significa que si un ID de grupo de proceso (negativo) se devolverá por `F_GETOWN` cae en el rango -1 a -4095, entonces el valor de retorno es interpretado erróneamente por glibc como un error en la llamada al sistema; es decir, el valor de retorno de `fcntl()` será -1, y `errno` Contendrá el ID del grupo de proceso (positivo) específico de Linux `F_GETOWN_EX` la operación evita este problema. Desde glibc 2.11, glibc hace que el problema del núcleo `F_GETOWN` sea invisible implementando `F_GETOWN` utilizando `F_GETOWN_EX`.

### `F_SETOWN`

En Linux 2.4 y antes, hay fallos que pueden ocurrir cuando un proceso no privatizado utiliza `F_SETOWN` para especificar el propietario de un descriptor de archivos socket como un proceso (grupo) que no sea el de la llamada. En este caso, `fcntl()` puede devolver -1 con `errno` conjunto a `EPERM`, incluso cuando el proceso del propietario (grupo) es uno que el destinatario tiene permiso para enviar señales a. A pesar de este error, el propietario del descriptor de archivos está establecido, y las señales serán enviadas al propietario.

## Véase también

`fcntl(2)`
