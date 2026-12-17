# ioprio_set(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioprio_set.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, International Business Machines Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ioprio_set.2`; SHA-256 `7447dced9420bc929892b6679218496272ff4525fbccc2dbb8d2381f74f85be2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`ioprio_get, ioprio_set` - conseguir/configurar la clase de programación y prioridad I/O

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/ioprio.h>    /* Definition of IOPRIO_* constants */
#include <sys/syscall.h>     /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_ioprio_get, int which, int who);
int syscall(SYS_ioprio_set, int which, int who, int ioprio);
```

`Note`: glibc no proporciona envolturas para estas llamadas al sistema, lo que requiere el uso de `syscall(2)`.

## Descripción

Las llamadas `ioprio_get()` y `ioprio_set()` del sistema consiguen y establecen la clase de programación I/O y prioridad de uno o más hilos.

Los argumentos `which` y `who` identifican los hilos en los que operan las llamadas al sistema. El argumento `which` determina cómo se interpreta `who` y tiene uno de los siguientes valores:

`IOPRIO_WHO_PROCESS`

: `who` es un ID de proceso o ID de hilo que identifica un solo proceso o hilo. Si `who` es 0, entonces opera en el hilo invocante.

`IOPRIO_WHO_PGRP`

: `who` es un grupo de proceso ID identificando a todos los miembros de un grupo de proceso. Si `who` es 0, entonces opera en el grupo de proceso del cual el destinatario es miembro.

`IOPRIO_WHO_USER`

: `who` es un ID de usuario que identifica todos los procesos que tienen un verdadero `UID`.

Si `which` se especifica como `IOPRIO_WHO_PGRP` o `IOPRIO_WHO_USER` al llamar a `ioprio_get()`, y más de un proceso coincide con `who`, entonces la prioridad devuelta será la más alta que se encuentra entre todos los procesos de coincidencia. Se dice que una prioridad es mayor que otra si pertenece a una clase de prioridad superior (`IOPRIO_CLASS_RT` es la clase de prioridad más alta; `IOPRIO_CLASS_IDLE` es la más baja) o si pertenece a la misma clase prioritaria como la prioridad

El argumento `ioprio` dado a `ioprio_set()` es una máscara de bits que especifica tanto la clase de programación como la prioridad a ser asignada al proceso(es) objetivo. Las siguientes macros se utilizan para montar y diseminar valores `ioprio`:

`IOPRIO_PRIO_VALUE(`*class***,***data***)**

: Dada la programación `class` y prioridad (`data`), esta macro combina los dos valores para producir un valor `ioprio`, que se devuelve como resultado de la macro.

`IOPRIO_PRIO_CLASS(`*mask***)**

: Dado `mask` (un valor `ioprio`), este macro devuelve su componente de clase I/O, es decir, uno de los valores `IOPRIO_CLASS_RT`, `IOPRIO_CLASS_BE`, o `IOPRIO_CLASS_IDLE`.

`IOPRIO_PRIO_DATA(`*mask***)**

: Dado `mask` (un valor `ioprio`), este macro devuelve su componente prioritario (`data`).

Vea la sección `NOTES` para más información sobre las clases y prioridades de programación, así como el significado de especificar `ioprio` como 0.

Las prioridades de I/O se apoyan para lecturas y para escrituras sincronizadas (`O_DIRECT`, `O_SYNC`). Las prioridades de I/O no se apoyan para escrituras asincrónicas porque se emiten fuera del contexto del programa ensuciando la memoria, y por lo tanto las prioridades específicas del programa no se aplican.

## Valor de retorno

En caso de éxito, `ioprio_get()` devuelve el valor `ioprio` del proceso con la máxima prioridad I/O de cualquiera de los procesos que coinciden con los criterios especificados en `which` y `who`. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `ioprio_set()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Valor inválido para `which` o `ioprio`. Consulte la sección `NOTES` para clases de agenda disponibles y niveles de prioridad para `ioprio`.

`EPERM`

: El proceso de convocatoria no tiene el privilegio necesario para asignar este `ioprio` al proceso(es) especificado. Consulte la sección `NOTES` para obtener más información sobre los privilegios requeridos para `ioprio_set()`.

`ESRCH`

: No se puede encontrar ningún proceso que coincida con la especificación en `which` y `who`.

## Estándares

Linux.

## Historia

Linux 2.6.13.

## Notas

Dos o más procesos o hilos pueden compartir un contexto I/O. Este será el caso cuando `clone(2)` fue llamado con el `CLONE_IO` indicador. Sin embargo, por defecto, los distintos hilos de un proceso no compartirán el mismo contexto I/O. Esto significa que si desea cambiar la prioridad I/O de todos los hilos en un proceso, puede que necesite llamar `ioprio_set()` en cada uno de los hilos. La identificación de hilo que usted necesita para esta operación es la que es devuelto por `gettid(2)` o `clone(2)`.

Estas llamadas al sistema sólo tienen efecto cuando se utilizan en conjunto con un programador I/O que soporta las prioridades I/O. Como en kernel 2.6.17 el único programador de este tipo es el programador Completamente Justo (`CFQ`) I/O scheduler.

Si no se ha establecido un programador de I/O para un hilo, por defecto la prioridad I/O seguirá el valor `CPU` agradable (`setpriority(2)`). Antes de Linux 2.6.24, una vez que se había establecido una prioridad I/O utilizando `ioprio_set()`, no había manera de restablecer el comportamiento de programación I/O al default. Desde Linux 2.6.24, especificando `ioprio` como 0 se puede utilizar el comportamiento por defecto para resetear.

### Selección de un programador I/O

Los programadores I/O se seleccionan en forma de dispositivo a través del archivo especial `/sys/block/`device`/queue/scheduler`.

Se puede ver el programador I/O actual a través del sistema de archivos `/sys`. Por ejemplo, el siguiente comando muestra una lista de todos los programadores actualmente cargados en el núcleo:

```
$ cat /sys/block/sda/queue/scheduler
noop anticipatory deadline [cfq]
```

El programador rodeado por corchetes es el que se utiliza realmente para el dispositivo (`sda` en el ejemplo). La configuración de otro programador se hace escribiendo el nombre del nuevo programador a este archivo. Por ejemplo, el siguiente comando establecerá el programador para el dispositivo `sda` a `cfq`:

```
$ su
Password:
# echo cfq > /sys/block/sda/queue/scheduler
```

### El programador I/O completamente justo (`CFQ`)

Desde la versión 3 (también conocida como `CFQ` Time Sliced), `CFQ` implementa niveles I/O agradables similares a los de `CPU` scheduling. Estos niveles agradables se agrupan en tres clases de programación, cada una conteniendo uno o más niveles prioritarios:

`IOPRIO_CLASS_RT` (1)

: Esta clase de programación es una prioridad más alta que cualquier otra clase: los procesos de esta clase tienen el primer acceso al disco cada vez. Por lo tanto, esta clase de I/O necesita ser utilizada con algún cuidado: un proceso de tiempo real de I/O puede morir de hambre en todo el sistema. Dentro de la clase de tiempo real, hay 8 niveles de datos de clase (prioridad) que determinan exactamente cuánto tiempo necesita este proceso en cada servicio. El nivel de prioridad más alto en tiempo real es 0; el más bajo es 7. En el futuro, esto podría cambiar para ser más directamente mappable al rendimiento, pasando en una tasa de datos deseada en su lugar.

`IOPRIO_CLASS_BE` (2)

: Esta es la clase de programación de mejores condiciones, que es el predeterminado para cualquier proceso que no haya fijado una prioridad I/O específica. Los datos de clase (prioridad) determina cuánto I/O ancho de banda obtendrá el proceso. Los niveles de prioridad de Best-effort son análogos a `CPU` valores agradables (ver `getpriority(2)`). El nivel de prioridad determina una prioridad relativa a otros procesos en la clase de programación de mejores condiciones. Los niveles de prioridad van desde 0 (más alto) hasta 7 (oeste).

`IOPRIO_CLASS_IDLE` (3)

: Esta es la clase de programación de ocio. Procesos que se ejecutan a este nivel reciben tiempo I/O sólo cuando nadie más necesita el disco. La clase ociosa no tiene datos de clase. Se requiere atención al asignar esta clase prioritaria a un proceso, ya que puede quedar ansiado si los procesos de prioridad superior están constantemente accediendo al disco.

Consulte el archivo fuente del núcleo `Documentation/block/ioprio.rst` para obtener más información sobre el programa `CFQ` I/O y un programa de ejemplo.

### Autorizaciones requeridas para establecer prioridades I/O

La autorización para cambiar la prioridad de un proceso se otorga o se niega sobre la base de dos criterios:

Procesamiento de propiedad

: Un proceso no privilegiado puede establecer la prioridad I/O sólo para un proceso cuyo verdadero `UID` coincide con el verdadero o efectivo `UID` del proceso invocante. Un proceso que tiene la capacidad `CAP_SYS_NICE` puede cambiar la prioridad de cualquier proceso.

¿Cuál es la prioridad deseada

: Los intentos de establecer prioridades muy altas (`IOPRIO_CLASS_RT`) requieren la capacidad `CAP_SYS_ADMIN`. Hasta Linux 2.6.24 también requiere `CAP_SYS_ADMIN` para establecer una prioridad muy baja (`IOPRIO_CLASS_IDLE`), pero desde Linux 2.6.25, esto ya no es necesario.

Una llamada a `ioprio_set()` debe seguir ambas reglas, o la llamada fallará con el error `EPERM`.

## Fallos

glibc todavía no proporciona un archivo de cabecera adecuado que define los prototipos de función y macros descritos en esta página. Definiciones adecuadas se pueden encontrar en `linux/ioprio.h`.

## Véase también

`ionice(1)`, `getpriority(2)`, `open(2)`, `capabilities(7)`, `cgroups(7)`

`Documentation/block/ioprio.rst` en el árbol fuente del núcleo Linux
