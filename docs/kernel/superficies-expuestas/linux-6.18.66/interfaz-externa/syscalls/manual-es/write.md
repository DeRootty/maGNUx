# write(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/write.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/write.2`; SHA-256 `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`write` - escribir a un descriptor de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
ssize_t write(size_t count;
              int fd, const void buf[count], size_t count);
```

## Descripción

`write()` escribe hasta `count` bytes desde el buffer comenzando a `buf` al archivo referido por el descriptor de fichero `fd`.

El número de bytes escrito puede ser inferior a `count` si, por ejemplo, no hay espacio suficiente en el medio físico subyacente, o se encuentra el límite de recursos `RLIMIT_FSIZE` (ver `setrlimit(2)`), o la llamada fue interrumpida por un manipulador de señal después de haber escrito menos que `count` bytes. (Ver también `pipe(7)`.)

Para un archivo de búsqueda (es decir, uno a el que se puede aplicar `lseek(2)`, por ejemplo, un archivo regular) la escritura tiene lugar en el offset del archivo, y el offset del archivo se incrementa por el número de bytes realmente escrito. Si el archivo fue `open(2)`ed con `O_APPEND`, el offset del archivo se establece primero al final del archivo antes de escribir. El ajuste del desplazamiento del archivo y la operación de escritura se realizan como un paso atómico.

`POSIX` requiere que un `read(2)` que puede ser probado para ocurrir después de que un `write()` ha devuelto devolverá los nuevos datos. Tenga en cuenta que no todos los sistemas de archivos son `POSIX` conformando.

Según `POSIX.1`, si `count` es mayor que `SSIZE_MAX`, el resultado es definido por la implementación; véase `NOTES` para el límite superior en Linux.

## Valor de retorno

En caso de éxito, se devuelve el número de bytes escritos. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

Note que un éxito `write()` puede transferir menos de lo que `count` bytes. Tales escritos parciales pueden ocurrir por varias razones; por ejemplo, porque no había espacio suficiente en el dispositivo del disco para escribir todos los bytes solicitados, o porque un bloque `write()` a socket, tubería, o similar fue interrumpido por un manipulador de señal después de que había transferido algunos, pero antes de que hubiera transferido todos los bytes solicitados. En caso de una escritura parcial, el llamante puede hacer otro `write()` llamar para transferir los bytes restantes. La llamada posterior transferirá bytes adicionales o puede resultar en un error (por ejemplo, si el disco está ahora lleno).

Si `count` es cero y `fd` se refiere a un archivo regular, entonces `write()` puede devolver un estado de fallo si uno de los errores a continuación se detecta. Si no se detectan errores, o no se realiza la detección de errores, 0 se devuelve sin causar ningún otro efecto. Si `count` es cero y `fd` se refiere a un archivo que no sea un archivo regular, los resultados no se especifican.

## Errores

`EAGAIN`

: El descriptor de archivos `fd` se refiere a un archivo que no sea socket y ha sido marcado como no bloque (`O_NONBLOCK`), y el escrito bloquearía. Ver `open(2)` para más detalles sobre el indicador `O_NONBLOCK`.

`EAGAIN` o `EWOULDBLOCK`

: El descriptor `fd` se refiere a un socket marcado como no bloqueante (`O_NONBLOCK`) y la escritura se bloquearía. `POSIX.1`-2001 permite devolver cualquiera de los dos errores para este caso y no exige que las dos constantes tengan el mismo valor, por lo que una aplicación portable debe comprobar ambas posibilidades.

`EBADF`

: `fd` no es un descriptor de archivos válido o no está abierto para escribir.

`EDESTADDRREQ`

: `fd` se refiere a un datagram socket para el cual no se ha establecido una dirección de pares utilizando `connect(2)`.

`EDQUOT`

: Se ha agotado la cuota de bloques de disco del usuario en el sistema de archivos que contiene el archivo a que se refiere `fd`.

`EFAULT`

: `buf` está fuera de su espacio de dirección accesible.

`EFBIG`

: Se intentó escribir un archivo que supere el tamaño máximo de archivo definido por la implementación o el límite de tamaño de archivo del proceso, o escribir en una posición más allá del máximo permitido offset.

`EINTR`

: La llamada fue interrumpida por una señal antes de que se redactaran datos; véase `signal(7)`.

`EINVAL`

: `fd` se adjunta a un objeto que no es adecuado para escribir; o el archivo fue abierto con el indicador `O_DIRECT`, y o la dirección especificada en `buf`, el valor especificado en `count`, o el offset del archivo no está alineado adecuadamente.

`EIO`

: Se produjo un error de I/O de bajo nivel al modificar el inodo. Este error puede relacionarse con el reverso de datos escritos por un anterior `write()`, que puede haber sido emitido a un descriptor de archivos diferente en el mismo archivo. Desde Linux 4.13, errores de la devolución de cuentas vienen con una promesa de que pueden ser reportados por posterior. `write()` solicitudes, y serán comunicadas por un `fsync(2)` (ya sea o no que también fueron reportados por `write()`). Una causa alternativa de `EIO` en sistemas de archivos en red es cuando se había sacado un candado de asesoramiento en el descriptor de archivos y este bloqueo se ha perdido. Vea la sección de bloqueos perdidos de `fcntl(2)` para más detalles.

`ENOSPC`

: El dispositivo que contiene el archivo a que se refiere `fd` no tiene espacio para los datos.

`EPERM`

: La operación fue prevenida por un sello de archivo; véase `fcntl(2)`.

`EPIPE`

: `fd` está conectado a una tubería o socket cuyo extremo de lectura está cerrado. Cuando esto sucede el proceso de escritura también recibirá una señal `SIGPIPE`. (Así, el valor de retorno de escritura se ve sólo si el programa atrapa, bloquea o ignora esta señal.)

Pueden ocurrir otros errores, dependiendo del objeto conectado a `fd`.

## Estándares

`POSIX.1`-2024.

## Historia

SVr4, 4.3BSD, `POSIX.1`-2001.

Bajo SVr4 se puede interrumpir un escrito y devolver `EINTR` en cualquier punto, no sólo antes de que se escriban datos.

## Notas

Un retorno exitoso de `write()` no garantiza que los datos se hayan comprometido a disco. En algunos sistemas de archivos, incluyendo `NFS`, no garantiza que el espacio haya sido reservado con éxito para los datos. En este caso, algunos errores podrían retrasarse hasta un futuro `write()`, `fsync(2)`, o incluso `close(2)`. La única manera de estar seguro es llamar `fsync(2)` después de que hayas escrito todos tus datos.

Si un `write()` es interrumpido por un manipulador de señal antes de que se escriban los bytes, entonces la llamada falla con el error `EINTR`; si se interrumpe después de que al menos un byte haya sido escrito, la llamada tiene éxito y devuelve el número de bytes escrito.

En Linux, `write()` (y llamadas similares) transfiere como máximo `0x7ffff000` (2.147.479.552) bytes, y devuelve el número de bytes realmente transferidos. (Esto vale para sistemas tanto de 32 como de 64 bits.)

Un valor de retorno de error al realizar `write()` utilizando la I/O directa no significa que todo el escrito ha fallado. Los datos parciales pueden ser escritos y los datos en el desplazamiento del archivo en el que se intentó la `write()` deben considerarse inconsistentes.

## Fallos

Según `POSIX.1`-2008/SUSv4 Section `XSI` 2.9.7 ("Interacciones de lectura con operaciones de archivos regulares"):

Todas las funciones siguientes serán atómicas respecto de los efectos especificados en `POSIX.1`-2008 cuando se ejecuten en archivos regulares o enlaces simbólicos: ...

Entre las API enumeradas a continuación están `write()` y `writev(2)`. Entre los efectos que deberían ser atómicos entre hilos (y procesos) figuran las actualizaciones del desplazamiento de archivo. Sin embargo, antes de Linux 3.14 no era así: si dos procesos que comparten una descripción de archivo abierto (véase `open(2)`) realizan simultáneamente `write()` (o `writev(2)`), sus operaciones de E/S no eran atómicas respecto a la actualización del desplazamiento del archivo, por lo que los bloques de datos escritos por ambos procesos podían solaparse incorrectamente. El problema se corrigió en Linux 3.14.

## Véase también

`close(2)`, `fcntl(2)`, `fsync(2)`, `ioctl(2)`, `lseek(2)`, `open(2)`, `pwrite(2)`, `read(2)`, `select(2)`, `writev(2)`, `fwrite(3)`
