# F_GETLEASE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETLEASE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETLEASE.2const`; SHA-256 `3b32f2e044f1afff6824082f7bb2f090809e8488ad6f634ab66dbba1ac5b32b0`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`F_GETLEASE, F_SETLEASE` - arrendamientos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE
#include <fcntl.h>
```

```
int fcntl(int fd, F_SETLEASE, int arg);
int fcntl(int fd, F_GETLEASE);
```

## Descripción

`F_SETLEASE` y `F_GETLEASE` se utilizan para establecer un nuevo contrato de arrendamiento, y recuperar el contrato de arrendamiento actual, en la descripción de archivo abierta a la que se refiere el descriptor de archivo `fd`. Un contrato de arrendamiento de archivos proporciona un mecanismo por el cual el proceso de mantenimiento del contrato (el "portero de arrendamiento") es notificado (a través de la entrega de una señal) cuando un proceso (el "comparador de salida") intenta `open(2)` o `truncate(2)` el archivo referido por el archivo.

`F_SETLEASE`

: Establecer o eliminar un contrato de arrendamiento de archivos según cuál de los siguientes valores se especifica en el entero `arg`:

`F_RDLCK`

: Establezca un contrato de arrendamiento de lectura. Esto hará que el proceso invocante sea notificado cuando el archivo se abra para escribir o se trunque. Un contrato de arrendamiento de lectura se puede colocar sólo en un descriptor de archivos que se abre sólo lectura.

`F_WRLCK`

: Establezca un contrato de arrendamiento de escritura. Esto hará que el callador sea notificado cuando el archivo se abra para la lectura o escritura o se trunque. Un contrato de arrendamiento de escritura puede ser colocado en un archivo sólo si no hay otros descriptores de archivo abierto para el archivo.

`F_UNLCK`

: Retire nuestro contrato de arrendamiento del archivo.

Los leas están asociados con una descripción de archivo abierta (véase `open(2)`). Esto significa que los descriptores de archivos duplicados (creados por, por ejemplo, `fork(2)` o `dup(2)`) se refieren al mismo contrato de arrendamiento, y este contrato puede ser modificado o liberado utilizando cualquiera de estos descriptores. Además, el contrato de arrendamiento es liberado por una operación explícita `F_UNLCK` en cualquiera de estos descriptores de archivos duplicados, o cuando todos cerrados

Los leas pueden ser sacados sólo en archivos regulares. Un proceso no privatizado puede llevar a cabo un contrato de arrendamiento sólo en un archivo cuyo `UID` (propista) coincide con el sistema de archivos `UID` del proceso. Un proceso con la capacidad `CAP_LEASE` puede llevar a cabo los arrendamientos en archivos arbitrarios.

`F_GETLEASE`

: Indica qué tipo de arrendamiento se asocia con el descriptor de archivos `fd` devolviendo `F_RDLCK`, `F_WRLCK`, o `F_UNLCK`, indicando, respectivamente, un contrato de arrendamiento de lectura, un contrato de arrendamiento de escritura o un contrato de arrendamiento. `arg` es ignorado.

Cuando un proceso (el "comparador de salida") realiza un `open(2)` o `truncate(2)` que conflictos con un contrato de arrendamiento establecido a través de `F_SETLEASE`, la llamada al sistema es bloqueada por el núcleo y el kernel notifica al arrendatario enviando una señal (`SIGIO` por defecto). El titular del contrato debe responder a la recepción de esta señal haciendo cualquier limpieza que sea necesaria en preparación para el archivo para ser accedido por otro proceso (por ejemplo, de caffer down Se retira un contrato de arrendamiento mediante la operación `F_SETLEASE` especificando `arg` como `F_UNLCK`. Si el titular del contrato de arrendamiento tiene actualmente un contrato de arrendamiento de escritura en el archivo, y el rompe-arrendado está abriendo el archivo para la lectura, entonces es suficiente para que el arrendatario reduzca el contrato a un arrendamiento de lectura. Esto se hace mediante la realización de una operación `F_SETLEASE` especificando `arg` como `F_RDLCK`.

Si el titular del contrato de arrendamiento no consigue rebajar o eliminar el contrato de arrendamiento dentro del número de segundos especificados en `/proc/sys/fs/lease-break-time`, el kernel elimina o rebaja por la fuerza el contrato de arrendamiento del titular.

Una vez iniciado un contrato de arrendamiento, `F_GETLEASE` devuelve el tipo de arrendamiento objetivo (ya sea `F_RDLCK` o `F_UNLCK`, dependiendo de lo que sería compatible con el rompe-arrendado) hasta que el titular del contrato de arrendamiento reduzca o elimine el contrato de arrendamiento o el kernel lo haga por la fuerza después de que el temporizador de arrendamiento expira.

Una vez que el contrato de arrendamiento ha sido retirado o rebajado voluntariamente o por la fuerza, y asumiendo que el rompe-arrendado no ha desbloqueado su llamada al sistema, el kernel permite que la llamada al sistema del arrendatario siga adelante.

Si el interruptor de arrendamiento bloqueado `open(2)` o `truncate(2)` es interrumpido por un manipulador de señal, entonces la llamada al sistema falla con el error `EINTR`, pero los otros pasos todavía ocurren como se describe anteriormente. Si el interruptor de arrendamiento es asesinado por una señal mientras bloqueado en `open(2)` o `truncate(2)`, entonces los otros pasos todavía ocurren como se describe anteriormente. Si el rompeordenadores especifica el indicador `O_NONBLOCK` al llamar `open(2)`, la llamada inmediatamente falla con el error `EWOULDBLOCK`, pero los otros pasos todavía ocurren como se describe anteriormente.

La señal predeterminada utilizada para notificar al titular del contrato de arrendamiento es `SIGIO`, pero esto puede cambiarse utilizando la operación `F_SETSIG` a `fcntl()`. Si se realiza una operación `F_SETSIG` (incluso una especificación `SIGIO`), y el manejador de señal se establece utilizando `SA_SIGINFO`, entonces el manejador recibirá una estructura `siginfo_t` como su segundo argumento, y el campo `si_fd` de este argumento mantendrá el descriptor de archivo alquilado del archivo de acceso (Esto es útil si el callador tiene arrendamientos contra múltiples archivos.)

## Valor de retorno

`F_GETLEASE`

: Tipo de arrendamiento mantenido en el descriptor de archivos.

`F_SETLEASE`

: Cero.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Vea `fcntl(2)`.

Estas operaciones también pueden fallar con los siguientes códigos de error:

`EAGAIN`

: La operación está prohibida porque el archivo está abierto de una manera que entrañe conflictos con el contrato de arrendamiento solicitado.

`EINVAL`

: La operación está prohibida porque el sistema de archivos subyacente no admite arrendamientos, o porque `fd` no representa un archivo regular.

## Estándares

Linux.

## Historia

Linux 2.4.

## Véase también

`fcntl(2)`
