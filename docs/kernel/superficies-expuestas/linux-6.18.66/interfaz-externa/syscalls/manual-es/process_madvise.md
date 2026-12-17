# process_madvise(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/process_madvise.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2021, Suren Baghdasaryan <surenb@google.com>; Copyright 2021, Minchan Kim <minchan@kernel.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/process_madvise.2`; SHA-256 `ea9e23ff5b5225868d932194ba3b1b783ae81930d514218a952e6401c6c3fb14`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`process_madvise` - dar consejos sobre el uso de la memoria a un proceso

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

La llamada al sistema `process_madvise()` se utiliza para dar consejos o direcciones al núcleo sobre los rangos de direcciones de otro proceso o del proceso invocante. Proporciona el asesoramiento para los rangos de direcciones descritos por `iovec` y `n`. El objetivo de dicho consejo es mejorar el rendimiento del sistema o de aplicaciones.

El argumento `pidfd` es un descriptor de archivos `PID` (ver `pidfd_open(2)`) que especifica el proceso al que se debe aplicar el consejo.

El puntero `iovec` apunta a una matriz de estructuras `iovec`, descrita en `iovec(3type)`.

`n` especifica el número de elementos en la matriz de estructuras `iovec`. Este valor debe ser inferior o igual a `IOV_MAX` (definido en `<limits.h>` o accesible a través de la llamada `sysconf(_SC_IOV_MAX)`).

Si manipula otro proceso, o antes de Linux 6.13, el argumento `advice` es uno de los siguientes valores:

`MADV_COLD`

: Vea `madvise(2)`.

`MADV_COLLAPSE`

: Vea `madvise(2)`.

`MADV_PAGEOUT`

: Vea `madvise(2)`.

`MADV_WILLNEED`

: Vea `madvise(2)`.

Desde Linux 6.13, cuando se manipula el proceso de convocatoria, se permite cualquier indicador de asesoramiento.

El argumento `flags` está reservado para uso futuro; actualmente, este argumento debe ser especificado como 0.

Los argumentos `n` y `iovec` se revisan antes de aplicar cualquier consejo. Si `n` es demasiado grande, o `iovec` es inválido, entonces un error será devuelto inmediatamente y no se aplicará ningún consejo.

El consejo podría aplicarse a una parte de `iovec` si uno de sus elementos apunta a una región de memoria inválida en el proceso remoto. No se procesarán más elementos más allá de ese punto. (Vea la discusión sobre el asesoramiento parcial en `RETURN` `VALUE`.)

Desde Linux 5.12, el permiso para solicitar asesoramiento a otro proceso se rige por ptrace modo de acceso `PTRACE_MODE_READ_FSCREDS` check (ver `ptrace(2)`); además, debido a las implicaciones de rendimiento de la aplicación del consejo, el callador debe tener la capacidad `CAP_SYS_NICE` (ver `capabilities(7)`).

## Valor de retorno

En caso de éxito, `process_madvise()` devuelve el número de bytes aconsejados. Este valor de retorno puede ser inferior al número total de bytes solicitados, si se produce un error después de que algunos elementos `iovec` ya se procesaran. El callador debe comprobar el valor de retorno para determinar si se ha producido un consejo parcial.

En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `pidfd` no es un descriptor válido de archivos `PID`.

`EFAULT`

: La memoria descrita por `iovec` está fuera del espacio de dirección accesible del proceso a que se refiere `pidfd`.

`EINVAL`

: `flags` no es 0.

`EINVAL`

: La suma de los valores `iov_len` de `iovec` desborda un valor `ssize_t`.

`EINVAL`

: `n` es demasiado grande.

`ENOMEM`

: No podía asignar memoria para copias internas de las estructuras `iovec`.

`EPERM`

: El callador no tiene permiso para acceder al espacio de dirección del proceso `pidfd`.

`ESRCH`

: El proceso objetivo no existe (es decir, ha terminado y se ha esperado).

Vea `madvise(2)` para errores `advice` específicos.

## Estándares

Linux.

## Historia

Linux 5.10, glibc 2.36.

El soporte para esta llamada al sistema es opcional, dependiendo de la configuración de la opción `CONFIG_ADVISE_SYSCALLS`.

Cuando esta llamada al sistema apareció por primera vez en Linux 5.10, el permiso para solicitar asesoramiento a otro proceso fue completamente gobernado por ptrace modo de acceso `PTRACE_MODE_ATTACH_FSCREDS` check (ver `ptrace(2)`).Este requisito se relajó en Linux 5.12 para que el callador no requiriera el control completo sobre el proceso de destino.

## Véase también

`madvise(2)`, `pidfd_open(2)`, `process_vm_readv(2)`, `process_vm_write(2)`
