# Introducción general

> [Índice del manual](README.md) · [Edición y licencia](00-edicion-y-licencia.md) · [Capítulo 1](01-lenguajes.md)

**Fuente:** GCC 16.1.0, `gcc/doc/gcc.texi`, líneas 126–173, blob `495f09bc9d3ec73daec1ebd3f32a5412c5fde34a`. Bloque 0383. Traducción directa asistida, pendiente de revisión humana y cotejo HTML íntegro. Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior.

<!-- @node Top, G++ and GCC
@top Introduction
@cindex introduction -->

## Bloque 0383

Este manual documenta cómo utilizar los compiladores de GNU, así como sus características e incompatibilidades, y cómo comunicar errores. Corresponde a la versión 16.1.0 de los compiladores. Los aspectos internos de los compiladores de GNU, incluido cómo adaptarlos a nuevos objetivos y cierta información sobre cómo escribir frontales para nuevos lenguajes, se documentan en un manual independiente. Véase la [Introducción de GNU Compiler Collection (GCC) Internals](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gccint/).

<!-- La fuente utiliza @ifset VERSION_PACKAGE / @value{VERSION_PACKAGE} / @end ifset y @value{version-GCC}; aquí se explicita la versión de referencia, sin fijar una etiqueta de paquete no acreditada. -->

## Menú del original

| Capítulo o sección | Descripción |
|---|---|
| [1. G++ y GCC](01-lenguajes.md) | Se pueden compilar programas C o C++. |
| [2. Estándares](02-estandares.md) | Estándares de lenguajes admitidos por GCC. |
| [3. Invocación de GCC](03-introduccion.md) | Opciones de órdenes admitidas por `gcc`. |
| [4. Implementación de C](04-comportamiento-c.md) | Cómo implementa GCC la especificación ISO C. |
| [5. Implementación de C++](05-comportamiento-cpp.md) | Cómo implementa GCC la especificación ISO C++. |
| [6. Extensiones de C](06-extensiones-c.md) | Extensiones GNU de la familia del lenguaje C. |
| [7. Funciones integradas](07-funciones-integradas.md) | Funciones de biblioteca integradas en GCC. |
| [8. Extensiones de C++](08-extensiones-cpp.md) | Extensiones GNU del lenguaje C++. |
| [9. Objective-C](09-caracteristicas-objc.md) | Características del entorno de ejecución de GNU Objective-C. |
| [10. Compatibilidad](10-compatibilidad-binaria.md) | Compatibilidad binaria. |
| [11. gcov](11-gcov.md) | `gcov`: programa de cobertura de pruebas. |
| [12. gcov-tool](12-gcov-tool.md) | `gcov-tool`: programa de procesamiento fuera de línea de perfiles gcda. |
| [13. gcov-dump](13-gcov-dump.md) | `gcov-dump`: herramienta de volcado fuera de línea de perfiles gcda y gcno. |
| [14. lto-dump](14-lto-dump.md) | `lto-dump`: herramienta para volcar archivos objeto LTO. |
| [15. Problemas](15-problemas-gcc.md) | Si se tienen dificultades al utilizar GCC. |
| [16. Errores](16-comunicacion-errores.md) | Cómo, por qué y dónde comunicar errores. |
| [17. Asistencia](17-obtener-ayuda.md) | Cómo obtener ayuda con GCC. |
| [18. Contribuir](18-contribuir-gcc.md) | Cómo contribuir a las pruebas y al desarrollo de GCC. |
| [Financiación](financiacion-informativa.md) | Cómo ayudar a asegurar la financiación del software libre. |
| [Proyecto GNU](proyecto-gnu.md) | El proyecto GNU y GNU/Linux. |
| [Copia — GPL](gpl-informativa.md) | La Licencia Pública General de GNU indica cómo se puede copiar y compartir GCC. |
| [GFDL](gfdl-informativa.md) | Cómo se puede copiar y compartir este manual. |
| [Colaboradores](colaboradores.md) | Personas que han contribuido a GCC. |
| [Índices](indices.md) | Lista de índices de este manual. |

**Nota editorial:** se mantiene el significado de las 24 entradas del menú original y se adaptan sus destinos a la navegación Markdown. Los textos legales ingleses se conservan; la GPLv3 tiene una guía, no aún traducción íntegra. La reconstrucción de índices es provisional.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
