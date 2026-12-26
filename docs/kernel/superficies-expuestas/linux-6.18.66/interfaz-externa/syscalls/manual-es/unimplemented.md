# unimplemented(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/unimplemented.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/unimplemented.2`; SHA-256 `09652d5f1cd437f058a3451975c3bacecfa117d31c18fa038e63c2ea4f43ea0d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`afs_syscall, break, fattach, fdetach, ftime, getmsg, getpmsg, gtty, isastream, lock, madvise1, mpx, prof, profil, putmsg, putpmsg, security, stty, tuxcall, ulimit, vserver` - llamadas al sistema no implementadas

## Sinopsis

Llamadas al sistema no implementadas.

## Descripción

Estas llamadas al sistema no están implementadas en el kernel Linux.

## Valor de retorno

Estas llamadas al sistema siempre devuelven -1 y establecen `errno` a `ENOSYS`.

## Notas

Tenga en cuenta que `ftime(3)`, `profil(3)`, y `ulimit(3)` se implementan como funciones de biblioteca.

Algunas llamadas al sistema, como `alloc_hugepages(2)`, `free_hugepages(2)`, `ioperm(2)`, `iopl(2)`, y `vm86(2)` existen solamente en ciertas arquitecturas.

Algunas llamadas al sistema, como `ipc(2)`, `create_module(2)`, `init_module(2)`, y `delete_module(2)` existen sólo cuando el kernel Linux se compiló con soporte para ellas.

## Véase también

`syscalls(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
