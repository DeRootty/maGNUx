# sysfs(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sysfs.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Thomas K. Dyas <tdyas@eden.rutgers.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sysfs.2`; SHA-256 `3281dd68e965b3f1a03695d5cab5408c33851f3a32c06456e0a2840964bfce70`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`sysfs` - obtener información tipo sistema de archivos

## Sinopsis

```
[[deprecated]] int sysfs(int option, const char *fsname);
[[deprecated]] int sysfs(int option, unsigned int fs_index, char *buf);
[[deprecated]] int sysfs(int option);
```

## Descripción

Nota: si busca información sobre el sistema de archivos `sysfs` que normalmente se monta en `/sys`, consulte `sysfs(5)`.

La llamada (obsolete) `sysfs()` sistema devuelve información sobre los tipos de sistemas de archivos presentes actualmente en el núcleo. La forma específica de la llamada `sysfs()` y la información devuelta depende de la `option` en efecto:

`1`

: Traducir la cadena identificador del sistema de archivos `fsname` en un índice de tipo de sistema de archivos.

`2`

: Traducir el índice de tipo filesystem `fs_index` en una cadena de identificador de sistema de archivos null. Esta cadena se escribirá al búfer apuntado por `buf`. Asegúrese de que `buf` tiene suficiente espacio para aceptar la cadena.

`3`

: Devuelve el número total de tipos de sistemas de archivos presentes actualmente en el núcleo.

La numeración de los índices tipo filesystem comienza con cero.

## Valor de retorno

En caso de éxito, `sysfs()` devuelve el índice de sistema de archivos para la opción `1`, cero para la opción `2`, y el número de sistemas de archivos actualmente configurados para la opción `3`. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Tanto `fsname` como `buf` están fuera de su espacio de dirección accesible.

`EINVAL`

: `fsname` no es un identificador válido de tipo sistema de archivos; `fs_index` está fuera de límites; `option` es inválido.

## Estándares

Ninguno.

## Historia

SVr4.

Esta llamada al sistema derivada del sistema-V es obsoleta; no la use. En sistemas con `/proc`, la misma información se puede obtener a través de `/proc`; use esa interfaz en su lugar.

## Fallos

No hay apoyo de libc o glibc. No hay manera de adivinar lo grande `buf` debe ser.

## Véase también

`proc(5)`, `sysfs(5)`
