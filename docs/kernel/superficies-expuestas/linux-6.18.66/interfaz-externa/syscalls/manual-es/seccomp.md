# seccomp(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/seccomp.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2017 Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2012, Will Drewry <wad@chromium.org>; Copyright 2017, Tyler Hicks <tyhicks@canonical.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/seccomp.2`; SHA-256 `7dd603b9c0e46845fb7c45d6ab16f8992fa39e4d5262658bfba82f994eef497c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 6.

## Nombre

seccomp - operar en estado de Computación Seguro del proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/seccomp.h>  /* Definition of SECCOMP_* constants */
#include <linux/filter.h>   /* Definition of struct sock_fprog */
#include <linux/audit.h>    /* Definition of AUDIT_* constants */
#include <linux/signal.h>   /* Definition of SIG* constants */
#include <sys/ptrace.h>     /* Definition of PTRACE_* constants */
#include <sys/syscall.h>    /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_seccomp, unsigned int operation, unsigned int flags,
            void *args);
```

`Note`: glibc no proporciona envoltura para `seccomp()`, necesitando el uso de `syscall(2)`.

## Descripción

La llamada al sistema `seccomp()` funciona en el estado de la llamada Secure Computing (seccomp).

Actualmente, Linux soporta los siguientes valores `operation`:

`SECCOMP_SET_MODE_STRICT`

: El único sistema llama que el hilo invocante está permitido hacer son `read(2)`, `write(2)`, `_exit(3)` (pero no `exit_group(2)`), y `sigreturn(2)`. Otras llamadas al sistema resultan en la terminación del hilo invocante, o la terminación del proceso completo con el `SIGKILL` señal cuando hay sólo un hilo. El modo de cálculo seguro estricto es útil para aplicaciones de numeración que pueden necesitar ejecutar código byte no confiable, tal vez obtenido mediante la lectura de una tubería o socket.

: Tenga en cuenta que aunque el hilo invocante ya no puede llamar a `sigprocmask(2)`, puede utilizar `sigreturn(2)` para bloquear todas las señales aparte de `SIGKILL` y `SIGSTOP`. Esto significa que `alarm(2)` (por ejemplo) no es suficiente para restringir el tiempo de ejecución del proceso. En lugar, para rescindir fiablemente el proceso, `SIGKILL` debe ser utilizado. Esto se puede hacer utilizando `timer_create(2)` con `SIGEV_SIGNAL` y `sigev_signo` configurado a `SIGKILL`, o utilizando `setrlimit(2)` para establecer el límite duro para `RLIMIT_CPU`.

: Esta operación está disponible sólo si el núcleo está configurado con `CONFIG_SECCOMP` habilitado.

: El valor de `flags` debe ser 0, y `args` debe ser `NULL`.

: Esta operación es funcionalmente idéntica a la llamada:

```
prctl(PR_SET_SECCOMP, SECCOMP_MODE_STRICT);
    
```

`SECCOMP_SET_MODE_FILTER`

: Las llamadas permitidas son definidas por un puntero a un filtro de paquete Berkeley (`BPF`) que pasa a través de `args`. Este argumento es un puntero a `struct sock_fprog`; puede ser diseñado para filtrar llamadas arbitrarias del sistema y argumentos de llamada al sistema. Si el filtro es inválido, `seccomp()` falla, volviendo `EINVAL` en `errno`.

: Si `fork(2)` o `clone(2)` se permite por el filtro, cualquier proceso infantil se limitará a los mismos filtros de llamada al sistema como el padre. Si se permite `execve(2)`, los filtros existentes se conservarán a través de una llamada a `execve(2)`.

: Para utilizar la operación `SECCOMP_SET_MODE_FILTER`, el hilo invocante debe tener la capacidad `CAP_SYS_ADMIN` en su espacio de nombres de usuario, o el hilo debe tener ya el conjunto `no_new_privs` bit. Si ese bit no fue ya fijado por un ancestro de este hilo, el hilo debe hacer la siguiente llamada:

```
prctl(PR_SET_NO_NEW_PRIVS, 1);
    
```

: De lo contrario, el `SECCOMP_SET_MODE_FILTER` operación falla y devoluciones `EACCES` in in ingles `errno`. Este requisito garantiza que un proceso no privilegiado no pueda aplicar un filtro malicioso y luego invocar un programa de usuario-ID u otro programa privilegiado utilizando `execve(2)`, por lo tanto potencialmente comprometer ese programa. (Tal filtro malicioso podría, por ejemplo, causar un intento de utilizar `setuid(2)` para establecer las IDs de usuario del callador a valores no cero para volver en lugar de 0 sin hacer que el sistema llame. Así, el programa podría ser engañado para retener privilegios superusuarios en circunstancias donde es posible influir en él para hacer cosas peligrosas porque en realidad no dejó caer privilegios.)

: Si `prctl(2)` o `seccomp()` se permite por el filtro adjunto, se pueden añadir más filtros. Esto aumentará el tiempo de evaluación, pero permite una mayor reducción de la superficie de ataque durante la ejecución de un hilo.

: La operación `SECCOMP_SET_MODE_FILTER` está disponible sólo si el núcleo está configurado con `CONFIG_SECCOMP_FILTER` habilitado.

: Cuando `flags` es 0, esta operación es funcionalmente idéntica a la llamada:

```
prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, args);
    
```

: El reconocido `flags` son:

`SECCOMP_FILTER_FLAG_LOG` (desde Linux 4.14)

: Todas las acciones de devolución de filtros excepto `SECCOMP_RET_ALLOW` deben ser registradas. Un administrador puede anular esta indicador de filtro evitando que acciones específicas se hayan iniciado a través del archivo `/proc/sys/kernel/seccomp/actions_logged`.

`SECCOMP_FILTER_FLAG_NEW_LISTENER` (desde Linux 5.0)

: Después de instalar con éxito el programa de filtro, devuelva un nuevo descriptor de archivo de notificación de espacio-usuario. (La indicador de close-on-exec está establecida para el descriptor de archivo.) Cuando el filtro devuelve `SECCOMP_RET_USER_NOTIF` una notificación se enviará a este descriptor de archivos.

: Como máximo puede instalarse un filtro seccomp que utilice el indicador `SECCOMP_FILTER_FLAG_NEW_LISTENER` por hilo.

: Vea `seccomp_unotify(2)` para más detalles.

`SECCOMP_FILTER_FLAG_SPEC_ALLOW` (desde Linux 4.17)

: Desactivar la mitigación de bypass de la tienda especulativa.

`SECCOMP_FILTER_FLAG_TSYNC`

: Al agregar un nuevo filtro, sincronice todos los demás hilos del proceso invocante al mismo árbol de filtro seccomp. Un "árbol de filtro" es la lista ordenada de filtros acoplados a un hilo. (Ataching filtros idénticos en separado `seccomp()` llamadas resultados en diferentes filtros desde esta perspectiva.)

: Si cualquier hilo no puede sincronizarse con el mismo árbol de filtro, la llamada no adjuntará el nuevo filtro seccomp, y fallará, devolviendo el primer ID de hilo encontrado que no puede sincronizar. La sincronización fallará si otro hilo en el mismo proceso está en `SECCOMP_MODE_STRICT` o si se ha adjuntado nuevos filtros seccomp a sí mismo, divergiendo del árbol de filtro del hilo invocante.

`SECCOMP_FILTER_FLAG_TSYNC_ESRCH` (desde Linux 5.7)

: Fail con `ESRCH` en lugar de devolver el ID de hilo en falla de sincronización si se especificó `SECCOMP_FILTER_FLAG_TSYNC`.

: Si esta indicador no está lista, usando `SECCOMP_FILTER_FLAG_NEW_LISTENER` y `SECCOMP_FILTER_FLAG_TSYNC` juntos resultados en `EINVAL`.

`SECCOMP_FILTER_FLAG_WAIT_KILLABLE_RECV` (desde Linux 5.19)

: Ignora las señales no mortales hasta que el supervisor envíe una respuesta.

: La indicador `SECCOMP_FILTER_FLAG_NEW_LISTENER` debe ser establecida.

`SECCOMP_GET_ACTION_AVAIL` (desde Linux 4.14)

: Prueba para ver si una acción es compatible con el núcleo. Esta operación es útil para confirmar que el núcleo sabe de una acción de devolución de filtros más recientemente añadido ya que el núcleo trata todas las acciones desconocidas como `SECCOMP_RET_KILL_PROCESS`.

: El valor de `flags` debe ser 0, y `args` debe ser un puntero a una acción de retorno de filtro no firmada 32-bit.

`SECCOMP_GET_NOTIF_SIZES` (desde Linux 5.0)

: Obtenga los tamaños de las estructuras de notificación seccomp espacio-usuario. Dado que estas estructuras pueden evolucionar y crecer con el tiempo, este comando puede ser utilizado para determinar cuánto memoria asignar para enviar y recibir notificaciones.

: El valor de `flags` debe ser 0, y `args` debe ser un puntero a `struct seccomp_notif_sizes`, que tiene el siguiente formulario:

```
struct seccomp_notif_sizes

    __u16 seccomp_notif;      /* Size of notification structure */

    __u16 seccomp_notif_resp; /* Size of response structure */

    __u16 seccomp_data;       /* Size of 'struct seccomp_data' */
};
    
```

: Vea `seccomp_unotify(2)` para más detalles.

### Filtros

Al agregar filtros a través de `SECCOMP_SET_MODE_FILTER`, `args` apunta a un programa de filtro:

```
struct sock_fprog {

    unsigned short      len;    /* Number of BPF instructions */

    struct sock_filter *filter; /* Pointer to array of

                                   BPF instructions */
};
```

Cada programa debe contener una o más instrucciones `BPF`:

```
struct sock_filter {            /* Filter block */

    __u16 code;                 /* Actual filter code */

    __u8  jt;                   /* Jump true */

    __u8  jf;                   /* Jump false */

    __u32 k;                    /* Generic multiuse field */
};
```

Al ejecutar las instrucciones, el programa `BPF` funciona en el sistema de llamadas información disponible (es decir, utilizar el modo de dirección `BPF_ABS`) como un buffer (sólo para leer) del siguiente formulario:

```
struct seccomp_data {

    int   nr;                   /* System call number */

    __u32 arch;                 /* AUDIT_ARCH_* value

                                   (see <linux/audit.h>) */

    __u64 instruction_pointer;  /* CPU instruction pointer */

    __u64 args[6];              /* Up to 6 system call arguments */
};
```

Debido a que la numeración de llamadas al sistema varía entre arquitecturas y algunas arquitecturas (por ejemplo, x86-64) permiten el código del espacio-usuario para utilizar las convenciones de llamadas de múltiples arquitecturas (y la convención que se utiliza puede variar a lo largo de la vida de un proceso que utiliza `execve(2)` para ejecutar binarios que emplean las diferentes convenciones), es generalmente necesario verificar el valor del campo `arch`.

Se recomienda encarecidamente utilizar un enfoque de lista de permisos siempre que sea posible porque ese enfoque es más robusto y sencillo. Una lista de denegación tendrá que actualizarse cuando se añada una llamada de sistema potencialmente peligrosa (o un indicador o opción peligrosa si se encuentran en una lista de denegación), y a menudo es posible alterar la representación de un valor sin alterar su significado, lo que lleva a un desvío de la lista de denegación. `Caveats` abajo.

El campo `arch` no es único para todas las convenciones de llamadas. El x86-64 `ABI` y el x32 `ABI` usan `AUDIT_ARCH_X86_64` como `arch`, y corren en los mismos procesadores. En cambio, la máscara `__X32_SYSCALL_BIT` se utiliza en el número de llamada al sistema para distinguir los dos ABIs.

Esto significa que una política debe negar todas las syscalls con `__X32_SYSCALL_BIT` o debe reconocer syscalls con y sin `__X32_SYSCALL_BIT` set. Una lista de llamadas al sistema a ser negado basado en `nr` que no contiene también valores `nr` con `__X32_SYSCALL_BIT` set puede ser superado por un programa malicioso que establece `__X32_SYSCALL_BIT`.

Adicionalmente, kernels anteriores a Linux 5.4 incorrectamente permitido `nr` en los rangos 512-547 así como las siscalls no x32 correspondientes ORed con `__X32_SYSCALL_BIT`. Por ejemplo, `nr` == 521 y `nr` == (101 | `__X32_SYSCALL_BIT`) resultaría en invocaciones de `ptrace(2)` con potencialmente confundido x32-vs-`x86_64` semántica en el núcleo. Las políticas destinadas a trabajar en los núcleos antes de Linux 5.4 deben asegurarse de que niegan o de otro modo manejan correctamente estas llamadas al sistema. En Linux 5.4 y más reciente, tales llamadas al sistema fallarán con el error `ENOSYS`, sin hacer nada.

El campo `instruction_pointer` proporciona la dirección de la instrucción de la máquina-idioma que realizó la llamada al sistema. Esto podría ser útil en conjunto con el uso de `/proc/`pid`/maps` para realizar cheques basados en qué región (mapping) del programa hizo la llamada al sistema. (Probablemente, es prudente bloquear las llamadas `mmap(2)` y `mprotect(2)` sistema para evitar que el programa subvertir tales cheques.)

Cuando se verifican los valores `args`, tener en cuenta que los argumentos a menudo se truncan silenciosamente antes de ser procesados, pero después de la seccomp Por ejemplo, esto sucede si el i386 `ABI` se utiliza en un x86-64 kernel: aunque el núcleo normalmente no mirará más allá del 32 más bajos de los argumentos, los valores de la totalidad 64- los registros de bits estarán presentes en los seccomp datos. Un ejemplo menos sorprendente es que si el x86-64 `ABI` se utiliza para realizar una llamada al sistema que toma un argumento del tipo `int`, la mitad más significativa del registro de argumentos es ignorada por la llamada al sistema, pero visible en los datos seccomp.

A seccomp filter devuelve un valor 32-bit que consiste en dos partes: los bits 16 más significativos (correspondiendo a la máscara definida por la constante `SECCOMP_RET_ACTION_FULL`) contienen uno de los valores de "acción" enumerados a continuación; los menos significativos 16-bits (definidos por la constante `SECCOMP_RET_DATA`) son "datos" para estar asociados con este valor de retorno.

Si existen varios filtros, todos se ejecutan, en orden inverso de su adición al árbol de filtro, es decir, el filtro más recientemente instalado se ejecuta primero. (Nota que todos los filtros serán llamados incluso si uno de los filtros anteriores devuelve `SECCOMP_RET_KILL`. Esto se hace para simplificar el código del núcleo y para proporcionar una pequeña velocidad en la ejecución de conjuntos de filtros evitando un cheque para este caso poco común.) El primer valor de retorno de la evaluación anterior con sus datos acompañantes) devueltos por ejecución de todos los filtros.

Al disminuir el orden de precedencia, los valores de acción que pueden ser devueltos por un filtro seccomp son:

`SECCOMP_RET_KILL_PROCESS` (desde Linux 4.14)

: Este valor resulta en la terminación inmediata del proceso, con un basurero. La llamada al sistema no se ejecuta. Al contrario de `SECCOMP_RET_KILL_THREAD` abajo, todos los hilos en el grupo de hilos se terminan. (Para una discusión de grupos de hilos, vea la descripción de el indicador `CLONE_THREAD` en `clone(2)`.)

: El proceso termina como si fuera asesinado por una señal `SIGSYS`. Incluso si un manipulador de señal ha sido registrado para `SIGSYS`, el manejador será ignorado en este caso y el proceso siempre termina. A un proceso padre que está esperando en este proceso (utilizando `waitpid(2)` o similar), el devuelto `wstatus` indicará que su hijo fue terminado como si por una señal `SIGSYS`.

`SECCOMP_RET_KILL_THREAD` (o `SECCOMP_RET_KILL`)

: Este valor resulta en la terminación inmediata del hilo que hizo la llamada al sistema. La llamada al sistema no se ejecuta. Otros hilos en el mismo grupo de hilos continuarán ejecutando.

: El hilo termina como si fuera asesinado por una señal `SIGSYS`. Véase `SECCOMP_RET_KILL_PROCESS` arriba.

: Antes de Linux 4.11, cualquier proceso terminado de esta manera no desencadenaría un coredump (aunque `SIGSYS` está documentado en `signal(7)` como una acción predeterminada de terminación con un vertedero de núcleo). Desde Linux 4.11, un proceso de un solo hilo desperdiciará el núcleo si termina de esta manera.

: Con la adición de `SECCOMP_RET_KILL_PROCESS` en Linux 4.14, `SECCOMP_RET_KILL_THREAD` fue agregado como sinónimo para `SECCOMP_RET_KILL`, para distinguir más claramente las dos acciones.

: Nota: el uso de `SECCOMP_RET_KILL_THREAD` para matar un solo hilo en un proceso multitelector es probable que abandone el proceso en un estado permanentemente inconsistente y posiblemente corrupto.

`SECCOMP_RET_TRAP`

: Este valor resulta en el kernel enviando una señal de dirección de hilo `SIGSYS` al hilo de activación. (La llamada al sistema no se ejecuta.) Se establecerán varios campos en la estructura `siginfo_t` (ver `sigaction(2)`) asociada a la señal:

•

: `si_signo` contendrá `SIGSYS`.

•

: `si_call_addr` mostrará la dirección de la instrucción de llamada al sistema.

•

: `si_syscall` y `si_arch` indicarán qué llamada al sistema fue intentado.

•

: `si_code` contendrá `SYS_SECCOMP`.

•

: `si_errno` contendrá la porción `SECCOMP_RET_DATA` del valor de retorno del filtro.

: El contador del programa será como si la llamada al sistema hubiera ocurrido (es decir, el contador del programa no apuntará a la instrucción de llamadas al sistema). El registro de valor de retorno contendrá un valor dependiente de la arquitectura; si reanudar la ejecución, establecerlo a algo apropiado para la llamada al sistema. (La dependencia de la arquitectura es porque reemplazarlo con `ENOSYS` podría sobreescribir alguna información útil.)

`SECCOMP_RET_ERRNO`

: Este valor resulta en la porción `SECCOMP_RET_DATA` del valor de retorno del filtro que se pasa al espacio de usuario como el valor `errno` sin ejecutar la llamada al sistema.

`SECCOMP_RET_USER_NOTIF` (desde Linux 5.0)

: A continuación, el sistema llama a un proceso de control de espacio-usuario adjunto para permitir que ese proceso decida qué hacer con la llamada al sistema. Si no hay un supervisor adjunto (ya sea porque el filtro no fue instalado con el `SECCOMP_FILTER_FLAG_NEW_LISTENER` indicador o porque el descriptor de archivo estaba cerrado), el filtro devuelve `ENOSYS` (similar a lo que sucede cuando un filtro regresa `SECCOMP_RET_TRACE` y no hay ningún rastreador). `seccomp_unotify(2)` para más detalles.

: Tenga en cuenta que el proceso de control no será notificado si otro filtro devuelve un valor de acción con una precedencia mayor que `SECCOMP_RET_USER_NOTIF`.

`SECCOMP_RET_TRACE`

: Cuando se devuelve, este valor hará que el núcleo trate de notificar a un rastreador `ptrace(2)` antes de ejecutar la llamada al sistema. Si no hay ningún rastreador presente, la llamada al sistema no se ejecuta y devuelve un estado de fracaso con `errno` set a `ENOSYS`.

: Se notificará un rastreador si solicita `PTRACE_O_TRACESECCOMP` utilizando `ptrace(PTRACE_SETOPTIONS)`. El trazador será notificado de un `PTRACE_EVENT_SECCOMP` y la porción `SECCOMP_RET_DATA` del valor de retorno del filtro estará disponible para el trazador a través de `PTRACE_GETEVENTMSG`.

: El rastreador puede saltar la llamada al sistema cambiando el número de llamada al sistema a -1. Alternativamente, el rastreador puede cambiar la llamada al sistema solicitada cambiando la llamada al sistema a un número de llamada válido del sistema. Si el rastreador pide que se salte la llamada al sistema, entonces la llamada al sistema parece devolver el valor que el trazador pone en el registro de valor de retorno.

: Antes de Linux 4.8, el cheque seccomp no se ejecutará de nuevo después de que se notifique el trazador. (Esto significa que, en los núcleos antiguos, seccomp-basuras basadas no debe permitir el uso de `ptrace(2)`—incluso de otros procesos de sandboxes—sin cuidado extremo; los ptracers pueden utilizar este mecanismo para escapar de la caja de arena seccomp.)

: Tenga en cuenta que un proceso de trazador no será notificado si otro filtro devuelve un valor de acción con una precedencia mayor que `SECCOMP_RET_TRACE`.

`SECCOMP_RET_LOG` (desde Linux 4.14)

: Este valor resulta en la llamada al sistema que se ejecuta después de que se haya iniciado la acción de devolución del filtro. Un administrador puede anular la iniciación de esta acción a través del archivo `/proc/sys/kernel/seccomp/actions_logged`.

`SECCOMP_RET_ALLOW`

: Este valor resulta en la llamada al sistema que se ejecuta.

Si se especifica un valor de acción distinto de uno de los anteriores, la acción de filtro se trata como `SECCOMP_RET_KILL_PROCESS` (ya que Linux 4.14) o `SECCOMP_RET_KILL_THREAD` (en Linux 4.13 y anteriormente).

### `/proc` interfaces

Los archivos del directorio `/proc/sys/kernel/seccomp` proporcionan información y configuración adicional seccomp:

`actions_avail` (desde Linux 4.14)

: Una lista ordenada de solo lectura de las acciones de retorno del filtro seccomp en forma de cadenas. De izquierda a derecha, el orden de precedencia es decreciente. La lista representa el conjunto de acciones de retorno del filtro seccomp que admite el kernel.

`actions_logged` (desde Linux 4.14)

: Una lista de lectura-escritura ordenada de seccomp acciones de devolución de filtro que se permiten iniciar sesión. Escribe al archivo no necesita estar en forma ordenada, pero lee del archivo se ordenará de la misma manera que el archivo `actions_avail`.

: Es importante señalar que el valor de `actions_logged` no impide que ciertas acciones de devolución de filtros se inicien cuando el subsistema de auditoría se configura para auditar una tarea. Si la acción no se encuentra en el archivo `actions_logged`, la decisión final sobre si auditar la acción para esa tarea se deja al subsistema de auditoría para decidir por todas las acciones de devolución de filtros que no sean `SECCOMP_RET_ALLOW`.

: La cadena "allow" no se acepta en el archivo `actions_logged` ya que no es posible iniciar sesión `SECCOMP_RET_ALLOW` acciones. Al intentar escribir "allow" al archivo fallará con el error `EINVAL`.

### Registro de auditorías de acciones seccomp

Desde Linux 4.14, el núcleo proporciona la instalación para registrar las acciones devueltas por los filtros seccomp en el registro de auditoría. El núcleo toma la decisión de iniciar una acción basada en el tipo de acción, ya sea o no la acción está presente en el archivo `actions_logged`, y si la auditoría del núcleo está habilitada (por ejemplo, a través de la opción de arranque del núcleo `audit=1`).

•

: Si la acción es `SECCOMP_RET_ALLOW`, la acción no se ha iniciado.

•

: De lo contrario, si la acción es `SECCOMP_RET_KILL_PROCESS` o `SECCOMP_RET_KILL_THREAD`, y esa acción aparece en el archivo `actions_logged`, la acción se ha iniciado.

•

: De lo contrario, si el filtro ha solicitado la iniciación (el indicador `SECCOMP_FILTER_FLAG_LOG`) y la acción aparece en el archivo `actions_logged`, la acción se ha iniciado.

•

: De lo contrario, si se activa la auditoría del núcleo y se está auditando el proceso (`autrace(8)`), la acción se ha iniciado.

•

: De lo contrario, la acción no se ha registrado.

## Valor de retorno

En caso de éxito, `seccomp()` devuelve 0. En caso de error, si se utilizó `SECCOMP_FILTER_FLAG_TSYNC`, el valor de retorno es el ID del hilo que causó el fallo de sincronización. (Este ID es un ID de hilo del kernel del tipo devuelto por `clone(2)` y `gettid(2)`.) En otros errores, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`seccomp()` puede fallar por las siguientes razones:

`EACCES`

: El callador no tenía la capacidad `CAP_SYS_ADMIN` en su espacio de nombres de usuario, o no había establecido `no_new_privs` antes de usar `SECCOMP_SET_MODE_FILTER`.

`EBUSY`

: Mientras instalaba un nuevo filtro, se especificó el indicador `SECCOMP_FILTER_FLAG_NEW_LISTENER`, pero ya se había instalado un filtro anterior con esa indicador.

`EFAULT`

: `args` no era una dirección válida.

`EINVAL`

: `operation` es desconocido o no es compatible con esta versión o configuración del kernel.

`EINVAL`

: El `flags` especificado es inválido para el dado `operation`.

`EINVAL`

: `operation` incluye `BPF_ABS`, pero el offset especificado no se alineaba a un límite 32-bit o se excedía `sizeof(struct seccomp_data)`.

`EINVAL`

: Ya se ha establecido un modo de computación seguro, y `operation` difiere del ajuste existente.

`EINVAL`

: `operation` especificó `SECCOMP_SET_MODE_FILTER`, pero el programa de filtro apuntado por `args` no era válido o la longitud del programa de filtro era cero o excedido `BPF_MAXINSNS` (4096) instrucciones.

`ENOMEM`

: Fuera de memoria.

`ENOMEM`

: La longitud total de todos los programas de filtro adjuntos al hilo invocante excedería las instrucciones `MAX_INSNS_PER_PATH` (32768). Tenga en cuenta que para los fines de calcular este límite, cada programa de filtros ya existente incurre en una penalización superior de 4 instrucciones.

`EOPNOTSUPP`

: `operation` especificó `SECCOMP_GET_ACTION_AVAIL`, pero el núcleo no soporta la acción de devolución de filtros especificada por `args`.

`ESRCH`

: Otro hilo causó un fallo durante la sincronización de hilos, pero su ID no pudo ser determinado.

## Estándares

Linux.

## Historia

Linux 3.17.

## Notas

En lugar de copiar filtros seccomp como se muestra en el ejemplo a continuación, puede preferir emplear la biblioteca `libseccomp`, que proporciona un extremo frontal para generar filtros seccomp.

El campo `Seccomp` del archivo `/proc/`pid`/status` proporciona un método para ver el modo seccomp de un proceso; véase `proc(5)`.

`seccomp()` proporciona un superset de la funcionalidad proporcionada por la operación `prctl(2)``PR_SET_SECCOMP` (que no admite `flags`).

Desde Linux 4.4, la operación `ptrace(2)` `PTRACE_SECCOMP_GET_FILTER` puede utilizarse para volcar los filtros seccomp de un proceso.

### Soporte de arquitectura para seccomp `BPF`

Soporte de arquitectura para seccomp `BPF` filtrado está disponible en las siguientes arquitecturas:

•

: x86-64, i386, x32 (desde Linux 3.5)

•

: `ARM` (desde Linux 3.8)

•

: s390 (desde Linux 3.8)

•

: `MIPS` (desde Linux 3.16)

•

: `ARM`64 (desde Linux 3.19)

•

: PowerPC (desde Linux 4.3)

•

: Azulejos (desde Linux 4.3)

•

: PA-`RISC` (desde Linux 4.6)

### Advertencias

Hay varias sutilezas a considerar al aplicar filtros seccomp a un programa, incluyendo los siguientes:

•

: Algunas llamadas tradicionales del sistema tienen implementaciones de espacio-usuario en la `vdso(7)` en muchas arquitecturas. Ejemplos notables incluyen `clock_gettime(2)`, `gettimeofday(2)`, y `time(2)`. En tales arquitecturas, seccomp filtrado para estas llamadas al sistema no tendrá ningún efecto. (Sin embargo, hay casos en que las implementaciones `vdso(7)` pueden caer de nuevo a invocar la verdadera llamada al sistema, en cuyo caso seccomp filtros vería el sistema llamar.

•

: El filtrado seccomp se basa en los números de las llamadas al sistema. Sin embargo, las aplicaciones no suelen invocar directamente las llamadas al sistema, sino funciones envoltorio de la biblioteca C, que a su vez invocan las llamadas al sistema. Por consiguiente, se debe tener presente lo siguiente:

•

: Los envoltorios glibc para algunas llamadas tradicionales del sistema pueden emplear llamadas de sistema con diferentes nombres en el núcleo. Por ejemplo, la función `exit(3)` wrapper emplea la llamada al sistema `exit_group(2)`, y la función `fork(2)` wrapper realmente llama `clone(2)`.

•

: El comportamiento de las funciones de envoltura puede variar a través de las arquitecturas, según la gama de llamadas al sistema proporcionadas en esas arquitecturas. En otras palabras, la misma función de envoltura puede invocar diferentes llamadas al sistema en diferentes arquitecturas.

•

: Por último, el comportamiento de las funciones de envoltura puede cambiar a través de versiones glibc. Por ejemplo, en versiones anteriores, la función de envoltura glibc para `open(2)` invocó la llamada al sistema del mismo nombre, pero comenzando en glibc 2.26, la implementación cambió a llamar `openat(2)` en todas las arquitecturas.

La consecuencia de los puntos anteriores es que puede ser necesario filtrar para una llamada al sistema que no sea de esperarse. Varias páginas manuales en la Sección 2 proporcionan detalles útiles sobre las diferencias entre las funciones del envoltorio y las llamadas al sistema subyacente en subsecciones tituladas `C library/kernel differences`.

Además, note que la aplicación de filtros seccomp corre el riesgo de causar errores en una aplicación, cuando los filtros causan fallos inesperados para operaciones legítimas que la aplicación podría necesitar para realizar. Tales errores no pueden ser fácilmente descubiertos cuando se prueban los filtros seccomp si los errores ocurren en raras ocasiones en las rutas de código de aplicación usado.

### Seccomp-specific `BPF` details

Nota los siguientes `BPF`s detalles específicos a los filtros seccomp:

•

: No se admiten los modificadores `BPF_H` y `BPF_B`: todas las operaciones deben cargar y almacenar (4-byte) palabras (`BPF_W`).

•

: Para acceder al contenido del buffer `seccomp_data`, utilice el modificador de modo `BPF_ABS`.

•

: El modificador de modo `BPF_LEN` que se dirige produce un modo operativo inmediato cuyo valor es el tamaño del buffer `seccomp_data`.

## Ejemplos

El programa a continuación acepta cuatro o más argumentos. Los tres primeros argumentos son un número de llamada al sistema, un identificador de arquitectura numérica y un número de error. El programa utiliza estos valores para construir un filtro `BPF` que se utiliza en el tiempo de ejecución para realizar los siguientes cheques:

•

: Si el programa no se ejecuta en la arquitectura especificada, el filtro `BPF` causa que el sistema llame a fallar con el error `ENOSYS`.

•

: Si el programa intenta ejecutar la llamada al sistema con el número especificado, el filtro `BPF` causa que la llamada al sistema falle, con `errno` se establece en el número de error especificado.

Los argumentos restantes de línea de comandos especifican el nombre de ruta y argumentos adicionales de un programa que el programa de ejemplo debe intentar ejecutar utilizando `execv(3)` (una función de biblioteca que emplea la llamada al sistema `execve(2)`).

En primer lugar, mostramos la arquitectura que estamos ejecutando (x86-64) y luego construimos una función de shell que mira hacia arriba números de llamadas al sistema en esta arquitectura:

```
$ uname -m;
x86_64
$ syscall_nr() {

    cat /usr/src/linux/arch/x86/syscalls/syscall_64.tbl | \

    awk '$2 != "x32" && $3 == "'$1'" { print $1 }'
};
```

Cuando el filtro `BPF` rechaza una llamada al sistema (caso [2] arriba), provoca que la llamada al sistema falle con el número de error especificado en la línea de comandos. En los experimentos mostrados aquí, usaremos el número de error 99:

```
$ errno 99;
EADDRNOTAVAIL 99 Cannot assign requested address
```

En el siguiente ejemplo, intentamos ejecutar el comando `whoami(1)`, pero el filtro `BPF` rechaza la llamada al sistema `execve(2)`, de modo que el comando no se ejecute:

```
$ syscall_nr execve;
59
$ ./a.out;
Usage: ./a.out <syscall_nr> <arch> <errno> <prog> [<args>]
Hint for <arch>: AUDIT_ARCH_I386: 0x40000003

                 AUDIT_ARCH_X86_64: 0xC000003E
$ ./a.out 59 0xC000003E 99 /bin/whoami;
execv: Cannot assign requested address
```

En el siguiente ejemplo, el filtro `BPF` rechaza la llamada al sistema `write(2)`, de modo que, aunque se inicia con éxito, el comando `whoami(1)` no puede escribir la salida:

```
$ syscall_nr write;
1
$ ./a.out 1 0xC000003E 99 /bin/whoami;
```

En el ejemplo final, el filtro `BPF` rechaza una llamada al sistema que no es utilizada por el comando `whoami(1)`, por lo que es capaz de ejecutar y producir con éxito la salida:

```
$ syscall_nr preadv;
295
$ ./a.out 295 0xC000003E 99 /bin/whoami;
cecilia
```

### Código fuente del programa

```
#include <linux/audit.h>
#include <linux/filter.h>
#include <linux/seccomp.h>
#include <stdcountof.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/prctl.h>
#include <sys/syscall.h>
#include <unistd.h>
#define X32_SYSCALL_BIT 0x40000000
static int
install_filter(int syscall_nr, unsigned int t_arch, int f_errno)
{

    unsigned int upper_nr_limit = 0xffffffff;

    /* Assume that AUDIT_ARCH_X86_64 means the normal x86-64 ABI

       (in the x32 ABI, all system calls have bit 30 set in the

       'nr' field, meaning the numbers are >= X32_SYSCALL_BIT).  */

    if (t_arch == AUDIT_ARCH_X86_64)

        upper_nr_limit = X32_SYSCALL_BIT - 1;

    struct sock_filter filter[] = {

        /* [0] Load architecture from 'seccomp_data' buffer into

               accumulator.  */

        BPF_STMT(BPF_LD | BPF_W | BPF_ABS,

                 (offsetof(struct seccomp_data, arch))),

        /* [1] Jump forward 5 instructions if architecture does not

               match 't_arch'.  */

        BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, t_arch, 0, 5),

        /* [2] Load system call number from 'seccomp_data' buffer into

               accumulator.  */

        BPF_STMT(BPF_LD | BPF_W | BPF_ABS,

                 (offsetof(struct seccomp_data, nr))),

        /* [3] Check ABI - only needed for x86-64 in deny-list use

               cases.  Use BPF_JGT instead of checking against the bit

               mask to avoid having to reload the syscall number.  */

        BPF_JUMP(BPF_JMP | BPF_JGT | BPF_K, upper_nr_limit, 3, 0),

        /* [4] Jump forward 1 instruction if system call number

               does not match 'syscall_nr'.  */

        BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, syscall_nr, 0, 1),

        /* [5] Matching architecture and system call: don't execute

           the system call, and return 'f_errno' in 'errno'.  */

        BPF_STMT(BPF_RET | BPF_K,

                 SECCOMP_RET_ERRNO | (f_errno & SECCOMP_RET_DATA)),

        /* [6] Destination of system call number mismatch: allow other

               system calls.  */

        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_ALLOW),

        /* [7] Destination of architecture mismatch: kill process.  */

        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_KILL_PROCESS),

    };

    struct sock_fprog prog = {

        .len = countof(filter),

        .filter = filter,

    };

    if (syscall(SYS_seccomp, SECCOMP_SET_MODE_FILTER, 0, &prog)) {

        perror("seccomp");

        return 1;

    }

    return 0;
}
int
main(int argc, char *argv[])
{

    if (argc < 5) {

        fprintf(stderr, "Usage: "

                "%s <syscall_nr> <arch> <errno> <prog> [<args>]\n"

                "Hint for <arch>: AUDIT_ARCH_I386: 0x%X\n"

                "                 AUDIT_ARCH_X86_64: 0x%X\n"

                "\n", argv[0], AUDIT_ARCH_I386, AUDIT_ARCH_X86_64);

        exit(EXIT_FAILURE);

    }

    if (prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0)) {

        perror("prctl");

        exit(EXIT_FAILURE);

    }

    if (install_filter(strtol(argv[1], NULL, 0),

                       strtoul(argv[2], NULL, 0),

                       strtol(argv[3], NULL, 0)))

        exit(EXIT_FAILURE);

    execv(argv[4], &argv[4]);

    perror("execv");

    exit(EXIT_FAILURE);
}
```

## Véase también

`bpfc(1)`, `strace(1)`, `bpf(2)`, `prctl(2)`, `ptrace(2)`, `seccomp_unotify(2)`, `sigaction(2)`, `proc(5)`, `signal(7)`, `socket(7)`

Varias páginas de la biblioteca `libseccomp`, incluyendo: `scmp_sys_resolver(1)`, `seccomp_export_bpf(3)`, `seccomp_init(3)`, `seccomp_load(3)`, y `seccomp_rule_add(3)`.

Los archivos fuente del núcleo `Documentation/networking/filter.rst` y `Documentation/userspace-api/seccomp_filter.rst`.

McCanne, S. y Jacobson, V. (1992) El filtro `BSD` Packet: Una nueva arquitectura para la captura de paquetes de nivel de usuario, Proceedings of the `USENIX` Winter 1993 Conference iere`http://www.tcpdump.org/papers/bpf-usenix93.pdf` título

Terence Kelly y Edison Fuh (2025) Sandboxing: Foolproof Boundaries vs. Unbounded Foolishness ■`https://dl.acm.org/doi/pdf/10.1145/3733699` conejo
