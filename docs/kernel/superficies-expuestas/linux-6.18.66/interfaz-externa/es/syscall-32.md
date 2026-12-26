<!-- SPDX-License-Identifier: GPL-2.0 WITH Linux-syscall-note -->

# Números de llamadas al sistema y vectores de entrada de 32 bits

> [Índice de la interfaz externa](../README.md) · [Registro editorial](../../registro.md) · [Original íntegro](../original/arch/x86/entry/syscalls/syscall_32.tbl)

**IEX-005 — Traducción técnica al castellano, no oficial; modificación editorial del 17-12-2026 asistida por IA, pendiente de revisión humana.**

- Fuente: [`arch/x86/entry/syscalls/syscall_32.tbl`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/entry/syscalls/syscall_32.tbl) · Linux v6.18.66, commit `2c7bb1d0212c23234a9f85123eb7a36eecc76776` · blob `4877e16da69a50f2225088e556661051dbe3c7a3`.
- Licencia del original: GPL-2.0 WITH Linux-syscall-note; véanse [COPYING](../original/COPYING) y [texto GPL](../original/LICENSES/preferred/GPL-2.0) ([excepción de syscall](../original/LICENSES/exceptions/Linux-syscall-note), en su alcance original). Autoría y avisos del proyecto Linux preservados en el original; no se someten al permiso alternativo de maGNUx.
- Cobertura: Comentarios; tabla íntegra original. Conservación de identificadores y ejemplos; enlaces de ReST convertidos a Markdown. No se certifica el comportamiento en ejecución.


Traducción de los comentarios de la tabla. Para la lista completa de filas, consultar el original sin modificaciones.

El formato es:

```text
<number> <abi> <name> <entry point> [<compat entry point> [noreturn]]
```

Número, ABI, nombre, punto de entrada, punto de entrada de compatibilidad opcional e indicador opcional de que no retorna.

Los stubs `__ia32_sys` y `__ia32_compat_sys` se crean al vuelo para las llamadas al sistema `sys_*()` y las llamadas de compatibilidad `compat_sys_*()` si está definido IA32_EMULATION, y esperan `struct pt_regs *regs` como único parámetro.

La ABI es siempre "i386" en este archivo.

- 222 no se utiliza.
- 223 no se utiliza.
- 251 está disponible para su reutilización (fue brevemente sys_set_zone_reclaim).
- 285 sys_setaltroot.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
