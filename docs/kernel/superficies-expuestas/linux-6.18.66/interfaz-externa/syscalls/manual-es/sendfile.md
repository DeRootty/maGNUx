# sendfile(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sendfile.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-028.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1998, Pawel Krawczyk; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-1-para](licencias/Linux-man-pages-1-para.txt)

Fuente exacta: `man/man2/sendfile.2`; SHA-256 `c106e7cc438e27f0c2d68c74af3d0bb258851cbbdb8a63938610a9f842b4d3a3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sendfile` — transferir datos entre descriptores de archivo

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

`sendfile()` copia datos entre dos descriptores de archivo. Como la copia se realiza dentro del núcleo, resulta más eficiente que combinar `read(2)` y `write(2)`, lo que exigiría transferir los datos al espacio de usuario y de vuelta al núcleo.

`in_fd` debe estar abierto para lectura y `out_fd` para escritura.

- Si `offset` es distinto de `NULL`, apunta a una variable que indica la posición del archivo desde la que `sendfile()` empezará a leer de `in_fd`. Al regresar de la llamada, la variable contiene la posición del byte siguiente al último leído. La posición de archivo asociada a `in_fd` permanece intacta.
- Si `offset` es `NULL`, la lectura empieza en la posición de archivo actual de `in_fd`. La llamada hace avanzar esa posición tantos bytes como haya leído.

`count` indica el número de bytes que se solicita copiar entre los descriptores.

`in_fd` debe corresponder a un archivo que admita operaciones similares a `mmap(2)`, lo que excluye los sockets. Hay una excepción desde Linux 5.12. Si `out_fd` es una tubería, `sendfile()` se traduce internamente en una operación `splice(2)` y se aplican las restricciones de esta última.

Antes de Linux 2.6.33, `out_fd` debía hacer referencia a un socket (véase la salvedad en Historia). Desde Linux 2.6.33 puede designar cualquier archivo. Si el archivo de salida admite cambios de posición, `sendfile()` actualiza su posición en función de la transferencia.

## Valor de retorno

Si la transferencia tiene éxito, se devuelve el número de bytes escritos en `out_fd`. Incluso en ese caso, `sendfile()` puede escribir menos bytes de los solicitados. Quien llama debe estar preparado para repetir la operación si quedan bytes por enviar. Véanse también las notas.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EAGAIN`. Se seleccionó E/S sin bloqueo mediante `O_NONBLOCK` y la escritura se bloquearía.
- `EBADF`. El archivo de entrada no se abrió para lectura o el de salida no se abrió para escritura.
- `EFAULT`. Dirección incorrecta.
- `EINVAL`. El descriptor no es válido o está bloqueado, `in_fd` no admite una operación similar a `mmap(2)` o `count` es negativo.
- `EINVAL`. `out_fd` tiene activado `O_APPEND`, opción que `sendfile()` no admite actualmente.
- `EIO`. Se produjo un error no especificado al leer de `in_fd`.
- `ENOMEM`. No hay memoria suficiente para leer de `in_fd`.
- `EOVERFLOW`. El valor de `count` es tan grande que la operación superaría el tamaño máximo del archivo de entrada o del de salida.
- `ESPIPE`. `offset` es distinto de `NULL`, pero el archivo de entrada no admite cambios de posición.

## Versiones

Otros sistemas UNIX implementan `sendfile()` con semánticas y prototipos diferentes. Debe evitarse en programas portables.

## Estándares

Ninguno.

## Historia

Linux 2.2, glibc 2.1.

En Linux 2.4 y versiones anteriores, `out_fd` también podía designar un archivo regular. Esta posibilidad desapareció en la serie 2.6.x del núcleo de Linux y se recuperó en Linux 2.6.33.

La llamada al sistema `sendfile()` original de Linux no se diseñó para manejar grandes desplazamientos de archivo. Por eso Linux 2.4 incorporó `sendfile64()`, con un tipo más ancho para el argumento `offset`. La función envoltorio `sendfile()` de glibc gestiona de forma transparente las diferencias entre versiones del núcleo.

## Notas

`sendfile()` transfiere como máximo `0x7ffff000` (2 147 479 552) bytes por llamada y devuelve el número de bytes efectivamente transferidos. Este límite se aplica tanto a sistemas de 32 bits como de 64 bits.

Si se utiliza `sendfile()` para enviar archivos a un socket TCP y hay que enviar una cabecera antes del contenido del archivo, la opción `TCP_CORK`, descrita en `tcp(7)`, ayuda a minimizar el número de paquetes y a ajustar el rendimiento.

Si `sendfile()` falla con `EINVAL` o `ENOSYS`, las aplicaciones pueden recurrir a `read(2)` y `write(2)`.

Si `out_fd` designa un socket o una tubería que admite transferencias sin copia, quien llama debe garantizar que las partes transferidas del archivo de `in_fd` permanezcan intactas hasta que el lector del otro extremo de `out_fd` haya consumido los datos.

La llamada `splice(2)`, específica de Linux, permite transferir datos entre dos descriptores de archivo cualesquiera siempre que al menos uno de ellos corresponda a una tubería.

## Véase también

`copy_file_range(2)`, `mmap(2)`, `open(2)`, `socket(2)`, `splice(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
