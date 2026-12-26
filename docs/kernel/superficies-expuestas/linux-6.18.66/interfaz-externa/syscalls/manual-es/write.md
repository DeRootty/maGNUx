# write(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/write.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/write.2`; SHA-256 `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`write` — escribir en un descriptor de archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

## Sinopsis

```
#include <unistd.h>
```

```
ssize_t write(size_t count;
              int fd, const void buf[count], size_t count);
```

## Descripción

`write()` escribe hasta `count` bytes del búfer que comienza en `buf` en el archivo al que se refiere el descriptor `fd`.

El número de bytes escritos puede ser inferior a `count` si, por ejemplo, no hay espacio suficiente en el medio físico subyacente, se alcanza el límite de recursos `RLIMIT_FSIZE` (véase `setrlimit(2)`), o un manejador de señales interrumpe la llamada después de escribir menos de `count` bytes. (Véase también `pipe(7)`).

En un archivo que permita reposicionar el desplazamiento (seek), es decir, uno al que pueda aplicarse `lseek(2)`, como un archivo regular, la escritura comienza en el desplazamiento actual del archivo y este aumenta en el número de bytes realmente escritos. Si se abrió el archivo (`open(2)`) con `O_APPEND`, primero se sitúa el desplazamiento al final del archivo antes de escribir. El ajuste del desplazamiento y la escritura constituyen una operación atómica.

POSIX exige que una llamada a `read(2)` que pueda demostrarse posterior al retorno de `write()` devuelva los datos nuevos. No todos los sistemas de archivos cumplen POSIX.

Según POSIX.1, si `count` supera `SSIZE_MAX`, el resultado depende de la implementación; véase NOTAS para el límite superior en Linux.

## Valor de retorno

En caso de éxito se devuelve el número de bytes escritos. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

Una llamada a `write()` que tenga éxito puede transferir menos de `count` bytes. Estas escrituras parciales pueden ocurrir por varios motivos; por ejemplo, por no haber espacio suficiente en el disco para escribir todos los bytes solicitados, o porque un manejador de señales haya interrumpido una llamada a `write()` bloqueada en un socket, tubería o similar después de transferir algunos, pero antes de transferir todos los bytes solicitados. En caso de escritura parcial, el invocante puede efectuar otra llamada a `write()` para transferir los bytes restantes. La llamada siguiente transferirá más bytes o podrá producir un error (por ejemplo, si ahora el disco está lleno).

Si `count` es cero y `fd` corresponde a un archivo regular, `write()` puede devolver un estado de fallo si detecta alguno de los errores siguientes. Si no se detecta ningún error o no se comprueba si existen errores, devuelve 0 sin ningún otro efecto. Si `count` es cero y `fd` corresponde a un archivo que no es regular, los resultados no están especificados.

## Errores

- `EAGAIN`: el descriptor `fd` corresponde a un archivo que no es un socket, está marcado como no bloqueante (`O_NONBLOCK`) y la escritura se bloquearía. Véase `open(2)` para más detalles sobre `O_NONBLOCK`.
- `EAGAIN` o `EWOULDBLOCK`: el descriptor `fd` corresponde a un socket marcado como no bloqueante (`O_NONBLOCK`) y la escritura se bloquearía. POSIX.1-2001 permite devolver cualquiera de estos dos errores en este caso y no exige que las constantes tengan el mismo valor, por lo que una aplicación portable debería comprobar ambas posibilidades.
- `EBADF`: `fd` no es un descriptor de archivo válido o no está abierto para escritura.
- `EDESTADDRREQ`: `fd` corresponde a un socket de datagramas para el que no se ha establecido una dirección del otro extremo mediante `connect(2)`.
- `EDQUOT`: se ha agotado la cuota de bloques de disco del usuario en el sistema de archivos que contiene el archivo al que se refiere `fd`.
- `EFAULT`: `buf` está fuera del espacio de direcciones accesible del proceso.
- `EFBIG`: se intentó escribir un archivo que supera el tamaño máximo definido por la implementación o el límite de tamaño de archivo del proceso, o se intentó escribir en una posición posterior al máximo desplazamiento permitido.
- `EINTR`: una señal interrumpió la llamada antes de que se escribiera dato alguno; véase `signal(7)`.
- `EINVAL`: `fd` corresponde a un objeto inadecuado para escritura; o el archivo se abrió con `O_DIRECT` y la dirección indicada por `buf`, el valor de `count` o el desplazamiento del archivo no están adecuadamente alineados.
- `EIO`: se produjo un error de E/S de bajo nivel al modificar el inodo. Puede estar relacionado con el volcado diferido de datos a almacenamiento (write-back) de una llamada anterior a `write()`, que podría haberse efectuado con otro descriptor del mismo archivo. Desde Linux 4.13 existe la garantía de que los errores de write-back **pueden** notificarse en llamadas posteriores a `write()` y **se notificarán** en una llamada posterior a `fsync(2)` (se hayan notificado o no en `write()`). Otra causa de `EIO` en sistemas de archivos en red es que se hubiera adquirido un bloqueo consultivo sobre el descriptor y se haya perdido dicho bloqueo. Véase «Bloqueos perdidos» (Lost locks) en `fcntl(2)`.
- `ENOSPC`: el dispositivo que contiene el archivo al que se refiere `fd` no tiene espacio para los datos.
- `EPERM`: un sello de archivo (file seal) impidió la operación; véase `fcntl(2)`.
- `EPIPE`: `fd` está conectado a una tubería o un socket cuyo extremo lector está cerrado. En tal caso, el proceso escritor recibe también una señal `SIGPIPE`. Por ello, solo se observa el valor de retorno de la escritura si el programa captura, bloquea o ignora esa señal.

Pueden ocurrir otros errores según el objeto asociado a `fd`.

## Estándares

POSIX.1-2024.

## Historia

SVr4, 4.3BSD, POSIX.1-2001.

En SVr4, una escritura puede ser interrumpida y devolver `EINTR` en cualquier momento, no solo antes de escribir dato alguno.

## Notas

El retorno exitoso de `write()` no garantiza que los datos se hayan grabado en disco. En algunos sistemas de archivos, incluido NFS, ni siquiera garantiza que se haya reservado correctamente espacio para los datos. En este caso algunos errores podrían retrasarse hasta una futura llamada a `write()`, `fsync(2)` o incluso `close(2)`. La única manera de asegurarse es llamar a `fsync(2)` después de terminar de escribir todos los datos.

Si un manejador de señales interrumpe `write()` antes de que se escriba algún byte, la llamada falla con `EINTR`; si se interrumpe después de escribir al menos un byte, la llamada tiene éxito y devuelve el número de bytes escritos.

En Linux, `write()` (y llamadas similares) transfiere como máximo `0x7ffff000` (2.147.479.552) bytes y devuelve el número de bytes realmente transferidos. Esto vale tanto para sistemas de 32 bits como de 64 bits.

Si `write()` con E/S directa devuelve un error, ello no significa que toda la escritura haya fallado. Es posible que se hayan escrito datos parciales; se deben considerar inconsistentes los datos en el desplazamiento del archivo en el que se intentó efectuar `write()`.

## Fallos

Según POSIX.1-2008/SUSv4, sección XSI 2.9.7 («Interacciones entre hilos y operaciones con archivos regulares»):

> Todas las funciones siguientes deberán ser atómicas entre sí en cuanto a los efectos especificados en POSIX.1-2008 cuando operen sobre archivos regulares o enlaces simbólicos: ...

Entre las API enumeradas a continuación están `write()` y `writev(2)`. Entre los efectos que deberían ser atómicos entre hilos (y procesos) figuran las actualizaciones del desplazamiento de archivo. Sin embargo, antes de Linux 3.14 no era así: si dos procesos que comparten una descripción de archivo abierto (véase `open(2)`) realizan simultáneamente `write()` (o `writev(2)`), sus operaciones de E/S no eran atómicas respecto de la actualización del desplazamiento del archivo, por lo que los bloques de datos escritos por ambos procesos podían solaparse incorrectamente. El problema se corrigió en Linux 3.14.

## Véase también

`close(2)`, `fcntl(2)`, `fsync(2)`, `ioctl(2)`, `lseek(2)`, `open(2)`, `pwrite(2)`, `read(2)`, `select(2)`, `writev(2)`, `fwrite(3)`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
