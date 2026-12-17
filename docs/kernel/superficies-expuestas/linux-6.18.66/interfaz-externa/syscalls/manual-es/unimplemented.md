# unimplemented(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/unimplemented.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/unimplemented.2`; SHA-256 `09652d5f1cd437f058a3451975c3bacecfa117d31c18fa038e63c2ea4f43ea0d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`afs_syscall, break, fattach, fdetach, ftime, getmsg, getpmsg, gtty, isastream, lock, madvise1, mpx, prof, profil, putmsg, putpmsg, security, stty, tuxcall, ulimit, vserver` - llamadas de sistema unimplementados

## Sinopsis

```
Unimplemented system calls.
```

## Descripción

Estas llamadas de sistema no se implementan en el núcleo Linux.

## Valor de retorno

Estos sistemas siempre vuelven -1 y se ponen `errno` a `ENOSYS`.

## Notas

Tenga en cuenta que `ftime(3)`, `profil(3)`, y `ulimit(3)` se implementan como funciones de biblioteca.

Algunos sistemas llaman, como `alloc_hugepages(2)`, `free_hugepages(2)`, `ioperm(2)`, `iopl(2)`, y `vm86(2)` existen solamente en ciertas arquitecturas.

Algunos sistemas llaman, como `ipc(2)`, `create_module(2)`, `init_module(2)`, y `delete_module(2)` existen sólo cuando el núcleo Linux fue construido con soporte para ellos.

## Véase también

`syscalls(2)`
