# Entradas históricas, no implementadas o reservadas
> [Volver a la guía de syscalls](README.md) · [Interfaz externa](../README.md) · [Manifiesto de fuentes](fuentes-man-pages.md)

**17-12-2026. Repertorio funcional en castellano asistido por IA.** Guía rápida de lectura para auditoría; las páginas completas se enlazan desde cada entrada con manual asociado. Números y destinos: tablas x86 del árbol Linux v6.18.66. Las declaraciones enlazadas proceden de cabeceras internas de la fuente y sirven solo para reconocer argumentos y tipos del punto de entrada; no son prototipos públicos en C ni instrucciones de ensamblador. Las variantes de una familia conservan cada nombre; las descripciones compartidas distinguen las variantes cuando corresponde.

Las menciones a errno y CAP_* se extraen del texto original de la página asociada (puede abarcar varias variantes, describir libc o citar capacidades por otros motivos); no prueban cada error, requisito o retorno en esta ABI o configuración. No se indican valores de retorno sin verificar. Sin destino explícito o sys_ni_syscall = entrada histórica/no operativa según la tabla, no funcionalidad acreditada. No se presupone autorización de xuped.

## afs_syscall

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [common 183](../original/arch/x86/entry/syscalls/syscall_64.tbl#L195) → sin destino explícito; [i386 137](../original/arch/x86/entry/syscalls/syscall_32.tbl#L152) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## break

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [i386 17](../original/arch/x86/entry/syscalls/syscall_32.tbl#L32) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## ftime

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [i386 35](../original/arch/x86/entry/syscalls/syscall_32.tbl#L50) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## getpmsg

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [common 181](../original/arch/x86/entry/syscalls/syscall_64.tbl#L193) → sin destino explícito; [i386 188](../original/arch/x86/entry/syscalls/syscall_32.tbl#L203) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## gtty

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [i386 32](../original/arch/x86/entry/syscalls/syscall_32.tbl#L47) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## lock

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [i386 53](../original/arch/x86/entry/syscalls/syscall_32.tbl#L68) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## mpx

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [i386 56](../original/arch/x86/entry/syscalls/syscall_32.tbl#L71) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## prof

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [i386 44](../original/arch/x86/entry/syscalls/syscall_32.tbl#L59) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## profil

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [i386 98](../original/arch/x86/entry/syscalls/syscall_32.tbl#L113) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## putpmsg

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [common 182](../original/arch/x86/entry/syscalls/syscall_64.tbl#L194) → sin destino explícito; [i386 189](../original/arch/x86/entry/syscalls/syscall_32.tbl#L204) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## security

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [common 185](../original/arch/x86/entry/syscalls/syscall_64.tbl#L197) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## stty

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [i386 31](../original/arch/x86/entry/syscalls/syscall_32.tbl#L46) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## tuxcall

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [common 184](../original/arch/x86/entry/syscalls/syscall_64.tbl#L196) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## ulimit

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [i386 58](../original/arch/x86/entry/syscalls/syscall_32.tbl#L73) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

## vserver

Nombres históricos o reservados; remitidos a unimplemented(2). No acreditar una operación funcional por el mero número de tabla.

- **Entradas de tabla:** [64 236](../original/arch/x86/entry/syscalls/syscall_64.tbl#L248) → sin destino explícito; [i386 273](../original/arch/x86/entry/syscalls/syscall_32.tbl#L288) → sin destino explícito.
- **Manual original 6.20:** [man/man2/unimplemented.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unimplemented.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/unimplemented.md)**.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
