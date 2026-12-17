# sendfile(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sendfile.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1998, Pawel Krawczyk; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-1-para](licencias/Linux-man-pages-1-para.txt)

Fuente exacta: `man/man2/sendfile.2`; SHA-256 `c106e7cc438e27f0c2d68c74af3d0bb258851cbbdb8a63938610a9f842b4d3a3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sendfile` - datos de transferencia entre descriptores de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/sendfile.h>
```

```
ssize_t sendfile(int out_fd, int in_fd, off_t *_Nullable offset,
                 size_t count);
```

## Descripción

`sendfile()` copia datos entre un descriptor de archivos y otro. Debido a que este copying se hace dentro del núcleo, `sendfile()` es más eficiente que la combinación de `read(2)` y `write(2)`, lo que requeriría transferir datos a y desde el espacio de usuario.

`in_fd` debe ser un descriptor de archivos abierto para la lectura y `out_fd` debe ser un descriptor abierto para la escritura.

Si `offset` no `NULL`, luego señala a una variable que sostiene el desplazamiento del archivo desde el cual `sendfile()` empezará a leer datos de `in_fd`. Cuando `sendfile()` devoluciones, esta variable se establecerá en el offset del byte después del último byte que se leía. `offset` no `NULL`Entonces `sendfile()` no modifica el offset del archivo `in_fd`; de lo contrario, el desplazamiento del archivo se ajusta para reflejar el número de bytes leídos a partir de `in_fd`.

Si `offset` es `NULL`, los datos serán leídos desde `in_fd` comenzando en el desplazamiento del archivo, y el desplazamiento del archivo será actualizado por la llamada.

`count` es el número de bytes para copiar entre los descriptores del archivo.

El argumento `in_fd` debe corresponder a un archivo que soporta `mmap(2)`-como operaciones (es decir, no puede ser socket). Excepto desde Linux 5.12 y si `out_fd` es una tubería, en cuyo caso `sendfile()` desugars a `splice(2)` y sus restricciones se aplican.

Antes de Linux 2.6.33, `out_fd` debe dirigirse a socket. Desde Linux 2.6.33 puede ser cualquier archivo. Si es deseable, entonces `sendfile()` cambia el archivo correctamente.

## Valor de retorno

Si la transferencia fue exitosa, se devuelve el número de bytes escritos a `out_fd`. Observe que una llamada exitosa a `sendfile()` puede escribir menos bytes que la solicitada; el callador debe estar preparado para retratar la llamada si hubo bytes no deseados. Vea también `NOTES`.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: El no bloqueo I/O ha sido seleccionado usando `O_NONBLOCK` y el escrito bloquearía.

`EBADF`

: El archivo de entrada no se abrió para la lectura o el archivo de salida no fue abierto para la escritura.

`EFAULT`

: Mala dirección.

`EINVAL`

: El descriptor no es válido o bloqueado, o una operación `mmap(2)`-como no está disponible para `in_fd`, o `count` es negativa.

`EINVAL`

: `out_fd` tiene el conjunto `O_APPEND` flag. Esto no es actualmente compatible con `sendfile()`.

`EIO`

: Error no especificado mientras se lee desde `in_fd`.

`ENOMEM`

: Memoria insuficiente para leer desde `in_fd`.

`EOVERFLOW`

: `count` es demasiado grande, la operación resultaría en exceder el tamaño máximo del archivo de entrada o del archivo de salida.

`ESPIPE`

: `offset` no es `NULL`, pero el archivo de entrada no es deseable.

## Versiones

Otros sistemas `UNIX` implementan `sendfile()` con diferentes semántica y prototipos. No debe ser utilizado en programas portátiles.

## Estándares

Ninguno.

## Historia

Linux 2.2, glibc 2.1.

En Linux 2.4 y antes, `out_fd` también podría referirse a un archivo regular; esta posibilidad se fue en la serie Linux 2.6.x kernel, pero fue restaurada en Linux 2.6.33.

La llamada original del sistema Linux `sendfile()` no fue diseñada para manejar grandes offsets de archivos. En consecuencia, Linux 2.4 agregó `sendfile64()`, con un tipo más amplio para el argumento `offset`. La función glibc `sendfile()` wrapper se ocupa de manera transparente de las diferencias del núcleo.

## Notas

`sendfile()` transferirá a la mayoría de los bytes `0x7ffff000` (2,147,479,552), devolviendo el número de bytes efectivamente transferidos. (Esto es cierto tanto en sistemas 32-bit como en 64-bit).

Si planea utilizar `sendfile()` para enviar archivos a `TCP` socket, pero necesita enviar algunos datos de encabezado delante del contenido del archivo, encontrará útil emplear la opción `TCP_CORK`, descrita en `tcp(7)`, para minimizar el número de paquetes y para ajustar el rendimiento.

Las solicitudes pueden desear volver a `read(2)` y `write(2)` en el caso en que `sendfile()` falla con `EINVAL` o `ENOSYS`.

Si `out_fd` se refiere a una socket o pipa con soporte de copia cero, los calladores deben garantizar que las partes transferidas del archivo a que se refiere `in_fd` permanecen sin modificar hasta que el lector en el otro extremo de `out_fd` haya consumido los datos transferidos.

La llamada `splice(2)` específica para Linux permite transferir datos entre descriptores de archivos arbitrarios proporcionados uno (o ambos) es una tubería.

## Véase también

`copy_file_range(2)`, `mmap(2)`, `open(2)`, `socket(2)`, `splice(2)`
