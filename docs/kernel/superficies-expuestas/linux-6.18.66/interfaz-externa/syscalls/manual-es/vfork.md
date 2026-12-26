# vfork(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/vfork.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-023.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1999, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2006-2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/vfork.2`; SHA-256 `0a9ae37a22984ea07690fa3c599aa471d0c3d2ab34cf998bea60f76c06118554`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 4.

## Nombre

`vfork` — crear un proceso hijo y bloquear al padre

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
pid_t vfork(void);
```

Macros de prueba de características requeridas por glibc (véase `feature_test_macros(7)`):

`vfork()`:

```


    Since glibc 2.12:

        (_XOPEN_SOURCE >= 500) && ! (_POSIX_C_SOURCE >= 200809L)

            || /* Since glibc 2.19: */ _DEFAULT_SOURCE

            || /* glibc <= 2.19: */ _BSD_SOURCE

    Before glibc 2.12:

        _BSD_SOURCE || _XOPEN_SOURCE >= 500
```

## Descripción

### Descripción estándar

(Según `POSIX.1`) La función `vfork()` tiene el mismo efecto que `fork(2)`, excepto que el comportamiento queda indefinido si el proceso creado por `vfork()` modifica algún dato distinto de una variable de tipo `pid_t` usada para almacenar el valor de retorno de `vfork()`, retorna de la función en que se llamó a `vfork()` o llama a cualquier otra función antes de invocar con éxito `_exit(3)` o una función de la familia `exec(3)`.

### Descripción de Linux

Al igual que `fork(2)`, `vfork()` crea un proceso hijo del proceso invocante. Véase `fork(2)` para conocer los detalles, el valor de retorno y los errores.

`vfork()` es un caso especial de `clone(2)`. Permite crear procesos sin copiar las tablas de páginas del proceso padre. Puede ser útil en aplicaciones sensibles al rendimiento que crean un hijo para que llame inmediatamente a `execve(2)`.

A diferencia de `fork(2)`, `vfork()` suspende el hilo invocante hasta que el hijo termina o llama a `execve(2)`. La terminación puede ser normal, mediante `_exit(3)`, o anormal, tras recibir una señal fatal. Hasta entonces, el hijo comparte con el padre toda la memoria, incluida la pila. El hijo no debe retornar de la función actual ni llamar a `exit(3)`, que ejecutaría los manejadores de salida instalados por el padre y vaciaría sus búferes de `stdio(3)`. Sí puede llamar a `_exit(3)`.

Como con `fork(2)`, el hijo creado mediante `vfork()` hereda copias de diversos atributos del proceso invocante, como los descriptores de archivo, las disposiciones de las señales y el directorio de trabajo actual. En este aspecto, `vfork()` solo difiere en el tratamiento del espacio de direcciones virtuales descrito anteriormente.

Las señales enviadas al padre se entregan una vez que el hijo deja de utilizar la memoria del padre, es decir, cuando termina o llama a `execve(2)`.

### Descripción histórica

Linux implementa `fork(2)` mediante páginas con copia en escritura. Por ello, su único coste es el tiempo y la memoria necesarios para duplicar las tablas de páginas del padre y crear una estructura de tarea propia para el hijo. Antiguamente, `fork(2)` exigía copiar por completo el espacio de datos del invocante, a menudo innecesariamente, ya que lo habitual era llamar a `exec(3)` inmediatamente después.

Para mejorar la eficiencia, BSD introdujo la llamada al sistema `vfork()`. En vez de copiar íntegramente el espacio de direcciones del padre, tomaba prestados su memoria y su hilo de control hasta que se llamaba a `execve(2)` o se producía la salida. El padre permanecía suspendido mientras el hijo utilizaba sus recursos. Usar `vfork()` era delicado. Por ejemplo, para evitar modificar datos del padre había que saber qué variables se almacenaban en registros.

## Versiones

Los estándares imponen menos requisitos a `vfork()` que a `fork(2)`, de modo que una implementación en la que ambas sean equivalentes cumple esos requisitos. En particular, el programador no puede dar por supuesto que el padre permanecerá bloqueado hasta que el hijo termine o llame a `execve(2)`, ni contar con un comportamiento concreto respecto a la memoria compartida.

Algunos consideran la semántica de `vfork()` un defecto de diseño. El manual de 4.2BSD decía lo siguiente.

> Esta llamada al sistema se eliminará cuando se implementen mecanismos adecuados para compartir recursos del sistema. Los usuarios no deberían depender de la semántica de memoria compartida de `vfork`, ya que entonces se hará equivalente a `fork`.

Aunque el hardware moderno de gestión de memoria ha reducido la diferencia de rendimiento entre `fork(2)` y `vfork()`, Linux y otros sistemas han conservado `vfork()` por varios motivos.

- Algunas aplicaciones en las que el rendimiento es crítico necesitan la pequeña ventaja que ofrece `vfork()`.
- `vfork()` se puede implementar en sistemas sin unidad de gestión de memoria (MMU), mientras que `fork(2)` no. POSIX.1-2008 retiró `vfork()` del estándar. La justificación de POSIX para `posix_spawn(3)` indica que esta función, equivalente en funcionalidad a `fork(2)` seguido de `exec(3)`, se diseñó para poder implementarse en sistemas sin MMU.
- Cuando la memoria es escasa, `vfork()` evita tener que comprometer memoria temporalmente para ejecutar otro programa (véase `/proc/sys/vm/overcommit_memory` en `proc(5)`). Esto puede resultar especialmente útil si un proceso padre grande quiere ejecutar un pequeño programa auxiliar en un hijo. En esas circunstancias, `fork(2)` exige comprometer tanta memoria como el tamaño del padre si se aplica un control estricto de la sobreasignación, o bien sobreasignar memoria con el riesgo de que el mecanismo de gestión de falta de memoria (OOM killer) termine algún proceso.

### Notas de Linux

Cuando un programa multihilo que utiliza NPTL llama a `vfork()`, no se invocan los manejadores de bifurcación registrados con `pthread_atfork(3)`. En esta situación sí se invocan si el programa utiliza LinuxThreads. Véase `pthreads(7)` para una descripción de las bibliotecas de hilos de Linux.

Una llamada a `vfork()` equivale a llamar a `clone(2)` con el siguiente valor de `flags`.

```


 CLONE_VM | CLONE_VFORK | SIGCHLD
```

## Estándares

Ninguno.

## Historia

4.3BSD y POSIX.1-2001 (marcada como obsoleta). POSIX.1-2008 eliminó la especificación de `vfork()`.

La llamada al sistema `vfork()` apareció en 3.0BSD. En 4.4BSD pasó a ser equivalente a `fork(2)`, pero NetBSD volvió a introducirla (véase la [documentación de NetBSD](http://www.netbsd.org/Documentation/kernel/vfork.html)). En Linux fue equivalente a `fork(2)` hasta aproximadamente Linux 2.2.0-pre6. Desde Linux 2.2.0-pre9 en i386, y algo después en otras arquitecturas, es una llamada al sistema independiente. glibc incorporó soporte en la versión 2.0.112.

## Advertencias

El hijo debería evitar modificar la memoria involuntariamente, pues el padre verá esos cambios cuando el hijo termine o ejecute otro programa. Los manejadores de señales pueden ser especialmente problemáticos. Si un manejador invocado en el hijo de `vfork()` modifica la memoria, el estado del proceso puede resultar incoherente desde la perspectiva del padre. Por ejemplo, el padre vería los cambios en la memoria, pero no los cambios en el estado de los descriptores de archivo abiertos.

Cuando un proceso multihilo llama a `vfork()`, solo se suspende el hilo invocante hasta que el hijo termina o ejecuta otro programa. El hijo comparte así el espacio de direcciones con otro código en ejecución. Si otro hilo del padre cambia las credenciales mediante `setuid(2)` o una función similar, dos procesos con distintos niveles de privilegios se ejecutan en el mismo espacio de direcciones.

El manual ilustra el riesgo con un programa multihilo que se ejecuta como root y crea un hijo mediante `vfork()`. Después, un hilo del padre reduce los privilegios del proceso a los de un usuario sin privilegios para ejecutar código no fiable, por ejemplo, un complemento cargado con `dlopen(3)`. En ese caso cabe la posibilidad de que el proceso padre mapee mediante `mmap(2)` código que se ejecutará en el hijo privilegiado.

## Fallos

Los detalles del tratamiento de señales son poco claros y varían entre sistemas. Según el manual de BSD, «para evitar un posible interbloqueo, nunca se envían las señales `SIGTTOU` ni `SIGTTIN` a los procesos hijos mientras está en curso una llamada a `vfork()`. Se permiten la salida y las operaciones `ioctl`, y los intentos de lectura reciben una indicación de fin de archivo».

## Véase también

`clone(2)`, `execve(2)`, `fork(2)`, `_Fork(3)`, `unshare(2)`, `wait(2)`, `_exit(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
