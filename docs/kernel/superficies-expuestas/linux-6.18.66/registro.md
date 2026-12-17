# Registro editorial de extracción y traducción

> [Fuentes](README.md) · [Glosario](glosario.md) · [Manual GCC y experiencia editorial](../../../laboratorios/gentoo/aula-gcc/manual/README.md)

**Estado (17-12-2026):** 8 archivos originales de referencia importados, 8 unidades de traducción (5 documentos completos, 3 traducciones de comentarios de fuente; tablas/cabecera íntegras en inglés), más 3 archivos de licencia originales. El glosario inicial sigue siendo propio, no traducción. No se declara completado el inventario general ni acreditada la implementación.

1. Obtener la fuente fijada, comprobar firma y hash cuando proceda, inventariar rutas bajo Documentation, include/uapi y archivos de contraste necesarios. Distinguir ABI concreta, manual de referencia y fuente de implementación.
2. Registrar ruta, commit, blob/hash, licencia por archivo, autores y rango. Mantener original en su idioma con avisos; no copiar material de terceros sin respetar los términos. Para textos no autorizados a redistribución, enlazar y redactar notas propias.
3. Preparar cola de unidades coherentes. Traducir sin alterar identificadores, ejemplos, enlaces y semántica; separar notas editoriales de la traducción.
4. Vincular cada bloque con familias KSE, fichas relacionales, consumo Slackware/LFS, consumidor maGNUx y prueba. Registrar revisión y discrepancias.
5. Conservar evidencia de cotejo; actualizar índice sin saltos ni duplicidades. No dar por ejecutados ejemplos traducidos.

| Unidad | Ruta original | Blob del commit fijado | Licencia | Traducción | Cotejo | Fichas |
|---|---|---|---|---|---|---|
| IEX-001 | [`Documentation/userspace-api/index.rst`](interfaz-externa/original/Documentation/userspace-api/index.rst) | `b8c73be4fb112e7b98930c3fd4e310ed4321179b` | Sin SPDX propio; COPYING de Linux | [Completa (índice)](interfaz-externa/es/uapi-index.md) | Texto cotejado con extracción; revisión humana y pruebas pendientes | KSE-01 |
| IEX-002 | [`Documentation/admin-guide/abi.rst`](interfaz-externa/original/Documentation/admin-guide/abi.rst) | `c6039359e5853eeedcba82f01f2c9a1f5617a8ab` | GPL-2.0 | [Completa (índice)](interfaz-externa/es/abi-index.md) | Texto cotejado con extracción; revisión humana y pruebas pendientes | KSE-01 |
| IEX-003 | [`Documentation/ABI/README`](interfaz-externa/original/Documentation/ABI/README) | `315fffe1f831fd6c4e7c07325473820f3cca4894` | Sin SPDX propio; COPYING de Linux | [Completa](interfaz-externa/es/abi-readme.md) | Texto cotejado con extracción; revisión humana y pruebas pendientes | KSE-01 |
| IEX-004 | [`arch/x86/entry/syscalls/syscall_64.tbl`](interfaz-externa/original/arch/x86/entry/syscalls/syscall_64.tbl) | `ced2a1deecd7ce082b786a8e7a7b094f6b74904c` | GPL-2.0 WITH Linux-syscall-note | [Comentarios; tabla íntegra original](interfaz-externa/es/syscall-64.md) | Texto cotejado con extracción; revisión humana y pruebas pendientes | KSE-01, KSE-09 |
| IEX-005 | [`arch/x86/entry/syscalls/syscall_32.tbl`](interfaz-externa/original/arch/x86/entry/syscalls/syscall_32.tbl) | `4877e16da69a50f2225088e556661051dbe3c7a3` | GPL-2.0 WITH Linux-syscall-note | [Comentarios; tabla íntegra original](interfaz-externa/es/syscall-32.md) | Texto cotejado con extracción; revisión humana y pruebas pendientes | KSE-01, KSE-09 |
| IEX-006 | [`Documentation/userspace-api/no_new_privs.rst`](interfaz-externa/original/Documentation/userspace-api/no_new_privs.rst) | `d060ea217ea1ccf80c58afaf2372b6e513e60db1` | Sin SPDX propio; COPYING de Linux | [Completa](interfaz-externa/es/no_new_privs.md) | Texto cotejado con extracción; revisión humana y pruebas pendientes | KSE-15 |
| IEX-007 | [`Documentation/userspace-api/seccomp_filter.rst`](interfaz-externa/original/Documentation/userspace-api/seccomp_filter.rst) | `cff0fa7f3175e4d2482aafd0ad4ed3b7045a437a` | Sin SPDX propio; COPYING de Linux | [Completa; salvedades de cotejo](interfaz-externa/es/seccomp_filter.md) | Texto cotejado con extracción; revisión humana y pruebas pendientes | KSE-15 |
| IEX-008 | [`include/uapi/linux/seccomp.h`](interfaz-externa/original/include/uapi/linux/seccomp.h) | `dbfc9b37fcaee47e0d9c0431abd32797a4a52d1d` | GPL-2.0 WITH Linux-syscall-note | [Comentarios; cabecera íntegra original](interfaz-externa/es/seccomp-uapi.md) | Texto cotejado con extracción; revisión humana y pruebas pendientes | KSE-15 |

El commit común de Linux es `2c7bb1d0212c23234a9f85123eb7a36eecc76776` (`v6.18.66`). Los originales y sus traducciones se conservan en [Interfaz externa](interfaz-externa/README.md). La extracción procede del repositorio Git de Linux estable; el tag se cotejó con el original. Se comprobaron los once blobs Git de las copias originales y licencias frente a los del commit Linux fijado, con coincidencia íntegra. Los archivos sin SPDX individual conservan su condición original y se remiten a COPYING. Los avisos y autoría originales permanecen en la copia fuente, no se aplica el permiso alternativo de maGNUx a fuentes ajenas. La traducción es provisional y no se ha probado su funcionamiento. La discrepancia de miembros de `seccomp_notif` y el literal hexadecimal del comentario de la cabecera se señalan en las notas editoriales correspondientes, sin modificar los originales.

Cola de ampliación (todavía pendiente): ABI/UAPI, arranque e initramfs, procesos/PID 1, VFS, procfs/sysfs/devtmpfs/TTY y seguridad mínima. El catálogo no se vuelve exhaustivo por añadir una familia.

## Segundo corte: inventario completo de las tablas de syscall x86 (17-12-2026)

[Catálogo íntegro](interfaz-externa/syscalls/README.md). Inventario derivado de IEX-004 e IEX-005, sin nuevos originales ni unidades de traducción íntegra: 878 filas verificadas (419 y 459) y 470 nombres literales diferentes. Cada fila tiene identificador estable y enlace a la línea original. Incluye nombres sin destino y sin implementación explícita. Los registros de nombres no se cuentan como documentos traducidos.

[Siete fichas iniciales de consulta](interfaz-externa/syscalls/fichas-iniciales.md): fork, execve, waitpid, kill, ioctl, mount y reboot, resumidas en castellano a partir del render HTML verificado de man-pages 6.20. No se han extraído los fuentes roff ni comprobado sus licencias particulares; no se han redistribuido obras originales de man-pages ni se declara una traducción completa. Las fichas se distinguen de IEX-001–008. Resto de nombres: pendiente de ficha individual, contraste de semántica, versión y ABI efectiva. Quedan correlaciones con funciones libc y suboperaciones, sin declarar el ámbito de SysVinit como límite del manual.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
