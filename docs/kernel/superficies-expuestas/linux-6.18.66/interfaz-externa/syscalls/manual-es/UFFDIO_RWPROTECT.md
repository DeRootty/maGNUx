# UFFDIO_RWPROTECT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_RWPROTECT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_RWPROTECT.2const`; SHA-256 `bb00c3ab47b47852f9191c87ab3f02f956c566c7a60cdc8ee4ca41460b686b92`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_RWPROTECT` - proteger o desproteger contra lectura y escritura un intervalo de memoria registrado con userfaultfd

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_RWPROTECT, struct uffdio_rwprotect *argp);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_rwprotect {
    struct uffdio_range  range;  /* Range to change RWP on */
    __u64                mode;   /* Mode flags */
};
```

## Descripción

Protege o desprotege contra lectura y escritura un intervalo de memoria registrado con userfaultfd en modo `UFFDIO_REGISTER_MODE_RWP`.

Se admiten los siguientes bits de modo:

`UFFDIO_RWPROTECT_MODE_RWP`

: Si está activado este bit, el ioctl instala protección contra lectura y escritura en cada página presente del intervalo especificado en `.range`. De lo contrario elimina dicha protección, que es también la forma en que un manejador de fallos resuelve una notificación `UFFD_PAGEFAULT_FLAG_RWP`.

`UFFDIO_RWPROTECT_MODE_DONTWAKE`

: Si está activado este bit, tras la operación no se despierta a ningún hilo que espere la resolución de un fallo de página. Solo puede especificarse cuando no se especifica `UFFDIO_RWPROTECT_MODE_RWP`.

La protección contra lectura y escritura solo afecta a las páginas actualmente pobladas en el intervalo; las direcciones no mapeadas quedan intactas. En mapeos anónimos, la protección se conserva durante la recuperación de páginas (el marcador permanece asociado a la entrada de intercambio) y su migración. En mapeos shmem y respaldados por archivos, la protección se pierde al recuperar la página de respaldo. Los invocantes también deben reactivar la protección de un intervalo con `UFFDIO_RWPROTECT` después de cualquier operación que descarte expresamente la página subyacente: `MADV_DONTNEED` en memoria anónima, perforación de huecos (hole-punch) en shmem o truncamiento de un mapeo de archivo.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: El campo `start` o `len` de la estructura `uffdio_range` no era un múltiplo del tamaño de la página del sistema, o `len` era cero, o el rango especificado era inválido, o se especificó un bit de modo inválido, o `UFFDIO_RWPROTECT_MODE_DONTWAKE` fue especificado junto con `UFFDIO_RWPROTECT_MODE_RWP`.

`EAGAIN`

: El proceso fue interrumpido; reinténtese la llamada.

`ENOENT`

: El rango especificado en `.range` no es válido; por ejemplo, la dirección virtual no existe, o parte del rango no está registrado con `UFFDIO_REGISTER_MODE_RWP`.

`EFAULT`

: Se produjo un fallo genérico durante el procesamiento.

## Estándares

Linux.

## Historia

Linux 7.2.

> Nota de alcance: el original sitúa esta operación en Linux 7.2, posterior a la versión 6.18.66 objeto del catálogo. La inclusión de esta página conserva el inventario de man-pages 6.20, no demuestra disponibilidad en ese kernel.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
