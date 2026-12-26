# Indicador de ausencia de nuevos privilegios

> [Índice de la interfaz externa](../README.md) · [Registro editorial](../../registro.md) · [Original íntegro](../original/Documentation/userspace-api/no_new_privs.rst)

**IEX-006 — Traducción técnica al castellano, no oficial; modificación editorial del 17-12-2026 asistida por IA, pendiente de revisión humana.**

- Fuente: [`Documentation/userspace-api/no_new_privs.rst`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/no_new_privs.rst) · Linux v6.18.66, commit `2c7bb1d0212c23234a9f85123eb7a36eecc76776` · blob `d060ea217ea1ccf80c58afaf2372b6e513e60db1`.
- Licencia del original: Sin SPDX propio; COPYING de Linux; véanse [COPYING](../original/COPYING) y [texto GPL](../original/LICENSES/preferred/GPL-2.0) ([excepción de syscall](../original/LICENSES/exceptions/Linux-syscall-note), en su alcance original). Autoría y avisos del proyecto Linux preservados en el original; no se someten al permiso alternativo de maGNUx.
- Cobertura: Completa. Conservación de identificadores y ejemplos; enlaces de ReST convertidos a Markdown. No se certifica el comportamiento en ejecución.


La llamada al sistema `execve` puede conceder a un programa recién iniciado privilegios que su proceso padre no tenía. Los ejemplos más evidentes son los programas setuid/setgid y las capacidades de archivo. Para evitar que el proceso padre adquiera también esos privilegios, tanto el kernel como el código de usuario deben procurar impedir que el padre haga cualquier cosa que pueda subvertir al hijo. Por ejemplo:

- El cargador dinámico trata las variables de entorno `LD_*` de un modo diferente si un programa es setuid.
- `chroot` no está permitido a los procesos sin privilegios, ya que permitiría sustituir `/etc/passwd` desde el punto de vista de un proceso que hubiera heredado chroot.
- El código de exec realiza un tratamiento especial de ptrace.

Todas estas son soluciones ad hoc. El bit `no_new_privs` (desde Linux 3.5) es un mecanismo nuevo y genérico para que un proceso pueda modificar de forma segura su entorno de ejecución de un modo que persista tras `execve`. Cualquier tarea puede activar `no_new_privs`. Una vez activado el bit, se hereda a través de fork, clone y execve, y no puede desactivarse. Con `no_new_privs` activado, `execve()` garantiza que no concederá privilegios para hacer nada que no pudiera haber sido hecho sin la llamada a execve. Por ejemplo, los bits setuid y setgid dejarán de cambiar el uid o gid; las capacidades de archivo no añadirán elementos al conjunto permitido y los LSM no relajarán las restricciones después de execve.

Para activar `no_new_privs`, se utiliza:

```c
    prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
```

Sin embargo, hay que tener cuidado: en el modo `no_new_privs`, los LSM también podrían dejar de endurecer las restricciones al ejecutar exec. (Esto significa que configurar un lanzador de servicios de propósito general para que active `no_new_privs` antes de ejecutar demonios mediante exec puede interferir con el aislamiento basado en LSM).

Obsérvese que `no_new_privs` no impide los cambios de privilegios que no impliquen `execve()`. Una tarea con los privilegios adecuados todavía puede llamar a `setuid(2)` y recibir datagramas SCM_RIGHTS.

Hasta ahora hay dos casos de uso principales de `no_new_privs`:

- Los filtros instalados para el aislamiento seccomp en modo 2 persisten después de execve y pueden cambiar el comportamiento de los programas recién ejecutados. Por ello, a los usuarios sin privilegios solo se les permite instalar dichos filtros si `no_new_privs` está activado.
- Por sí solo, `no_new_privs` puede utilizarse para reducir la superficie de ataque disponible para un usuario sin privilegios. Si todo lo que se ejecuta con determinado uid tiene `no_new_privs` activado, ese uid no podrá elevar sus privilegios atacando directamente binarios setuid, setgid o que utilicen capacidades de archivo (fcap); primero tendría que comprometer algo que no tuviera activado el bit `no_new_privs`.

En el futuro, podrían ponerse otras funcionalidades potencialmente peligrosas del kernel a disposición de tareas sin privilegios si `no_new_privs` está activado. En principio, varias opciones de `unshare(2)` y `clone(2)` serían seguras con `no_new_privs` activado, y `no_new_privs` + `chroot` es considerablemente menos peligroso que chroot por sí solo.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
