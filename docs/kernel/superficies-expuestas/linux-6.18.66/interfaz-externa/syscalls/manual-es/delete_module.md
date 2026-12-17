# delete_module(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/delete_module.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/delete_module.2`; SHA-256 `4599bf70c2527c91e82efba6901d9d18bdb0fe869e905a7cb232c5ac7a6d03fe`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`delete_module` - descargar un módulo de kernel

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>            /* Definition of O_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_delete_module, const char *name, unsigned int flags);
```

`Note`: glibc no proporciona envoltura para `delete_module()`, necesitando el uso de `syscall(2)`.

## Descripción

La llamada al sistema `delete_module()` intenta eliminar la entrada de módulos cargables no utilizada identificada por `name`. Si el módulo tiene una función `exit`, entonces esa función se ejecuta antes de descargar el módulo. El argumento `flags` se utiliza para modificar el comportamiento de la llamada al sistema, como se describe a continuación.

La eliminación del módulo se intenta de acuerdo con las siguientes reglas:

(1)

: Si hay otros módulos cargados que dependen de (es decir, consulte los símbolos definidos en) este módulo, entonces la llamada falla.

(2)

: De lo contrario, si el recuento de referencia para el módulo (es decir, el número de procesos que actualmente utilizan el módulo) es cero, el módulo se descarga inmediatamente.

(3)

: Si un módulo tiene un recuento de referencia no cero, entonces el comportamiento depende de los bits establecidos en `flags`. En el uso normal (ver `NOTES`), el indicador `O_NONBLOCK` siempre se especifica, y el indicador `O_TRUNC` puede ser especificada adicionalmente.

: Las diversas combinaciones para `flags` tienen el siguiente efecto:

`flags == O_NONBLOCK`

: La llamada regresa inmediatamente, con un error.

`flags == (O_NONBLOCK | O_TRUNC)`

: El módulo se descarga inmediatamente, independientemente de si tiene un recuento de referencia no cero.

`(flags & O_NONBLOCK) == 0`

: Si `flags` no especifica `O_NONBLOCK`, se dan los siguientes pasos:

•

: El módulo está marcado para que no se permita ninguna referencia nueva.

•

: Si el recuento de referencia del módulo es no cero, el callador se coloca en un estado de sueño ininterrumpido (`TASK_UNINTERRUPTIBLE`) hasta que el recuento de referencia sea cero, en cuyo punto la llamada desbloquea.

•

: El módulo se descarga de la manera habitual.

La indicador `O_TRUNC` tiene un efecto adicional en las reglas descritas anteriormente. Por defecto, si un módulo tiene una función `init` pero no `exit` función, entonces un intento de eliminar el módulo falla. Sin embargo, si se especifica `O_TRUNC`, este requisito se pasa por alto.

¡Usando el indicador `O_TRUNC` es peligroso! Si el núcleo no fue construido con `CONFIG_MODULE_FORCE_UNLOAD`, esta indicador es ignorada silenciosamente. (Normally, `CONFIG_MODULE_FORCE_UNLOAD` está habilitado.) Usando esta indicador taints el núcleo (`TAINT_FORCED_RMMOD`).

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBUSY`

: El módulo no es "en vivo" (es decir, todavía se está inicializando o ya está marcado para la eliminación); o, el módulo tiene una función `init` pero no tiene función `exit`, y `O_TRUNC` no se especificó en `flags`.

`EFAULT`

: `name` se refiere a una ubicación fuera del espacio de dirección accesible del proceso.

`ENOENT`

: No existe ningún módulo por ese nombre.

`EPERM`

: El callador no fue privilegiado (no tenía la capacidad `CAP_SYS_MODULE`), o la descarga del módulo es deshabilitado (ver `/proc/sys/kernel/modules_disabled` en `proc(5)`).

`EWOULDBLOCK`

: Otros módulos dependen de este módulo; o, `O_NONBLOCK` fue especificado en `flags`, pero el recuento de referencia de este módulo es nocero y `O_TRUNC` no se especificó en `flags`.

## Estándares

Linux.

## Historia

El `delete_module()` no se apoya en la llamada al sistema glibc. No se proporciona ninguna declaración en los encabezados glibc, pero, a través de un quirk de historia, versiones glibc antes de glibc 2.23 exportó un `ABI` por esta llamada al sistema. Por lo tanto, para utilizar esta llamada al sistema, es (antes glibc 2.23) suficiente para declarar manualmente la interfaz en su código; alternativamente, puede invocar la llamada al sistema utilizando `syscall(2)`.

### Linux 2.4 y antes

En Linux 2.4 y antes, la llamada al sistema tomó sólo un argumento:

`int delete_module(const char `**nombre***);**

Si `name` es `NULL`, todos los módulos no utilizados marcados autolimpiados son eliminados.

Algunos detalles adicionales de las diferencias en el comportamiento de `delete_module()` en Linux 2.4 y anteriores no se explican actualmente en esta página manual.

## Notas

El sueño ininterrumpido que puede ocurrir si `O_NONBLOCK` es omitido desde `flags` es considerado indeseable, porque el proceso de sueño se deja en un estado incalculable. Como en Linux 3.7, especificar `O_NONBLOCK` es opcional, pero en futuros kernels es probable que sea obligatorio.

## Véase también

`create_module(2)`, `init_module(2)`, `query_module(2)`, `lsmod(8)`, `modprobe(8)`, `rmmod(8)`
