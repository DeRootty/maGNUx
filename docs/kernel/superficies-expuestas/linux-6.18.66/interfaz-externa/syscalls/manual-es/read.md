# read(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/read.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2009-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/read.2`; SHA-256 `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`read` — leer de un descriptor de archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

## Sinopsis

```
#include <unistd.h>
```

```
ssize_t read(size_t count;
             int fd, void buf[count], size_t count);
```

## Descripción

`read()` intenta leer hasta `count` bytes del descriptor de archivo `fd` y almacenarlos en el búfer que comienza en `buf`.

En los archivos que permiten reposicionar el desplazamiento (seek), la lectura comienza en el desplazamiento actual del archivo; dicho desplazamiento aumenta en el número de bytes leídos. Si el desplazamiento está al final del archivo o más allá, no se lee ningún byte y `read()` devuelve cero.

Si `count` es cero, `read()` puede detectar los errores descritos más abajo. En ausencia de errores, o si `read()` no comprueba si existen errores, una llamada con `count` igual a 0 devuelve cero y no tiene otros efectos.

Según POSIX.1, si `count` supera `SSIZE_MAX`, el resultado depende de la implementación; véase NOTAS para el límite superior en Linux.

## Valor de retorno

En caso de éxito se devuelve el número de bytes leídos (cero indica fin de archivo) y se avanza la posición del archivo en ese número. Que sea inferior al número solicitado no es un error: puede suceder, por ejemplo, porque haya menos bytes disponibles en ese momento (quizá por estar cerca del fin del archivo, o porque se lee de una tubería o terminal), o porque una señal haya interrumpido `read()`. Véase también NOTAS.

En caso de error se devuelve -1 y se establece `errno` para indicar el error. En este caso no se especifica si cambia la posición del archivo (si la hay).

## Errores

- `EAGAIN`: el descriptor `fd` corresponde a un archivo que no es un socket, está marcado como no bloqueante (`O_NONBLOCK`) y la lectura se bloquearía. Véase `open(2)` para más detalles sobre `O_NONBLOCK`.
- `EAGAIN` o `EWOULDBLOCK`: el descriptor `fd` corresponde a un socket marcado como no bloqueante (`O_NONBLOCK`) y la lectura se bloquearía. POSIX.1-2001 permite devolver cualquiera de estos dos errores en este caso y no exige que las constantes tengan el mismo valor, por lo que una aplicación portable debería comprobar ambas posibilidades.
- `EBADF`: `fd` no es un descriptor válido o no está abierto para lectura.
- `EFAULT`: `buf` está fuera del espacio de direcciones accesible del proceso.
- `EINTR`: una señal interrumpió la llamada antes de que se leyera dato alguno; véase `signal(7)`.
- `EINVAL`: `fd` corresponde a un objeto inadecuado para lectura; o el archivo se abrió con `O_DIRECT` y la dirección indicada por `buf`, el valor de `count` o el desplazamiento del archivo no están adecuadamente alineados.
- `EINVAL`: `fd` se creó mediante `timerfd_create(2)` y se pasó a `read()` un búfer de tamaño incorrecto; véase `timerfd_create(2)`.
- `EIO`: error de E/S. Sucede, por ejemplo, cuando el proceso pertenece a un grupo de procesos en segundo plano, intenta leer de su terminal de control y, además, ignora o bloquea `SIGTTIN` o su grupo de procesos es huérfano. También puede ocurrir por un error de E/S de bajo nivel al leer de un disco o cinta. Otra posible causa de `EIO` en sistemas de archivos en red es que se hubiera adquirido un bloqueo consultivo sobre el descriptor de archivo y se haya perdido dicho bloqueo. Véase la sección «Bloqueos perdidos» (Lost locks) de `fcntl(2)`.
- `EISDIR`: `fd` corresponde a un directorio.

Pueden ocurrir otros errores según el objeto asociado a `fd`.

## Estándares

POSIX.1-2008.

## Historia

SVr4, 4.3BSD, POSIX.1-2001.

## Notas

En Linux, `read()` (y llamadas similares) transfiere como máximo `0x7ffff000` (2.147.479.552) bytes, y devuelve el número realmente transferido. Esto vale tanto en sistemas de 32 bits como de 64 bits.

En sistemas de archivos NFS, las lecturas de pequeñas cantidades de datos actualizarán la marca temporal solo la primera vez; las llamadas posteriores pueden no hacerlo. Se debe a la caché de atributos del cliente: la mayoría de los clientes NFS, si no todos, dejan al servidor las actualizaciones de `st_atime` (último acceso al archivo); las lecturas satisfechas desde la caché del cliente no actualizan `st_atime` en el servidor porque no hay lecturas en este último. Se puede obtener la semántica UNIX deshabilitando la caché de atributos del cliente, pero en la mayoría de las situaciones ello aumentará sustancialmente la carga del servidor y reducirá el rendimiento.

## Fallos

Según POSIX.1-2008/SUSv4, sección XSI 2.9.7 («Interacciones entre hilos y operaciones con archivos regulares»):

> Todas las funciones siguientes deberán ser atómicas entre sí en cuanto a los efectos especificados en POSIX.1-2008 cuando operen sobre archivos regulares o enlaces simbólicos: ...

Entre las API enumeradas a continuación están `read()` y `readv(2)`. Entre los efectos que deberían ser atómicos entre hilos (y procesos) están las actualizaciones del desplazamiento de archivo. Sin embargo, antes de Linux 3.14 no era así: si dos procesos que comparten una descripción de archivo abierto (véase `open(2)`) realizan simultáneamente `read()` (o `readv(2)`), sus operaciones de E/S no eran atómicas respecto de la actualización del desplazamiento del archivo, de modo que los bloques de datos obtenidos por ambos procesos podían solaparse incorrectamente. El problema se corrigió en Linux 3.14.

## Véase también

`close(2)`, `fcntl(2)`, `ioctl(2)`, `lseek(2)`, `open(2)`, `pread(2)`, `readdir(2)`, `readlink(2)`, `readv(2)`, `select(2)`, `write(2)`, `fread(3)`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
