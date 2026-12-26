<!-- SPDX-License-Identifier: GPL-2.0 WITH Linux-syscall-note -->

# Números de llamadas al sistema y vectores de entrada de 64 bits

> [Índice de la interfaz externa](../README.md) · [Registro editorial](../../registro.md) · [Original íntegro](../original/arch/x86/entry/syscalls/syscall_64.tbl)

**IEX-004 — Traducción técnica al castellano, no oficial; modificación editorial del 17-12-2026 asistida por IA, pendiente de revisión humana.**

- Fuente: [`arch/x86/entry/syscalls/syscall_64.tbl`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/entry/syscalls/syscall_64.tbl) · Linux v6.18.66, commit `2c7bb1d0212c23234a9f85123eb7a36eecc76776` · blob `ced2a1deecd7ce082b786a8e7a7b094f6b74904c`.
- Licencia del original: GPL-2.0 WITH Linux-syscall-note; véanse [COPYING](../original/COPYING) y [texto GPL](../original/LICENSES/preferred/GPL-2.0) ([excepción de syscall](../original/LICENSES/exceptions/Linux-syscall-note), en su alcance original). Autoría y avisos del proyecto Linux preservados en el original; no se someten al permiso alternativo de maGNUx.
- Cobertura: Comentarios; tabla íntegra original. Conservación de identificadores y ejemplos; enlaces de ReST convertidos a Markdown. No se certifica el comportamiento en ejecución.


Traducción de los comentarios de la tabla. Para la lista completa de filas, consultar el original sin modificaciones.

El formato es:

```text
<number> <abi> <name> <entry point> [<compat entry point> [noreturn]]
```

Número, ABI, nombre, punto de entrada, punto de entrada de compatibilidad opcional e indicador opcional de que no retorna.

Los stubs `__x64_sys_*()` se crean al vuelo para las llamadas al sistema `sys_*()`.

La ABI es "common", "64" o "x32" en este archivo.

No utilice los números del 387 al 423; añada las nuevas llamadas después de la última entrada 'common'.

Debido a un error histórico de diseño, determinadas llamadas al sistema se numeran de manera diferente en x32 respecto de x86_64 nativo. Estas llamadas tienen los números 512-547. No añada llamadas nuevas en este intervalo. Los números 548 y superiores están disponibles para usos distintos de x32.

Este es el final del intervalo histórico x32. Los números 548 y superiores no son especiales y no deben utilizarse para llamadas al sistema específicas de x32.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
