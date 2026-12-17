# syslog(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/syslog.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2012-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/syslog.2`; SHA-256 `fe56d0846b6514d5812098cc77e86aeef1a477afde367b1e26b7bc2a2851bef4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 3.

## Nombre

`syslog, klogctl` - leer y/o abrir el anillo de mensaje del núcleo; set `console_loglevel`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>     /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_syslog, int type, char *bufp, int size);
```

```
/* The glibc interface */
#include <sys/klog.h>
```

```
int klogctl(int type, char *bufp, int size);
```

## Descripción

`Note`: Probablemente, usted está buscando la función de la biblioteca C `syslog()`, que habla a `syslogd(8)`; ver `syslog(3)` para obtener más información.

Esta página describe la llamada al sistema del kernel `syslog()`, que se utiliza para controlar el búfer del kernel `printk`(); la función de envoltura glibc para la llamada al sistema se llama `klogctl()`.

### El búfer de registro del núcleo

El núcleo tiene un búfer cíclico de tamaño `LOG_BUF_LEN` en los que los mensajes se dan como argumentos a la función del núcleo `printk()` se almacenan (sin importar su nivel de registro). En los núcleos tempranos, `LOG_BUF_LEN` tenía el valor 4096; desde Linux 1.3.54, era 8192; desde Linux 2.1.113, era 16384; desde Linux 2.4.23/2.6, el valor es una opción de configuración del kernel (`CONFIG_LOG_BUF_SHIFT`, valor predeterminado dependiente de la arquitectura). Desde Linux 2.6.6, el tamaño puede ser consultado con el tipo de comando 10 (ver abajo).

### Comandos

El argumento `type` determina la acción que esta función ha adoptado. La lista siguiente especifica los valores para `type`. Los nombres simbólicos se definen en la fuente del núcleo, pero no se exportan al espacio de usuario; o bien necesitará utilizar los números, o definir los nombres usted mismo.

`SYSLOG_ACTION_CLOSE` (0)

: Cerrar el registro. Actualmente a `NOP`.

`SYSLOG_ACTION_OPEN` (1)

: Abrir el registro. Actualmente a `NOP`.

`SYSLOG_ACTION_READ` (2)

: Lea desde el registro. La llamada espera hasta que el bloque de registro del núcleo no esté vacío, y luego lee a la mayoría de los bytes `len` en el búfer apuntado por `bufp`. La llamada devuelve el número de bytes leídos. Los bytes leídos desde el registro desaparecen del búfer de registro: la información se puede leer sólo una vez. Esta es la función ejecutada por el núcleo cuando un programa de usuario lee `/proc/kmsg`.

`SYSLOG_ACTION_READ_ALL` (3)

: Lea todos los mensajes que quedan en el búfer de anillo, colocándolos en el búfer apuntado por `bufp`. La llamada lee los últimos bytes `len` del búfer de registro (nodestructivamente), pero no leerá más de lo que se escribió en el búfer desde el último comando "búfer de anillo claro" (ver comando 5 abajo)).

`SYSLOG_ACTION_READ_CLEAR` (4)

: Lea y despeje todos los mensajes que quedan en el búfer de anillo. La llamada hace exactamente lo mismo que para un `type` de 3, pero también ejecuta el comando "Búfer de anillo claro".

`SYSLOG_ACTION_CLEAR` (5)

: La llamada ejecuta sólo el comando "clear ring buffer". Los argumentos `bufp` y `size` son ignorados.

: Este comando no aclara el buffer de anillo. En cambio, establece una variable de contabilidad del núcleo que determina los resultados devueltos por comandos 3 (`SYSLOG_ACTION_READ_ALL`) y 4 (`SYSLOG_ACTION_READ_CLEAR`). Este comando no tiene efecto en los comandos 2 (`SYSLOG_ACTION_READ`) y 9 (`SYSLOG_ACTION_SIZE_UNREAD`).

`SYSLOG_ACTION_CONSOLE_OFF` (6)

: El comando guarda el valor actual de `console_loglevel` y luego se establece `console_loglevel` a `minimum_console_loglevel`, de modo que no se imprimen mensajes a la consola. Antes de Linux 2.6.32, el comando simplemente se establece `console_loglevel` a `minimum_console_loglevel`. Ver la discusión de `/proc/sys/kernel/printk`, abajo.

: Los argumentos `bufp` y `size` son ignorados.

`SYSLOG_ACTION_CONSOLE_ON` (7)

: Si se ha realizado un comando `SYSLOG_ACTION_CONSOLE_OFF` anterior, este comando restaura `console_loglevel` al valor que fue guardado por ese comando. Antes de Linux 2.6.32, este comando simplemente establece `console_loglevel` a `default_console_loglevel`. Ver la discusión de `/proc/sys/kernel/printk`, abajo.

: Los argumentos `bufp` y `size` son ignorados.

`SYSLOG_ACTION_CONSOLE_LEVEL` (8)

: La llamada establece `console_loglevel` al valor dado en `size`, que debe ser un entero entre 1 y 8 (inclusive).El núcleo ejecuta silenciosamente un valor mínimo de `minimum_console_loglevel` para `size`. Vea la sección de nivel de registro para detalles. El argumento `bufp` es ignorado.

`SYSLOG_ACTION_SIZE_UNREAD` (9) (desde Linux 2.4.10)

: La llamada devuelve el número de bytes que se pueden leer actualmente en el buffer de registro del núcleo a través del comando 2 (`SYSLOG_ACTION_READ`). Los argumentos `bufp` y `size` son ignorados.

`SYSLOG_ACTION_SIZE_BUFFER` (10) (desde Linux 2.6.6)

: Este comando devuelve el tamaño total del buffer de registro del núcleo. Los argumentos `bufp` y `size` son ignorados.

Todos los comandos excepto 3 y 10 requieren privilegio. En Linux kernels antes de Linux 2.6.37, los tipos de comando 3 y 10 se permiten procesos no privilegiados; ya que Linux 2.6.37, estos comandos se permiten a procesos no privatizados solamente si `/proc/sys/kernel/dmesg_restrict` tiene el valor 0. Antes de Linux 2.6.37, "privileged" significa que el caller tiene la `CAP_SYS_ADMIN` Desde Linux 2.6.37, "privileged" significa que el callador tiene la capacidad `CAP_SYS_ADMIN` (ahora deprecatada para este propósito) o la (nueva) capacidad `CAP_SYSLOG`.

### `/proc/sys/kernel/printk`

`/proc/sys/kernel/printk` es un archivo de escritura que contiene cuatro valores enteros que influyen en el comportamiento del kernel `printk()` al imprimir o registrar mensajes de error. Los cuatro valores son:

`console_loglevel`

: Sólo los mensajes con un nivel de registro inferior al valor de este valor se imprimen a la consola. `DEFAULT_CONSOLE_LOGLEVEL` (7), pero está listo para 4 si la línea de comando del núcleo contiene la palabra "quiet", 10 si la línea de comando del núcleo contiene la palabra "debug", y 15 en caso de falla del núcleo (el 10 y 15 son sólo tontos, y equivalentes a 8). El valor de `console_loglevel` se puede configurar (a un valor en el rango 1–8) por una llamada `syslog()` con `type` de 8.

`default_message_loglevel`

: Este valor se utilizará como nivel de registro para los mensajes `printk()` que no tienen un nivel explícito. Hasta e incluyendo Linux 2.6.38, el valor predeterminado codificado por el valor predeterminado para este campo fue 4 (`KERN_WARNING`); ya que Linux 2.6.39, el valor predeterminado se define por la opción configuración del kernel `CONFIG_DEFAULT_MESSAGE_LOGLEVEL`, que predetermina 4.

`minimum_console_loglevel`

: El valor en este campo es el valor mínimo al que se puede configurar `console_loglevel`.

`default_console_loglevel`

: Este es el valor predeterminado de `console_loglevel`.

### El nivel de registro

Cada mensaje `printk`() tiene su propio nivel de registro. Si el nivel de registro no se especifica explícitamente como parte del mensaje, se omite a `default_message_loglevel`. El significado convencional del nivel de registro es el siguiente:

|  |  |  |
| --- | --- | --- |
| Constante de la pila | Valor de nivel | `Meaning` |
| `KERN_EMERG` | 0 | El sistema es inutilizable |
| `KERN_ALERT` | 1 | Se deben tomar medidas inmediatamente |
| `KERN_CRIT` | 2 | Condiciones críticas |
| `KERN_ERR` | 3 | Condiciones de error |
| `KERN_WARNING` | 4 | Condiciones de alerta |
| `KERN_NOTICE` | 5 | Estado normal pero significativo |
| `KERN_INFO` | 6 | Información |
| `KERN_DEBUG` | 7 | Mensajes de nivel de depuración |

La rutina del kernel `printk()` imprimirá un mensaje en la consola sólo si tiene un nivel de registro inferior al valor de `console_loglevel`.

## Valor de retorno

Para `type` iguales a 2, 3, o 4, una llamada exitosa `syslog()` devuelve el número de bytes leído. `type` 9, `syslog()` devuelve el número de bytes disponibles actualmente para ser leído en el buffer de registro del núcleo. `type` 10, `syslog()` devuelve el tamaño total del búfer de registro del núcleo. Para otros valores de `type`, 0 es devuelto por el éxito.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Malas discusiones (por ejemplo, mala `type`; o para `type` 2, 3, o 4, `buf` es `NULL`, o `size` es menos que cero; o para `type` 8, el `level` está fuera del rango 1 a 8).

`ENOSYS`

: Esta llamada al sistema `syslog()` no está disponible, porque el núcleo fue compilado con la opción `CONFIG_PRINTK` configuración del kernel deshabilitado.

`EPERM`

: Se intentó cambiar `console_loglevel` o despejar el búfer de anillo de mensaje del núcleo por un proceso sin privilegio suficiente (más precisamente: sin la capacidad `CAP_SYS_ADMIN` o `CAP_SYSLOG`).

`ERESTARTSYS`

: La llamada al sistema fue interrumpida por una señal; nada se leía. (Esto sólo se puede ver durante un rastro.)

## Estándares

Linux.

## Historia

Desde el principio, la gente señaló que es lamentable que una llamada al sistema y una rutina de biblioteca del mismo nombre sean animales completamente diferentes.

## Véase también

`dmesg(1)`, `syslog(3)`, `capabilities(7)`
