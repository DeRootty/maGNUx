# Glosario semilla de superficies del kernel

> [Fuentes](README.md) · [Registro editorial](registro.md) · [Ficha relacional](../../../relaciones/ficha.md) · [Constitución del userland](../../../../zalty/reingenieria/constitucion-userland/README.md)

**Propuesta de índice operativo, no traducción ni inventario certificado.** Cada ID identifica una pregunta trazable; falta fijar el archivo original y su estabilidad particular, configuración efectiva y prueba.

| ID | Interfaz candidata | Naturaleza/fase | Necesidad que se estudia | Ensayo |
|---|---|---|---|---|
| KSE-02.01 | .config, Kconfig, Kbuild | construcción | elegir drivers y FS | comparar dos configuraciones |
| KSE-04.01 | rootfs, initramfs, /init | arranque | entregar control a PID 1 | raíz directa vs initramfs |
| KSE-04.02 | mount/umount, VFS | operativa | disponer de montajes | montar FS en VM y verificar mountinfo |
| KSE-05.01 | /sys | observable y atributos específicos | descubrir objetos | inventario y permisos |
| KSE-06.01 | /proc/self/mountinfo | observable | evidencia de montajes | comparar antes/después |
| KSE-06.02 | /proc/meminfo | observable | estado agregado de RAM | registrar instantánea; no es reserva |
| KSE-07.01 | /proc/sys | configuración | parámetros autorizados | lectura, cambio reversible selectivo |
| KSE-09.01 | fork/clone, execve, wait, señales | operativa | responsabilidad PID 1 | crear/recoger hijo inocuo |
| KSE-10.01 | swapon/swapoff, /proc/swaps | operativa/observable | intercambio | dispositivo de prueba aislado |
| KSE-11.01 | cgroup v2 | operativa/observable | límites de recursos | controlador disponible y límites de prueba |
| KSE-12.01 | devtmpfs, /dev/console, devpts | arranque/operativa | acceso a dispositivos y terminal | login y permisos |
| KSE-13.01 | Netlink | operativa/eventos | notificación y configuración | consulta sin cambios |
| KSE-14.01 | AF_UNIX, SO_PEERCRED | operativa | IPC local, identidad de par | conexión permitida y denegada |
| KSE-15.01 | UID/GID, capabilities, namespaces | autorización | restringir operaciones | solicitud sin privilegio requerido |
| KSE-16.01 | carga de módulos, /sys/module | operativa/observable | funcionalidades dinámicas | módulo inocuo o caso no disponible |
| KSE-18.01 | consola, logs, trazas | diagnóstico | evidencia de arranque | correlacionar evento y estado |

Las operaciones de escritura son ensayos futuros en VM desechable y no instrucciones para ejecutarlas en el anfitrión. La disponibilidad depende de arquitectura, configuración, fase, permisos y estado real. La consulta del catálogo no concede competencia. Las fichas se ampliarán con contratos solo cuando se demuestre que ROOT admite negociar la capacidad.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
