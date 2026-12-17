# process_vm_readv(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/process_vm_readv.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2011, Christopher Yeoh <cyeoh@au1.ibm.com>; Copyright 2012, Mike Frysinger <vapier@gentoo.org>; Copyright 2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/process_vm_readv.2`; SHA-256 `0d1ab784210104145d97a01e3cf6b710c52be1b99c5249115400a01935d30dce`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`process_vm_readv, process_vm_writev` - datos de transferencia entre espacios de dirección de proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/uio.h>
```

```
ssize_t process_vm_readv(pid_t pid,
                       const struct iovec *local_iov,
                       unsigned long liovcnt,
                       const struct iovec *remote_iov,
                       unsigned long riovcnt,
                       unsigned long flags);
ssize_t process_vm_writev(pid_t pid,
                       const struct iovec *local_iov,
                       unsigned long liovcnt,
                       const struct iovec *remote_iov,
                       unsigned long riovcnt,
                       unsigned long flags);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`process_vm_readv()`, `process_vm_writev()`:

```


    _GNU_SOURCE
```

## Descripción

Este sistema llama a transferir datos entre el espacio de dirección del proceso invocante ("el proceso local") y el proceso identificado por `pid` ("el proceso remoto"). Los datos se mueven directamente entre los espacios de dirección de los dos procesos, sin pasar por el espacio del núcleo.

La llamada `process_vm_readv()` del sistema transfiere datos del proceso remoto al proceso local. Los datos que se transferirán son identificados por `remote_iov` y `riovcnt`: `remote_iov` es un puntero a un array que describe los rangos de direcciones en el proceso `pid`, y `riovcnt` especifica el número de elementos en `remote_iov`. Los datos se transfieren a los lugares especificados por `local_iov` y `liovcnt`: `local_iov` es un puntero a un array que describe los rangos de direcciones en el proceso invocante, y `liovcnt` especifica el número de elementos en `local_iov`.

La llamada al sistema `process_vm_writev()` es el contrario de `process_vm_readv()`, transfiere datos del proceso local al proceso remoto. Aparte de la dirección de la transferencia, los argumentos `liovcnt`, `local_iov`, `riovcnt`, y `remote_iov` tienen el mismo significado que para `process_vm_readv()`.

Los argumentos `local_iov` y `remote_iov` apuntan a una matriz de estructuras `iovec`, descrita en `iovec(3type)`.

Los buffers se procesan en orden de array. Esto significa que `process_vm_readv()` llena completamente `local_iov[0]` antes de proceder a `local_iov[1]`, etc. Asimismo, `remote_iov[0]` es leído completamente antes de proceder a `remote_iov[1]`, etc.

De igual manera, `process_vm_writev()` escribe todo el contenido de `local_iov[0]` antes de proceder a `local_iov[1]`, y llena completamente `remote_iov[0]` antes de proceder a `remote_iov[1]`.

Las longitudes de `remote_iov[i].iov_len` y `local_iov[i].iov_len` no tienen que ser las mismas. Por lo tanto, es posible dividir un único buffer local en múltiples buffers remotos, o viceversa.

El argumento `flags` está actualmente sin usar y debe ser establecido a 0.

Los valores especificados en los argumentos `liovcnt` y `riovcnt` deben ser inferiores o iguales a `IOV_MAX` (definidos en `<limits.h>` o accesibles a través de la llamada `sysconf(_SC_IOV_MAX)`).

Los argumentos de cuenta y `local_iov` se revisan antes de realizar cualquier transferencia. Si los conteos son demasiado grandes, o `local_iov` es inválido, o las direcciones se refieren a regiones que son inaccesibles al proceso local, ninguno de los vectores será procesado y un error será devuelto inmediatamente.

Obsérvese, sin embargo, que estas llamadas al sistema no comprueban las regiones de memoria del proceso remoto hasta inmediatamente antes de realizar la lectura o escritura. Por consiguiente, puede resultar una lectura o escritura parcial (véase VALOR DE RETORNO) si un elemento de `remote_iov` apunta a una región de memoria inválida del proceso remoto. No se intentarán más lecturas o escrituras después de ese punto. Téngase esto presente al intentar leer datos de longitud desconocida (por ejemplo, cadenas C terminadas en nulo) de un proceso remoto, evitando abarcar varias páginas de memoria (normalmente de 4 KiB) en un solo elemento iovec remoto. (En su lugar, divida la lectura remota en dos elementos de `remote_iov` que se fusionen en una única entrada de escritura `local_iov`. La primera entrada de lectura llega hasta el límite de página y la segunda empieza en el límite de la página siguiente.)

La autorización para leer o escribir a otro proceso se rige por un modo de acceso ptrace `PTRACE_MODE_ATTACH_REALCREDS` check; ver `ptrace(2)`.

## Valor de retorno

En caso de éxito, `process_vm_readv()` devuelve el número de bytes leídos y `process_vm_writev()` devuelve el número de bytes escritos. Este valor de retorno puede ser inferior al número total de bytes solicitados, si se produjo una lectura/escritura parcial. (Las transferencias parciales se aplican a la granularidad de las páginas en el proceso remoto. Si un elemento remoto `iovec` abarca múltiples páginas, y una de esas páginas es inválida o no residente, los datos pueden ser transferidos de/a las páginas anteriores a la página de fallo, lo que resulta en una transferencia parcial que divide un único elemento `iovec`.) El interlocutor debe comprobar el valor de retorno para determinar si se produjo una lectura/escritura parcial.

En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: La memoria descrita por `local_iov` está fuera del espacio de dirección accesible del callador.

`EFAULT`

: La memoria descrita por `remote_iov` está fuera del espacio de dirección accesible del proceso `pid`.

`EINVAL`

: La suma de los valores `iov_len` de `local_iov` o `remote_iov` desborda un valor `ssize_t`.

`EINVAL`

: `flags` no es 0.

`EINVAL`

: `liovcnt` o `riovcnt` es demasiado grande.

`ENOMEM`

: No podía asignar memoria para copias internas de las estructuras `iovec`.

`EPERM`

: El callador no tiene permiso para acceder al espacio de dirección del proceso `pid`.

`ESRCH`

: No existe ningún proceso con ID `pid`.

## Estándares

Linux.

## Historia

Linux 3.2, glibc 2.15.

## Notas

Las transferencias de datos realizadas por `process_vm_readv()` y `process_vm_writev()` no están garantizadas para ser atómicas de ninguna manera.

Estas llamadas al sistema fueron diseñadas para permitir el paso rápido de mensajes permitiendo que los mensajes se intercambian con una sola operación de copia (en lugar de la copia doble que se requeriría al utilizar, por ejemplo, memoria compartida o tuberías).

## Ejemplos

La siguiente muestra de código muestra el uso de `process_vm_readv()`. Lee 20 bytes en la dirección `0x10000` desde el proceso con `PID` 10 y escribe el primer 10 bytes en `buf1` y el segundo 10 bytes en `buf2`.

```
#define _GNU_SOURCE
#include <stdlib.h>
#include <sys/types.h>
#include <sys/uio.h>
int
main(void)
{

    char          buf1[10];

    char          buf2[10];

    pid_t         pid = 10;    /* PID of remote process */

    ssize_t       nread;

    struct iovec  local[2];

    struct iovec  remote[1];

    local[0].iov_base = buf1;

    local[0].iov_len = 10;

    local[1].iov_base = buf2;

    local[1].iov_len = 10;

    remote[0].iov_base = (void *) 0x10000;

    remote[0].iov_len = 20;

    nread = process_vm_readv(pid, local, 2, remote, 1, 0);

    if (nread != 20)

        exit(EXIT_FAILURE);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`readv(2)`, `writev(2)`
