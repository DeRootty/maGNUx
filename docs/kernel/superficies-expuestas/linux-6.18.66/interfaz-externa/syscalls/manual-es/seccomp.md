# seccomp(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/seccomp.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-085.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 2008-2017 Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2012, Will Drewry <wad@chromium.org>; Copyright 2017, Tyler Hicks <tyhicks@canonical.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/seccomp.2`; SHA-256 `7dd603b9c0e46845fb7c45d6ab16f8992fa39e4d5262658bfba82f994eef497c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 6.

## Nombre

`seccomp` - operar sobre el estado de computación segura de un proceso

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

*Nota:* glibc no proporciona una función envoltorio para `seccomp()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

La llamada al sistema `seccomp()` opera sobre el estado de computación segura (Secure Computing, seccomp) del proceso invocante.

Actualmente Linux admite los siguientes valores de `operation`:

`SECCOMP_SET_MODE_STRICT`

: Las únicas llamadas al sistema que puede efectuar el hilo invocante son `read(2)`, `write(2)`, `_exit(3)` (pero no `exit_group(2)`) y `sigreturn(2)`. Otras llamadas al sistema provocan la terminación del hilo invocante, o la terminación del proceso completo mediante la señal `SIGKILL` cuando solo hay un hilo. El modo estricto de computación segura es útil para aplicaciones de cálculo que puedan necesitar ejecutar código de bytes no confiable, quizá obtenido leyendo de una tubería o un socket.

: Obsérvese que, aunque el hilo invocante ya no puede llamar a `sigprocmask(2)`, puede utilizar `sigreturn(2)` para bloquear todas las señales salvo `SIGKILL` y `SIGSTOP`. Esto significa, por ejemplo, que `alarm(2)` no basta para restringir el tiempo de ejecución del proceso. En cambio, para terminar el proceso de manera fiable, debe utilizarse `SIGKILL`. Esto puede hacerse mediante `timer_create(2)` con `SIGEV_SIGNAL` y `sigev_signo` establecido a `SIGKILL`, o mediante `setrlimit(2)` para establecer el límite estricto de `RLIMIT_CPU`.

: Esta operación solo está disponible si el núcleo se ha configurado con `CONFIG_SECCOMP` habilitado.

: El valor de `flags` debe ser 0 y `args` debe ser NULL.

: Esta operación es funcionalmente idéntica a la llamada:

```
prctl(PR_SET_SECCOMP, SECCOMP_MODE_STRICT);
    
```

`SECCOMP_SET_MODE_FILTER`

: Las llamadas al sistema permitidas se definen mediante un puntero a un filtro de paquetes Berkeley (BPF) que se pasa mediante `args`. Este argumento es un puntero a una `struct sock_fprog`; puede diseñarse para filtrar llamadas al sistema y argumentos arbitrarios de llamadas al sistema. Si el filtro no es válido, `seccomp()` falla y devuelve `EINVAL` en `errno`.

: Si el filtro permite `fork(2)` o `clone(2)`, todos los procesos hijos quedan sujetos a los mismos filtros de llamadas al sistema que el padre. Si se permite `execve(2)`, los filtros existentes se conservan tras una llamada a `execve(2)`.

: Para utilizar la operación `SECCOMP_SET_MODE_FILTER`, el hilo invocante debe tener la capacidad `CAP_SYS_ADMIN` en su espacio de nombres de usuario, o bien debe tener ya establecido el bit `no_new_privs`. Si el bit aún no fue establecido por un ancestro de ese hilo, el hilo debe efectuar la llamada siguiente:

```
prctl(PR_SET_NO_NEW_PRIVS, 1);
    
```

: En caso contrario, la operación `SECCOMP_SET_MODE_FILTER` falla y devuelve `EACCES` en `errno`. Este requisito garantiza que un proceso sin privilegios no pueda aplicar un filtro malicioso y luego invocar un programa set-user-ID u otro programa privilegiado mediante `execve(2)`, lo que podría comprometer ese programa. (Por ejemplo, un filtro malicioso podría hacer que un intento de utilizar `setuid(2)` para establecer en valores distintos de cero los ID de usuario del invocante devolviera 0 sin realizar realmente la llamada al sistema. Así podría engañarse al programa para que conservara los privilegios de superusuario en circunstancias en las que sería posible influir en él para que hiciera cosas peligrosas por no haber renunciado realmente a sus privilegios.)

: Si el filtro adjunto permite `prctl(2)` o `seccomp()`, pueden añadirse más filtros. Esto aumentará el tiempo de evaluación, pero permite reducir aún más la superficie de ataque durante la ejecución de un hilo.

: La operación `SECCOMP_SET_MODE_FILTER` solo está disponible si el núcleo se ha configurado con `CONFIG_SECCOMP_FILTER` habilitado.

: Cuando `flags` es 0, esta operación es funcionalmente idéntica a la llamada:

```
prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, args);
    
```

: Los indicadores `flags` reconocidos son:

  `SECCOMP_FILTER_FLAG_LOG` (desde Linux 4.14)

  : Deben registrarse todas las acciones de retorno del filtro excepto `SECCOMP_RET_ALLOW`. Un administrador puede anular este indicador del filtro impidiendo que se registren acciones específicas mediante el archivo `/proc/sys/kernel/seccomp/actions_logged`.

  `SECCOMP_FILTER_FLAG_NEW_LISTENER` (desde Linux 5.0)

  : Tras instalar correctamente el programa de filtrado, devuelve un nuevo descriptor de archivo de notificación de espacio de usuario. (Se establece el indicador de cierre durante exec, o close-on-exec, para ese descriptor.) Cuando el filtro devuelve `SECCOMP_RET_USER_NOTIF`, se enviará una notificación a este descriptor de archivo.

  : Como máximo puede instalarse un filtro seccomp que utilice el indicador `SECCOMP_FILTER_FLAG_NEW_LISTENER` por hilo.

  : Véase `seccomp_unotify(2)` para más detalles.

  `SECCOMP_FILTER_FLAG_SPEC_ALLOW` (desde Linux 4.17)

  : Deshabilita la mitigación de la elusión de escrituras especulativas (Speculative Store Bypass).

  `SECCOMP_FILTER_FLAG_TSYNC`

  : Al añadir un nuevo filtro, sincroniza todos los demás hilos del proceso invocante con el mismo árbol de filtros seccomp. Un «árbol de filtros» es la lista ordenada de filtros adjuntos a un hilo. (Adjuntar filtros idénticos en llamadas separadas a `seccomp()` da lugar a filtros distintos desde esta perspectiva.)

  : Si algún hilo no puede sincronizarse con el mismo árbol de filtros, la llamada no adjunta el nuevo filtro seccomp y falla, devolviendo el ID del primer hilo encontrado que no puede sincronizarse. La sincronización falla si otro hilo del mismo proceso está en `SECCOMP_MODE_STRICT` o si se ha adjuntado a sí mismo nuevos filtros seccomp, por lo que diverge del árbol de filtros del hilo invocante.

  `SECCOMP_FILTER_FLAG_TSYNC_ESRCH` (desde Linux 5.7)

  : Falla con `ESRCH` en lugar de devolver el ID del hilo si la sincronización falla y se ha especificado `SECCOMP_FILTER_FLAG_TSYNC`.

  : Si este indicador no está establecido, utilizar juntos `SECCOMP_FILTER_FLAG_NEW_LISTENER` y `SECCOMP_FILTER_FLAG_TSYNC` da lugar a `EINVAL`.

  `SECCOMP_FILTER_FLAG_WAIT_KILLABLE_RECV` (desde Linux 5.19)

  : Ignora las señales no fatales hasta que el supervisor envíe una respuesta.

  : Debe estar establecido el indicador `SECCOMP_FILTER_FLAG_NEW_LISTENER`.

`SECCOMP_GET_ACTION_AVAIL` (desde Linux 4.14)

: Comprueba si el núcleo admite una acción. Esta operación es útil para confirmar que el núcleo conoce una acción de retorno de filtro añadida más recientemente, puesto que trata todas las acciones desconocidas como `SECCOMP_RET_KILL_PROCESS`.

: El valor de `flags` debe ser 0 y `args` debe ser un puntero a una acción de retorno de filtro de 32 bits sin signo.

`SECCOMP_GET_NOTIF_SIZES` (desde Linux 5.0)

: Obtiene los tamaños de las estructuras de notificación seccomp de espacio de usuario. Dado que estas estructuras pueden evolucionar y crecer con el tiempo, esta operación puede utilizarse para determinar cuánta memoria reservar para enviar y recibir notificaciones.

: El valor de `flags` debe ser 0 y `args` debe ser un puntero a una `struct seccomp_notif_sizes`, que tiene la siguiente forma:

```
struct seccomp_notif_sizes

    __u16 seccomp_notif;      /* Size of notification structure */

    __u16 seccomp_notif_resp; /* Size of response structure */

    __u16 seccomp_data;       /* Size of 'struct seccomp_data' */
};
    
```

: Véase `seccomp_unotify(2)` para más detalles.

### Filtros

Al añadir filtros mediante `SECCOMP_SET_MODE_FILTER`, `args` apunta a un programa de filtrado:

```
struct sock_fprog {

    unsigned short      len;    /* Number of BPF instructions */

    struct sock_filter *filter; /* Pointer to array of

                                   BPF instructions */
};
```

Cada programa debe contener una o más instrucciones BPF:

```
struct sock_filter {            /* Filter block */

    __u16 code;                 /* Actual filter code */

    __u8  jt;                   /* Jump true */

    __u8  jf;                   /* Jump false */

    __u32 k;                    /* Generic multiuse field */
};
```

Al ejecutar las instrucciones, el programa BPF opera sobre la información disponible de la llamada al sistema (es decir, utiliza el modo de direccionamiento `BPF_ABS`), presentada como un búfer de solo lectura de la siguiente forma:

```
struct seccomp_data {

    int   nr;                   /* System call number */

    __u32 arch;                 /* AUDIT_ARCH_* value

                                   (see <linux/audit.h>) */

    __u64 instruction_pointer;  /* CPU instruction pointer */

    __u64 args[6];              /* Up to 6 system call arguments */
};
```

Puesto que la numeración de las llamadas al sistema varía entre arquitecturas, y algunas arquitecturas (p. ej., x86-64) permiten que el código de espacio de usuario utilice las convenciones de llamada de varias arquitecturas (y la convención utilizada puede variar durante la vida de un proceso que utiliza `execve(2)` para ejecutar binarios que emplean distintas convenciones), generalmente es necesario verificar el valor del campo `arch`.

Se recomienda encarecidamente utilizar un enfoque de lista de permitidos siempre que sea posible, porque resulta más robusto y sencillo. Una lista de denegados deberá actualizarse cada vez que se añada una llamada al sistema potencialmente peligrosa (o un indicador u opción peligrosa, si se incluyen en la lista de denegados); a menudo es posible alterar la representación de un valor sin modificar su significado, lo que permite eludir una lista de denegados. Véase también «Advertencias» más adelante.

El campo `arch` no es único para todas las convenciones de llamada. Tanto la ABI x86-64 como la ABI x32 utilizan `AUDIT_ARCH_X86_64` como `arch` y se ejecutan en los mismos procesadores. En su lugar se utiliza la máscara `__X32_SYSCALL_BIT` sobre el número de la llamada al sistema para distinguir ambas ABI.

Esto significa que una política debe denegar todas las llamadas al sistema que tengan `__X32_SYSCALL_BIT` establecido o debe reconocer las llamadas al sistema con y sin `__X32_SYSCALL_BIT` establecido. Una lista de llamadas al sistema que se han de denegar basada en `nr`, pero que no incluya también los valores de `nr` con `__X32_SYSCALL_BIT` establecido, puede ser eludida por un programa malicioso que establezca `__X32_SYSCALL_BIT`.

Además, los núcleos anteriores a Linux 5.4 permitían incorrectamente `nr` en el intervalo 512-547, así como las correspondientes llamadas al sistema que no son x32 combinadas mediante OR con `__X32_SYSCALL_BIT`. Por ejemplo, `nr == 521` y `nr == (101 | __X32_SYSCALL_BIT)` provocarían invocaciones de `ptrace(2)` con una posible confusión entre la semántica x32 y x86_64 en el núcleo. Las políticas destinadas a funcionar en núcleos anteriores a Linux 5.4 deben asegurarse de denegar o de gestionar correctamente esas llamadas al sistema de otro modo. En Linux 5.4 y posteriores, esas llamadas al sistema fallarán con el error `ENOSYS`, sin realizar ninguna acción.

El campo `instruction_pointer` proporciona la dirección de la instrucción en lenguaje máquina que efectuó la llamada al sistema. Esto podría ser útil junto con el uso de `/proc/pid/maps` para realizar comprobaciones en función de la región (mapeo) del programa desde la que se efectuó la llamada al sistema. (Probablemente sea prudente restringir las llamadas al sistema `mmap(2)` y `mprotect(2)` para impedir que el programa eluda esas comprobaciones.)

Al comprobar los valores de `args`, debe tenerse presente que a menudo los argumentos se truncan silenciosamente antes de procesarlos, pero después de la comprobación seccomp. Por ejemplo, esto sucede si se utiliza la ABI i386 en un núcleo x86-64: aunque el núcleo normalmente no examinará más allá de los 32 bits de menor peso de los argumentos, los valores de los registros completos de 64 bits estarán presentes en los datos seccomp. Un ejemplo menos sorprendente es que, si se utiliza la ABI x86-64 para realizar una llamada al sistema que toma un argumento de tipo `int`, la mitad de mayor peso del registro del argumento es ignorada por la llamada al sistema, pero es visible en los datos seccomp.

Un filtro seccomp devuelve un valor de 32 bits compuesto por dos partes: los 16 bits de mayor peso (correspondientes a la máscara definida por la constante `SECCOMP_RET_ACTION_FULL`) contienen uno de los valores de «acción» enumerados más adelante; los 16 bits de menor peso (definidos por la constante `SECCOMP_RET_DATA`) son los «datos» que se asociarán a este valor de retorno.

Si existen varios filtros, se ejecutan *todos* en orden inverso al de su incorporación al árbol de filtros; es decir, primero se ejecuta el filtro instalado más recientemente. (Obsérvese que se invocarán todos los filtros, incluso si uno de los anteriores devuelve `SECCOMP_RET_KILL`. Esto se hace para simplificar el código del núcleo y lograr una pequeña aceleración de la ejecución de conjuntos de filtros evitando una comprobación para este caso poco frecuente.) El valor de retorno de la evaluación de una determinada llamada al sistema es el valor de acción de mayor precedencia que se haya encontrado primero, junto con sus datos asociados, de entre los devueltos al ejecutar todos los filtros.

En orden decreciente de precedencia, los valores de acción que puede devolver un filtro seccomp son:

`SECCOMP_RET_KILL_PROCESS` (desde Linux 4.14)

: Este valor provoca la terminación inmediata del proceso, con un volcado de memoria (core dump). La llamada al sistema no se ejecuta. A diferencia de `SECCOMP_RET_KILL_THREAD`, descrito más adelante, terminan todos los hilos del grupo de hilos. (Para una explicación de los grupos de hilos, véase la descripción del indicador `CLONE_THREAD` en `clone(2)`.)

: El proceso termina *como si* hubiera sido eliminado mediante una señal `SIGSYS`. Aunque se haya registrado un manejador de señales para `SIGSYS`, en este caso se ignora dicho manejador y el proceso siempre termina. Para un proceso padre que esté esperando a este proceso (mediante `waitpid(2)` o una función similar), el `wstatus` devuelto indicará que su hijo terminó como si hubiera recibido una señal `SIGSYS`.

`SECCOMP_RET_KILL_THREAD` (o `SECCOMP_RET_KILL`)

: Este valor provoca la terminación inmediata del hilo que efectuó la llamada al sistema. La llamada al sistema no se ejecuta. Los demás hilos del mismo grupo de hilos continúan ejecutándose.

: El hilo termina *como si* hubiera sido eliminado mediante una señal `SIGSYS`. Véase `SECCOMP_RET_KILL_PROCESS` más arriba.

: Antes de Linux 4.11, un proceso terminado de esta manera no provocaba un volcado de memoria (aunque `SIGSYS` se documenta en `signal(7)` con una acción predeterminada de terminación con volcado de memoria). Desde Linux 4.11, un proceso de un solo hilo genera un volcado de memoria si termina de esta manera.

: Al añadirse `SECCOMP_RET_KILL_PROCESS` en Linux 4.14, se añadió `SECCOMP_RET_KILL_THREAD` como sinónimo de `SECCOMP_RET_KILL` para distinguir con mayor claridad ambas acciones.

: **Nota:** es probable que utilizar `SECCOMP_RET_KILL_THREAD` para terminar un solo hilo de un proceso multihilo deje al proceso en un estado permanentemente incoherente y posiblemente corrupto.

`SECCOMP_RET_TRAP`

: Este valor hace que el núcleo envíe una señal `SIGSYS` dirigida al hilo que provocó la acción. (La llamada al sistema no se ejecuta.) Se establecerán varios campos de la estructura `siginfo_t` (véase `sigaction(2)`) asociada a la señal:

  - `si_signo` contendrá `SIGSYS`.
  - `si_call_addr` mostrará la dirección de la instrucción de llamada al sistema.
  - `si_syscall` y `si_arch` indicarán qué llamada al sistema se intentó efectuar.
  - `si_code` contendrá `SYS_SECCOMP`.
  - `si_errno` contendrá la parte `SECCOMP_RET_DATA` del valor de retorno del filtro.

: El contador de programa quedará como si la llamada al sistema hubiera ocurrido (es decir, no apuntará a la instrucción de llamada al sistema). El registro del valor de retorno contendrá un valor dependiente de la arquitectura; si se reanuda la ejecución, se debe establecer ese registro a un valor apropiado para la llamada al sistema. (La dependencia de la arquitectura se debe a que sustituirlo por `ENOSYS` podría sobrescribir cierta información útil.)

`SECCOMP_RET_ERRNO`

: Este valor hace que se pase al espacio de usuario la parte `SECCOMP_RET_DATA` del valor de retorno del filtro como valor de `errno`, sin ejecutar la llamada al sistema.

`SECCOMP_RET_USER_NOTIF` (desde Linux 5.0)

: Reenvía la llamada al sistema a un proceso supervisor de espacio de usuario adjunto, para permitir que ese proceso decida qué hacer con la llamada al sistema. Si no hay un supervisor adjunto (ya sea porque no se instaló el filtro con el indicador `SECCOMP_FILTER_FLAG_NEW_LISTENER` o porque se cerró el descriptor de archivo), el filtro devuelve `ENOSYS` (de manera similar a lo que sucede cuando un filtro devuelve `SECCOMP_RET_TRACE` y no hay un trazador). Véase `seccomp_unotify(2)` para más detalles.

: Obsérvese que no se notificará al proceso supervisor si otro filtro devuelve un valor de acción de mayor precedencia que `SECCOMP_RET_USER_NOTIF`.

`SECCOMP_RET_TRACE`

: Al devolverse, este valor hace que el núcleo intente notificar a un trazador basado en `ptrace(2)` antes de ejecutar la llamada al sistema. Si no hay ningún trazador presente, la llamada al sistema no se ejecuta y devuelve un estado de fallo con `errno` establecido a `ENOSYS`.

: Se notificará a un trazador si solicita `PTRACE_O_TRACESECCOMP` mediante `ptrace(PTRACE_SETOPTIONS)`. Se notificará al trazador un `PTRACE_EVENT_SECCOMP` y la parte `SECCOMP_RET_DATA` del valor de retorno del filtro estará disponible para él mediante `PTRACE_GETEVENTMSG`.

: El trazador puede omitir la llamada al sistema cambiando el número de llamada al sistema a -1. Alternativamente, puede cambiar la llamada al sistema solicitada modificando su número a un número de llamada al sistema válido. Si el trazador solicita omitir la llamada al sistema, esta parecerá devolver el valor que el trazador coloque en el registro del valor de retorno.

: Antes de Linux 4.8, no se volvía a ejecutar la comprobación seccomp después de notificar al trazador. (Esto significa que, en núcleos más antiguos, los entornos aislados basados en seccomp *no deben* permitir el uso de `ptrace(2)` —ni siquiera sobre otros procesos aislados— sin extremar las precauciones; los trazadores pueden utilizar este mecanismo para escapar del aislamiento seccomp.)

: Obsérvese que no se notificará a un proceso trazador si otro filtro devuelve un valor de acción de mayor precedencia que `SECCOMP_RET_TRACE`.

`SECCOMP_RET_LOG` (desde Linux 4.14)

: Este valor hace que se ejecute la llamada al sistema después de registrar la acción de retorno del filtro. Un administrador puede anular el registro de esta acción mediante el archivo `/proc/sys/kernel/seccomp/actions_logged`.

`SECCOMP_RET_ALLOW`

: Este valor hace que se ejecute la llamada al sistema.

Si se especifica un valor de acción distinto de los anteriores, la acción del filtro se trata como `SECCOMP_RET_KILL_PROCESS` (desde Linux 4.14) o como `SECCOMP_RET_KILL_THREAD` (en Linux 4.13 y versiones anteriores).

### Interfaces de `/proc`

Los archivos del directorio `/proc/sys/kernel/seccomp` proporcionan información y configuración adicionales de seccomp:

`actions_avail` (desde Linux 4.14)

: Lista ordenada de solo lectura de las acciones de retorno de los filtros seccomp, en forma de cadenas. De izquierda a derecha, el orden de precedencia es decreciente. La lista representa el conjunto de acciones de retorno de filtros seccomp admitidas por el núcleo.

`actions_logged` (desde Linux 4.14)

: Lista ordenada de lectura y escritura de las acciones de retorno de filtros seccomp cuyo registro está permitido. Las escrituras en el archivo no necesitan estar ordenadas, pero las lecturas del archivo estarán ordenadas del mismo modo que en el archivo `actions_avail`.

: Es importante señalar que el valor de `actions_logged` no impide que se registren ciertas acciones de retorno de los filtros cuando el subsistema de auditoría está configurado para auditar una tarea. Si la acción no está en el archivo `actions_logged`, la decisión final sobre si se audita la acción para esa tarea queda, en última instancia, en manos del subsistema de auditoría para todas las acciones de retorno de los filtros excepto `SECCOMP_RET_ALLOW`.

: La cadena «allow» no se acepta en el archivo `actions_logged`, ya que no es posible registrar acciones `SECCOMP_RET_ALLOW`. El intento de escribir «allow» en el archivo falla con el error `EINVAL`.

### Registro de auditoría de las acciones seccomp

Desde Linux 4.14, el núcleo proporciona la posibilidad de registrar en el registro de auditoría las acciones devueltas por los filtros seccomp. El núcleo decide si registra una acción en función del tipo de acción, de si está presente o no en el archivo `actions_logged` y de si está habilitada la auditoría del núcleo (p. ej., mediante la opción de arranque del núcleo `audit=1`). Las reglas son las siguientes:

- Si la acción es `SECCOMP_RET_ALLOW`, no se registra.
- En caso contrario, si la acción es `SECCOMP_RET_KILL_PROCESS` o `SECCOMP_RET_KILL_THREAD`, y aparece en el archivo `actions_logged`, se registra.
- En caso contrario, si el filtro ha solicitado el registro (indicador `SECCOMP_FILTER_FLAG_LOG`) y la acción aparece en el archivo `actions_logged`, se registra.
- En caso contrario, si está habilitada la auditoría del núcleo y se está auditando el proceso (`autrace(8)`), se registra.
- En caso contrario, no se registra.

## Valor de retorno

En caso de éxito, `seccomp()` devuelve 0. En caso de error, si se utilizó `SECCOMP_FILTER_FLAG_TSYNC`, el valor de retorno es el ID del hilo que provocó el fallo de sincronización. (Este ID es un ID de hilo del núcleo del tipo que devuelven `clone(2)` y `gettid(2)`.) En los demás casos de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`seccomp()` puede fallar por los siguientes motivos:

`EACCES`

: El invocante no tenía la capacidad `CAP_SYS_ADMIN` en su espacio de nombres de usuario, o no había establecido `no_new_privs` antes de utilizar `SECCOMP_SET_MODE_FILTER`.

`EBUSY`

: Al instalar un nuevo filtro se especificó el indicador `SECCOMP_FILTER_FLAG_NEW_LISTENER`, pero ya se había instalado un filtro anterior con ese indicador.

`EFAULT`

: `args` no era una dirección válida.

`EINVAL`

: `operation` es desconocido o no se admite en esta versión o configuración del núcleo.

`EINVAL`

: Los `flags` especificados no son válidos para la `operation` indicada.

`EINVAL`

: `operation` incluía `BPF_ABS`, pero el desplazamiento especificado no estaba alineado a un límite de 32 bits o excedía `sizeof(struct seccomp_data)`.

`EINVAL`

: Ya se ha establecido un modo de computación segura, y `operation` difiere de la configuración existente.

`EINVAL`

: `operation` especificaba `SECCOMP_SET_MODE_FILTER`, pero el programa de filtrado al que apuntaba `args` no era válido o su longitud era cero o excedía `BPF_MAXINSNS` (4096) instrucciones.

`ENOMEM`

: Memoria agotada.

`ENOMEM`

: La longitud total de todos los programas de filtrado adjuntos al hilo invocante excedería `MAX_INSNS_PER_PATH` (32768) instrucciones. Obsérvese que, a efectos del cálculo de este límite, cada programa de filtrado que ya exista supone una sobrecarga de 4 instrucciones.

`EOPNOTSUPP`

: `operation` especificaba `SECCOMP_GET_ACTION_AVAIL`, pero el núcleo no admite la acción de retorno de filtro especificada por `args`.

`ESRCH`

: Otro hilo provocó un fallo durante la sincronización de hilos, pero no se pudo determinar su ID.

## Estándares

Linux.

## Historia

Linux 3.17.

## Notas

En lugar de escribir manualmente filtros seccomp como se muestra en el ejemplo siguiente, puede preferirse utilizar la biblioteca `libseccomp`, que proporciona una interfaz para la generación de filtros seccomp.

El campo `Seccomp` del archivo `/proc/pid/status` proporciona un método para consultar el modo seccomp de un proceso; véase `proc(5)`.

`seccomp()` proporciona un superconjunto de la funcionalidad ofrecida por la operación `PR_SET_SECCOMP` de `prctl(2)` (que no admite `flags`).

Desde Linux 4.4, la operación `PTRACE_SECCOMP_GET_FILTER` de `ptrace(2)` puede utilizarse para volcar los filtros seccomp de un proceso.

### Soporte por arquitectura del filtrado BPF de seccomp

El soporte por arquitectura del filtrado BPF de seccomp está disponible en las siguientes arquitecturas:

- x86-64, i386, x32 (desde Linux 3.5)
- ARM (desde Linux 3.8)
- s390 (desde Linux 3.8)
- MIPS (desde Linux 3.16)
- ARM-64 (desde Linux 3.19)
- PowerPC (desde Linux 4.3)
- Tile (desde Linux 4.3)
- PA-RISC (desde Linux 4.6)

### Advertencias

Hay diversos matices que deben tenerse en cuenta al aplicar filtros seccomp a un programa, entre ellos los siguientes:

- Algunas llamadas tradicionales al sistema tienen implementaciones de espacio de usuario en `vdso(7)` en muchas arquitecturas. Entre los ejemplos destacados están `clock_gettime(2)`, `gettimeofday(2)` y `time(2)`. En dichas arquitecturas, el filtrado seccomp de estas llamadas al sistema no tendrá efecto. (Sin embargo, hay casos en los que las implementaciones de `vdso(7)` pueden recurrir a invocar la verdadera llamada al sistema, en cuyo caso los filtros seccomp sí verían la llamada al sistema.)
- El filtrado seccomp se basa en los números de las llamadas al sistema. Sin embargo, las aplicaciones no suelen invocar directamente las llamadas al sistema, sino que llaman a funciones envoltorio de la biblioteca C que, a su vez, invocan las llamadas al sistema. Por consiguiente, debe tenerse presente lo siguiente:
  - Los envoltorios de glibc de algunas llamadas tradicionales al sistema pueden utilizar realmente llamadas al sistema con nombres distintos en el núcleo. Por ejemplo, la función envoltorio `exit(3)` utiliza realmente la llamada al sistema `exit_group(2)`, y la función envoltorio `fork(2)` llama realmente a `clone(2)`.
  - El comportamiento de las funciones envoltorio puede variar entre arquitecturas, según el conjunto de llamadas al sistema proporcionado por esas arquitecturas. En otras palabras, la misma función envoltorio puede invocar distintas llamadas al sistema en distintas arquitecturas.
  - Por último, el comportamiento de las funciones envoltorio puede cambiar entre versiones de glibc. Por ejemplo, en versiones anteriores, la función envoltorio de glibc para `open(2)` invocaba la llamada al sistema del mismo nombre, pero a partir de glibc 2.26 la implementación pasó a llamar a `openat(2)` en todas las arquitecturas.

La consecuencia de los puntos anteriores es que puede ser necesario filtrar una llamada al sistema distinta de la que cabría esperar. Varias páginas del manual de la sección 2 proporcionan detalles útiles de las diferencias entre las funciones envoltorio y las llamadas al sistema subyacentes en las subsecciones tituladas «C library/kernel differences» (Diferencias entre la biblioteca C y el núcleo).

Además, obsérvese que la aplicación de filtros seccomp conlleva incluso el riesgo de provocar fallos en una aplicación cuando esos filtros causan fallos inesperados en operaciones legítimas que la aplicación puede necesitar realizar. Puede resultar difícil descubrir esos fallos al probar los filtros seccomp si se producen en rutas de código poco utilizadas de la aplicación.

### Detalles de BPF específicos de seccomp

Obsérvense los siguientes detalles de BPF específicos de los filtros seccomp:

- No se admiten los modificadores de tamaño `BPF_H` y `BPF_B`: todas las operaciones deben cargar y almacenar palabras de 4 bytes (`BPF_W`).
- Para acceder al contenido del búfer `seccomp_data`, utilícese el modificador del modo de direccionamiento `BPF_ABS`.
- El modificador del modo de direccionamiento `BPF_LEN` produce un operando en modo inmediato cuyo valor es el tamaño del búfer `seccomp_data`.

## Ejemplos

El programa siguiente admite cuatro o más argumentos. Los tres primeros argumentos son un número de llamada al sistema, un identificador numérico de arquitectura y un número de error. El programa utiliza esos valores para construir un filtro BPF que se utiliza en tiempo de ejecución para realizar las siguientes comprobaciones:

- Si el programa no se está ejecutando en la arquitectura especificada, el filtro BPF hace que las llamadas al sistema fallen con el error `ENOSYS`.
- Si el programa intenta ejecutar la llamada al sistema con el número especificado, el filtro BPF hace que esa llamada al sistema falle, estableciendo `errno` al número de error especificado.

Los argumentos restantes de la línea de órdenes especifican el nombre de ruta y los argumentos adicionales de un programa que el programa de ejemplo debe intentar ejecutar mediante `execv(3)` (una función de biblioteca que utiliza la llamada al sistema `execve(2)`). A continuación se muestran algunos ejemplos de ejecución del programa.

Primero mostramos la arquitectura en la que nos estamos ejecutando (x86-64) y a continuación construimos una función de shell que busca los números de las llamadas al sistema de esta arquitectura:

```
$ uname -m;
x86_64
$ syscall_nr() {

    cat /usr/src/linux/arch/x86/syscalls/syscall_64.tbl | \

    awk '$2 != "x32" && $3 == "'$1'" { print $1 }'
};
```

Cuando el filtro BPF rechaza una llamada al sistema (caso [2] anterior), hace que la llamada al sistema falle con el número de error especificado en la línea de órdenes. En los experimentos que se muestran aquí utilizaremos el número de error 99:

```
$ errno 99;
EADDRNOTAVAIL 99 Cannot assign requested address
```

En el siguiente ejemplo intentamos ejecutar la orden `whoami(1)`, pero el filtro BPF rechaza la llamada al sistema `execve(2)`, por lo que ni siquiera se ejecuta la orden:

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

En el siguiente ejemplo, el filtro BPF rechaza la llamada al sistema `write(2)`, por lo que, aunque se inicia correctamente, la orden `whoami(1)` no puede escribir su salida:

```
$ syscall_nr write;
1
$ ./a.out 1 0xC000003E 99 /bin/whoami;
```

En el ejemplo final, el filtro BPF rechaza una llamada al sistema que no utiliza la orden `whoami(1)`, por lo que esta puede ejecutarse correctamente y producir salida:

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

Varias páginas de la biblioteca `libseccomp`, entre ellas: `scmp_sys_resolver(1)`, `seccomp_export_bpf(3)`, `seccomp_init(3)`, `seccomp_load(3)` y `seccomp_rule_add(3)`.

Los archivos fuente del núcleo `Documentation/networking/filter.rst` y `Documentation/userspace-api/seccomp_filter.rst`.

McCanne, S. y Jacobson, V. (1992), *The BSD Packet Filter: A New Architecture for User-level Packet Capture*, actas de la conferencia USENIX de invierno de 1993. [Artículo](http://www.tcpdump.org/papers/bpf-usenix93.pdf).

Terence Kelly y Edison Fuh (2025), *Sandboxing: Foolproof Boundaries vs. Unbounded Foolishness*. [Artículo](https://dl.acm.org/doi/pdf/10.1145/3733699).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
