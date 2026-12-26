# ioprio_set(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioprio_set.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-039.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2006, International Business Machines Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ioprio_set.2`; SHA-256 `7447dced9420bc929892b6679218496272ff4525fbccc2dbb8d2381f74f85be2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`ioprio_get, ioprio_set` - consultar o establecer la clase de planificación y la prioridad de E/S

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

**Nota.** glibc no ofrece envoltorios para estas llamadas al sistema, por lo que se requiere `syscall(2)`.

## Descripción

Las llamadas al sistema `ioprio_get()` e `ioprio_set()` consultan y establecen, respectivamente, la clase de planificación y la prioridad de E/S de uno o varios hilos.

Los argumentos `which` y `who` identifican los hilos sobre los que actúan las llamadas. El valor de `which` determina cómo se interpreta `who`.

- `IOPRIO_WHO_PROCESS`. `who` es un identificador de proceso o de hilo que designa un único proceso o hilo. Si `who` vale 0, se opera sobre el hilo invocante.
- `IOPRIO_WHO_PGRP`. `who` es un identificador de grupo de procesos que designa a todos los miembros del grupo. Si `who` vale 0, se opera sobre el grupo de procesos al que pertenece el invocante.
- `IOPRIO_WHO_USER`. `who` es un identificador de usuario que designa a todos los procesos cuyo UID real coincide con ese valor.

Si se llama a `ioprio_get()` con `which` igual a `IOPRIO_WHO_PGRP` o `IOPRIO_WHO_USER` y varios procesos coinciden con `who`, se devuelve la prioridad más alta de todos ellos. Una prioridad es superior a otra si pertenece a una clase de mayor prioridad (`IOPRIO_CLASS_RT` es la más alta y `IOPRIO_CLASS_IDLE` la más baja) o si, dentro de la misma clase, su nivel de prioridad es superior. Un número menor indica un nivel de prioridad mayor.

El argumento `ioprio` de `ioprio_set()` es una máscara de bits que especifica la clase de planificación y la prioridad que se asignarán a los procesos de destino. Las siguientes macros permiten componer y descomponer los valores de `ioprio`.

- `IOPRIO_PRIO_VALUE(class, data)` combina la clase de planificación `class` y la prioridad `data` y devuelve el valor `ioprio` resultante.
- `IOPRIO_PRIO_CLASS(mask)` devuelve el componente de clase de E/S del valor `ioprio` contenido en `mask`. Los valores posibles son `IOPRIO_CLASS_RT`, `IOPRIO_CLASS_BE` e `IOPRIO_CLASS_IDLE`.
- `IOPRIO_PRIO_DATA(mask)` devuelve el componente de prioridad (`data`) del valor `ioprio` contenido en `mask`.

El apartado Notas amplía la información sobre las clases y prioridades de planificación y explica qué significa asignar el valor 0 a `ioprio`.

Las prioridades de E/S se admiten para las lecturas y las escrituras síncronas (`O_DIRECT`, `O_SYNC`). Las escrituras asíncronas se emiten fuera del contexto del programa que modificó la memoria, por lo que las prioridades específicas de ese programa no son aplicables y estas escrituras no admiten prioridades de E/S.

## Valor de retorno

En caso de éxito, `ioprio_get()` devuelve el valor `ioprio` del proceso con mayor prioridad de E/S entre todos los que cumplen los criterios de `which` y `who`. En caso de error, devuelve -1 y establece `errno` para indicar el error.

En caso de éxito, `ioprio_set()` devuelve 0. En caso de error, devuelve -1 y establece `errno` para indicar el error.

## Errores

- `EINVAL`. Valor inválido de `which` o `ioprio`. Véanse en Notas las clases de planificación y los niveles de prioridad disponibles para `ioprio`.
- `EPERM`. El proceso invocante carece del privilegio necesario para asignar este valor de `ioprio` a los procesos especificados. Véanse en Notas los privilegios requeridos por `ioprio_set()`.
- `ESRCH`. No se encontró ningún proceso que cumpliera los criterios de `which` y `who`.

## Estándares

Linux.

## Historia

Linux 2.6.13.

## Notas

Dos o más procesos o hilos pueden compartir un contexto de E/S. Así ocurre cuando se llama a `clone(2)` con `CLONE_IO`. Por defecto, los distintos hilos de un proceso no comparten el mismo contexto de E/S. Por tanto, para cambiar la prioridad de E/S de todos los hilos de un proceso puede ser necesario llamar a `ioprio_set()` para cada hilo. El identificador de hilo necesario para esta operación es el que devuelve `gettid(2)` o `clone(2)`.

Estas llamadas al sistema solo tienen efecto con un planificador de E/S que admita prioridades de E/S. En la versión 2.6.17 del núcleo, el único planificador que las admitía era Completely Fair Queuing (CFQ).

Si no se ha establecido un planificador de E/S para un hilo, su prioridad de E/S sigue por defecto el valor *nice* de la CPU (`setpriority(2)`). Antes de Linux 2.6.24, una vez establecida la prioridad de E/S mediante `ioprio_set()`, no había forma de restablecer el comportamiento predeterminado de la planificación de E/S. Desde Linux 2.6.24 se puede restablecer especificando 0 en `ioprio`.

### Selección de un planificador de E/S

El planificador de E/S se selecciona para cada dispositivo mediante el fichero especial `/sys/block/device/queue/scheduler`, donde `device` representa el dispositivo.

Se puede consultar el planificador actual en el sistema de archivos `/sys`. Por ejemplo, la siguiente orden muestra todos los planificadores cargados en el núcleo en ese momento.

```
$ cat /sys/block/sda/queue/scheduler
noop anticipatory deadline [cfq]
```

Los corchetes señalan el planificador que utiliza el dispositivo (`sda` en el ejemplo). Para cambiarlo, se escribe en ese fichero el nombre del nuevo planificador. La siguiente orden selecciona `cfq` para `sda`.

```
$ su
Password:
# echo cfq > /sys/block/sda/queue/scheduler
```

### El planificador de E/S Completely Fair Queuing (CFQ)

Desde la versión 3, también conocida como CFQ Time Sliced, CFQ implementa niveles *nice* de E/S similares a los de planificación de CPU. Se agrupan en tres clases de planificación, cada una con uno o más niveles de prioridad.

- **`IOPRIO_CLASS_RT` (1)**. Es la clase de E/S en tiempo real. Tiene prioridad sobre todas las demás y sus procesos siempre acceden primero al disco. Debe usarse con cuidado porque un solo proceso de E/S en tiempo real puede privar al resto del sistema de acceso al disco. Dentro de esta clase hay ocho niveles de datos de clase (prioridad) que determinan cuánto tiempo necesita el proceso utilizar el disco en cada turno de servicio. El nivel más alto es 0 y el más bajo es 7. En el futuro, para relacionar la prioridad más directamente con el rendimiento, podría pasarse en su lugar una tasa de datos deseada.
- **`IOPRIO_CLASS_BE` (2)**. Es la clase de mejor esfuerzo (*best effort*), predeterminada para cualquier proceso que no haya establecido una prioridad de E/S específica. Los datos de clase (prioridad) determinan el ancho de banda de E/S que recibirá el proceso. Los niveles son análogos a los valores *nice* de CPU (véase `getpriority(2)`). El nivel determina la prioridad relativa a los demás procesos de esta clase y va de 0 (máxima) a 7 (mínima).
- **`IOPRIO_CLASS_IDLE` (3)**. Es la clase de inactividad. Sus procesos solo reciben tiempo de E/S cuando nadie más necesita el disco. Esta clase carece de datos de clase. Hay que asignarla con cuidado, pues un proceso podría quedar indefinidamente sin servicio si otros de mayor prioridad acceden al disco constantemente.

El fichero `Documentation/block/ioprio.rst` del árbol de fuentes del núcleo ofrece más información sobre el planificador CFQ y un programa de ejemplo.

### Permisos necesarios para establecer prioridades de E/S

El permiso para cambiar la prioridad de un proceso depende de dos criterios.

- **Titularidad del proceso.** Un proceso sin privilegios solo puede establecer la prioridad de E/S de un proceso cuyo UID real coincida con el UID real o efectivo del invocante. Un proceso con la capacidad `CAP_SYS_NICE` puede cambiar la prioridad de cualquier proceso.
- **Prioridad deseada.** Establecer prioridades muy altas (`IOPRIO_CLASS_RT`) requiere la capacidad `CAP_SYS_ADMIN`. Hasta Linux 2.6.24 inclusive, establecer una prioridad muy baja (`IOPRIO_CLASS_IDLE`) también requería `CAP_SYS_ADMIN`. Desde Linux 2.6.25 ya no se exige para esa clase.

La llamada a `ioprio_set()` debe cumplir ambas reglas o fallará con `EPERM`.

## Fallos

glibc aún no proporciona una cabecera adecuada que defina los prototipos de función y las macros descritos en esta página. Pueden encontrarse definiciones adecuadas en `linux/ioprio.h`.

## Véase también

`ionice(1)`, `getpriority(2)`, `open(2)`, `capabilities(7)`, `cgroups(7)`

`Documentation/block/ioprio.rst` en el árbol fuente del núcleo Linux

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
