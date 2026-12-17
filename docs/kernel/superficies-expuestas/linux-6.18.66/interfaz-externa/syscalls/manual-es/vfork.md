# vfork(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/vfork.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1999, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2006-2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/vfork.2`; SHA-256 `0a9ae37a22984ea07690fa3c599aa471d0c3d2ab34cf998bea60f76c06118554`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 4.

## Nombre

`vfork` - crear un proceso infantil y bloquear a los padres

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
pid_t vfork(void);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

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

(Desde `POSIX.1`) La función `vfork()` tiene el mismo efecto que `fork(2)`, excepto que el comportamiento no está definido si el proceso creado por `vfork()` modifica cualquier otro dato que una variable de tipo `pid_t` utilizado para almacenar el valor de retorno de `vfork()`, o devuelve de la función en la que se llamó `vfork()`, o llama cualquier otra función antes de llamar a `_exit(3)` o una de las funciones de la familia `exec(3)`.

### Descripción de Linux

`vfork()`, al igual que `fork(2)`, crea un proceso infantil del proceso invocante. Para detalles y valor de retorno y errores, consulte `fork(2)`.

`vfork()` es un caso especial de `clone(2)`. Se utiliza para crear nuevos procesos sin copiar las tablas de página del proceso padre. Puede ser útil en aplicaciones sensibles al rendimiento donde se crea un niño que luego emite un `execve(2)`.

`vfork()` difiere de `fork(2)` en que el hilo invocante se suspende hasta que el niño termine (ya sea normalmente, llamando a `_exit(3)`, o anormalmente, después de la entrega de una señal fatal), o hace una llamada a `execve(2)`. Hasta ese punto, el niño comparte toda la memoria con su padre, incluyendo la pila. El niño no debe regresar de la función actual o llamar a `exit(3)` (que tendría el efecto de llamar a los controladores de salida establecidos por el proceso padre y desactivar los búferes `stdio(3)` del padre), pero puede llamar a `_exit(3)`.

Como con `fork(2)`, el proceso infantil creado por `vfork()` hereda copias de varios atributos de proceso del callador (por ejemplo, descriptores de archivos, disposiciones de señalización y directorio de trabajo actual); la llamada `vfork()` difiere sólo en el tratamiento del espacio de dirección virtual, como se describe anteriormente.

Las señales enviadas al padre llegan después de que el niño libera la memoria del padre (es decir, después de que el niño termine o llame a `execve(2)`).

### Descripción histórica

En Linux, `fork(2)` se implementa usando páginas de copia-en-escritura, por lo que la única penalización incurrida por `fork(2)` es el tiempo y la memoria requeridos para duplicar las tablas de página de los padres, y para crear una estructura de tarea única para el niño. Sin embargo, en los malos viejos tiempos un `fork(2)` requeriría hacer una copia completa del espacio de datos del callador, a menudo innecesariamente, ya que normalmente se hace un `exec(3)`. Así, para mayor eficiencia, `BSD` introdujo la llamada al sistema `vfork()`, que no copiaba completamente el espacio de dirección del proceso padre, pero tomó prestado la memoria del padre y el hilo de control hasta que se realizó una llamada a `execve(2)` o una salida.El proceso padre fue suspendido mientras el niño estaba utilizando sus recursos. El uso de `vfork()` fue complicado: por ejemplo, no modificar datos en el proceso padre dependía de saber qué variables se llevaban.

## Versiones

Los requisitos puestos en `vfork()` por las normas son más débiles que los puestos en `fork(2)`, por lo que una implementación donde los dos son sinónimos es compatible. En particular, el programador no puede confiar en el padre que permanece bloqueado hasta que el niño termina o llama `execve(2)`, y no puede confiar en ningún comportamiento específico con respecto a la memoria compartida.

Algunos consideran la semántica de `vfork()` ser una mancha arquitectónica, y el 4.2BSD página de hombre: “Esta llamada al sistema se eliminará cuando se implementen los mecanismos adecuados de compartir el sistema. Los usuarios no deben depender de la semántica de compartir memoria de `vfork` como en ese caso, se hará sinónimo de `fork`. Sin embargo, aunque el hardware moderno de gestión de memoria ha disminuido la diferencia de rendimiento entre `fork(2)` y `vfork()`, hay varias razones por las que Linux y otros sistemas han retenido `vfork()`:

•

: Algunas aplicaciones de rendimiento-críticas requieren la pequeña ventaja de rendimiento conferida por `vfork()`.

•

: `vfork()` puede implementarse en sistemas que carecen de una unidad de gestión de memoria (`MMU`), pero `fork(2)` no se puede implementar en tales sistemas. (`POSIX.1`-2008 Retirada `vfork()` de la norma; `POSIX` racionalidad para el `posix_spawn(3)` función señala que esa función, que proporciona funcionalidad equivalente a `fork(2)`+`exec(3)`, está diseñado para ser implementable en sistemas que carecen de `MMU`.)

•

: En sistemas donde la memoria se limita, `vfork()` evita la necesidad de comprometer temporalmente la memoria (ver la descripción de `/proc/sys/vm/overcommit_memory` en `proc(5)`) para ejecutar un nuevo programa. (Esto puede ser especialmente beneficioso cuando un proceso padre grande desea ejecutar un programa de ayuda pequeña en un proceso infantil.) Por contraste, usar `fork(2)` en este escenario requiere o bien comprometer una cantidad de memoria igual al tamaño del proceso padre terminando (si la sobrecommisión estricta) fuera de la memoria (`OOM`) asesino.

### Notas de Linux

Los manipuladores de horquilla establecidos usando `pthread_atfork(3)` no se llaman cuando un programa multihilo que emplea la biblioteca de hilo `NPTL` llama a `vfork()`. Los manipuladores de horquillas se llaman en este caso en un programa que utiliza la biblioteca de hilo LinuxThreads. (Ver `pthreads(7)` para una descripción de las bibliotecas de hiloción de Linux.)

Una llamada a `vfork()` es equivalente a llamar a `clone(2)` con `flags` especificado como:

```


 CLONE_VM | CLONE_VFORK | SIGCHLD
```

## Estándares

Ninguno.

## Historia

4.3BSD; `POSIX.1`-2001 (pero marcado `OBSOLETE`). `POSIX.1`-2008 elimina la especificación de `vfork()`.

El `vfork()` sistema llamada apareció 3.0BSD. In 4.4BSD se hizo sinónimo de `fork(2)` pero NetBSD lo introdujo de nuevo; ver`http://www.netbsd.org/Documentation/kernel/vfork.html`√. En Linux, ha sido equivalente a `fork(2)` hasta Linux 2.2.0-pre6 o así. Desde Linux 2.2.0-pre9 (en i386, algo más tarde en otras arquitecturas) es una llamada al sistema independiente. 2.0.112.

## Advertencias

El proceso infantil debe tener cuidado de no modificar la memoria de manera no deseada, ya que estos cambios serán vistos por el proceso padre una vez que el niño termina o ejecuta otro programa. A este respecto, los manipuladores de señales pueden ser especialmente problemáticos: si un manejador de señales que se invoca en el niño de `vfork()` cambia la memoria, esos cambios pueden resultar en un estado de proceso inconsistente desde la perspectiva del proceso padre (por ejemplo, los cambios de memoria serían visibles en el archivo no abiertos).

Cuando `vfork()` se llama en un proceso multihilo, sólo el hilo invocante se suspende hasta que el niño termine o ejecute un nuevo programa. Esto significa que el niño está compartiendo un espacio de dirección con otro código de ejecución. Esto puede ser peligroso si otro hilo en el proceso de padre cambia las credenciales (usando `setuid(2)` o similar), ya que ahora hay dos procesos con diferentes niveles de privilegios que se ejecutan en el mismo espacio de direcciones. Como ejemplo de los peligros, supone que un programa multitejido que funciona como root crea un niño que utiliza `vfork()`. Después de `vfork()`, un hilo en el proceso padre deja caer el proceso a un usuario no privilegiado para ejecutar algún código no confiable (por ejemplo, tal vez mediante plug-in abierto con `dlopen(3)`). En este caso, los ataques son posibles donde el proceso padre utiliza `mmap(2)` para mapear en código que será ejecutado por el proceso infantil privilegiado.

## Fallos

Los detalles de la manipulación de la señal son oscuros y difieren entre los sistemas. La página `BSD` man afirma: "Para evitar una posible situación de estancamiento, los procesos que son niños en medio de una `vfork()` nunca se envían a `SIGTTOU` o `SIGTTIN`s; más bien, se permite la salida o `ioctl`s y los intentos de entrada resultan en una indicación de extremo".

## Véase también

`clone(2)`, `execve(2)`, `fork(2)`, `_Fork(3)`, `unshare(2)`, `wait(2)`, `_exit(3)`
