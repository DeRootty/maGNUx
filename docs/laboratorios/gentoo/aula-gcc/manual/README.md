# Manual GCC 16.1.0 en español

> [Aula de integración](../README.md) · [Laboratorio Gentoo](../../README.md) · [Inicio](../../../../../README.md)

**Proyecto de traducción completa** de *Using the GNU Compiler Collection*, a partir de las fuentes originales de la versión 16.1.0. La cola original de 383 fragmentos está agotada. La edición aún no está cerrada: la traducción adicional GPLv3 está publicada, pero faltan la revisión lingüística de las claves conceptuales, el cotejo bilingüe del texto y la revisión editorial y de licencia. La edición comentada anterior no se contabiliza como texto íntegramente traducido.

[Edición, atribución y licencia](00-edicion-y-licencia.md) · [Manual inglés](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/) · [Protocolo editorial](../protocolo.md)

## Traducción automática complementaria

[Motor de traducción y flujo de GitHub Actions](../../../../../tools/traduccion-gcc/README.md). El proceso genera un inventario y borradores separados cuando se ejecuta; no se contabilizan como texto revisado ni se sustituyen los capítulos de esta edición.

Las observaciones de investigación de maGNUx se registran fuera del texto traducido, en las [notas GCC y sus laboratorios](../../../../notas/gcc/README.md).

## Índice de capítulos (numeración del original)

| Capítulo | Estado de traducción directa |
|---|---|
| [Introducción general](introduccion-general.md) | Traducción directa del bloque 0383; 24 entradas del menú enlazadas; revisión pendiente |
| 1 — [Lenguajes de programación admitidos por GCC](01-lenguajes.md) | Texto completo del capítulo; revisión humana pendiente |
| 2 — [Estándares de lenguajes admitidos por GCC](02-estandares.md) | Texto completo del capítulo, 2.1–2.8; revisión humana pendiente |
| 3 — [Opciones de línea de órdenes de GCC](03-introduccion.md) | Traducción completa de la introducción y secciones 3.1–3.23; revisión pendiente |
| 4 — [Comportamiento de C definido por la implementación](04-comportamiento-c.md) | Texto completo, 4.1–4.18 (bloques 0171–0174); revisión humana pendiente |
| 5 — [Comportamiento de C++ definido por la implementación](05-comportamiento-cpp.md) | Texto completo, 5.1–5.2 (bloque 0175); cotejo HTML realizado; revisión humana pendiente |
| 6 — [Extensiones de la familia del lenguaje C](06-extensiones-c.md) | Traducción directa completa según la cola, bloques 0176–0269: apartados 6.1–6.13; revisión humana y cotejo HTML íntegro pendientes |
| 7 — [Funciones integradas de GCC](07-funciones-integradas.md) | Traducción directa completa según la cola, bloques 0270–0337: apartados 7.1–7.13; revisión humana y cotejo HTML íntegro pendientes |
| 8 — [Extensiones del lenguaje C++](08-extensiones-cpp.md) | Traducción directa completa según la cola, bloques 0338–0342: apartados 8.1–8.11; revisión humana y cotejo HTML íntegro pendientes |
| 9 — [Características de GNU Objective-C](09-caracteristicas-objc.md) | Traducción directa completa según la cola, bloques 0343–0347: apartados 9.1–9.10; revisión humana y cotejo HTML íntegro pendientes |
| 10 — [Compatibilidad binaria](10-compatibilidad-binaria.md) | Traducción directa completa según la cola, bloque 0348; revisión humana y cotejo HTML íntegro pendientes |
| 11 — [gcov: programa de cobertura de pruebas](11-gcov.md) | Traducción directa completa según la cola, bloques 0349–0355, apartados 11.1–11.6; revisión humana y cotejo HTML íntegro pendientes |
| 12 — [gcov-tool: tratamiento de perfiles Gcda fuera de línea](12-gcov-tool.md) | Traducción directa completa según la cola, bloque 0356, apartados 12.1–12.2; revisión humana y cotejo HTML íntegro pendientes |
| 13 — [gcov-dump: volcado de perfiles Gcda y Gcno fuera de línea](13-gcov-dump.md) | Traducción directa completa según la cola, bloque 0357, apartados 13.1–13.2; revisión humana y cotejo HTML íntegro pendientes |
| 14 — [lto-dump: herramienta de volcado de archivos objeto LTO](14-lto-dump.md) | Traducción directa completa según la cola, bloque 0358, apartados 14.1–14.2; revisión humana y cotejo HTML íntegro pendientes |
| 15 — [Causas conocidas de problemas con GCC](15-problemas-gcc.md) | Traducción directa completa según la cola, bloques 0359–0364, apartados 15.1–15.9; revisión humana y cotejo HTML íntegro pendientes |
| 16 — [Comunicación de errores](16-comunicacion-errores.md) | Traducción directa completa según cola, 0365; revisión pendiente |
| 17 — [Cómo obtener ayuda con GCC](17-obtener-ayuda.md) | Traducción directa completa según cola, 0366; revisión pendiente |
| 18 — [Contribuir al desarrollo de GCC](18-contribuir-gcc.md) | Traducción directa completa según cola, 0367; revisión pendiente |
| Funding Free Software | [Original inglés preservado](originales/Funding-Free-Software.md); [traducción adicional informativa](financiacion-informativa.md), 0368; revisión pendiente |
| [El proyecto GNU y GNU/Linux](proyecto-gnu.md) | Traducción directa completa según cola, 0369; revisión pendiente |
| [Licencia Pública General de GNU](gpl-informativa.md) | Original íntegro y traducción informativa adicional publicada (0370–0373); revisión pendiente |
| [Licencia de Documentación Libre de GNU](gfdl-informativa.md) | [Original íntegro](originales/fdl.texi) y traducción informativa adicional de las secciones 0–11 y apéndice, 0374–0376; revisión pendiente |
| [Colaboradores de GCC](colaboradores.md) | Traducción directa completa según cola, 0377–0381; 502 entradas; revisión pendiente |
| [Apéndice A — Índices](indices.md) | Cobertura HTML oficial consolidada: 7269 ocurrencias y 6677 claves por categoría; [índices principales](indices-html/README.md). Traducción conceptual y cotejo semántico pendientes |

## Capítulo 3: opciones de GCC

| Sección | Disponibilidad |
|---|---|
| 3.1 — [Resumen de opciones](03-01-resumen-opciones.md) | Sección completa, incluidas todas las arquitecturas; revisión pendiente |
| 3.2 — [Control del tipo de salida](03-02-tipo-salida.md) | Texto completo de la sección, incluida la entrada @file; revisión pendiente |
| 3.3 — [Compilación de programas C++](03-03-compilar-cpp.md) | Texto completo de la sección; revisión pendiente |
| 3.4 — [Dialecto C](03-04-dialecto-c.md) | Texto completo de la sección (bloques 0001–0003); revisión pendiente |
| 3.5 — [Dialecto C++](03-05-dialecto-cpp.md) | Texto completo de la sección (bloques 0004–0013); revisión pendiente |
| 3.6 — [Dialectos Objective-C y Objective-C++](03-06-dialectos-objc.md) | Texto completo de la sección (bloques 0014–0015); revisión pendiente |
| 3.7 — [OpenMP y OpenACC](03-07-openmp-openacc.md) | Texto completo de la sección (bloque 0016); revisión pendiente |
| 3.8 — [Formato de diagnósticos](03-08-formato-diagnosticos.md) | Texto completo de la sección (bloques 0017–0020); revisión pendiente |
| 3.9 — [Solicitar o suprimir advertencias](03-09-advertencias.md) | Texto completo según la cola (bloques 0021–0042; invoke.texi, líneas 6566–11528; incluye cppwarnopts.texi, líneas 1–87); revisión pendiente |
| 3.10 — [Análisis estático](03-10-analisis-estatico.md) | Texto completo según la cola (bloques 0043–0048, líneas 11529–12778); revisión pendiente |
| 3.11 — [Depuración](03-11-depuracion.md) | Texto completo según la cola (bloques 0049–0051, líneas 12779–13306); revisión pendiente |
| 3.12 — [Optimización](03-12-optimizacion.md) | Texto completo según la cola (bloques 0052–0066, líneas 13307–16818); revisión pendiente |
| 3.13 — [Instrumentación](03-13-instrumentacion.md) | Texto completo según la cola (bloques 0067–0073, líneas 16819–18275); revisión pendiente |
| 3.14 — [Preprocesador](03-14-preprocesador.md) | Texto completo según la cola (0074–0078; invoke.texi y cppopts.texi); revisión pendiente |
| 3.15 — [Opciones para el ensamblador](03-15-ensamblador.md) | Texto completo de la sección; revisión pendiente |
| 3.16 — [Enlace](03-16-enlace.md) | Texto completo según la cola (0079–0081, líneas 18363–18831); revisión pendiente |
| 3.17 — [Búsqueda de directorios](03-17-directorios.md) | Texto completo según la cola (0082–0084; invoke.texi y cppdiropts.texi); revisión pendiente |
| 3.18 — [Convenciones de generación de código](03-18-generacion-codigo.md) | Texto completo según la cola (0085–0088, líneas 18941–19713); revisión pendiente |
| 3.19 — [Opciones para desarrolladores de GCC](03-19-desarrolladores.md) | Texto completo según la cola (0089–0094, líneas 19714–21144); revisión pendiente |
| 3.20 — [Opciones específicas del objetivo](03-20-objetivos.md) | Texto completo según la cola, bloques 0095–0164, invoke.texi 21145–37451, incluye avr-mmcu.texi 1–83 y riscv-ext.texi 1–753, riscv-mcpu.texi 1–97 y riscv-mtune.texi 1–67; revisión pendiente |
| 3.21 — [Variables de entorno](03-21-entorno.md) | Texto completo según la cola, bloques 0165–0167; cotejo HTML realizado; revisión humana pendiente |
| 3.22 — [Cabeceras precompiladas](03-22-cabeceras-precompiladas.md) | Texto completo según la cola, bloque 0168; cotejo HTML realizado; revisión humana pendiente |
| 3.23 — [Módulos de C++](03-23-modulos-cpp.md) | Texto completo según la cola, bloques 0169–0170; cotejo HTML realizado; revisión humana pendiente |

**Cola Texinfo:** agotada (0001–0383). Véase el [registro de entregas](registro-bloques.md).

Los títulos pendientes no enlazan a archivos ficticios. El [índice original completo](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/) conserva el acceso a las subdivisiones de cada capítulo. Los ejercicios y las referencias a Kbuild/Portage se encuentran en la [adaptación experimental](../integracion-gentoo.md).

**Corte operativo GCC-R01, 05-12-2026:** 383/383 bloques atendidos, con traducción de su texto visible o preservación de metadatos cuando no hay prosa, incluidas las traducciones adicionales no oficiales de GPLv3 y GFDL. Índices principales consolidados con HTML oficial (7269 ocurrencias, 6677 claves sumadas por categoría), con concordancia literal auxiliar preservada; revisión conceptual pendiente. Cero fragmentos por recibir; no equivale a una traducción íntegra certificada. Véase [programa de rectificaciones](../rectificaciones-r01.md).

<!-- magnux:navigation:start -->

**Documentos de esta sección**

- [auditoria-gfdl.md](auditoria-gfdl.md)
- [colaboradores-0377.md](colaboradores-0377.md)
- [colaboradores-0378.md](colaboradores-0378.md)
- [colaboradores-0379.md](colaboradores-0379.md)
- [colaboradores-0380-0381.md](colaboradores-0380-0381.md)
- [gpl-traduccion-0370.md](gpl-traduccion-0370.md)
- [gpl-traduccion-0371.md](gpl-traduccion-0371.md)
- [gpl-traduccion-0372.md](gpl-traduccion-0372.md)
- [gpl-traduccion-0373.md](gpl-traduccion-0373.md)
- [indice-atributos.md](indice-atributos.md)
- [indice-conceptos-simbolos.md](indice-conceptos-simbolos.md)
- [indice-opciones-1.md](indice-opciones-1.md)
- [indice-opciones-2.md](indice-opciones-2.md)
- [indice-opciones-3.md](indice-opciones-3.md)
- [indice-opciones-4.md](indice-opciones-4.md)
- [indice-opciones-5.md](indice-opciones-5.md)
- [indice-opciones-6.md](indice-opciones-6.md)
- [indice-opciones.md](indice-opciones.md)
- [indices-suplemento.md](indices-suplemento.md)

<!-- magnux:navigation:end -->
