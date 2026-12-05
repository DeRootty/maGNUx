# 14. lto-dump: herramienta de volcado de archivos objeto LTO

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción directa completa según la cola Texinfo, bloque 0358, apartados 14.1–14.2. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo HTML íntegro.
**Original:** [lto-dump.texi, líneas 1–131](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/lto-dump.texi#L1-L131), blob `85936cd3f472f7827860f85a895d6cf064cb9366`.
Copyright © 2018–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0358, lto-dump.texi 1–131 -->
<a id="bloque-0358"></a>

<!--
@ignore
@c man begin COPYRIGHT
Copyright @copyright{} 2017-2026 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document
under the terms of the GNU Free Documentation License, Version 1.3 or
any later version published by the Free Software Foundation; with the
Invariant Sections being ``GNU General Public License'' and ``Funding
Free Software'', the Front-Cover texts being (a) (see below), and with
the Back-Cover Texts being (b) (see below).  A copy of the license is
included in the gfdl(7) man page.

(a) The FSF's Front-Cover Text is:

     A GNU Manual

(b) The FSF's Back-Cover Text is:

     You have freedom to copy and modify this GNU Manual, like GNU
     software.  Copies published by the Free Software Foundation raise
     funds for GNU development.
@c man end
@c Set file name and title for the man page.
@setfilename lto-dump
@settitle Tool for dumping LTO object files.
@end ignore
-->

<!--
@node lto-dump
@chapter @command{lto-dump}&#45;&#45;-Tool for dumping LTO object files.
-->

<!--
@menu
* lto-dump Intro::             Introduction to lto-dump.
* Invoking lto-dump::          How to use lto-dump.
@end menu
-->

## 14.1. Introducción a lto-dump

<!-- @node lto-dump Intro -->

`lto-dump` es una herramienta que puede utilizar junto con GCC para volcar archivos objeto de optimización en tiempo de enlace.

## 14.2. Invocación de lto-dump

<!-- @node Invoking lto-dump -->

~~~text
Usage: lto-dump [OPTION] ... objfiles
~~~

`lto-dump` acepta las siguientes opciones:

<!--
@ignore
@c man begin SYNOPSIS
lto-dump [@option{-list}]
     [@option{-demangle}]
     [@option{-defined-only}]
     [@option{-print-value}]
     [@option{-name-sort}]
     [@option{-size-sort}]
     [@option{-reverse-sort}]
     [@option{-no-sort}]
     [@option{-symbol=}]
     [@option{-objects}]
     [@option{-type-stats}]
     [@option{-tree-stats}]
     [@option{-gimple-stats}]
     [@option{-dump-level=}]
     [@option{-dump-body=}]
     [@option{-help}] @var{lto-dump}
@c man end
@end ignore
-->

- `-list`: vuelca una lista de detalles de funciones y variables.
- `-demangle`: vuelca la salida con los nombres decodificados.
- `-defined-only`: vuelca únicamente los símbolos definidos.
- `-print-value`: vuelca los valores iniciales de las variables.
- `-name-sort`: ordena los símbolos alfabéticamente.
- `-size-sort`: ordena los símbolos según su tamaño.
- `-reverse-sort`: vuelca los símbolos en orden inverso.
- `-no-sort`: vuelca los símbolos en orden de aparición.
- `-symbol=`: vuelca los detalles de un símbolo específico.
- `-objects`: vuelca los detalles de los objetos LTO.
- `-type-stats`: vuelca las estadísticas de los tipos de árbol.
- `-tree-stats`: vuelca las estadísticas de los árboles.
- `-gimple-stats`: vuelca las estadísticas de las sentencias GIMPLE.
- `-dump-level=`: permite decidir el nivel de optimización del cuerpo.
- `-dump-body=`: vuelca el cuerpo GIMPLE específico.
- `-help`: muestra la ayuda de la herramienta de volcado.

**Nota editorial:** se conservan las fechas diferentes del encabezado (2018–2026) y del aviso man (2017–2026) del original.

**Fin del capítulo 14.** El bloque `0359-15-trouble.texi` abre el capítulo 15.

---

[Anterior: gcov-dump](13-gcov-dump.md) · [Índice](README.md) · [Siguiente: capítulo 15](15-problemas-gcc.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
