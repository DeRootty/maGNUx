# reboot(2) — reiniciar o habilitar/deshabilitar Ctrl-Alt-Supr

> [Repertorio de llamadas](../referencia-es.md) · [Original roff de man-pages 6.20](original/reboot.2) · [Licencia](licencias/Linux-man-pages-copyleft.txt)

Copyright 1998, Andries E. Brouwer; copyright de los autores del proyecto Linux man-pages. SPDX-License-Identifier: Linux-man-pages-copyleft. Traducción no oficial asistida por IA, 17-12-2026. Original íntegro y permisos conservados. Fecha interna 2026-02-08. Traducción de todas las secciones visibles, pendiente de revisión humana. No ejecutar estas operaciones en el anfitrión como verificación documental.

## Nombre

reboot — reiniciar o habilitar/deshabilitar Ctrl-Alt-Supr.

## Biblioteca

Biblioteca C estándar (libc, `-lc`).

## Sinopsis

Desde Linux 2.1.30 hay nombres simbólicos LINUX_REBOOT_* para las constantes y un cuarto argumento de la llamada:

```c
#include <linux/reboot.h> /* Constantes LINUX_REBOOT_* */
#include <sys/syscall.h>  /* Constantes SYS_* */
#include <unistd.h>
int syscall(SYS_reboot, int magic, int magic2, int op, void *arg);
```

En glibc y la mayoría de libc alternativas (incluidas uclibc, dietlibc, musl y otras) algunas constantes implicadas han recibido nombres simbólicos RB_* y la llamada de biblioteca es una envoltura de un argumento alrededor de la llamada al sistema:

```c
#include <sys/reboot.h> /* Constantes RB_* */
#include <unistd.h>
int reboot(int op);
```

## Descripción

reboot() reinicia el sistema o habilita/deshabilita la combinación de teclas de reinicio (abreviada CAD, pues por defecto es Ctrl-Alt-Supr; puede cambiarse mediante loadkeys(1)).

La llamada al sistema falla (error EINVAL) salvo que magic sea LINUX_REBOOT_MAGIC1 (0xfee1dead) y magic2 sea LINUX_REBOOT_MAGIC2 (0x28121969). Desde Linux 2.1.17 se admite asimismo LINUX_REBOOT_MAGIC2A (0x05121996); desde Linux 2.1.97, LINUX_REBOOT_MAGIC2B (0x16041998); y desde Linux 2.5.71, LINUX_REBOOT_MAGIC2C (0x20112000). Los valores hexadecimales de estas constantes tienen significado.

El argumento op admite los siguientes valores:

- **LINUX_REBOOT_CMD_CAD_OFF** (RB_DISABLE_CAD, 0). Se deshabilita CAD: la combinación de teclas provoca el envío de SIGINT a init (proceso 1), que puede decidir la acción apropiada (quizá terminar todos los procesos, sincronizar y reiniciar).
- **LINUX_REBOOT_CMD_CAD_ON** (RB_ENABLE_CAD, 0x89abcdef). Se habilita CAD: la combinación provoca inmediatamente la acción asociada a LINUX_REBOOT_CMD_RESTART.
- **LINUX_REBOOT_CMD_HALT** (RB_HALT_SYSTEM, 0xcdef0123; desde Linux 1.1.76). Se muestra el mensaje «System halted.» y se detiene el sistema. Se entrega el control al monitor de ROM, si existe. Sin una sincronización previa mediante sync(2) se perderán datos.
- **LINUX_REBOOT_CMD_KEXEC** (RB_KEXEC, 0x45584543; desde Linux 2.6.13). Ejecuta un kernel previamente cargado con kexec_load(2). Solo está disponible si se configuró el kernel con CONFIG_KEXEC.
- **LINUX_REBOOT_CMD_POWER_OFF** (RB_POWER_OFF, 0x4321fedc; desde Linux 2.1.30). Se muestra «Power down.», se detiene el sistema y se retira la alimentación, si es posible. Sin una llamada previa a sync(2) se perderán datos.
- **LINUX_REBOOT_CMD_RESTART** (RB_AUTOBOOT, 0x1234567). Se muestra «Restarting system.» y se realiza inmediatamente un reinicio por defecto. Sin una llamada previa a sync(2) se perderán datos.
- **LINUX_REBOOT_CMD_RESTART2** (0xa1b2c3d4; desde Linux 2.1.30). Se muestra «Restarting system with command '%s'» y se realiza inmediatamente un reinicio usando la cadena indicada en arg. Sin una llamada previa a sync(2) se perderán datos.
- **LINUX_REBOOT_CMD_SW_SUSPEND** (RB_SW_SUSPEND, 0xd000fce1; desde Linux 2.5.18). Se suspende el sistema (hibernación) a disco. Solo disponible si el kernel se configuró con CONFIG_HIBERNATION.

Solo el superusuario puede llamar a reboot() (véanse los errores y la capacidad CAP_SYS_BOOT).

El efecto exacto de las acciones depende de la arquitectura. Para i386 el argumento adicional no hacía nada en ese momento (2.1.122), pero el tipo de reinicio podía determinarse mediante parámetros de la línea de comandos del kernel («reboot=...»): en caliente o en frío, y por hardware o mediante BIOS. Esta es la nota histórica de la fuente, no un ensayo sobre 6.18.66.

### Comportamiento dentro de espacios de nombres PID

Desde Linux 3.4, si reboot() se invoca desde un espacio de nombres PID distinto del inicial con uno de los valores de op enumerados abajo, efectúa un «reinicio» de ese espacio de nombres: el proceso init del espacio PID termina de inmediato, con los efectos descritos en pid_namespaces(7).

- LINUX_REBOOT_CMD_RESTART y LINUX_REBOOT_CMD_RESTART2: el proceso init termina y wait(2), en el padre, informa de que el hijo murió por una señal SIGHUP.
- LINUX_REBOOT_CMD_POWER_OFF y LINUX_REBOOT_CMD_HALT: el proceso init termina y wait(2), en el padre, informa de que el hijo murió por SIGINT.

Con los demás valores de op, reboot() retorna -1 y establece errno a EINVAL.

## Valor de retorno

Para los valores de op que detienen o reinician el sistema, una llamada exitosa no retorna. Con los otros valores, retorna cero si tiene éxito. En todos los casos, devuelve -1 ante fallo y establece errno para indicarlo.

## Errores

- EFAULT: problema al obtener datos de espacio de usuario bajo LINUX_REBOOT_CMD_RESTART2.
- EINVAL: números magic u op incorrectos.
- EPERM: el proceso invocante carece de privilegio suficiente para reboot(); debe disponer de CAP_SYS_BOOT en su espacio de nombres de usuario.

## Estándares

Linux.

## Véase también

systemctl(1), systemd(1), kexec_load(2), sync(2), bootparam(7), capabilities(7), ctrlaltdel(8), halt(8), shutdown(8).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
