# wait(2), waitpid(2), waitid(2) — esperar un cambio de estado de proceso

> [Repertorio de llamadas](../referencia-es.md) · [Original roff de man-pages 6.20](original/wait.2) · [Remisión waitpid(2)](original/waitpid.2) · [Remisión waitid(2)](original/waitid.2) · [Licencia](licencias/Linux-man-pages-copyleft.txt)

Copyright 1993, Thomas Koenig; copyright 2004, Michael Kerrisk; copyright de los autores del proyecto Linux man-pages. SPDX-License-Identifier: Linux-man-pages-copyleft. Traducción no oficial asistida por IA, 17-12-2026; se conserva el original íntegro con avisos y licencia. Fecha interna 2026-06-05. Traducción de secciones visibles, pendiente de revisión humana. waitpid y waitid remiten a esta página; no se presenta la función C waitpid como una syscall nativa en x86-64.

## Nombre

wait, waitpid, waitid — esperar a que un proceso cambie de estado.

## Biblioteca

Biblioteca C estándar (libc, `-lc`).

## Sinopsis

```c
#include <sys/wait.h>

pid_t wait(int *_Nullable wstatus);
pid_t waitpid(pid_t pid, int *_Nullable wstatus, int options);
int waitid(idtype_t idtype, id_t id,
           siginfo_t *infop, int options);
/* Interfaz glibc/POSIX; véase VERSIONES para la syscall cruda. */
```

Macros de prueba de características necesarias en glibc (feature_test_macros(7)) para waitid():

```c
/* Desde glibc 2.26 */
_XOPEN_SOURCE >= 500 || _POSIX_C_SOURCE >= 200809L
/* glibc 2.25 y anteriores */
_XOPEN_SOURCE
    || /* Desde glibc 2.12: */ _POSIX_C_SOURCE >= 200809L
    || /* glibc <= 2.19: */ _BSD_SOURCE
```

## Descripción

Estas llamadas sirven para esperar cambios de estado en un hijo del proceso invocante y obtener información sobre el hijo que ha cambiado de estado. Se considera cambio de estado: terminación del hijo, parada por señal o reanudación por señal. Cuando un hijo ha terminado, una espera permite al sistema liberar los recursos asociados a él; si no se realiza ninguna espera, permanece en estado «zombi» (véanse NOTAS).

Si un hijo ya cambió de estado, las llamadas retornan inmediatamente. En otro caso, bloquean hasta que un hijo cambie de estado o un manejador de señales interrumpa la llamada (suponiendo que esta no se reinicie automáticamente mediante SA_RESTART de sigaction(2)). En lo sucesivo, se denomina «pendiente de recogida» (waitable) al hijo que cambió de estado y sobre el cual todavía no se ha realizado una espera mediante alguna de estas llamadas.

### wait() y waitpid()

wait() suspende la ejecución del hilo invocante hasta que uno de sus hijos termine. La llamada wait(&wstatus) equivale a:

```c
waitpid(-1, &wstatus, 0);
```

waitpid() suspende la ejecución del hilo invocante hasta que cambie de estado un hijo especificado por pid. Por defecto espera únicamente hijos terminados, pero options permite modificar este comportamiento.

Valores de pid:

- Menor que -1: espera cualquier hijo cuyo ID de grupo de procesos sea el valor absoluto de pid.
- -1: espera cualquier hijo.
- 0: espera cualquier hijo cuyo grupo de procesos sea el del invocante en el momento de la llamada.
- Mayor que 0: espera al hijo cuyo PID sea pid.

options es un OR de cero o más de estas constantes:

- WNOHANG: retorna inmediatamente si no ha terminado ningún hijo.
- WUNTRACED: retorna también si un hijo se ha detenido (sin estar trazado por ptrace(2)). Se proporciona el estado de hijos trazados que se hayan detenido aunque no se especifique esta opción.
- WCONTINUED (desde Linux 2.6.10): retorna asimismo si un hijo detenido se ha reanudado por SIGCONT.

Véanse más adelante las opciones exclusivas de Linux.

Si wstatus no es NULL, wait() y waitpid() guardan el estado en el entero apuntado. Este entero puede examinarse con las macros siguientes, que reciben el entero en sí, no un puntero a él como en las llamadas wait() y waitpid():

- WIFEXITED(wstatus): verdadero si el hijo terminó normalmente, es decir, llamó a exit(3), _exit(3) o retornó desde main().
- WEXITSTATUS(wstatus): estado de salida del hijo, formado por los 8 bits menos significativos del argumento status de exit(3), _exit(3) o del return de main(). Solo debe emplearse si WIFEXITED devolvió verdadero.
- WIFSIGNALED(wstatus): verdadero si el hijo terminó debido a una señal.
- WTERMSIG(wstatus): número de la señal que provocó la terminación. Solo debe emplearse si WIFSIGNALED devolvió verdadero.
- WCOREDUMP(wstatus) (POSIX.1-2024): verdadero si el hijo produjo un volcado de núcleo (core(5)). Solo debe emplearse si WIFSIGNALED devolvió verdadero.
- WIFSTOPPED(wstatus) (POSIX.1-2024): verdadero si el hijo se detuvo por una señal; solo es posible si se usó WUNTRACED o si el hijo está siendo trazado (ptrace(2)).
- WSTOPSIG(wstatus): número de la señal que provocó la parada del hijo. Solo se debe emplear si WIFSTOPPED devolvió verdadero.
- WIFCONTINUED(wstatus) (desde Linux 2.6.10): verdadero si el hijo se reanudó mediante SIGCONT.

### waitid()

Disponible desde Linux 2.6.9, waitid() ofrece un control más preciso de los cambios de estado que se esperan.

Los argumentos idtype e id seleccionan el hijo o hijos, de la siguiente manera:

- idtype == P_PID: espera al hijo cuyo PID coincide con id.
- idtype == P_PIDFD (desde Linux 5.4): espera al hijo referido por el descriptor PID especificado en id (véase pidfd_open(2)).
- idtype == P_PGID: espera cualquier hijo cuyo ID de grupo coincida con id. Desde Linux 5.4, si id es 0, espera cualquier hijo que pertenezca al grupo de procesos del invocante en el momento de la llamada.
- idtype == P_ALL: espera cualquier hijo; se ignora id.

Los cambios de estado se especifican mediante OR de uno o más de los indicadores siguientes en options:

- WEXITED: espera hijos que hayan terminado.
- WSTOPPED: espera hijos detenidos por una señal.
- WCONTINUED: espera hijos antes detenidos y reanudados mediante SIGCONT.

Además pueden incorporarse con OR estos indicadores:

- WNOHANG: igual que en waitpid().
- WNOWAIT: deja al hijo pendiente de recogida; una espera posterior puede obtener nuevamente su estado.

En caso de retorno exitoso, waitid() rellena los siguientes campos de siginfo_t apuntada por infop:

- si_pid: PID del hijo.
- si_uid: UID real del hijo (la mayoría de las demás implementaciones no rellena este campo).
- si_signo: siempre SIGCHLD.
- si_status: estado de salida del hijo proporcionado a _exit(3) o exit(3), o señal que causó terminación, parada o continuación. si_code permite interpretar este campo.
- si_code: CLD_EXITED (el hijo llamó a _exit(3)); CLD_KILLED (terminó por una señal); CLD_DUMPED (terminó por señal y produjo volcado); CLD_STOPPED (detenido por señal); CLD_TRAPPED (el hijo bajo trazado ha incurrido en una trampa); o CLD_CONTINUED (reanudado por SIGCONT).

Si se especificó WNOHANG y no hay hijos pendientes de recogida, waitid() retorna 0 inmediatamente y el estado de la estructura siginfo_t apuntada por infop depende de la implementación. Para distinguir este caso portablemente del caso en que sí había un hijo pendiente, ponga a cero si_pid antes de llamar y compruebe si este campo es distinto de cero tras el retorno.

La corrección técnica 1 (2013) de POSIX.1-2008 añade que, si se especifica WNOHANG y no hay hijos pendientes de recogida, waitid() debe poner a cero si_pid y si_signo. En Linux y demás implementaciones que cumplen esta exigencia no es necesario inicializar si_pid, pero no todas las implementaciones respetan esta disposición de POSIX.1.

## Valor de retorno

- wait(): en caso de éxito, PID del hijo terminado; en caso de fallo, -1.
- waitpid(): en caso de éxito, PID del hijo cuyo estado cambió. Si se indicó WNOHANG y existen uno o más hijos seleccionados por pid que todavía no cambiaron de estado, retorna 0. En caso de fallo, -1.
- waitid(): retorna 0 en caso de éxito o si se indicó WNOHANG y ninguno de los hijos seleccionados por id cambió aún de estado; -1 en caso de fallo.

Si se produce un fallo, todas estas llamadas establecen errno para indicar el error.

## Errores

- EAGAIN: el descriptor PID indicado en id es no bloqueante y el proceso referido no ha terminado.
- ECHILD (wait()): el invocante no tiene hijos pendientes de espera.
- ECHILD (waitpid() o waitid()): el proceso especificado mediante pid (waitpid()) o idtype e id (waitid()) no existe o no es hijo del invocante. Esto puede suceder con el propio hijo si SIGCHLD se configura a SIG_IGN. Véanse también las notas Linux acerca de hilos.
- EINTR: WNOHANG no estaba establecido y se capturó una señal no bloqueada o SIGCHLD; véase signal(7).
- EINVAL: argumento options no válido.
- ESRCH (wait() o waitpid() según la página original): pid es igual a INT_MIN.

## Versiones

### Diferencias entre la biblioteca C y el kernel

wait() es realmente una función de biblioteca que en glibc se implementa llamando a wait4(2).

En ciertas arquitecturas no hay syscall waitpid(); la interfaz se implementa mediante una envoltura C que llama a wait4(2).

La llamada cruda waitid() toma un quinto argumento de tipo struct rusage *. Si no es NULL, se usa para devolver información de uso de recursos del hijo, como wait4(2). Véase getrusage(2).

## Estándares

POSIX.1-2024.

## Historia

SVr4, 4.3BSD, POSIX.1-2001.

## Notas

Un hijo que termina sin que se haya realizado la espera correspondiente se convierte en «zombi». El kernel mantiene un conjunto mínimo de datos del zombi (PID, estado de terminación, información de uso de recursos) para que el padre pueda realizar después una espera y obtenerlos. Hasta ser retirado mediante una espera, el zombi consume una posición en la tabla de procesos del kernel; si se llena, no podrán crearse más procesos. Si termina el padre, sus hijos zombis (si los hay) son adoptados por init(1), o por el proceso subreaper más próximo definido mediante PR_SET_CHILD_SUBREAPER de prctl(2). init(1) realiza automáticamente una espera para retirar zombis.

POSIX.1-2001 especifica que, si la disposición de SIGCHLD se configura a SIG_IGN o se establece SA_NOCLDWAIT para SIGCHLD (sigaction(2)), los hijos que terminan no se convierten en zombis y wait() o waitpid() bloquea hasta que hayan terminado todos los hijos, fallando a continuación con errno = ECHILD. (El POSIX original dejaba sin especificar el comportamiento de SIGCHLD configurada a SIG_IGN. Aunque la disposición por defecto de SIGCHLD es «ignorar», establecerla explícitamente a SIG_IGN produce un tratamiento distinto de los hijos zombis.)

Linux 2.6 cumple los requisitos POSIX. Linux 2.4 y anteriores no: al invocar wait() o waitpid() mientras SIGCHLD se ignora, la llamada se comporta como si no se ignorase, es decir, bloquea hasta que termine el siguiente hijo y retorna su PID y estado.

### Notas de Linux

En el kernel Linux, un hilo planificado por el kernel no es una construcción distinta de un proceso. Un hilo es un proceso creado usando la llamada exclusiva de Linux clone(2); otras rutinas como la llamada portable pthread_create(3) se implementan usando clone(2). Antes de Linux 2.4, un hilo era solo un caso especial de proceso: no podía esperar a los hijos de otro hilo, aunque este perteneciera al mismo grupo de hilos. POSIX exige esa funcionalidad y desde Linux 2.4 un hilo puede esperar (y por defecto espera) a hijos de otros hilos del mismo grupo.

Las siguientes opciones específicas de Linux se utilizan con hijos creados mediante clone(2); desde Linux 4.7 también pueden usarse con waitid():

- __WCLONE: espera solo hijos «clone». Si se omite, espera solo hijos «no clone». Un hijo «clone» no envía ninguna señal al padre al terminar, o envía una distinta de SIGCHLD. Se ignora esta opción si se especifica también __WALL.
- __WALL (desde Linux 2.4): espera todos los hijos, con independencia del tipo («clone» o «no clone»).
- __WNOTHREAD (desde Linux 2.4): no espera a los hijos de otros hilos del mismo grupo; era el comportamiento por defecto antes de Linux 2.4.

Desde Linux 4.7, __WALL está implícito automáticamente si el hijo está siendo trazado con ptrace.

## Fallos

Según POSIX.1-2008, una aplicación que llama a waitid() debe garantizar que infop apunta a una estructura siginfo_t (puntero no nulo). En Linux, si infop es NULL, waitid() tiene éxito y retorna el PID del hijo esperado. Las aplicaciones deben evitar depender de esta característica incoherente, no estándar e innecesaria.

## Ejemplos

El programa siguiente demuestra el uso de fork(2) y waitpid(). Crea un hijo. Si no se proporciona argumento de línea de comandos, el hijo suspende su ejecución con pause(2) para permitir que el usuario le envíe señales. Si se proporciona un argumento, el hijo termina inmediatamente usando como estado de salida el entero indicado. El padre ejecuta un bucle que monitoriza al hijo con waitpid() y utiliza las macros W*() descritas para analizar el estado de espera.

La sesión de terminal que sigue demuestra el uso del programa (original sin cambios).

```text
$ ./a.out &
Child PID is 32360
[1] 32359
$ kill -STOP 32360
stopped by signal 19
$ kill -CONT 32360
continued
$ kill -TERM 32360
killed by signal 15
[1]+  Done                    ./a.out
$
```

### Código fuente del programa

```c
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

int
main(int argc, char *argv[])
{
    int    wstatus;
    pid_t  cpid, w;

    cpid = fork();
    if (cpid == -1) {
        perror("fork");
        exit(EXIT_FAILURE);
    }

    if (cpid == 0) {            /* Code executed by child */
        printf("Child PID is %jd\n", (intmax_t) getpid());
        if (argc == 1)
            pause();                    /* Wait for signals */
        _exit(atoi(argv[1]));

    } else {                    /* Code executed by parent */
        do {
            w = waitpid(cpid, &wstatus, WUNTRACED | WCONTINUED);
            if (w == -1) {
                perror("waitpid");
                exit(EXIT_FAILURE);
            }

            if (WIFEXITED(wstatus)) {
                printf("exited, status=%d\n", WEXITSTATUS(wstatus));
            } else if (WIFSIGNALED(wstatus)) {
                printf("killed by signal %d\n", WTERMSIG(wstatus));
            } else if (WIFSTOPPED(wstatus)) {
                printf("stopped by signal %d\n", WSTOPSIG(wstatus));
            } else if (WIFCONTINUED(wstatus)) {
                printf("continued\n");
            }
        } while (!WIFEXITED(wstatus) && !WIFSIGNALED(wstatus));
        exit(EXIT_SUCCESS);
    }
}
```

## Véase también

clone(2), fork(2), kill(2), ptrace(2), sigaction(2), signal(2), wait4(2), _exit(3), pthread_create(3), core(5), credentials(7), signal(7).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
