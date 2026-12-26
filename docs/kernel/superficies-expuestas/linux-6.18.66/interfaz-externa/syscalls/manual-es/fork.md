# fork(2) — crear un proceso hijo

> [Repertorio de llamadas](../referencia-es.md) · [Original roff de man-pages 6.20](original/fork.2) · [Licencia](licencias/Linux-man-pages-copyleft.txt)

Copyright 2006, Michael Kerrisk; copyright de los autores del proyecto Linux man-pages. SPDX-License-Identifier: Linux-man-pages-copyleft. Traducción no oficial asistida por IA, 17-12-2026; original íntegro y permisos conservados. Fecha interna 2026-06-05. Traducción de todas las secciones visibles, pendiente de revisión humana.

## Nombre

fork — crear un proceso hijo.

## Biblioteca

Biblioteca C estándar (libc, `-lc`).

## Sinopsis

```c
#include <unistd.h>
pid_t fork(void);
```

## Descripción

fork() crea un proceso nuevo duplicando el proceso invocante. El nuevo proceso se denomina hijo, y el invocante, padre.

El proceso hijo y el padre se ejecutan en espacios de memoria separados. En el momento de fork(), ambos espacios tienen el mismo contenido. Las escrituras en memoria, los mapeos de archivos (mmap(2)) y las eliminaciones de mapeos (munmap(2)) que realiza uno de los procesos no afectan al otro.

El hijo es un duplicado exacto del padre salvo por los siguientes puntos:

- El hijo tiene un identificador de proceso propio y único; este PID no coincide con el identificador de ningún grupo de procesos (setpgid(2)) ni sesión existente.
- El identificador de proceso padre del hijo es el PID del padre.
- El hijo no hereda los bloqueos en memoria del padre (mlock(2), mlockall(2)).
- Los contadores de uso de recursos (getrusage(2)) y tiempo de CPU (times(2)) del hijo se ponen a cero.
- Inicialmente el conjunto de señales pendientes del hijo está vacío (sigpending(2)).
- El hijo no hereda los ajustes de semáforos del padre (semop(2)).
- El hijo no hereda los bloqueos de registros asociados al proceso del padre (fcntl(2)). En cambio, sí hereda los bloqueos asociados a descripciones de archivo abiertas de fcntl(2) y los bloqueos flock(2).
- El hijo no hereda temporizadores del padre (setitimer(2), alarm(2), timer_create(2)).
- El hijo no hereda operaciones asíncronas de E/S pendientes del padre (aio_read(3), aio_write(3)) ni sus contextos de E/S asíncrona (io_setup(2)).

Todos los atributos de la lista anterior están especificados en POSIX.1. El padre y el hijo también difieren en los siguientes atributos de proceso específicos de Linux:

- El hijo no hereda notificaciones de cambios de directorio (dnotify) del padre; véase F_NOTIFY en fcntl(2).
- La configuración PR_SET_PDEATHSIG de prctl(2) se restablece, de modo que el hijo no recibe señal cuando termina su padre.
- El valor por defecto de holgura temporal de temporizadores (timer slack) se establece al valor actual del padre. Véase PR_SET_TIMERSLACK en prctl(2).
- Los mapeos de memoria marcados mediante MADV_DONTFORK de madvise(2) no se heredan al realizar fork().
- La memoria de los intervalos de direcciones marcados mediante MADV_WIPEONFORK de madvise(2) se pone a cero en el hijo tras fork(). La configuración MADV_WIPEONFORK permanece vigente para dichos intervalos en el hijo.
- La señal de terminación del hijo es siempre SIGCHLD (véase clone(2)).
- Los bits de permiso de acceso a puertos configurados mediante ioperm(2) no se heredan; el hijo debe activar los que necesite mediante ioperm(2).

Ténganse en cuenta además los siguientes puntos:

- El hijo se crea con un solo hilo, el que invocó fork(). Se replica en el hijo todo el espacio de direcciones virtual del padre, incluidos los estados de mutex, variables de condición y otros objetos pthreads; pthread_atfork(3) puede ayudar a tratar los problemas derivados de ello.
- Tras fork() en un programa multihilo, el hijo solo puede invocar con seguridad funciones seguras frente a señales asíncronas (signal-safety(7)) hasta que invoque execve(2).
- El hijo hereda copias del conjunto de descriptores de archivos abiertos del padre. Cada descriptor del hijo referencia la misma descripción de archivo abierto (open(2)) que su correspondiente descriptor del padre. Comparten, por ello, indicadores de estado del archivo abierto, desplazamiento del archivo y atributos de E/S dirigida por señales (F_SETOWN y F_SETSIG en fcntl(2)).
- El hijo hereda copias del conjunto de descriptores de colas de mensajes abiertas del padre (mq_overview(7)). Cada descriptor referencia la misma descripción de cola de mensajes abierta que el descriptor correspondiente del padre. Los descriptores comparten por tanto los mismos indicadores (mq_flags).
- El hijo hereda copias de los flujos de directorios abiertos del padre (opendir(3)). POSIX.1 indica que los flujos de directorio correspondientes del padre y del hijo pueden compartir posición; en Linux/glibc no la comparten.

## Valor de retorno

En caso de éxito se devuelve el PID del hijo en el padre y cero en el hijo. Si falla, retorna -1 en el padre, no se crea ningún hijo y se establece errno para indicar el error.

## Errores

- EAGAIN: se alcanzó un límite impuesto por el sistema al número de hilos. Puede deberse a:
  - El límite blando de recursos RLIMIT_NPROC (setrlimit(2)), que limita procesos e hilos por UID real.
  - El límite global del kernel para procesos e hilos, /proc/sys/kernel/threads-max (proc(5)).
  - El máximo de PID, /proc/sys/kernel/pid_max (proc(5)).
  - El límite PID (pids.max) impuesto por el controlador de cgroups de número de procesos (PIDs).
- EAGAIN: el invocante usa la política de planificación SCHED_DEADLINE y no tiene configurado el indicador reset-on-fork. Véase sched(7).
- ENOMEM: fork() no pudo asignar las estructuras necesarias del kernel por escasez de memoria.
- ENOMEM: se intentó crear un hijo en un espacio de nombres PID cuyo proceso init terminó. Véase pid_namespaces(7).
- ENOSYS: esta plataforma no admite fork() (por ejemplo, hardware sin unidad de gestión de memoria).
- ERESTARTNOINTR (desde Linux 2.6.17): una señal interrumpió la llamada y esta será reiniciada. Solo es visible durante una traza.

## Versiones

### Diferencias entre biblioteca C y kernel

Desde glibc 2.3.3, en lugar de invocar la llamada al sistema fork() del kernel, la envoltura fork() de glibc proporcionada como parte de su implementación de hilos NPTL invoca clone(2) con indicadores que producen el mismo efecto que la llamada tradicional. Una llamada a fork() equivale a clone(2) especificando únicamente SIGCHLD como flags. La envoltura de glibc invoca los manejadores de fork establecidos mediante pthread_atfork(3).

### Seguridad ante señales asíncronas

_Fork(3) es una variante de fork(2) segura frente a señales asíncronas.

## Estándares

POSIX.1-2024.

## Historia

4.3BSD, SVr4, POSIX.1-1988.

## Notas

En Linux, fork() se implementa usando páginas de copia al escribir (copy-on-write); por ello el coste que supone es el tiempo y la memoria requeridos para duplicar las tablas de páginas del padre y crear una estructura de tarea única para el hijo.

## Ejemplos

Véanse pipe(2) y wait(2) para más ejemplos.

El ejemplo original se conserva sin alterar el comportamiento ni traducir las cadenas de salida:

```c
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <unistd.h>

int
main(void)
{
    pid_t pid;

    if (signal(SIGCHLD, SIG_IGN) == SIG_ERR) {
        perror("signal");
        exit(EXIT_FAILURE);
    }
    pid = fork();
    switch (pid) {
    case -1:
        perror("fork");
        exit(EXIT_FAILURE);
    case 0:
        puts("Child exiting.");
        fflush(stdout);
        _exit(EXIT_SUCCESS);
    default:
        printf("Child is PID %jd\n", (intmax_t) pid);
        puts("Parent exiting.");
        exit(EXIT_SUCCESS);
    }
}
```

## Véase también

clone(2), execve(2), exit(2), _exit(3), setrlimit(2), unshare(2), vfork(2), wait(2), daemon(3), _Fork(3), pthread_atfork(3), capabilities(7), credentials(7).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
