# kill(2) — enviar una señal a un proceso

> [Repertorio de llamadas](../referencia-es.md) · [Original roff de man-pages 6.20](original/kill.2) · [Licencia](licencias/Linux-man-pages-copyleft.txt)

Copyright 1992, Drew Eckhardt; copyright de los autores del proyecto Linux man-pages. SPDX-License-Identifier: Linux-man-pages-copyleft. Traducción no oficial asistida por IA, realizada el 17-12-2026; se conserva el original íntegro con su aviso de autoría y su permiso de distribución. La fecha interna del original es 2026-06-05. Las referencias a C, libc y POSIX proceden de la página original; no se está documentando la implementación de glibc. Traducción de todas las secciones visibles; pendiente de revisión humana.

## Nombre

kill — enviar una señal a un proceso.

## Biblioteca

Biblioteca C estándar (libc, `-lc`).

## Sinopsis

```c
#include <signal.h>
int kill(pid_t pid, int sig);
```

Macros de prueba de características necesarias para glibc (véase feature_test_macros(7)): `_POSIX_C_SOURCE`.

## Descripción

La llamada al sistema kill() permite enviar cualquier señal a un proceso o grupo de procesos.

- Si `pid` es positivo, se envía la señal `sig` al proceso cuyo identificador es `pid`.
- Si `pid` es cero, se envía `sig` a todos los procesos del grupo del invocante.
- Si `pid` es -1, se envía `sig` a todos los procesos a los que el invocante está autorizado a enviar señales, excepto al proceso 1 (init); véanse las notas.
- Si `pid` es menor que -1, se envía `sig` a todos los procesos del grupo con identificador `-pid`.
- Si `sig` es cero, no se envía ninguna señal, pero se comprueba existencia y autorización. Esto permite determinar si existe un PID o un grupo al que el invocante está autorizado a enviar señales.

Para disponer de permiso de envío, un proceso tiene que ser privilegiado (en Linux, poseer la capacidad `CAP_KILL` dentro del espacio de nombres de usuario del proceso de destino), o bien su UID real o efectivo debe coincidir con el UID real o el UID guardado del destino. Para `SIGCONT` basta con que emisor y receptor pertenezcan a la misma sesión. Las reglas históricas eran distintas; véase HISTORIA.

## Valor de retorno

En caso de éxito se devuelve cero. Si se envían señales al grupo, el éxito significa que al menos una señal llegó a un destino. Si hay error, devuelve -1 y establece `errno` para indicarlo.

## Errores

- `EINVAL`: la señal especificada no es válida.
- `EPERM`: el invocante no tiene permiso para enviar la señal a ninguno de los destinatarios.
- `ESRCH`: no existe el proceso o grupo de procesos de destino. Un proceso existente podría ser zombi: ha terminado la ejecución pero todavía no se ha recogido su estado mediante wait(2).

## Estándares

POSIX.1-2024.

## Historia

4.3BSD, SVr4, POSIX.1-1988.

### Notas de Linux

Las versiones del kernel Linux han aplicado diferentes reglas a procesos sin privilegio que envían señales a otros procesos. En Linux 1.0 a 1.2.2, se permitía el envío si coincidían los UID efectivos de emisor y destinatario, o si coincidían sus UID reales. Desde Linux 1.2.3 hasta 1.3.77, se permitía si el UID efectivo del emisor coincidía con el UID real o efectivo del destinatario. Las reglas actuales, conformes con POSIX.1, se adoptaron en Linux 1.3.78.

## Notas

Solo pueden enviarse al proceso con PID 1 (init) las señales para las que init haya instalado explícitamente manejadores. De este modo se evita detener accidentalmente el sistema.

POSIX.1 exige que kill(-1,sig) envíe `sig` a todos los procesos a los que el invocante puede enviar señales, salvo posiblemente ciertos procesos del sistema que define la implementación. Linux permite que un proceso se envíe señales a sí mismo, pero en Linux kill(-1,sig) no envía la señal al invocante.

POSIX.1 exige que, si un proceso se envía una señal a sí mismo, el hilo emisor no la tiene bloqueada y no hay otro hilo que la tenga desbloqueada o que la espere mediante sigwait(3), se entregue al menos una señal no bloqueada al hilo emisor antes de que kill() retorne.

## Fallos históricos

En Linux 2.6 hasta Linux 2.6.7 inclusive había un fallo: al enviar señales a un grupo, kill() retornaba EPERM si el invocante carecía de permiso para alguno (en lugar de todos) de sus miembros. A pesar de ese retorno de error, se enviaba la señal a todos los procesos a los que el invocante sí estaba autorizado a enviarla.

## Véase también

kill(1), pidfd_send_signal(2), signal(2), tkill(2), _exit(3), exit(3), killpg(3), sigqueue(3), capabilities(7), credentials(7), signal(7).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
