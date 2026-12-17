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

## Tercer corte: referencia funcional y fuentes de manual (17-12-2026)

[Repertorio de 470 nombres en castellano](interfaz-externa/syscalls/referencia-es.md). Comprobación automática: mismo conjunto de 470 identificadores que las tablas originales, cada uno documentado una sola vez en nueve familias y enlazado desde su fila; 878 entradas preservadas. 447 nombres tienen página asociada de man-pages (25 por referencia de familia, no necesariamente nominal); 260 páginas canónicas distintas, 23 nombres sin página asociada en este corte; se remiten a código fuente fijado. 433 nombres tienen al menos una declaración de destino encontrada en las tres cabeceras cotejadas. Esas declaraciones son referencias documentales, no API interna habilitada al usuario ni documentación de glibc.

[Manifiesto de man-pages 6.20](interfaz-externa/syscalls/fuentes-man-pages.md): se descargó el tarball original, SHA-256 `180f0d16a2142dd9671760ac0afeadcc25e861f695eb420293e1206a87ca083f` igual al listado publicado por kernel.org; no se verificó la firma criptográfica del listado. La edición de man-pages es independiente de la versión del kernel. Se extrajeron y se consignaron hashes y licencias de las páginas resueltas desde el tarball. Las descripciones sintetizadas no se cuentan como traducciones íntegras. Las menciones de errno/CAP_* no certifican retornos ni privilegios por ABI; se requieren cotejo semántico y revisión humana.

| Unidad | Original y traducción provisional | SHA-256 del original | Licencia |
|---|---|---|---|
| IEX-009 | [fork(2)](interfaz-externa/syscalls/manual-es/fork.md) · [roff](interfaz-externa/syscalls/manual-es/original/fork.2) | `a946a0c13fafb1ba1129e4fd844ed371872c9d2232d86e0b0b94ccb432774f5d` | Linux-man-pages-copyleft |
| IEX-010 | [kill(2)](interfaz-externa/syscalls/manual-es/kill.md) · [roff](interfaz-externa/syscalls/manual-es/original/kill.2) | `2ba4cca41fea2c71ffaff11b6cc90e944b147f6604b1ba12d2237f3c0bcef213` | Linux-man-pages-copyleft |
| IEX-011 | [ioctl(2)](interfaz-externa/syscalls/manual-es/ioctl.md) · [roff](interfaz-externa/syscalls/manual-es/original/ioctl.2) | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | BSD-4-Clause-UC |
| IEX-012 | [reboot(2)](interfaz-externa/syscalls/manual-es/reboot.md) · [roff](interfaz-externa/syscalls/manual-es/original/reboot.2) | `b2434081a87ce6a6c8e2a1db00947ea8904d81cdc8763adc023a05142b1bd378` | Linux-man-pages-copyleft |

Se conservan los originales completos con sus avisos y los dos textos de licencia del tarball. Traducción de secciones visibles, provisional, no validación humana o ejecución. No se han traducido íntegramente execve(2), wait(2) ni mount(2); las fichas anteriores se conservan.

[Inventarios de superficies](interfaz-externa/inventarios/README.md): 659 archivos bajo los cuatro directorios ABI; 479 archivos bajo Documentation/userspace-api; 963 bajo include/uapi y 50 bajo arch/x86/include/uapi. Árbol exacto, rutas y hashes de objeto; no traducidos ni interpretados individualmente. No es un cierre de la interfaz exterior. No se modifican postulados, código del kernel, glibc ni ASM.

## Cuarto corte: siete páginas solicitadas y suboperaciones (17-12-2026)

Se amplían IEX-009–012 con tres páginas adicionales, preservando todos los apartados visibles, los ejemplos, los originales y su licencia Linux-man-pages-copyleft. No se declaran verificadas por un revisor humano ni ejecutadas las operaciones.

| Unidad | Original y traducción provisional | SHA-256 del original |
|---|---|---|
| IEX-013 | [wait(2)/waitpid(2)/waitid(2)](interfaz-externa/syscalls/manual-es/wait.md) · [roff](interfaz-externa/syscalls/manual-es/original/wait.2) | `6b812363b6caa579ad5cdb40d2ccfb4eb1d44d1de85bf533d77fb9f82c7acb8d` |
| IEX-014 | [execve(2)](interfaz-externa/syscalls/manual-es/execve.md) · [roff](interfaz-externa/syscalls/manual-es/original/execve.2) | `79cdd0741c208331e6d8dabf0d47e3d41e3969e01038c17936af6908627da4ae` |
| IEX-015 | [mount(2)](interfaz-externa/syscalls/manual-es/mount.md) · [roff](interfaz-externa/syscalls/manual-es/original/mount.2) | `82dc601c7dbad7a6a7c242c9347ea955a72d49095eb6e89794ed0956aa61535f` |

Las remisiones originales [waitpid.2](interfaz-externa/syscalls/manual-es/original/waitpid.2) y [waitid.2](interfaz-externa/syscalls/manual-es/original/waitid.2) coinciden (SHA-256 `0a08666a362fec495a13d9aefd42bf07d5a39886ed9422ac664361814cf4b0f8`). Así quedan traducidas las siete páginas solicitadas expresamente; waitid se cubre en la misma página. El resto del manual completo sigue pendiente; siete páginas no equivalen a siete nombres únicos de las tablas ni cubren todas sus operaciones.

[Inventario de constantes y tipos](interfaz-externa/syscalls/constantes-tipos.md): 362 entradas man2const y 10 man2type del mismo tarball, con nombre, enlace al tag y SHA-256 de archivo. No se cuentan como traducciones ni como inventario exhaustivo de suboperaciones del kernel. Quedan pendientes sus descripciones, revisión de aplicabilidad/licencia y las operaciones de UAPI/ABI no recogidas en esas secciones.

## Quinto corte: biblioteca íntegra de páginas localizadas (17-12-2026)

Se cotejó el árbol publicado antes de incorporar materiales nuevos. Se conservaron, sin duplicarlas ni modificarlas, las siete traducciones previas IEX-009–015. Se incorporaron 253 borradores automáticos de texto íntegro de las páginas de manual restantes previamente localizadas y 241 de las páginas canónicas adicionales vinculadas a las entradas de man2const y man2type. Total: 501 páginas canónicas (494 nuevas), con sus fuentes roff exactas, avisos y licencias.

[Índice de la biblioteca](interfaz-externa/syscalls/manual-es/README.md) · [Método de incorporación](interfaz-externa/syscalls/manual-es/metodo.md) · [Metadatos por página](interfaz-externa/syscalls/manual-es/metadatos.json). Se verificaron 4.698 apartados principales, 1.700 bloques literales y hashes por archivo. El motor local de traducción y sus límites se documentan; no se ha realizado revisión semántica sistemática. La guía rápida y las traducciones completas provisionales son recursos distintos.

Se mantiene el catálogo de 470 nombres x86: 447 enlazados a una página de manual (25 por referencia de familia), 23 sin página localizada en la edición de man-pages 6.20, con remisión al código fuente. Se preserva el alcance abierto de las demás interfaces ABI/UAPI y suboperaciones no cubiertas por el manual. No se modifican postulados ni código del kernel.

## Sexto corte: cotejo semántico y correcciones (17-12-2026)

[Registro de cotejo semántico](interfaz-externa/syscalls/manual-es/auditoria-semantica/README.md) sobre el commit 6b8ad52. Se aplicó retrotraducción y reglas de contraste a 30.446 frases, fragmentos o encabezados de las 501 páginas; las alertas son indicios, no pruebas de error o equivalencia. Se corrigieron directamente contra el original 206 pasajes de 104 páginas; los cambios abarcan negaciones, requisitos, disyunciones, condiciones de error, modo de bloqueo, tipos de C, operadores, omisiones y otros conceptos. Se preservan los originales, bloques de código y encabezados. Se conservan las siete primeras traducciones. Los resultados detallados del cribado, los IDs editoriales y las huellas de las versiones se enlazan desde ese registro. No se afirma concluido el cotejo técnico exhaustivo, ni aprobadas las traducciones por el autor.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
