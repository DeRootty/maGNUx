# execve(2) — ejecutar un programa

> [Repertorio de llamadas](../referencia-es.md) · [Original roff de man-pages 6.20](original/execve.2) · [Licencia](licencias/Linux-man-pages-copyleft.txt)

Copyright 1992, Drew Eckhardt; copyright 2006, Michael Kerrisk; copyright de los autores del proyecto Linux man-pages. SPDX-License-Identifier: Linux-man-pages-copyleft. Traducción no oficial asistida por IA, 17-12-2026; original íntegro, avisos y licencia conservados. Fecha interna 2026-02-08. Traducción de secciones visibles, pendiente de revisión humana.

## Nombre

execve — ejecutar un programa.

## Biblioteca

Biblioteca C estándar (libc, `-lc`).

## Sinopsis

```c
#include <unistd.h>
int execve(const char *path, char *const _Nullable argv[],
           char *const _Nullable envp[]);
```

## Descripción

execve() ejecuta el programa al que se refiere path. El programa que el proceso invocante está ejecutando se reemplaza por un programa nuevo, con pila, montón y segmentos de datos inicializados y no inicializados nuevamente preparados.

path debe ser un ejecutable binario o un script que comience por una línea de la forma:

```text
#!interpreter [optional-arg]
```

Véanse más adelante los detalles de scripts de intérprete.

argv es un vector de punteros a cadenas que se pasan al nuevo programa como argumentos de línea de comandos. Por convención, la primera de esas cadenas, argv[0], debería contener el nombre asociado al archivo que se está ejecutando. El vector debe terminar con un puntero nulo; por tanto, argv[argc] será un puntero nulo en el nuevo programa.

envp es un vector de punteros a cadenas, convencionalmente de la forma clave=valor, que se pasan como entorno del nuevo programa. Debe terminar en un puntero nulo.

Esta página describe detalladamente la llamada al sistema Linux. Para conocer la nomenclatura y las numerosas variantes estándar de libc, a menudo preferibles, incluidas las que buscan en la variable de entorno PATH, véase exec(3).

La función main del nuevo programa puede acceder al vector de argumentos y al entorno si se define así:

```c
int main(int argc, char *argv[], char *envp[])
```

Sin embargo, POSIX.1 no especifica ese tercer argumento de main; según POSIX.1, se debe acceder al entorno mediante la variable externa environ(7).

execve() no retorna si tiene éxito; el segmento de código (text), los datos inicializados, los datos no inicializados (bss) y la pila del proceso invocante se sobrescriben conforme al contenido del programa recién cargado.

Si el programa actual está siendo trazado mediante ptrace, se le envía SIGTRAP después de un execve() exitoso.

Si el bit set-user-ID está establecido en el archivo de programa al que se refiere path, el UID efectivo del invocante pasa a ser el del propietario del archivo. De manera análoga, si está establecido el bit set-group-ID, el GID efectivo pasa a ser el grupo del archivo de programa.

Estas transformaciones de los identificadores efectivos no se realizan (se ignoran los bits set-user-ID y set-group-ID) cuando sucede cualquiera de lo siguiente:

- El atributo no_new_privs está establecido en el hilo invocante (prctl(2)).
- El sistema de archivos subyacente está montado con nosuid (indicador MS_NOSUID de mount(2)).
- El proceso invocante está siendo trazado con ptrace.

Las capacidades del archivo de programa (capabilities(7)) también se ignoran si se cumple cualquiera de las condiciones anteriores.

El UID efectivo del proceso se copia en el UID guardado; análogamente, el GID efectivo se copia en el GID guardado. La copia se efectúa después de los posibles cambios de identificadores efectivos debidos a los bits de modo set-user-ID y set-group-ID.

El UID real, el GID real y los grupos suplementarios del proceso no cambian con execve().

Si el ejecutable es un binario a.out enlazado dinámicamente que contiene stubs de bibliotecas compartidas, al comienzo de la ejecución se llama al enlazador dinámico `ld.so(8)` para llevar a memoria los objetos compartidos necesarios y enlazar el ejecutable con ellos.

Si es un ejecutable ELF enlazado dinámicamente, se usa el intérprete indicado en el segmento PT_INTERP para cargar los objetos compartidos necesarios. Para los binarios enlazados con glibc, suele ser `/lib/ld-linux.so.2` (`ld-linux.so(8)`).

### Efecto sobre atributos del proceso

Se conservan todos los atributos del proceso durante execve(), salvo los siguientes:

- Se restablecen a la disposición por defecto las señales capturadas (signal(7)).
- No se conserva ninguna pila alternativa de señal (sigaltstack(2)).
- No se conservan mapeos de memoria (mmap(2)).
- Se desasocian segmentos de memoria compartida System V asociados (shmat(2)).
- Se eliminan los mapeos de regiones de memoria compartida POSIX (shm_open(3)).
- Se cierran los descriptores de colas de mensajes POSIX abiertas (mq_overview(7)).
- Se cierran los semáforos POSIX con nombre que estén abiertos (sem_overview(7)).
- No se conservan temporizadores POSIX (timer_create(2)).
- Se cierran los flujos de directorios abiertos (opendir(3)).
- No se conservan bloqueos de memoria (mlock(2), mlockall(2)).
- No se conservan manejadores de salida (atexit(3), on_exit(3)).
- El entorno de coma flotante se restablece al valor por defecto (fenv(3)).

Todos los atributos anteriores están especificados en POSIX.1. Los atributos de proceso específicos de Linux que tampoco se conservan durante execve() son:

- El atributo dumpable se establece a 1, salvo cuando se ejecuta un programa set-user-ID, set-group-ID o con capacidades. En esos casos puede restablecerse al valor de /proc/sys/fs/suid_dumpable bajo las circunstancias descritas para PR_SET_DUMPABLE en prctl(2). Los cambios de dumpable pueden hacer que la propiedad de archivos en el directorio /proc/pid del proceso cambie a root:root (proc(5)).
- Se limpia el indicador PR_SET_KEEPCAPS de prctl(2).
- Desde Linux 2.4.36 / 2.6.23, si se ejecuta un programa set-user-ID o set-group-ID, se limpia la señal de muerte del padre configurada por PR_SET_PDEATHSIG de prctl(2).
- El nombre del proceso configurado mediante PR_SET_NAME de prctl(2) (mostrado por ps -o comm) se restablece al nombre del nuevo archivo ejecutable.
- Se limpia el indicador securebits SECBIT_KEEP_CAPS (capabilities(7)).
- La señal de terminación se restablece a SIGCHLD (clone(2)).
- La tabla de descriptores deja de estar compartida, deshaciendo el efecto del indicador CLONE_FILES de clone(2).

Ténganse en cuenta además estos puntos:

- Se destruyen todos los hilos excepto el invocante durante execve(). No se conservan mutex, variables de condición ni otros objetos pthreads.
- Al iniciar el programa se ejecuta el equivalente a setlocale(LC_ALL, "C").
- POSIX.1 especifica que se dejan sin cambios las disposiciones de señales ignoradas o configuradas a su valor por defecto. Especifica una excepción: si SIGCHLD se ignora, una implementación puede mantener su disposición o restablecerla a la predeterminada; Linux la mantiene.
- Se cancelan las operaciones de E/S asíncrona pendientes (aio_read(3), aio_write(3)).
- Para el tratamiento de capacidades durante execve(), véase capabilities(7).
- Por defecto, los descriptores de archivo permanecen abiertos al pasar por execve(). Los marcados close-on-exec se cierran (véase FD_CLOEXEC en fcntl(2)). Si se cierra un descriptor se liberan todos los bloqueos de registros que este proceso haya adquirido sobre el archivo subyacente (fcntl(2)). POSIX.1 indica que, si los descriptores 0, 1 y 2 quedarían cerrados tras execve() y el proceso ganaría privilegios debido al bit set-user-ID o set-group-ID del archivo ejecutado, el sistema puede abrir un archivo no especificado para cada descriptor. En general ningún programa portable, privilegiado o no, puede suponer que los tres permanecerán cerrados tras execve().

### Scripts de intérprete

Un script de intérprete es un archivo de texto con permiso de ejecución y primera línea de la forma:

```text
#!interpreter [optional-arg]
```

interpreter debe ser una ruta válida a un archivo ejecutable. Se invocará con los siguientes argumentos:

```text
interpreter [optional-arg] path arg ...
```

arg ... es la serie de palabras apuntadas por argv en execve(), comenzando por argv[1]. No hay forma de recuperar el argv[0] pasado a la llamada execve().

Para un uso portable, optional-arg debería omitirse o ser una sola palabra (sin espacios en blanco); véase VERSIONES.

Desde Linux 2.6.28, el kernel permite que el intérprete de un script sea a su vez un script. Se permite recursivamente hasta cuatro niveles de recursión: un script puede ser interpretado por otro, y así sucesivamente.

### Límites del tamaño de argumentos y entorno

La mayoría de implementaciones UNIX impone algún límite al tamaño total de las cadenas de argumentos de línea de comandos (argv) y entorno (envp) suministradas al nuevo programa. POSIX.1 permite anunciarlo mediante la constante ARG_MAX (definida en <limits.h> o disponible en tiempo de ejecución mediante sysconf(_SC_ARG_MAX)).

Antes de Linux 2.6.23, la memoria usada para guardar las cadenas de entorno y argumentos se limitaba a 32 páginas, definidas por MAX_ARG_PAGES del kernel. En arquitecturas con páginas de 4 kB, ello da un máximo de 128 kB.

Desde Linux 2.6.23, la mayoría de arquitecturas usa un límite derivado del límite blando de recursos RLIMIT_STACK (getrlimit(2)) vigente al invocar execve(). Se exceptúan las arquitecturas sin unidad de gestión de memoria, que mantienen el límite anterior a Linux 2.6.23. Esto posibilita listas mucho mayores de argumentos y/o entorno.

En estas arquitecturas el tamaño total se limita a un cuarto del tamaño permitido de pila (así el nuevo programa siempre dispone de algo de pila). Además, queda limitado a tres cuartos de la constante del kernel _STK_LIM (8 MiB). Desde Linux 2.6.25, el kernel establece también un mínimo de 32 páginas para ese límite, de modo que incluso fijando RLIMIT_STACK muy bajo, las aplicaciones tienen garantizado al menos el espacio de argumentos y entorno proporcionado hasta Linux 2.6.22 (no había tal garantía en Linux 2.6.23 y 2.6.24). El límite por cadena es además de 32 páginas (MAX_ARG_STRLEN), y el número máximo de cadenas es 0x7FFFFFFF.

## Valor de retorno

En caso de éxito execve() no retorna; en caso de error retorna -1 y establece errno para indicar el error.

## Errores

- E2BIG: el total de bytes de entorno (envp) y lista de argumentos (argv) es demasiado grande, alguna cadena de argumento o entorno es demasiado larga, o la ruta completa del ejecutable es demasiado larga. El byte nulo final cuenta como parte de la longitud.
- EACCES: se deniega permiso de búsqueda en un componente del prefijo de path o del nombre del intérprete del script (path_resolution(7)).
- EACCES: el archivo o intérprete del script no es un archivo regular.
- EACCES: se deniega permiso de ejecución del archivo, intérprete de script o intérprete ELF.
- EACCES: el sistema de archivos está montado como noexec.
- EAGAIN (desde Linux 3.1): tras cambiar el UID real usando una de las llamadas set*uid(), el invocante superaba y sigue superando su límite RLIMIT_NPROC (setrlimit(2)). Véase explicación detallada en NOTAS.
- EFAULT: path o un puntero de argv o envp señala fuera del espacio de direcciones accesible.
- EINVAL: un ejecutable ELF contiene más de un segmento PT_INTERP (intenta indicar más de un intérprete).
- EIO: error de E/S.
- EISDIR: el intérprete ELF es un directorio.
- ELIBBAD: el intérprete ELF tiene formato no reconocido.
- ELOOP: demasiados enlaces simbólicos al resolver path o el nombre del intérprete del script o ELF.
- ELOOP: se alcanzó el límite máximo de recursión en la interpretación de scripts (véase scripts de intérprete). Antes de Linux 3.8 se producía ENOEXEC.
- EMFILE: se alcanzó el límite de descriptores abiertos por proceso.
- ENAMETOOLONG: path demasiado larga.
- ENFILE: se alcanzó el límite global de archivos abiertos.
- ENOENT: no existe path o el intérprete de script o ELF.
- ENOEXEC: el ejecutable no tiene formato reconocido, corresponde a arquitectura incorrecta o presenta otro error de formato que impide ejecutarlo.
- ENOMEM: memoria del kernel insuficiente.
- ENOTDIR: algún componente del prefijo de path o del intérprete de script o ELF no es un directorio.
- EPERM: el sistema de archivos está montado nosuid, el usuario no es superusuario y el archivo tiene el bit set-user-ID o set-group-ID.
- EPERM: el proceso está siendo trazado, el usuario no es superusuario y el archivo tiene el bit set-user-ID o set-group-ID.
- EPERM: una aplicación que desconoce las capacidades («capability-dumb») no obtendría el conjunto completo de capacidades permitidas otorgadas por el archivo ejecutable (capabilities(7)).
- ETXTBSY: el ejecutable especificado estaba abierto para escritura por uno o más procesos.

## Versiones

POSIX no documenta el comportamiento de #!, pero existe, con variaciones, en otros UNIX.

En Linux pueden especificarse argv y envp como NULL; en ambos casos equivale a un puntero a una lista que contiene un único puntero nulo. **¡No se debe aprovechar esta característica errónea no estándar y no portable!** En muchos otros UNIX, argv NULL produce EFAULT. Algunos otros UNIX tratan envp == NULL de la misma manera que Linux.

POSIX.1 indica que los valores devueltos por sysconf(3) deberían mantenerse invariantes durante la vida de un proceso. Sin embargo, desde Linux 2.6.23, si cambia el límite de recursos RLIMIT_STACK, cambia también el valor informado por _SC_ARG_MAX, reflejando el nuevo límite del espacio de argumentos y variables de entorno.

### Scripts de intérprete

El kernel impone una longitud máxima al texto después de #! al comienzo del script; se ignoran caracteres que excedan ese límite. Antes de Linux 5.1 era de 127 caracteres; desde Linux 5.1, de 255.

La semántica de optional-arg difiere entre implementaciones. En Linux toda la cadena posterior al nombre del intérprete se pasa como un argumento único, que puede contener espacios en blanco. Algunos sistemas usan el primer espacio en blanco para finalizar optional-arg. En otros, un script de intérprete puede tener múltiples argumentos y los espacios en optional-arg delimitan esos argumentos.

Linux (como la mayoría de UNIX modernos) ignora los bits set-user-ID y set-group-ID de scripts.

## Estándares

POSIX.1-2024.

## Historia

4.3BSD, SVr4, POSIX.1-1988.

En UNIX V6, la lista de argumentos de exec() terminaba con 0 y la lista de argumentos de main con -1. Por tanto, esa lista de argumentos no podía usarse directamente en una posterior llamada exec(). Desde UNIX V7 ambas terminan en NULL.

## Notas

A veces se describe execve() (y las funciones relacionadas de exec(3)) como ejecución de un «nuevo proceso» o algo similar. Es una descripción muy engañosa: no hay proceso nuevo; muchos atributos del invocante permanecen sin cambios (en particular, el PID). execve() hace que un proceso existente, el invocante, ejecute un nuevo programa.

No pueden trazarse con ptrace(2) los procesos set-user-ID y set-group-ID.

El resultado de montar un sistema de archivos nosuid difiere entre versiones de Linux: algunas rechazan ejecutar archivos set-user-ID y set-group-ID cuando ello otorgaría al usuario poderes que antes no tenía (retornan EPERM); otras simplemente ignoran los bits y ejecutan el programa correctamente.

En la mayoría de fallos de execve(), el control retorna a la imagen ejecutable original y el invocante puede tratar el error. Pero, en raros casos (normalmente por agotamiento de recursos), el fallo puede ocurrir después del punto de no retorno: la imagen original ya se ha desmontado y no pudo construirse por completo la nueva. En estos casos el kernel termina el proceso con SIGSEGV (SIGKILL hasta Linux 3.17).

### execve() y EAGAIN

La explicación ampliada del error EAGAIN que puede ocurrir desde Linux 3.1 es la siguiente.

EAGAIN puede ocurrir si una llamada anterior a setuid(2), setreuid(2) o setresuid(2) hizo cambiar el UID real y provocó que el proceso superase el límite RLIMIT_NPROC; es decir, el número de procesos del nuevo UID real supera el límite. De Linux 2.6.0 a Linux 3.0 esto hacía fallar set*uid(). (Antes de Linux 2.6 no se imponía ese límite a procesos que cambiaban sus UID.)

Desde Linux 3.1 esa situación ya no hace fallar set*uid(), porque generaba con demasiada frecuencia vulnerabilidades en aplicaciones defectuosas que no comprobaban el retorno y suponían que, con privilegios root, la llamada siempre tendría éxito. En cambio set*uid() modifica correctamente el UID real, pero el kernel activa un indicador interno, PF_NPROC_EXCEEDED, para dejar constancia de que se superó RLIMIT_NPROC. Si está establecido y aún se excede el límite al intentar después execve(), esta llamada falla con EAGAIN. Así el kernel garantiza que se sigue aplicando RLIMIT_NPROC al flujo habitual de demonios privilegiados: fork(2) + set*uid() + execve().

Si ya no se excede el límite cuando se invoca execve() (porque entre set*uid() y execve() terminaron otros procesos pertenecientes a ese UID real), execve() tiene éxito y el kernel borra PF_NPROC_EXCEEDED. También se borra si tiene éxito una posterior llamada fork(2) del proceso.

## Ejemplos

El siguiente programa está pensado para ejecutarse mediante el segundo programa que aparece debajo. Se limita a mostrar sus argumentos de línea de comandos, uno por línea. Código de ejemplo original conservado.

```c
/* myecho.c */

#include <stdio.h>
#include <stdlib.h>

int
main(int argc, char *argv[])
{
    for (size_t j = 0; j < argc; j++)
        printf("argv[%zu]: %s\n", j, argv[j]);

    exit(EXIT_SUCCESS);
}
```

Este programa puede usarse para ejecutar el programa especificado mediante su argumento de línea de comandos:

```c
/* execve.c */

#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int
main(int argc, char *argv[])
{
    static char *newargv[] = { NULL, "hello", "world", NULL };
    static char *newenviron[] = { NULL };

    if (argc != 2) {
        fprintf(stderr, "Usage: %s <file-to-exec>\n", argv[0]);
        exit(EXIT_FAILURE);
    }

    newargv[0] = argv[1];

    execve(argv[1], newargv, newenviron);
    perror("execve");   /* execve() returns only on error */
    exit(EXIT_FAILURE);
}
```

Se puede usar el segundo programa para ejecutar el primero así:

```text
$ cc myecho.c -o myecho
$ cc execve.c -o execve
$ ./execve ./myecho
argv[0]: ./myecho
argv[1]: hello
argv[2]: world
```

También se puede demostrar el uso de un intérprete de scripts. Para ello se crea un script cuyo intérprete es nuestro programa myecho:

```text
$ cat > script
#!./myecho script-arg
^D
$ chmod +x script
```

Después se puede usar el programa para ejecutar el script:

```text
$ ./execve ./script
argv[0]: ./myecho
argv[1]: script-arg
argv[2]: ./script
argv[3]: hello
argv[4]: world
```

## Véase también

chmod(2), execveat(2), fork(2), get_robust_list(2), ptrace(2), exec(3), fexecve(3), getauxval(3), getopt(3), system(3), capabilities(7), credentials(7), environ(7), path_resolution(7), `ld.so(8)`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
