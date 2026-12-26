# Cotejo directo de significado — lote CD-20261218-003

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Huellas verificables del lote](cotejo-directo-003.json)

**18-12-2026. 12 páginas nuevas cotejadas; 31/501 acumuladas.** [Commit de partida](https://github.com/DeRootty/maGNUx/commit/8286b24af7d36a3915c78a4f7e4d5cd3755e6b88). Comparación contextual del roff original íntegro fijado en GitHub con todos los apartados de su traducción. En este lote se leyó directamente el roff, sin depender de un renderizador local. Se inspeccionaron los prototipos, expresiones, macros, ejemplos y referencias, se comprobó que todos los bloques literales de las traducciones permanecen idénticos al baseline y se revisaron las fórmulas en la prosa. Se contrastaron además las huellas SHA-256 y de blobs con las versiones exactas publicadas. El número de apartados corresponde a las directivas SH y el de bloques a los bloques literales de la traducción, no a una medición de equivalencia automática.

## Registro de rectificaciones

| ID | Página y fuente | Apartados / bloques | Discrepancia | Corrección y evidencia contextual |
|---|---|---:|---|---|
| CD-20261218-003-01 | [getsid(2)](../getsid.md) · [original](../original/getsid.2) | 11 / 3 | La sinopsis confundía las macros de prueba con análisis de imágenes. | Se conserva la condición de pid=0, la distinción EPERM/ESRCH y la particularidad de Linux. Se restituye el significado de las macros de glibc. |
| CD-20261218-003-02 | [gettid(2)](../gettid.md) · [original](../original/gettid.2) | 10 / 2 | Terminología de identificación de hilo imprecisa. | Se distingue TID, PID compartido, identificador POSIX opaco, líder de grupo y efecto de CLONE_THREAD. |
| CD-20261218-003-03 | [alarm(2)](../alarm.md) · [original](../original/alarm.2) | 9 / 2 | La cancelación de la alarma anterior y la noción de planificación estaban mal expresadas. | Restituye el temporizador compartido, cancelación previa, valor restante, conservación en execve y ausencia de herencia por fork. |
| CD-20261218-003-04 | [exit_group(2)](../exit_group.md) · [original](../original/exit_group.2) | 9 / 2 | Terminología de terminación y envoltorio imprecisa. | Preserva terminación de todos los hilos del grupo, ausencia de retorno, sinopsis SYS_exit_group y relación con _exit de glibc. |
| CD-20261218-003-05 | [sched_yield(2)](../sched_yield.md) · [original](../original/sched_yield.2) | 10 / 2 | La planificación se confundía con programación; los cambios de contexto con interruptores. | Se restituyen la cola de prioridad estática, planificación real/no determinista, excepción del único hilo de mayor prioridad y coste de cambios de contexto. |
| CD-20261218-003-06 | [sigpending(2)](../sigpending.md) · [original](../original/sigpending.2) | 11 / 3 | El segundo argumento era descrito como tamaño de una señal fijada; explicación del tipo ampliado ilegible. | Se restituye conjunto de señales, tamaño en bytes, unión de pendientes de hilo/proceso, disposición ignorada y conservación tras execve. |
| CD-20261218-003-07 | [sigsuspend(2)](../sigsuspend.md) · [original](../original/sigsuspend.2) | 10 / 3 | La longitud de sigset_t y el argumento de la syscall cruda se describían de manera ininteligible. | Se restaura la condición de tamaño en bytes, EINVAL, máscara previa, bloqueo de SIGKILL/SIGSTOP imposible y secuencia de sección crítica. |
| CD-20261218-003-08 | [rmdir(2)](../rmdir.md) · [original](../original/rmdir.2) | 10 / 2 | EACCES omitía permiso de escritura y ENOMEM invertía la disponibilidad. | Se restituye el requisito de escritura/búsqueda, insuficiencia de memoria, alcance del bit sticky, CAP_FOWNER y demás condiciones de eliminación. |
| CD-20261218-003-09 | [getresuid(2)](../getresuid.md) · [original](../original/getresuid.2) | 9 / 2 | El saved set-user-ID aparecía como marcador-ID guardado. | Se distinguen los tres UID y los GID análogos, argumentos de salida, dirección inválida y versiones de 16/32 bits. |
| CD-20261218-003-10 | [umask(2)](../umask.md) · [original](../original/umask.2) | 9 / 5 | Se sustituyó AND por comparación mayor que; OR por TEN; las máscaras octales tenían representaciones erróneas. | Corregidos operador bit a bit, máscara 0777, OR de permisos, representaciones 0666/0644, ACL predeterminada, falta de atomicidad y distinción IPC POSIX/System V. |
| CD-20261218-003-11 | [exit(2)](../exit.md) · [original](../original/exit.2) | 8 / 2 | Reparenting se traducía como repercusión de procesos infantiles. | Se restituye reasignación de procesos hijo y condición exclusiva del último hilo para SIGCHLD y reparenting, frente a _exit(3). |
| CD-20261218-003-12 | [nice(2)](../nice.md) · [original](../original/nice.2) | 11 / 3 | El nombre técnico nice se traducía por bueno/agradable; la diferencia syscall/libc era opaca. | Se conserva valor nice, límites, inversión prioridad/valor, RLIMIT_NICE, CAP_SYS_NICE, comprobación errno y retorno 0 de syscall cruda frente al envoltorio. |

Se conserva la notación de sinopsis de las fuentes, aun cuando describa una invocación por syscall y no una declaración C portable. El cotejo cubre todas las secciones visibles, no las líneas comentadas no renderizadas del roff. No se realizan pruebas de ejecución ni se infiere que las llamadas se utilicen en SysVinit. Quedan 470 páginas pendientes. Revisión humana y validación de implementación pendientes.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
