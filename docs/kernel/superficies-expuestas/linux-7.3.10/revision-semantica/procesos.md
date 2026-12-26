# Creación de procesos y separación de namespaces — diferencial

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencias del lote 002](lote-002.json)

**Revisiones:** Linux vanilla v6.18.66 (`2c7bb1d0212c23234a9f85123eb7a36eecc76776`) → v7.3.10 (`ea5adf2e9e933a41805de530979d773340ee0cc0`). Cotejo estático de contratos seleccionados, no auditoría integral ni prueba ejecutada.

## 1. ABI de clone3 y unshare

| Símbolo | Valor en destino | Operación |
|---|---|---|
| CLONE_AUTOREAP | bit 34 (0x400000000) | clone3: recolección automática |
| CLONE_NNP | bit 35 (0x800000000) | clone3: no_new_privs del hijo |
| CLONE_PIDFD_AUTOKILL | bit 36 (0x1000000000) | clone3: pidfd con terminación al liberarse |
| CLONE_EMPTY_MNTNS | bit 37 (0x2000000000) | clone3: namespace de montajes sin submontajes |
| UNSHARE_EMPTY_MNTNS | 0x00100000 | unshare: misma modalidad de namespace |

En destino, `CLONE_CLEAR_SIGHAND` y `CLONE_INTO_CGROUP` se reescriben como desplazamientos de bits 32 y 33; sus valores numéricos no cambian. Las cuatro nuevas opciones altas no estaban admitidas por la validación de clone3 en la base. El clone legacy continúa tomando solo los 32 bits inferiores y separando allí CSIGNAL: no es una vía para solicitar las nuevas opciones altas. UNSHARE_EMPTY_MNTNS coincide numéricamente con CLONE_PARENT_SETTID en el espacio de flags de **otra** syscall; no confundir sus contratos.

`struct clone_args` conserva los tamaños publicados 64, 80 y 88 bytes y sus campos; las extensiones usan la máscara de 64 bits existente. La validación sigue contemplando tamaño mínimo y máximo (EINVAL y E2BIG), copia de argumentos y comprobaciones de combinaciones.

Fuentes: cabecera ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/sched.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sched.h)); validación y copia ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/fork.c#L2875-L2935) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c#L2914-L3110)); [validación unshare](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c#L3198-L3315).

## 2. CLONE_AUTOREAP y wait

- Para solicitar AUTOREAP, `CLONE_THREAD` y `CLONE_PARENT` deben estar ausentes, y `exit_signal` debe ser cero; en caso contrario EINVAL. No exige PIDFD; el hijo puede crearse sin descriptor.
- La propiedad queda en el grupo de hilos del nuevo proceso, no en la política SIGCHLD del padre. En la vía no trazada de notificación de salida, el kernel suprime la señal de salida y permite la recolección automática. El líder no se recolecta hasta que corresponda a la terminación de su grupo. La ruta ptrace tiene tratamiento propio; no se afirma que toda salida trazada se recolecte inmediatamente.
- Después de la recolección, waitpid sobre ese hijo ya no obtiene su estado mediante un zombi: ECHILD en la prueba upstream. Un pidfd retenido puede seguir permitiendo poll y consulta del estado de salida por PIDFD_GET_INFO. Recolección automática no equivale a pérdida inmediata de toda evidencia de salida.
- La propiedad se conserva en el proceso aunque cambie su padre; no se hereda de modo general por sus descendientes. Se crea explícitamente en el nuevo grupo si se solicita AUTOREAP.
- Cambio adicional para una operación **existente**: destino rechaza CLONE_PARENT (EINVAL) si el proceso invocante pertenece a un grupo con autoreap. Está en copy_process, no solamente en el validador de clone3. Se debe considerar también al invocar clone legacy con CLONE_PARENT desde ese grupo.

Evidencia: [validaciones](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c#L2082-L2115), [creación del grupo](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c#L2535-L2564), notificación de padre ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/signal.c) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/signal.c#L2305-L2342)), salida ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/exit.c) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/exit.c#L748-L778)), [pruebas upstream](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/pidfd/pidfd_autoreap_test.c).

## 3. CLONE_NNP y credenciales

- CLONE_NNP establece `no_new_privs` en la nueva tarea durante la creación, después de copiar el estado seccomp y antes de publicar la tarea. CLONE_THREAD no es una combinación válida (EINVAL).
- No establece no_new_privs en el padre como efecto colateral. La herencia ordinaria del no_new_privs del padre continúa; AUTOREAP por sí solo no activa ese atributo en un hijo de un padre sin él.
- El nuevo contrato reduce la ventana entre creación y configuración del hijo. No convierte por sí solo al hijo en un proceso sin privilegios: no revoca capacidades o credenciales existentes ni constituye una política completa de aislamiento.
- Es distinto del cambio de Landlock (lote 001): allí NO_NEW_PRIVS es una opción de aplicación de la política al invocante; aquí es un atributo de creación del hijo. PR_SET_NO_NEW_PRIVS y PR_GET_NO_NEW_PRIVS continúan siendo operaciones de prctl; las pruebas consultan el atributo en padre e hijo.

Fuentes: [copy_seccomp](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c#L1812-L1825), [aplicación CLONE_NNP](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c#L2522-L2530), [prctl de NNP](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sys.c#L2709-L2718), [pruebas NNP](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/pidfd/pidfd_autoreap_test.c#L527-L642).

## 4. CLONE_EMPTY_MNTNS y UNSHARE_EMPTY_MNTNS

- CLONE_EMPTY_MNTNS implica CLONE_NEWNS antes de copy_process; por tanto la exclusión de CLONE_NEWNS con CLONE_FS también opera con la nueva opción (EINVAL). UNSHARE_EMPTY_MNTNS implica CLONE_NEWNS y, consecuentemente, CLONE_FS para separar el estado FS del invocante.
- El nuevo namespace **no está desprovisto de raíz**: se clona el montaje raíz del namespace previo, sin clonar su árbol de submontajes. Tanto la raíz de búsqueda como el directorio de trabajo se reajustan a la raíz del montaje clonado. El lote 003 precisó que en destino ese montaje estructural es nullfs (no el rootfs visible completo), por lo que queda el directorio raíz vacío e inmutable. Véase [raíz VFS](raiz-vfs.md). No se debe equiparar al caso especial failfs de fchroot.
- Las comprobaciones de creación de namespace comprueban CAP_SYS_ADMIN en el user namespace aplicable (por ejemplo, el de unas credenciales nuevas cuando se combina CLONE_NEWUSER). Si el invocante está bajo chroot, el reinicio de raíz y cwd requiere además CAP_SYS_CHROOT en el user namespace pertinente; la falta de autoridad produce EPERM.
- Se clona el nullfs ya existente; no se transforma el filesystem de origen. No se presupone que los descriptores previamente abiertos queden revocados. El resto de los cambios de propagación, pertenencia y montaje permanece sin cierre exhaustivo; véase [lote 003](montajes.md).

Evidencia: [normalización clone](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c#L2757-L2769), [normalización unshare](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c#L3295-L3315), [autoridad y conversión del flag](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/nsproxy.c#L169-L237), implementación ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namespace.c) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L4423-L4496)).

## 5. Contratos y dependencias

Afecta a clone3(2), clone(2) cuando se usa CLONE_PARENT desde un grupo autoreap, unshare(2), wait(2), prctl(2), y a las interfaces de consulta por pidfd. Ver [pidfd y cierre](pidfd.md) para el cambio de semántica de liberación. Ver [prctl](prctl.md) para las nuevas operaciones. No se cambia el catálogo histórico ni se asignan las operaciones a cuentas maGNUx.

Pendiente de ejecución: matriz de nuevos flags y errores en ambos kernels, grupo multihilo, ptrace, reparentado, herencia NNP y combinación con user/mount namespace; verificar root/cwd, montajes y autorización efectiva.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
