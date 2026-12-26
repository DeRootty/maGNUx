# Siete fichas iniciales de consulta de llamadas al kernel

> [Catálogo íntegro de syscalls x86](README.md) · [Interfaz externa](../README.md) · [Registro editorial](../../registro.md)

**17-12-2026.** Resúmenes técnicos propios en castellano, asistidos por IA, no traducciones íntegras. Las siete páginas de referencia del proyecto Linux man-pages consultadas el 17-12-2026 indican en su colofón la edición 6.20 (renderizada desde el tarball descargado el 13-12-2026). [Distribución original man-pages 6.20](https://www.kernel.org/pub/linux/docs/man-pages/). La versión de man-pages es independiente de la versión del kernel. No se ha extraído la fuente roff original ni comprobado su firma, hashes o licencias particulares para redistribuir una traducción íntegra. No se han ejecutado pruebas sobre SysVinit ni fijado su libc. Los errores citados son ejemplos, no listas exhaustivas. Para el número y la disponibilidad documental, la referencia es el [catálogo obtenido de Linux v6.18.66](README.md).

## fork

- **Interfaz C:** `pid_t fork(void)`, cabecera `<unistd.h>`.
- **Finalidad:** crear un hijo a partir del proceso actual. La copia de su memoria tiene semántica de espacio separado; los descriptores heredados pueden referirse a las mismas descripciones de archivo abiertas.
- **Resultado:** en el padre, PID del nuevo hijo; en el hijo, cero; en caso de fallo, -1 con errno.
- **Condiciones y errores:** disponibilidad de recursos, límites de procesos y del espacio de PID; EAGAIN y ENOMEM, entre otros.
- **ABI x86-64:** syscall `fork` nº 57, aunque la envoltura NPTL de glibc utiliza `clone` (nº 56) para obtener el efecto de fork. No debe inferirse la syscall ejecutada solamente a partir del nombre de la función en C. i386: fork nº 2.
- **Fuente:** [fork(2), man-pages 6.20](https://man7.org/linux/man-pages/man2/fork.2.html).

## execve

- **Interfaz C:** `int execve(const char *path, char *const argv[], char *const envp[])`, cabecera `<unistd.h>`.
- **Finalidad:** sustituir el programa que ejecuta el proceso, no crear un PID nuevo. Recibe ruta, argumentos y entorno; los dos vectores terminan en puntero nulo.
- **Resultado:** no retorna al programa anterior si tiene éxito; en caso de fallo retorna -1 y establece errno.
- **Condiciones y errores:** permisos de ejecución y formato de archivo, entre otras comprobaciones. ENOENT, EACCES, ENOEXEC, E2BIG son ejemplos de error.
- **ABI x86-64:** 59; x32: base 520; i386: 11. No confundir con las demás funciones de la familia exec de libc.
- **Fuente:** [execve(2), man-pages 6.20](https://man7.org/linux/man-pages/man2/execve.2.html).

## waitpid

- **Interfaz C:** `pid_t waitpid(pid_t pid, int *wstatus, int options)`, cabecera `<sys/wait.h>`.
- **Finalidad:** observar cambios de estado de un hijo y recoger su terminación cuando corresponda. `pid` selecciona los hijos; `options` permite precisar qué cambios se esperan, incluyendo la opción no bloqueante `WNOHANG`; `wstatus` recibe el estado.
- **Resultado:** PID del hijo con cambio notificable; cero en el caso no bloqueante sin cambio disponible; -1 si hay error.
- **Condiciones y errores:** deben existir hijos elegibles; ECHILD, EINTR e EINVAL son ejemplos.
- **ABI:** i386, `waitpid` nº 7. La tabla nativa x86-64 no tiene una fila waitpid; la envoltura puede usar `wait4` (61 en x86-64, 114 en i386). Cotejar con la biblioteca efectiva. La documentación individual completa de wait4 y waitid continúa pendiente.
- **Fuente:** [wait(2), man-pages 6.20](https://man7.org/linux/man-pages/man2/wait.2.html).

## kill

- **Interfaz C:** `int kill(pid_t pid, int sig)`, cabecera `<signal.h>`.
- **Finalidad:** solicitar el envío de una señal a un proceso o grupo; el nombre no implica necesariamente terminarlo. PID positivo selecciona un proceso; cero el grupo propio; otros valores negativos permiten seleccionar grupos o conjuntos. Señal cero comprueba existencia y autorización sin entregar señal.
- **Resultado:** cero en caso de éxito, -1 si falla.
- **Autorización:** comprobaciones de credenciales y capacidad CAP_KILL en el espacio de usuario del destinatario; hay excepciones específicas por señal y sesión. Ejemplos de error: EPERM, ESRCH, EINVAL.
- **ABI x86-64:** 62; i386: 37.
- **Fuente:** [kill(2), man-pages 6.20](https://man7.org/linux/man-pages/man2/kill.2.html).

## ioctl

- **Interfaz C (glibc):** `int ioctl(int fd, unsigned long op, ...)`, cabecera `<sys/ioctl.h>`.
- **Finalidad:** solicitar una operación propia del objeto accesible mediante un descriptor abierto. `op` identifica la operación; la forma de los argumentos adicionales depende de esa operación y del subsistema que atiende la petición.
- **Resultado:** a menudo cero o un valor no negativo específico; -1 en caso de error.
- **Condiciones:** descriptor válido, operación admitida y permisos dependientes del objeto y la petición. EBADF, ENOTTY, EINVAL y EFAULT son ejemplos.
- **ABI x86-64:** 16; x32: base 514; i386: 54. El inventario de las operaciones concretas de ioctl debe ser un catálogo separado, no se considera incluido por haber identificado esta syscall.
- **Fuente:** [ioctl(2), man-pages 6.20](https://man7.org/linux/man-pages/man2/ioctl.2.html).

## mount

- **Interfaz C:** `int mount(const char *source, const char *target, const char *filesystemtype, unsigned long mountflags, const void *data)`, cabecera `<sys/mount.h>`.
- **Finalidad:** administrar montajes en el espacio de nombres correspondiente. Según los indicadores, puede añadir un montaje, reutilizar una parte del árbol, mover un montaje, modificar opciones o ajustar propagación; los argumentos no tienen el mismo efecto para todas las variantes.
- **Resultado:** cero si se completa, -1 en caso de fallo.
- **Autorización:** CAP_SYS_ADMIN y restricciones que dependen del espacio de nombres, tipo de sistema de archivos y demás controles. EPERM, EINVAL, ENODEV, EBUSY son ejemplos.
- **ABI x86-64:** 165; i386: 21. Hay otras syscalls de la API de montaje que figuran separadamente en el catálogo, como fsopen, fsconfig, fsmount, open_tree y move_mount.
- **Fuente:** [mount(2), man-pages 6.20](https://man7.org/linux/man-pages/man2/mount.2.html).

## reboot

- **Interfaz C (glibc):** `int reboot(int op)`, cabecera `<sys/reboot.h>`. La syscall cruda tiene cuatro argumentos (dos valores de comprobación, operación y puntero opcional), no uno.
- **Finalidad:** solicitar reinicio, detención, apagado u operaciones asociadas según el código op. En un espacio de nombres PID no inicial ciertas operaciones tienen efecto sobre ese espacio, no sobre toda la máquina.
- **Resultado:** los reinicios o detenciones exitosos no retornan; otras operaciones válidas pueden retornar cero; -1 si se produce un error.
- **Autorización:** CAP_SYS_BOOT en el espacio de usuario aplicable. EPERM, EINVAL o EFAULT son ejemplos.
- **ABI x86-64:** 169; i386: 88. No ejecutar operaciones de apagado o reinicio como comprobación sobre el anfitrión.
- **Fuente:** [reboot(2), man-pages 6.20](https://man7.org/linux/man-pages/man2/reboot.2.html).

---

Estas fichas no sustituyen las siete páginas completas ni delimitan el manual. Para ampliar cada nombre del catálogo se registrará la página de referencia aplicable, la licencia, la ABI efectiva, sus posibles suboperaciones, dependencias, semántica, errores y estados de revisión. No se acredita que una llamada esté autorizada a xuped por haberla documentado.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
