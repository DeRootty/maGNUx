# Aula especializada — Constitución y protección de la RAM semiótica

**15-12-2026.** El autor sitúa esta materia en una especialización equivalente a una asignatura de último curso. No altera el camino crítico Linux vanilla + SysVinit hasta login → sysBinit → sysXinit → xMETUpeD. La analogía académica no establece cursos oficiales ni calendario.

## Pregunta y premisas

El autor distingue aplicaciones destinadas al gobierno del metal de las destinadas al servicio del usuario y plantea que sus privilegios de memoria no deben ser equivalentes. Propone además el PID 1 como testigo de relevo. La clasificación y su materialización quedan por contrastar; no se aprueba una nueva estructura del kernel.

Linux ya aísla espacios virtuales y aplica credenciales y políticas. PID identifica una tarea en un espacio de nombres; no es una clase, dirección de RAM ni privilegio. task_struct representa una tarea, no un lanzador. execve sustituye la imagen de un proceso conservando su PID; no transfiere ese número entre procesos independientes. La permanencia funcional de los estratos y la continuidad del supervisor requieren diseño específico. Los anillos lógicos no son CPL físicos.

## Temario propuesto por el asistente

| Bloque | Materia |
|---|---|
| 1 | task_struct, creación y planificación de tareas |
| 2 | PID, namespaces, identidad y ciclo de vida |
| 3 | execve, PID 1, señales, recolección de hijos y relevo |
| 4 | mm_struct, memoria virtual y ciclo de vida |
| 5 | MMU, tablas de páginas y protección |
| 6 | Gobierno y servicio: clasificación y autoridad de asignación |
| 7 | Credenciales, capabilities, LSM, seccomp y dominios de protección |
| 8 | Binder: búferes IPC, identidad y mediación |
| 9 | Competencias, contratos y evidencia de protección |

## Contraste y acreditación

Distinguir privilegio de instrucción, acceso a memoria y legitimidad semiótica. Fijar revisión y arquitectura; comparar mecanismos vanilla y alternativas de adaptación con requisitos iguales. Examinar clasificación antes de ejecución, revocación, herencia, accesos cruzados, fallo del relevo, continuidad de servicios y compatibilidad. Un resultado que demuestre innecesaria una modificación del kernel es igualmente válido. No se presupone que los componentes de gobierno necesiten acceso general a RAM ni que un navegador carezca de componentes privilegiados.

Artix es referente comparativo propuesto para separar paquetes funcionales de adaptaciones de servicios y contrastar OpenRC, runit, s6 y dinit; no sustituye Slackware ni acredita semiosis. Estudiar versiones, dependencias, supervisión y costes antes de adoptar factores. Los rings físicos 1 y 2 permanecen en horizonte tecnológico: el bit U/S convencional no aísla por sí solo los niveles supervisor.

Fuentes de partida (sin auditoría de revisión): [Linux init](https://github.com/torvalds/linux/blob/master/init/main.c), [tareas](https://github.com/torvalds/linux/blob/master/include/linux/sched.h), [creación](https://github.com/torvalds/linux/blob/master/kernel/fork.c), [PID](https://github.com/torvalds/linux/blob/master/kernel/pid.c), [exec](https://github.com/torvalds/linux/blob/master/fs/exec.c), [LSM](https://docs.kernel.org/security/lsm.html), [Artix](https://wiki.artixlinux.org/).

Conexiones: [Aula general y Binder](README.md), [anillos](../../arquitectura/08-anillos-anclajes-arranque.md), [método](../../notas/metodologia-investigacion.md), [cuaderno](../../notas/notas-del-asistente.md). Evidencia: diálogo directo y autorización editorial del 15-12-2026; ningún ensayo, modificación del kernel ni dependencia acreditada.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->
