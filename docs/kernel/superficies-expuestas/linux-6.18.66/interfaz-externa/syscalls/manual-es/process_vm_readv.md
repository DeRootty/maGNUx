# process_vm_readv(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/process_vm_readv.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-030.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2011, Christopher Yeoh <cyeoh@au1.ibm.com>; Copyright 2012, Mike Frysinger <vapier@gentoo.org>; Copyright 2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/process_vm_readv.2`; SHA-256 `0d1ab784210104145d97a01e3cf6b710c52be1b99c5249115400a01935d30dce`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`process_vm_readv`, `process_vm_writev` — transferir datos entre espacios de direcciones de procesos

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

Macros de prueba de características requeridas por glibc (véase `feature_test_macros(7)`):

`process_vm_readv()`, `process_vm_writev()`:

```


    _GNU_SOURCE
```

## Descripción

Estas llamadas al sistema transfieren datos entre el espacio de direcciones del proceso que llama (el proceso local) y el del proceso identificado por `pid` (el proceso remoto). Los datos pasan directamente de un espacio de direcciones al otro sin pasar por el espacio del núcleo.

`process_vm_readv()` transfiere datos del proceso remoto al local. El origen y el destino se describen mediante dos pares de argumentos.

- `remote_iov` apunta a un vector que describe intervalos de direcciones del proceso `pid`. `riovcnt` indica el número de elementos de ese vector.
- `local_iov` apunta a un vector que describe los intervalos de direcciones del proceso que llama donde se depositarán los datos. `liovcnt` indica su número de elementos.

`process_vm_writev()` transfiere datos en sentido inverso, del proceso local al remoto. Salvo por el sentido de la transferencia, `liovcnt`, `local_iov`, `riovcnt` y `remote_iov` tienen el mismo significado que en `process_vm_readv()`.

Los vectores a los que apuntan `local_iov` y `remote_iov` contienen estructuras `iovec`, descritas en `iovec(3type)`.

Los búferes se procesan en el orden de cada vector. `process_vm_readv()` llena por completo `local_iov[0]` antes de pasar a `local_iov[1]` y así sucesivamente. Del mismo modo, lee todo `remote_iov[0]` antes de pasar a `remote_iov[1]`.

Por su parte, `process_vm_writev()` escribe todo el contenido de `local_iov[0]` antes de pasar a `local_iov[1]` y llena por completo `remote_iov[0]` antes de pasar a `remote_iov[1]`.

Las longitudes `remote_iov[i].iov_len` y `local_iov[i].iov_len` pueden diferir. Es posible repartir un solo búfer local entre varios búferes remotos y viceversa.

Actualmente `flags` no se utiliza y debe valer 0.

Ni `liovcnt` ni `riovcnt` pueden superar `IOV_MAX`, definido en `<limits.h>` y consultable mediante `sysconf(_SC_IOV_MAX)`.

Antes de iniciar la transferencia se comprueban ambos recuentos y `local_iov`. Si algún recuento es excesivo, `local_iov` no es válido o las direcciones locales designan regiones inaccesibles para el proceso local, se devuelve un error de inmediato sin procesar ninguno de los vectores.

Las regiones de memoria del proceso remoto se comprueban justo antes de cada lectura o escritura. Por tanto, si un elemento de `remote_iov` apunta a una región no válida del proceso remoto, la transferencia puede quedar incompleta (véase el valor de retorno). A partir de ese punto no se intentan más lecturas ni escrituras.

Al leer del proceso remoto datos de longitud desconocida, como cadenas de C terminadas en un carácter nulo, conviene evitar que un único elemento `iovec` remoto abarque varias páginas de memoria (normalmente de 4 KiB). La lectura remota se puede dividir en dos elementos de `remote_iov` que se reúnen en una sola entrada de escritura de `local_iov`. La primera lectura llega hasta el límite de la página y la segunda empieza al comienzo de la página siguiente.

El permiso para leer o escribir en la memoria de otro proceso se determina mediante una comprobación de acceso de `ptrace` en modo `PTRACE_MODE_ATTACH_REALCREDS`. Véase `ptrace(2)`.

## Valor de retorno

En caso de éxito, `process_vm_readv()` devuelve el número de bytes leídos y `process_vm_writev()` el número de bytes escritos. Si la transferencia fue parcial, el resultado puede ser inferior al total solicitado.

Las transferencias parciales se producen por páginas del proceso remoto. Si un elemento `iovec` remoto abarca varias páginas y una de ellas no es válida o no está residente en memoria, pueden haberse transferido datos desde o hacia las páginas anteriores al fallo. La transferencia puede quedar incompleta incluso dentro de un mismo elemento `iovec`. Quien llama debe comprobar el valor devuelto para detectar una lectura o escritura parcial.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EFAULT`. La memoria descrita por `local_iov` queda fuera del espacio de direcciones accesible del proceso que llama.
- `EFAULT`. La memoria descrita por `remote_iov` queda fuera del espacio de direcciones accesible del proceso `pid`.
- `EINVAL`. La suma de los campos `iov_len` de alguno de los vectores, `local_iov` o `remote_iov`, desborda el tipo `ssize_t`.
- `EINVAL`. `flags` es distinto de 0.
- `EINVAL`. `liovcnt` o `riovcnt` es demasiado grande.
- `ENOMEM`. No se pudo reservar memoria para las copias internas de las estructuras `iovec`.
- `EPERM`. Quien llama carece de permiso para acceder al espacio de direcciones del proceso `pid`.
- `ESRCH`. No existe ningún proceso con el identificador `pid`.

## Estándares

Linux.

## Historia

Linux 3.2, glibc 2.15.

## Notas

`process_vm_readv()` y `process_vm_writev()` no ofrecen ninguna garantía de atomicidad de las transferencias.

Estas llamadas se diseñaron para agilizar el paso de mensajes. Permiten intercambiar un mensaje con una sola operación de copia, frente a las dos que se necesitarían, por ejemplo, al usar memoria compartida o tuberías.

## Ejemplos

El ejemplo utiliza `process_vm_readv()` para leer 20 bytes a partir de la dirección `0x10000` del proceso con PID 10. Escribe los primeros 10 bytes en `buf1` y los 10 siguientes en `buf2`.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
