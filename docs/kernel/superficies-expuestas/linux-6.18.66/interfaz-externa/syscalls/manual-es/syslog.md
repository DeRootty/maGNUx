# syslog(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/syslog.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 21-12-2026 (CD-20261221-101). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-101.md).

Autoría: Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2012-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/syslog.2`; SHA-256 `fe56d0846b6514d5812098cc77e86aeef1a477afde367b1e26b7bc2a2851bef4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 3.

## Nombre

`syslog`, `klogctl` — leer y/o vaciar el búfer circular de mensajes del núcleo; establecer `console_loglevel`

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

**Nota:** probablemente se esté buscando la función `syslog()` de la biblioteca C, que se comunica con `syslogd(8)`; véase `syslog(3)` para más detalles.

Esta página describe la llamada al sistema `syslog()` del núcleo, que se utiliza para controlar el búfer de `printk()` del núcleo; la función envoltorio de glibc para la llamada al sistema se denomina `klogctl()`.

### El búfer de registro del núcleo

El núcleo dispone de un búfer circular de tamaño `LOG_BUF_LEN` en el que se almacenan los mensajes pasados como argumentos a la función `printk()` del núcleo (independientemente de su nivel de registro). En los primeros núcleos, `LOG_BUF_LEN` tenía el valor 4096; desde Linux 1.3.54 era 8192; desde Linux 2.1.113 era 16384; desde Linux 2.4.23/2.6, el valor es una opción de configuración del núcleo (`CONFIG_LOG_BUF_SHIFT`, con un valor predeterminado que depende de la arquitectura). Desde Linux 2.6.6 se puede consultar el tamaño mediante el comando de tipo 10 (véase más abajo).

### Comandos

El argumento `type` determina la acción que realiza esta función. La lista siguiente especifica los valores de `type`. Los nombres simbólicos están definidos en el código fuente del núcleo, pero no se exportan al espacio de usuario; habrá que utilizar los números o definir los nombres de forma explícita.

`SYSLOG_ACTION_CLOSE` (0)

: Cerrar el registro. Actualmente no realiza ninguna operación (NOP).

`SYSLOG_ACTION_OPEN` (1)

: Abrir el registro. Actualmente no realiza ninguna operación (NOP).

`SYSLOG_ACTION_READ` (2)

: Leer del registro. La llamada espera hasta que el búfer de registro del núcleo no esté vacío y, a continuación, lee como máximo `len` bytes en el búfer al que apunta `bufp`. Devuelve el número de bytes leídos. Los bytes leídos del registro desaparecen del búfer de registro: la información solo puede leerse una vez. Esta es la función que ejecuta el núcleo cuando un programa de usuario lee `/proc/kmsg`.

`SYSLOG_ACTION_READ_ALL` (3)

: Leer todos los mensajes que quedan en el búfer circular y colocarlos en el búfer al que apunta `bufp`. La llamada lee los últimos `len` bytes del búfer de registro (de forma no destructiva), pero no lee más de lo que se escribió en el búfer desde el último comando de vaciado del búfer circular (véase el comando 5 más abajo). La llamada devuelve el número de bytes leídos.

`SYSLOG_ACTION_READ_CLEAR` (4)

: Leer y vaciar todos los mensajes que quedan en el búfer circular. La llamada realiza exactamente lo mismo que con un `type` de 3, pero además ejecuta el comando de vaciado del búfer circular.

`SYSLOG_ACTION_CLEAR` (5)

: La llamada ejecuta únicamente el comando de vaciado del búfer circular. Se ignoran los argumentos `bufp` y `size`.

: Este comando no vacía realmente el búfer circular. En su lugar, establece una variable de control interno del núcleo que determina los resultados que devuelven los comandos 3 (`SYSLOG_ACTION_READ_ALL`) y 4 (`SYSLOG_ACTION_READ_CLEAR`). No tiene efecto sobre los comandos 2 (`SYSLOG_ACTION_READ`) y 9 (`SYSLOG_ACTION_SIZE_UNREAD`).

`SYSLOG_ACTION_CONSOLE_OFF` (6)

: El comando guarda el valor actual de `console_loglevel` y después establece `console_loglevel` a `minimum_console_loglevel`, de modo que no se imprimen mensajes en la consola. Antes de Linux 2.6.32, simplemente establecía `console_loglevel` a `minimum_console_loglevel`. Véase la explicación de `/proc/sys/kernel/printk` más abajo.

: Se ignoran los argumentos `bufp` y `size`.

`SYSLOG_ACTION_CONSOLE_ON` (7)

: Si se ha ejecutado anteriormente un comando `SYSLOG_ACTION_CONSOLE_OFF`, este comando restaura `console_loglevel` al valor guardado por aquel. Antes de Linux 2.6.32, simplemente establecía `console_loglevel` a `default_console_loglevel`. Véase la explicación de `/proc/sys/kernel/printk` más abajo.

: Se ignoran los argumentos `bufp` y `size`.

`SYSLOG_ACTION_CONSOLE_LEVEL` (8)

: La llamada establece `console_loglevel` al valor indicado en `size`, que debe ser un entero entre 1 y 8, ambos inclusive. El núcleo impone silenciosamente `minimum_console_loglevel` como valor mínimo de `size`. Véase la sección dedicada al nivel de registro para más detalles.

: Se ignora el argumento `bufp`.

`SYSLOG_ACTION_SIZE_UNREAD` (9) (desde Linux 2.4.10)

: La llamada devuelve el número de bytes actualmente disponibles para su lectura en el búfer de registro del núcleo mediante el comando 2 (`SYSLOG_ACTION_READ`).

: Se ignoran los argumentos `bufp` y `size`.

`SYSLOG_ACTION_SIZE_BUFFER` (10) (desde Linux 2.6.6)

: Este comando devuelve el tamaño total del búfer de registro del núcleo.

: Se ignoran los argumentos `bufp` y `size`.

Todos los comandos excepto el 3 y el 10 requieren privilegios. En los núcleos Linux anteriores a Linux 2.6.37, se permite a los procesos sin privilegios utilizar los comandos de tipo 3 y 10; desde Linux 2.6.37, solo se permite a los procesos sin privilegios utilizar estos comandos si `/proc/sys/kernel/dmesg_restrict` tiene el valor 0. Antes de Linux 2.6.37, «privilegiado» significa que el llamante dispone de la capacidad `CAP_SYS_ADMIN`. Desde Linux 2.6.37, «privilegiado» significa que el llamante dispone de la capacidad `CAP_SYS_ADMIN` (actualmente desaconsejada para esta finalidad) o de la (nueva) capacidad `CAP_SYSLOG`.

### `/proc/sys/kernel/printk`

`/proc/sys/kernel/printk` es un archivo en el que se puede escribir y que contiene cuatro valores enteros que influyen en el comportamiento de `printk()` del núcleo al imprimir o registrar mensajes de error. Los cuatro valores son:

`console_loglevel`

: Solo se imprimen en la consola los mensajes con un nivel de registro inferior a este valor. El valor predeterminado de este campo es `DEFAULT_CONSOLE_LOGLEVEL` (7), pero se establece a 4 si la línea de órdenes del núcleo contiene la palabra «quiet», a 10 si contiene la palabra «debug» y a 15 en caso de fallo del núcleo (10 y 15 carecen de utilidad adicional y equivalen a 8). El valor de `console_loglevel` puede establecerse (en el intervalo de 1 a 8) mediante una llamada a `syslog()` con `type` igual a 8.

`default_message_loglevel`

: Este valor se utiliza como nivel de registro de los mensajes de `printk()` que no tienen un nivel explícito. Hasta Linux 2.6.38 inclusive, el valor predeterminado codificado directamente para este campo era 4 (`KERN_WARNING`); desde Linux 2.6.39, el valor predeterminado viene definido por la opción de configuración del núcleo `CONFIG_DEFAULT_MESSAGE_LOGLEVEL`, cuyo valor predeterminado es 4.

`minimum_console_loglevel`

: El valor de este campo es el valor mínimo que se puede asignar a `console_loglevel`.

`default_console_loglevel`

: Es el valor predeterminado de `console_loglevel`.

### El nivel de registro

Cada mensaje de `printk()` tiene su propio nivel de registro. Si el nivel de registro no se especifica explícitamente como parte del mensaje, se utiliza el valor de `default_message_loglevel`. El significado convencional del nivel de registro es el siguiente:

| Constante del núcleo | Nivel | Significado |
| --- | ---: | --- |
| `KERN_EMERG` | 0 | El sistema es inutilizable |
| `KERN_ALERT` | 1 | Se deben tomar medidas inmediatamente |
| `KERN_CRIT` | 2 | Condiciones críticas |
| `KERN_ERR` | 3 | Condiciones de error |
| `KERN_WARNING` | 4 | Condiciones de advertencia |
| `KERN_NOTICE` | 5 | Condición normal pero significativa |
| `KERN_INFO` | 6 | Información |
| `KERN_DEBUG` | 7 | Mensajes de depuración |

La rutina `printk()` del núcleo solo imprimirá un mensaje en la consola si tiene un nivel de registro inferior al valor de `console_loglevel`.

## Valor de retorno

Para `type` igual a 2, 3 o 4, una llamada satisfactoria a `syslog()` devuelve el número de bytes leídos. Para `type` igual a 9, `syslog()` devuelve el número de bytes actualmente disponibles para su lectura en el búfer de registro del núcleo. Para `type` igual a 10, `syslog()` devuelve el tamaño total del búfer de registro del núcleo. Para los demás valores de `type`, se devuelve 0 si la llamada tiene éxito.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: Argumentos no válidos (por ejemplo, `type` no válido; o, para `type` 2, 3 o 4, `buf` es `NULL` o `size` es inferior a cero; o, para `type` 8, `level` está fuera del intervalo de 1 a 8).

`ENOSYS`

: Esta llamada al sistema `syslog()` no está disponible porque el núcleo se compiló con la opción de configuración `CONFIG_PRINTK` deshabilitada.

`EPERM`

: Un proceso sin privilegios suficientes intentó cambiar `console_loglevel` o vaciar el búfer circular de mensajes del núcleo (más precisamente, sin disponer de la capacidad `CAP_SYS_ADMIN` o `CAP_SYSLOG`).

`ERESTARTSYS`

: La llamada al sistema fue interrumpida por una señal; no se leyó nada. (Esto solo puede observarse durante una traza.)

## Estándares

Linux.

## Historia

Desde el principio se señaló que resulta desafortunado que una llamada al sistema y una rutina de biblioteca del mismo nombre sean cosas completamente distintas.

## Véase también

`dmesg(1)`, `syslog(3)`, `capabilities(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
