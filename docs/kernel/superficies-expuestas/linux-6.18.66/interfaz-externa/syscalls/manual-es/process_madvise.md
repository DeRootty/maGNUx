# process_madvise(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/process_madvise.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-030.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2021, Suren Baghdasaryan <surenb@google.com>; Copyright 2021, Minchan Kim <minchan@kernel.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/process_madvise.2`; SHA-256 `ea9e23ff5b5225868d932194ba3b1b783ae81930d514218a952e6401c6c3fb14`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`process_madvise` — dar al núcleo indicaciones sobre el uso de la memoria de un proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mman.h>
```

```
ssize_t process_madvise(size_t n;
                        int pidfd, const struct iovec iovec[n],
                        size_t n, int advice, unsigned int flags);
```

## Descripción

La llamada al sistema `process_madvise()` proporciona al núcleo indicaciones o instrucciones sobre los intervalos de direcciones de otro proceso o del propio proceso que llama. Los argumentos `iovec` y `n` describen esos intervalos. El objetivo es mejorar el rendimiento del sistema o de la aplicación.

El argumento `pidfd` es un descriptor de archivo de PID (véase `pidfd_open(2)`) que identifica el proceso al que se aplicará la indicación.

El puntero `iovec` apunta a un vector de estructuras `iovec`, descritas en `iovec(3type)`. El argumento `n` indica el número de elementos del vector. Su valor no debe superar `IOV_MAX`, definido en `<limits.h>` y consultable mediante `sysconf(_SC_IOV_MAX)`.

Cuando se actúa sobre otro proceso o se utiliza una versión anterior a Linux 6.13, `advice` debe tomar uno de los valores siguientes, descritos en `madvise(2)`.

- `MADV_COLD`
- `MADV_COLLAPSE`
- `MADV_PAGEOUT`
- `MADV_WILLNEED`

Desde Linux 6.13, cuando se actúa sobre el propio proceso que llama, se admite cualquier indicación en `advice`.

El argumento `flags` está reservado para usos futuros y actualmente debe valer 0.

Los argumentos `n` e `iovec` se comprueban antes de aplicar la indicación. Si `n` es demasiado grande o `iovec` no es válido, se devuelve un error de inmediato sin aplicar la indicación a ningún intervalo.

Si un elemento de `iovec` apunta a una región de memoria no válida del proceso remoto, la indicación puede haberse aplicado solo a una parte del vector. El procesamiento se detiene ahí. Véase el apartado sobre el valor de retorno.

Desde Linux 5.12, para aplicar una indicación a otro proceso se comprueba el permiso de acceso de `ptrace` en modo `PTRACE_MODE_READ_FSCREDS` (véase `ptrace(2)`). Además, debido al posible efecto sobre el rendimiento, quien llama debe tener la capacidad `CAP_SYS_NICE` (véase `capabilities(7)`).

## Valor de retorno

En caso de éxito, `process_madvise()` devuelve el número de bytes a los que se aplicó la indicación. Puede ser inferior al total solicitado si se produjo un error después de procesar algunos elementos de `iovec`. Quien llama debe comprobar el resultado para detectar una aplicación parcial.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EBADF`. `pidfd` no es un descriptor de archivo de PID válido.
- `EFAULT`. La memoria descrita por `iovec` queda fuera del espacio de direcciones accesible del proceso identificado por `pidfd`.
- `EINVAL`. `flags` es distinto de 0.
- `EINVAL`. La suma de los campos `iov_len` del vector `iovec` desborda el tipo `ssize_t`.
- `EINVAL`. `n` es demasiado grande.
- `ENOMEM`. No se pudo reservar memoria para las copias internas de las estructuras `iovec`.
- `EPERM`. Quien llama carece de permiso para acceder al espacio de direcciones del proceso identificado por `pidfd`.
- `ESRCH`. El proceso de destino ya no existe. Ha terminado y ya se ha recogido su estado de terminación.

Para los errores específicos de cada valor de `advice`, véase `madvise(2)`.

## Estándares

Linux.

## Historia

Linux 5.10, glibc 2.36.

La disponibilidad de esta llamada al sistema depende de la opción de configuración `CONFIG_ADVISE_SYSCALLS`.

Cuando se introdujo en Linux 5.10, el permiso para aplicar indicaciones a otro proceso dependía exclusivamente de la comprobación de acceso de `ptrace` en modo `PTRACE_MODE_ATTACH_FSCREDS` (véase `ptrace(2)`). En Linux 5.12 se flexibilizó este requisito para que quien llama pudiera actuar sin tener el control completo del proceso de destino.

## Véase también

`madvise(2)`, `pidfd_open(2)`, `process_vm_readv(2)`, `process_vm_writev(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
