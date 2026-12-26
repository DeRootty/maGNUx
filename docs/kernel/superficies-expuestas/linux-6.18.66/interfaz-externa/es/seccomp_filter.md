# Seccomp BPF (SECure COMPuting con filtros)

> [Índice de la interfaz externa](../README.md) · [Registro editorial](../../registro.md) · [Original íntegro](../original/Documentation/userspace-api/seccomp_filter.rst)

**IEX-007 — Traducción técnica al castellano, no oficial; modificación editorial del 17-12-2026 asistida por IA, pendiente de revisión humana.**

- Fuente: [`Documentation/userspace-api/seccomp_filter.rst`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/seccomp_filter.rst) · Linux v6.18.66, commit `2c7bb1d0212c23234a9f85123eb7a36eecc76776` · blob `cff0fa7f3175e4d2482aafd0ad4ed3b7045a437a`.
- Licencia del original: Sin SPDX propio; COPYING de Linux; véanse [COPYING](../original/COPYING) y [texto GPL](../original/LICENSES/preferred/GPL-2.0) ([excepción de syscall](../original/LICENSES/exceptions/Linux-syscall-note), en su alcance original). Autoría y avisos del proyecto Linux preservados en el original; no se someten al permiso alternativo de maGNUx.
- Cobertura: Completa; salvedades de cotejo. Conservación de identificadores y ejemplos; enlaces de ReST convertidos a Markdown. No se certifica el comportamiento en ejecución.


## Introducción

Se expone un gran número de llamadas al sistema a cada proceso del espacio de usuario, muchas de las cuales no llegan a utilizarse durante toda la vida del proceso. A medida que las llamadas al sistema cambian y maduran, se descubren y eliminan errores. Un determinado subconjunto de las aplicaciones del espacio de usuario se beneficia de disponer de un conjunto reducido de llamadas al sistema disponibles. El conjunto resultante reduce la superficie total del kernel expuesta a la aplicación. El filtrado de llamadas al sistema está destinado a esas aplicaciones.

El filtrado mediante seccomp proporciona un medio para que un proceso especifique un filtro para las llamadas al sistema entrantes. El filtro se expresa como un programa Berkeley Packet Filter (BPF), al igual que los filtros de sockets, excepto que los datos sobre los que opera se refieren a la llamada al sistema que se está realizando: su número y sus argumentos. Esto permite un filtrado expresivo de llamadas al sistema mediante un lenguaje de programas de filtrado con una larga trayectoria de exposición al espacio de usuario y un conjunto de datos sencillo.

Además, BPF impide que los usuarios de seccomp sean víctimas de los ataques de tiempo de comprobación frente a tiempo de utilización (TOCTOU), habituales en los entornos de interposición de llamadas al sistema. Los programas BPF no pueden desreferenciar punteros, lo que limita todos los filtros a evaluar directamente únicamente los argumentos de la llamada al sistema.

## Lo que no es

El filtrado de llamadas al sistema no es un entorno de aislamiento (sandbox). Proporciona un mecanismo claramente definido para minimizar la superficie expuesta del kernel. Está pensado como herramienta para los desarrolladores de entornos de aislamiento. Más allá de ello, la política de comportamiento lógico y flujo de información debe gestionarse mediante una combinación de otras técnicas de endurecimiento del sistema y, potencialmente, un LSM de su elección. Los filtros expresivos y dinámicos ofrecen más opciones en este sentido (por ejemplo, evitar tamaños patológicos o seleccionar cuáles de las llamadas al sistema multiplexadas en socketcall() están permitidas), que podrían interpretarse, erróneamente, como una solución de aislamiento más completa.

## Uso

Se añade un modo seccomp adicional, que se habilita mediante la misma llamada `prctl(2)` que el seccomp estricto. Si la arquitectura dispone de `CONFIG_HAVE_ARCH_SECCOMP_FILTER`, pueden añadirse filtros como se indica a continuación:

**`PR_SET_SECCOMP`:**

Ahora recibe un argumento adicional que especifica un nuevo filtro mediante un programa BPF.

El programa BPF se ejecutará sobre struct seccomp_data, que refleja el número de la llamada al sistema, sus argumentos y otros metadatos. El programa BPF debe devolver entonces uno de los valores aceptados para indicar al kernel qué acción debe llevarse a cabo.

Uso:

```c
prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, prog);
```

El argumento 'prog' es un puntero a una struct sock_fprog que contendrá el programa de filtrado. Si el programa no es válido, la llamada devolverá -1 y establecerá errno a `EINVAL`.

Si @prog permite `fork`/`clone` y `execve`, todos los procesos hijos estarán sujetos a los mismos filtros y a la misma ABI de llamadas al sistema que el padre.

Antes de su utilización, la tarea debe llamar a `prctl(PR_SET_NO_NEW_PRIVS, 1)` o ejecutarse con privilegios `CAP_SYS_ADMIN` en su espacio de nombres. Si no se cumple ninguna de estas condiciones, se devolverá `-EACCES`. Este requisito garantiza que no puedan aplicarse programas de filtrado a procesos hijos con mayores privilegios que la tarea que los instaló.

Además, si el filtro asociado permite `prctl(2)`, se pueden superponer filtros adicionales, lo que aumentará el tiempo de evaluación, pero permitirá seguir reduciendo la superficie de ataque durante la ejecución de un proceso.

La llamada anterior devuelve 0 en caso de éxito y un valor distinto de cero en caso de error.

## Valores devueltos

Un filtro seccomp puede devolver cualquiera de los valores siguientes. Si hay varios filtros, el valor devuelto por la evaluación de determinada llamada al sistema utilizará siempre el valor de mayor precedencia. (Por ejemplo, `SECCOMP_RET_KILL_PROCESS` tendrá siempre precedencia).

Por orden de precedencia, son:

**`SECCOMP_RET_KILL_PROCESS`:**

Hace que todo el proceso termine inmediatamente sin ejecutar la llamada al sistema. El estado de salida de la tarea (`status & 0x7f`) será `SIGSYS`, no `SIGKILL`.

**`SECCOMP_RET_KILL_THREAD`:**

Hace que la tarea termine inmediatamente sin ejecutar la llamada al sistema. El estado de salida de la tarea (`status & 0x7f`) será `SIGSYS`, no `SIGKILL`.

**`SECCOMP_RET_TRAP`:**

Hace que el kernel envíe una señal `SIGSYS` a la tarea que la desencadenó, sin ejecutar la llamada al sistema. `siginfo->si_call_addr` mostrará la dirección de la instrucción de llamada al sistema, y `siginfo->si_syscall` y `siginfo->si_arch` indicarán qué llamada al sistema se intentó efectuar. El contador de programa quedará como si la llamada se hubiera producido (es decir, no apuntará a la instrucción de llamada al sistema). El registro del valor devuelto contendrá un valor dependiente de la arquitectura; si se reanuda la ejecución, habrá que establecerlo a algo adecuado. (Esta dependencia de la arquitectura se debe a que sustituirlo por `-ENOSYS` podría sobrescribir información útil).

La parte `SECCOMP_RET_DATA` del valor devuelto se pasará como `si_errno`.

Una señal `SIGSYS` desencadenada por seccomp tendrá un si_code de `SYS_SECCOMP`.

**`SECCOMP_RET_ERRNO`:**

Hace que los 16 bits inferiores del valor devuelto se pasen al espacio de usuario como errno, sin ejecutar la llamada al sistema.

**`SECCOMP_RET_USER_NOTIF`:**

Hace que se envíe un mensaje `struct seccomp_notif` por el descriptor de notificación del espacio de usuario, si está asociado, o se devuelva `-ENOSYS` si no lo está. Véase más abajo la explicación de cómo tratar las notificaciones al usuario.

**`SECCOMP_RET_TRACE`:**

Cuando se devuelve este valor, hace que el kernel intente notificar a un trazador basado en `ptrace()` antes de ejecutar la llamada al sistema. Si no hay trazador presente, se devuelve `-ENOSYS` al espacio de usuario y no se ejecuta la llamada al sistema.

Se notificará a un trazador si solicita `PTRACE_O_TRACESECCOMP` mediante `ptrace(PTRACE_SETOPTIONS)`. Se notificará al trazador un `PTRACE_EVENT_SECCOMP` y la parte `SECCOMP_RET_DATA` del valor devuelto por el programa BPF estará disponible para el trazador mediante `PTRACE_GETEVENTMSG`.

El trazador puede omitir la llamada al sistema cambiando su número a -1. Alternativamente, puede cambiar la llamada solicitada sustituyendo su número por un número válido de llamada al sistema. Si pide omitir la llamada al sistema, parecerá que esta devuelve el valor que el trazador coloca en el registro del valor devuelto.

La comprobación de seccomp no se volverá a ejecutar después de que se notifique al trazador. (Esto significa que los entornos de aislamiento basados en seccomp NO DEBEN permitir el uso de ptrace, ni siquiera sobre otros procesos aislados, sin extremar las precauciones; los trazadores pueden utilizar este mecanismo para escapar).

**`SECCOMP_RET_LOG`:**

Hace que se ejecute la llamada al sistema después de registrarla. Los desarrolladores de aplicaciones deberían utilizarlo para averiguar qué llamadas al sistema necesita su aplicación sin tener que recorrer múltiples ciclos de pruebas y desarrollo para elaborar la lista.

Esta acción solo se registrará si "log" está presente en la cadena sysctl actions_logged.

**`SECCOMP_RET_ALLOW`:**

Hace que se ejecute la llamada al sistema.

Si hay varios filtros, el valor devuelto por la evaluación de determinada llamada al sistema utilizará siempre el valor de mayor precedencia.

La precedencia se determina únicamente mediante la máscara `SECCOMP_RET_ACTION`. Cuando varios filtros devuelven valores de la misma precedencia, solo se devolverá `SECCOMP_RET_DATA` del filtro instalado más recientemente.

## Escollos

El mayor escollo que debe evitarse durante su uso es filtrar por el número de llamada al sistema sin comprobar el valor de arquitectura. ¿Por qué? En cualquier arquitectura que admita varias convenciones de invocación de llamadas al sistema, los números de las llamadas al sistema pueden variar en función de la invocación concreta. Si los números se solapan entre las distintas convenciones de llamada, se puede abusar de las comprobaciones de los filtros. ¡Compruebe siempre el valor arch!

## Ejemplo

El directorio `samples/seccomp/` contiene tanto un ejemplo específico de x86 como otro más genérico de una interfaz de macros de nivel superior para generar programas BPF.

## Notificación al espacio de usuario

El código de retorno `SECCOMP_RET_USER_NOTIF` permite que los filtros seccomp pasen una determinada llamada al sistema al espacio de usuario para su tratamiento. Esto puede ser útil para aplicaciones como los gestores de contenedores, que desean interceptar determinadas llamadas al sistema (`mount()`, `finit_module()`, etc.) y cambiar su comportamiento.

Para obtener un descriptor de notificación, utilice el argumento `SECCOMP_FILTER_FLAG_NEW_LISTENER` de la llamada al sistema `seccomp()`:

```c
    fd = seccomp(SECCOMP_SET_MODE_FILTER, SECCOMP_FILTER_FLAG_NEW_LISTENER, &prog);
```

Si tiene éxito, devolverá un descriptor de escucha del filtro, que podrá transmitirse mediante `SCM_RIGHTS` o un mecanismo similar. Obsérvese que los descriptores de filtro corresponden a un filtro concreto y no a una tarea concreta. Así, si esta tarea hace fork, aparecerán notificaciones de ambas tareas en el mismo descriptor de filtro. Las lecturas y escrituras desde y hacia el descriptor de filtro también están sincronizadas, por lo que un descriptor de filtro puede tener muchos lectores de forma segura.

La interfaz de un descriptor de notificación seccomp consta de dos estructuras:

```c
    struct seccomp_notif_sizes {
        __u16 seccomp_notif;
        __u16 seccomp_notif_resp;
        __u16 seccomp_data;
    };

    struct seccomp_notif {
        __u64 id;
        __u32 pid;
        __u32 flags;
        struct seccomp_data data;
    };

    struct seccomp_notif_resp {
        __u64 id;
        __s64 val;
        __s32 error;
        __u32 flags;
    };
```

La estructura `struct seccomp_notif_sizes` se puede utilizar para determinar el tamaño de las distintas estructuras utilizadas en las notificaciones seccomp. El tamaño de `struct seccomp_data` puede cambiar en el futuro, de modo que el código debería utilizar:

```c
    struct seccomp_notif_sizes sizes;
    seccomp(SECCOMP_GET_NOTIF_SIZES, 0, &sizes);
```

para determinar el tamaño de las distintas estructuras que se deban reservar. Véase samples/seccomp/user-trap.c como ejemplo.

Los usuarios pueden leer mediante `ioctl(SECCOMP_IOCTL_NOTIF_RECV)` (o `poll()`) sobre un descriptor de notificación seccomp para recibir una `struct seccomp_notif`, que contiene cinco miembros: la longitud de entrada de la estructura, un `id` único para el filtro y el `pid` de la tarea que desencadenó esta solicitud (que puede ser 0 si la tarea se encuentra en un espacio de nombres PID no visible desde el espacio de nombres PID del descriptor de escucha). La notificación también contiene los `data` pasados a seccomp y un indicador de filtros. La estructura debe inicializarse a cero antes de llamar a ioctl.

El espacio de usuario puede entonces tomar una decisión sobre qué hacer basándose en esta información y enviar una respuesta mediante `ioctl(SECCOMP_IOCTL_NOTIF_SEND)`, indicando qué debe devolverse al espacio de usuario. El miembro `id` de `struct seccomp_notif_resp` debe ser el mismo `id` que el de `struct seccomp_notif`.

El espacio de usuario también puede añadir descriptores de archivo al proceso notificante mediante `ioctl(SECCOMP_IOCTL_NOTIF_ADDFD)`. El miembro `id` de `struct seccomp_notif_addfd` debe ser el mismo `id` que el de `struct seccomp_notif`. El indicador `newfd_flags` puede utilizarse para establecer indicadores como O_CLOEXEC en el descriptor de archivo del proceso notificante. Si el supervisor quiere inyectar el descriptor de archivo con un número específico, se puede utilizar el indicador `SECCOMP_ADDFD_FLAG_SETFD` y establecer el miembro `newfd` al número concreto que se desea utilizar. Si ese descriptor de archivo ya está abierto en el proceso notificante, será reemplazado. El supervisor también puede añadir un descriptor y responder de manera atómica mediante el indicador `SECCOMP_ADDFD_FLAG_SEND`; el valor devuelto será el número del descriptor de archivo inyectado.

El proceso notificante puede ser desalojado de la ejecución, lo que da lugar a la cancelación de la notificación. Esto puede ser problemático cuando se intenta actuar en nombre del proceso notificante con acciones de larga duración y normalmente reintentables (montar un sistema de archivos). Alternativamente, en el momento de instalar el filtro se puede establecer el indicador `SECCOMP_FILTER_FLAG_WAIT_KILLABLE_RECV`. Este indicador hace que, cuando el supervisor recibe una notificación de usuario, el proceso notificante ignore las señales no fatales hasta que se envíe la respuesta. Las señales enviadas antes de que el espacio de usuario reciba la notificación se tratan normalmente.

Conviene señalar que `struct seccomp_data` contiene los valores de los argumentos de registro de la llamada al sistema, pero no contiene punteros a memoria. La memoria de la tarea es accesible para trazadores con privilegios adecuados mediante `ptrace()` o `/proc/pid/mem`. Sin embargo, debe tenerse cuidado para evitar el TOCTOU mencionado anteriormente en este documento: todos los argumentos que se lean de la memoria de la tarea trazada deben leerse en la memoria del trazador antes de adoptar decisiones de política. Esto permite una decisión atómica sobre los argumentos de la llamada al sistema.

## Sysctls

Los archivos sysctl de seccomp se encuentran en el directorio `/proc/sys/kernel/seccomp/`. A continuación se describe cada archivo de ese directorio:

**`actions_avail`:**

Una lista ordenada de solo lectura de valores de retorno de seccomp (véanse las macros `SECCOMP_RET_*` anteriores), en forma de cadenas. La ordenación, de izquierda a derecha, va del valor de retorno menos permisivo al más permisivo.

La lista representa el conjunto de valores de retorno de seccomp admitidos por el kernel. Un programa de espacio de usuario puede utilizar esta lista para determinar si las acciones que se encontraban en `seccomp.h` cuando se construyó el programa difieren del conjunto de acciones realmente admitidas por el kernel que se está ejecutando.

**`actions_logged`:**

Una lista ordenada de lectura y escritura de valores de retorno de seccomp (véanse las macros `SECCOMP_RET_*` anteriores) que pueden registrarse. Las escrituras en el archivo no necesitan estar ordenadas, pero las lecturas del archivo estarán ordenadas del mismo modo que en el sysctl actions_avail.

La cadena `allow` no se acepta en el sysctl `actions_logged`, ya que no es posible registrar acciones `SECCOMP_RET_ALLOW`. Intentar escribir `allow` en el sysctl hará que se devuelva EINVAL.

## Incorporación de soporte para una arquitectura

Véase `arch/Kconfig` para conocer los requisitos de referencia. En general, si una arquitectura admite tanto ptrace_event como seccomp, será capaz de admitir el filtro seccomp con pequeños ajustes: soporte de `SIGSYS` y comprobación del valor devuelto por seccomp. Después solo tiene que añadir `CONFIG_HAVE_ARCH_SECCOMP_FILTER` a su Kconfig específico de arquitectura.

## Salvedades

El vDSO puede hacer que algunas llamadas al sistema se ejecuten por completo en el espacio de usuario, lo que puede provocar sorpresas al ejecutar programas en distintas máquinas que recurran a llamadas al sistema reales. Para minimizar estas sorpresas en x86, asegúrese de realizar las pruebas con `/sys/devices/system/clocksource/clocksource0/current_clocksource` establecido a algo como `acpi_pm`.

En x86-64, la emulación de vsyscall está habilitada por defecto. (Las vsyscalls son variantes antiguas de las llamadas vDSO). Actualmente, las vsyscalls emuladas respetarán seccomp, con algunas peculiaridades:

- Un valor de retorno `SECCOMP_RET_TRAP` establecerá un `si_call_addr` que apunta a la entrada vsyscall de esa llamada y no a la dirección posterior a la instrucción 'syscall'. Cualquier código que desee reiniciar la llamada debe tener en cuenta que (a) se ha emulado una instrucción ret y (b) intentar reanudar la llamada al sistema activará de nuevo las comprobaciones estándar de seguridad de emulación de vsyscall, lo que hace que reanudarla carezca en gran medida de sentido.
- Un valor de retorno `SECCOMP_RET_TRACE` enviará una señal al trazador como de costumbre, pero no se podrá cambiar la llamada al sistema por otra mediante el registro orig_rax. Solo puede cambiarse a -1 para omitir la llamada que se está emulando. Cualquier otro cambio PUEDE terminar el proceso. El valor rip que ve el trazador será la dirección de entrada de la llamada al sistema; esto difiere del comportamiento normal. El trazador NO DEBE modificar rip ni rsp. (No se debe confiar en que otros cambios terminen el proceso. Podrían funcionar. Por ejemplo, en algunos kernels, seleccionar una llamada al sistema que solo exista en futuros kernels se emulará correctamente devolviendo `-ENOSYS`).

Para detectar este comportamiento peculiar, compruébese `addr & ~0x0C00 == 0xFFFFFFFFFF600000`. (Para `SECCOMP_RET_TRACE`, utilícese rip. Para `SECCOMP_RET_TRAP`, utilícese `siginfo->si_call_addr`). No se debe comprobar ninguna otra condición: los kernels futuros pueden mejorar la emulación de vsyscall y los kernels actuales en modo vsyscall=native se comportarán de otro modo, pero las instrucciones en `0xF...F600{0,4,8,C}00` no serán llamadas al sistema en esos casos.

Obsérvese que es poco probable que los sistemas modernos utilicen vsyscalls: son una funcionalidad antigua y son considerablemente más lentas que las llamadas al sistema estándar. El código nuevo utilizará el vDSO, y las llamadas al sistema emitidas por el vDSO son indistinguibles de las llamadas al sistema normales.

---

## Notas de cotejo editorial (no forman parte del manual original)

- La prosa original atribuye cinco miembros y una longitud de entrada a `struct seccomp_notif`, mientras que el ejemplo y la [cabecera UAPI del mismo commit](../original/include/uapi/linux/seccomp.h) declaran cuatro miembros (`id`, `pid`, `flags`, `data`). La discrepancia queda documentada sin corregir silenciosamente la fuente.
- La misma cabecera contiene una [advertencia explícita sobre las notificaciones y la política de seguridad](seccomp-uapi.md#indicadores-válidos-para-struct-seccomp_notif_resp). No debe interpretarse la descripción del supervisor como garantía de exclusividad. Los ejemplos y afirmaciones históricas se conservan; no se han probado ni verificado experimentalmente.
- La sección sobre incorporar soporte a una arquitectura se conserva por integridad de la traducción, pero no forma parte del alcance de modificación del kernel: este trabajo es documental.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
