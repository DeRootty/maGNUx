# 13. gcov-dump: volcado de perfiles Gcda y Gcno fuera de línea

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción directa completa según la cola Texinfo, bloque 0357, apartados 13.1–13.2. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo HTML íntegro.
**Original:** [gcov-dump.texi, líneas 1–99](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/gcov-dump.texi#L1-L99), blob `07db4f5cab7a86c6523cde94b33bfd6eb4694d97`.
Copyright © 2017–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0357, gcov-dump.texi 1–99 -->
<a id="bloque-0357"></a>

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
@setfilename gcov-dump
@settitle offline gcda and gcno profile dump tool
@end ignore
-->

<!--
@node Gcov-dump
@chapter @command{gcov-dump}&#45;&#45;-an Offline Gcda and Gcno Profile Dump Tool
-->

<!--
@menu
* Gcov-dump Intro::             Introduction to gcov-dump.
* Invoking Gcov-dump::          How to use gcov-dump.
@end menu
-->

## 13.1. Introducción a gcov-dump

<!-- @node Gcov-dump Intro -->

`gcov-dump` es una herramienta que puede utilizar junto con GCC para volcar fuera de línea el contenido de los archivos de perfil gcda y gcno.

## 13.2. Invocación de gcov-dump

<!-- @node Invoking Gcov-dump -->

~~~text
Usage: gcov-dump [OPTION] ... gcovfiles
~~~

`gcov-dump` acepta las siguientes opciones:

<!--
@ignore
@c man begin SYNOPSIS
gcov-dump [@option{-v}|@option{&#45;&#45;version}]
     [@option{-h}|@option{&#45;&#45;help}]
     [@option{-l}|@option{&#45;&#45;long}]
     [@option{-p}|@option{&#45;&#45;positions}]
     [@option{-r}|@option{&#45;&#45;raw}]
     [@option{-s}|@option{&#45;&#45;stable}]
     @var{gcovfiles}
@c man end
@end ignore
-->

- `-h`, `--help`: muestra ayuda sobre el uso de `gcov-dump` (en la salida estándar) y termina sin efectuar ningún otro procesamiento.
- `-l`, `--long`: vuelca el contenido de los registros.
- `-p`, `--positions`: vuelca las posiciones de los registros.
- `-r`, `--raw`: imprime el contenido de los registros en formato bruto.
- `-s`, `--stable`: imprime el contenido en un formato estable utilizable para comparación.
- `-v`, `--version`: muestra el número de versión de `gcov-dump` (en la salida estándar) y termina sin efectuar ningún otro procesamiento.

**Fin del capítulo 13.**

---

[Anterior: gcov-tool](12-gcov-tool.md) · [Índice](README.md) · [Siguiente: lto-dump](14-lto-dump.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
