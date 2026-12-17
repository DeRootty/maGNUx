# F_GETDELEG(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETDELEG.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETDELEG.2const`; SHA-256 `6c5f6a1dbc6c04c9dfe1dc786c28858d1f365491bab2882d14a82fd38752fccf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`F_GETDELEG, F_SETDELEG` - delegaciones

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE
#include <fcntl.h>
```

```
int fcntl(int fd, F_SETDELEG, const struct delegation *deleg);
int fcntl(int fd, F_GETDELEG, struct delegation *deleg);
```

```
struct delegation {
	__u32  d_flags;
	__u16  d_type;
	__u16  __pad;
};
```

## Descripción

`F_SETDELEG` y `F_GETDELEG` se utilizan para establecer una nueva delegación, y recuperar la delegación actual, en la descripción de archivo abierta a la que se refiere el descriptor de ficheros `fd`.

Una delegación de archivos es un mecanismo por el que el proceso de la delegación (el "portero de delegación") es notificado (a través de la entrega de una señal) cuando un proceso (el "comparador de delegada") intenta `open(2)` o `truncate(2)` el archivo a que se refiere ese descriptor de archivo, o trata de `unlink(2)` o `rename(2)` la dentry que fue originalmente abierto para el archivo.

Las delegaciones también pueden establecerse en los descriptores de archivos del directorio. Se notificará al titular de una delegación del directorio si hay un nombre de usuario, creador o eliminado dentro del directorio.

`F_SETDELEG`

: Establecer o eliminar una delegación de archivos o directorios según el valor especificado en `deleg->d_type`:

`F_RDLCK`

: Establezca una delegación de lectura, lo que hará que el proceso de convocatoria sea notificado cuando el archivo se abra por escrito, o se trunque, no se enlace o se renombre. Una delegación de lectura sólo puede ser colocada en un descriptor de archivos que se abre de forma leída.

: Si `fd` se refiere a un directorio, entonces el proceso invocante será notificado si hay cambios en los nombres de archivo dentro del directorio, o cuando el directorio en sí mismo se renombra.

`F_WRLCK`

: Establece una delegación de escritura. Se notificará al invocante cuando el archivo se abra para lectura o escritura, se trunque, se renombre o se desenlace. Solo puede establecerse una delegación de escritura cuando no hay otros descriptores de archivo abiertos para ese archivo. El archivo debe estar abierto para escritura a fin de establecer una delegación de escritura. Las delegaciones de escritura no pueden establecerse en descriptores de directorios.

`F_UNLCK`

: Quitar a nuestra delegación del expediente.

Como arrendamientos, las delegaciones están asociadas con una descripción de archivos abiertas (véase `open(2)`). Esto significa que los descriptores de archivos duplicados (creados por, por ejemplo, `fork(2)` o `dup(2)`) se refieren a la misma delegación, y esta delegación puede ser modificada o publicada usando cualquiera de estos descriptores. Además, la delegación es liberada por una operación explícita `F_UNLCK` en cualquiera de estos descriptores de archivos duplicados, o cuando todos ellos han sido cerrados.

Un proceso no privatizado puede establecer una delegación sólo en un archivo cuyo `UID` (propietario) coincida con el sistema de archivos `UID` del proceso. Un proceso con la capacidad `CAP_LEASE` puede establecer delegaciones en archivos y directorios arbitrarios.

`F_GETDELEG`

: Indica qué tipo de delegación está asociada con el descriptor de archivos `fd` estableciendo `deleg->d_type` a `F_RDLCK`, `F_WRLCK`, o `F_UNLCK`, indicando, respectivamente, una delegación de lectura, una delegación de escritura o ninguna delegación.

Cuando un proceso (el "deslegador") realiza una actividad que entra en conflicto con una delegación establecida a través de `F_SETDELEG`, la llamada al sistema está bloqueada por el núcleo y el kernel notifica al titular de la delegación enviando una señal (`SIGIO` por defecto). El titular de la delegación debe responder a la recepción de esta señal haciendo cualquier limpieza que se requiere en preparación para que el archivo sea accedido por otro proceso (por ejemplo, removiendo los búferros cachédos) Una delegación se retira realizando una operación `F_SETDELEG` que especifica `deleg->d_type` como `F_UNLCK`. Si el titular de la delegación tiene actualmente una delegación de escritura en el archivo, y el desguace de la delegación está abriendo el archivo para su lectura, entonces es suficiente para que el titular de la delegación reduzca la delegación a una delegación de lectura. Esto se hace realizando mediante una operación `F_SETDELEG` que especifica `deleg->d_type` como `F_RDLCK`.

Si el titular de la delegación no logra rebajar o eliminar la delegación dentro del número de segundos especificados en `/proc/sys/fs/lease-break-time`, el núcleo elimina o reduce por la fuerza la delegación del titular de la delegación.

Una vez iniciada la pausa de la delegación, `F_GETDELEG` devuelve el tipo de delegación objetivo en la `deleg->d_type` (ya sea `F_RDLCK` o `F_UNLCK`, dependiendo de lo que sea compatible con el interruptor de la delegación) hasta que el titular de la delegación descienda voluntariamente o elimine la delegación o el núcleo por la fuerza lo hace después de que la delegación descomponga el plazo.

Una vez que la delegación ha sido retirada o rebajada voluntaria o forzadamente, y suponiendo que el descomponedor de la delegación no haya desbloqueado su llamada al sistema, el núcleo permite que el sistema de la delegación descomponga la llamada a proceder.

Si la llamada bloqueada del sistema de la delegación rompe la voz es interrumpida por un manipulador de señal, entonces la llamada al sistema falla con el error `EINTR`, pero los otros pasos todavía se producen como se describe anteriormente. Si el interruptor de la delegación es asesinado por una señal mientras se bloquea en `open(2)` o `truncate(2)`, entonces los otros pasos todavía se producen como se describe anteriormente. Si el interruptor de la delegación especifica el `O_NONBLOCK` indicador cuando llama `open(2)`, entonces la llamada inmediatamente falla con el error `EWOULDBLOCK`, pero los otros pasos todavía ocurren como se describe anteriormente.

La señal predeterminada para notificar al titular de la delegación es `SIGIO`, pero puede cambiarse mediante `F_SETSIG(2const)`. Si se realiza una operación `F_SETSIG(2const)` (incluso especificando `SIGIO`) y el manejador de señales se establece utilizando `SA_SIGINFO`, recibe como segundo argumento una estructura `siginfo_t`, cuyo campo `si_fd` contiene el descriptor del archivo con delegación al que ha accedido otro proceso. (Esto es útil si el invocante posee delegaciones sobre varios archivos.)

## Notas

Las delegaciones fueron diseñadas para implementar las delegaciones NFSv4 (`RFC` 8881) para el servidor Linux `NFS`.

## Valor de retorno

En el éxito se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error. Una exitosa llamada `F_GETDELEG` también actualizará el campo `deleg->d_type`.

## Errores

Vea `fcntl(2)`. Estas operaciones también pueden devolver los siguientes errores:

`EAGAIN`

: El expediente se abrió de manera que entrañe conflicto con la delegación solicitada.

`EINVAL`

: El callador trató de establecer una delegación `F_WRLCK` y `fd` representa un directorio.

`EINVAL`

: `fd` no representa un archivo o directorio.

`EINVAL`

: El sistema de archivos subyacente no apoya a las delegaciones.

## Estándares

Linux, `IETF` `RFC` 8881.

## Historia

Linux 6.19.

## Véase también

`fcntl(2)``,` `F_SETLEASE(2const)`
