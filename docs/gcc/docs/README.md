# GCC 16.1.0 en español — índice de consulta y edición técnica comentada

> [Portada GCC](../README.md) · [Documentación maGNUx](../../README.md) · [Inicio del repositorio](../../../README.md)

**Estado actualizado: 5 de diciembre de 2026.** Acceso directo a 141 documentos Markdown del corpus GCC en español o de consulta en español (incluidas las guías de índices con claves originales), más el original invariante inglés identificado separadamente. No se cuentan archivos JSON ni Texinfo como documentos Markdown. Este directorio conserva la primera edición técnica comentada de *Using the GNU Compiler Collection*, para GCC 16.1.0. Es material complementario de estudio, no la traducción directa canónica del manual.

## Lectura principal: traducción directa del manual

La referencia documental vigente de la traducción española está en el [Aula de integración GCC](../../laboratorios/gentoo/aula-gcc/README.md), en su carpeta `manual/`. La edición directa sigue la organización del original y conserva las referencias a los fragmentos Texinfo, sus intervalos y hashes.

- [Manual GCC 16.1.0 en español](../../laboratorios/gentoo/aula-gcc/manual/README.md): introducción, capítulos 1–18 y anexos; capítulo 3 con las secciones 3.1–3.23.
- [Introducción general](../../laboratorios/gentoo/aula-gcc/manual/introduccion-general.md) y [edición, atribución y licencia](../../laboratorios/gentoo/aula-gcc/manual/00-edicion-y-licencia.md).
- [Índices principales consolidados](../../laboratorios/gentoo/aula-gcc/manual/indices-html/README.md): opciones, atributos GNU y conceptos/símbolos.
- [Registro de los 383 bloques Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md) y [protocolo editorial vigente](../../laboratorios/gentoo/aula-gcc/protocolo.md).
- [Programa GCC-R01 — certificación editorial](../../laboratorios/gentoo/aula-gcc/rectificaciones-r01.md).

### Estado real de avance

| Elemento | Estado |
|---|---|
| Cola original Texinfo | 383/383 bloques atendidos; cero pendientes de recepción |
| Cobertura de capítulos | Introducción, capítulos 1–18 y anexos disponibles en la edición directa |
| GPLv3 y GFDL | Originales ingleses preservados y traducciones adicionales informativas no oficiales publicadas |
| Índices HTML oficiales | 7.269 ocurrencias y 6.677 claves distintas sumadas por categoría; cero filas sin destino documental español |
| Índice literal de marcadores Texinfo | 6.573 ocurrencias; concordancia auxiliar preservada, no sumable a la anterior |
| Certificación editorial | Pendiente de cotejo bilingüe integral, revisión humana, revisión conceptual de índices y auditoría de licencia y navegación |

La cobertura de la cola y de los índices no equivale a certificar la fidelidad de toda la traducción ni la correspondencia semántica individual de cada entrada de índice. Los identificadores técnicos conservan su grafía original.

### Acceso directo a los índices

| Índice | Ocurrencias HTML | Claves distintas |
|---|---:|---:|
| [Opciones de línea de órdenes](../../laboratorios/gentoo/aula-gcc/manual/indices-html/opciones.md) | 4.705 | 4.252 |
| [Atributos de extensiones GNU](../../laboratorios/gentoo/aula-gcc/manual/indices-html/atributos.md) | 460 | 458 |
| [Conceptos y símbolos](../../laboratorios/gentoo/aula-gcc/manual/indices-html/conceptos.md) | 2.104 | 1.967 |
| **Total** | **7.269** | **6.677** |

[Apéndice A — Índices](../../laboratorios/gentoo/aula-gcc/manual/indices.md) · [Evidencia de generación y hashes](../../laboratorios/gentoo/aula-gcc/manual/indices-html/verificacion.json) · [Concordancia con los enlaces originales](../../laboratorios/gentoo/aula-gcc/manual/indices-html/concordancia.json).

## Manual en español: todos los capítulos y anexos

| Capítulo | Estado de traducción directa |
|---|---|
| [Introducción general](../../laboratorios/gentoo/aula-gcc/manual/introduccion-general.md) | Traducción directa del bloque 0383; 24 entradas del menú enlazadas; revisión pendiente |
| 1 — [Lenguajes de programación admitidos por GCC](../../laboratorios/gentoo/aula-gcc/manual/01-lenguajes.md) | Texto completo del capítulo; revisión humana pendiente |
| 2 — [Estándares de lenguajes admitidos por GCC](../../laboratorios/gentoo/aula-gcc/manual/02-estandares.md) | Texto completo del capítulo, 2.1–2.8; revisión humana pendiente |
| 3 — [Opciones de línea de órdenes de GCC](../../laboratorios/gentoo/aula-gcc/manual/03-introduccion.md) | Traducción completa de la introducción y secciones 3.1–3.23; revisión pendiente |
| 4 — [Comportamiento de C definido por la implementación](../../laboratorios/gentoo/aula-gcc/manual/04-comportamiento-c.md) | Texto completo, 4.1–4.18 (bloques 0171–0174); revisión humana pendiente |
| 5 — [Comportamiento de C++ definido por la implementación](../../laboratorios/gentoo/aula-gcc/manual/05-comportamiento-cpp.md) | Texto completo, 5.1–5.2 (bloque 0175); cotejo HTML realizado; revisión humana pendiente |
| 6 — [Extensiones de la familia del lenguaje C](../../laboratorios/gentoo/aula-gcc/manual/06-extensiones-c.md) | Traducción directa completa según la cola, bloques 0176–0269: apartados 6.1–6.13; revisión humana y cotejo HTML íntegro pendientes |
| 7 — [Funciones integradas de GCC](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md) | Traducción directa completa según la cola, bloques 0270–0337: apartados 7.1–7.13; revisión humana y cotejo HTML íntegro pendientes |
| 8 — [Extensiones del lenguaje C++](../../laboratorios/gentoo/aula-gcc/manual/08-extensiones-cpp.md) | Traducción directa completa según la cola, bloques 0338–0342: apartados 8.1–8.11; revisión humana y cotejo HTML íntegro pendientes |
| 9 — [Características de GNU Objective-C](../../laboratorios/gentoo/aula-gcc/manual/09-caracteristicas-objc.md) | Traducción directa completa según la cola, bloques 0343–0347: apartados 9.1–9.10; revisión humana y cotejo HTML íntegro pendientes |
| 10 — [Compatibilidad binaria](../../laboratorios/gentoo/aula-gcc/manual/10-compatibilidad-binaria.md) | Traducción directa completa según la cola, bloque 0348; revisión humana y cotejo HTML íntegro pendientes |
| 11 — [gcov: programa de cobertura de pruebas](../../laboratorios/gentoo/aula-gcc/manual/11-gcov.md) | Traducción directa completa según la cola, bloques 0349–0355, apartados 11.1–11.6; revisión humana y cotejo HTML íntegro pendientes |
| 12 — [gcov-tool: tratamiento de perfiles Gcda fuera de línea](../../laboratorios/gentoo/aula-gcc/manual/12-gcov-tool.md) | Traducción directa completa según la cola, bloque 0356, apartados 12.1–12.2; revisión humana y cotejo HTML íntegro pendientes |
| 13 — [gcov-dump: volcado de perfiles Gcda y Gcno fuera de línea](../../laboratorios/gentoo/aula-gcc/manual/13-gcov-dump.md) | Traducción directa completa según la cola, bloque 0357, apartados 13.1–13.2; revisión humana y cotejo HTML íntegro pendientes |
| 14 — [lto-dump: herramienta de volcado de archivos objeto LTO](../../laboratorios/gentoo/aula-gcc/manual/14-lto-dump.md) | Traducción directa completa según la cola, bloque 0358, apartados 14.1–14.2; revisión humana y cotejo HTML íntegro pendientes |
| 15 — [Causas conocidas de problemas con GCC](../../laboratorios/gentoo/aula-gcc/manual/15-problemas-gcc.md) | Traducción directa completa según la cola, bloques 0359–0364, apartados 15.1–15.9; revisión humana y cotejo HTML íntegro pendientes |
| 16 — [Comunicación de errores](../../laboratorios/gentoo/aula-gcc/manual/16-comunicacion-errores.md) | Traducción directa completa según cola, 0365; revisión pendiente |
| 17 — [Cómo obtener ayuda con GCC](../../laboratorios/gentoo/aula-gcc/manual/17-obtener-ayuda.md) | Traducción directa completa según cola, 0366; revisión pendiente |
| 18 — [Contribuir al desarrollo de GCC](../../laboratorios/gentoo/aula-gcc/manual/18-contribuir-gcc.md) | Traducción directa completa según cola, 0367; revisión pendiente |
| Funding Free Software | [Original inglés preservado](../../laboratorios/gentoo/aula-gcc/manual/originales/Funding-Free-Software.md); [traducción adicional informativa](../../laboratorios/gentoo/aula-gcc/manual/financiacion-informativa.md), 0368; revisión pendiente |
| [El proyecto GNU y GNU/Linux](../../laboratorios/gentoo/aula-gcc/manual/proyecto-gnu.md) | Traducción directa completa según cola, 0369; revisión pendiente |
| [Licencia Pública General de GNU](../../laboratorios/gentoo/aula-gcc/manual/gpl-informativa.md) | Original íntegro y traducción informativa adicional publicada (0370–0373); revisión pendiente |
| [Licencia de Documentación Libre de GNU](../../laboratorios/gentoo/aula-gcc/manual/gfdl-informativa.md) | [Original íntegro](../../laboratorios/gentoo/aula-gcc/manual/originales/fdl.texi) y traducción informativa adicional de las secciones 0–11 y apéndice, 0374–0376; revisión pendiente |
| [Colaboradores de GCC](../../laboratorios/gentoo/aula-gcc/manual/colaboradores.md) | Traducción directa completa según cola, 0377–0381; 502 entradas; revisión pendiente |
| [Apéndice A — Índices](../../laboratorios/gentoo/aula-gcc/manual/indices.md) | Cobertura HTML oficial consolidada: 7269 ocurrencias y 6677 claves por categoría; [índices principales](../../laboratorios/gentoo/aula-gcc/manual/indices-html/README.md). Traducción conceptual y cotejo semántico pendientes |

### Capítulo 3: acceso a las 23 secciones

| Sección | Disponibilidad |
|---|---|
| 3.1 — [Resumen de opciones](../../laboratorios/gentoo/aula-gcc/manual/03-01-resumen-opciones.md) | Sección completa, incluidas todas las arquitecturas; revisión pendiente |
| 3.2 — [Control del tipo de salida](../../laboratorios/gentoo/aula-gcc/manual/03-02-tipo-salida.md) | Texto completo de la sección, incluida la entrada @file; revisión pendiente |
| 3.3 — [Compilación de programas C++](../../laboratorios/gentoo/aula-gcc/manual/03-03-compilar-cpp.md) | Texto completo de la sección; revisión pendiente |
| 3.4 — [Dialecto C](../../laboratorios/gentoo/aula-gcc/manual/03-04-dialecto-c.md) | Texto completo de la sección (bloques 0001–0003); revisión pendiente |
| 3.5 — [Dialecto C++](../../laboratorios/gentoo/aula-gcc/manual/03-05-dialecto-cpp.md) | Texto completo de la sección (bloques 0004–0013); revisión pendiente |
| 3.6 — [Dialectos Objective-C y Objective-C++](../../laboratorios/gentoo/aula-gcc/manual/03-06-dialectos-objc.md) | Texto completo de la sección (bloques 0014–0015); revisión pendiente |
| 3.7 — [OpenMP y OpenACC](../../laboratorios/gentoo/aula-gcc/manual/03-07-openmp-openacc.md) | Texto completo de la sección (bloque 0016); revisión pendiente |
| 3.8 — [Formato de diagnósticos](../../laboratorios/gentoo/aula-gcc/manual/03-08-formato-diagnosticos.md) | Texto completo de la sección (bloques 0017–0020); revisión pendiente |
| 3.9 — [Solicitar o suprimir advertencias](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md) | Texto completo según la cola (bloques 0021–0042; invoke.texi, líneas 6566–11528; incluye cppwarnopts.texi, líneas 1–87); revisión pendiente |
| 3.10 — [Análisis estático](../../laboratorios/gentoo/aula-gcc/manual/03-10-analisis-estatico.md) | Texto completo según la cola (bloques 0043–0048, líneas 11529–12778); revisión pendiente |
| 3.11 — [Depuración](../../laboratorios/gentoo/aula-gcc/manual/03-11-depuracion.md) | Texto completo según la cola (bloques 0049–0051, líneas 12779–13306); revisión pendiente |
| 3.12 — [Optimización](../../laboratorios/gentoo/aula-gcc/manual/03-12-optimizacion.md) | Texto completo según la cola (bloques 0052–0066, líneas 13307–16818); revisión pendiente |
| 3.13 — [Instrumentación](../../laboratorios/gentoo/aula-gcc/manual/03-13-instrumentacion.md) | Texto completo según la cola (bloques 0067–0073, líneas 16819–18275); revisión pendiente |
| 3.14 — [Preprocesador](../../laboratorios/gentoo/aula-gcc/manual/03-14-preprocesador.md) | Texto completo según la cola (0074–0078; invoke.texi y cppopts.texi); revisión pendiente |
| 3.15 — [Opciones para el ensamblador](../../laboratorios/gentoo/aula-gcc/manual/03-15-ensamblador.md) | Texto completo de la sección; revisión pendiente |
| 3.16 — [Enlace](../../laboratorios/gentoo/aula-gcc/manual/03-16-enlace.md) | Texto completo según la cola (0079–0081, líneas 18363–18831); revisión pendiente |
| 3.17 — [Búsqueda de directorios](../../laboratorios/gentoo/aula-gcc/manual/03-17-directorios.md) | Texto completo según la cola (0082–0084; invoke.texi y cppdiropts.texi); revisión pendiente |
| 3.18 — [Convenciones de generación de código](../../laboratorios/gentoo/aula-gcc/manual/03-18-generacion-codigo.md) | Texto completo según la cola (0085–0088, líneas 18941–19713); revisión pendiente |
| 3.19 — [Opciones para desarrolladores de GCC](../../laboratorios/gentoo/aula-gcc/manual/03-19-desarrolladores.md) | Texto completo según la cola (0089–0094, líneas 19714–21144); revisión pendiente |
| 3.20 — [Opciones específicas del objetivo](../../laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md) | Texto completo según la cola, bloques 0095–0164, invoke.texi 21145–37451, incluye avr-mmcu.texi 1–83 y riscv-ext.texi 1–753, riscv-mcpu.texi 1–97 y riscv-mtune.texi 1–67; revisión pendiente |
| 3.21 — [Variables de entorno](../../laboratorios/gentoo/aula-gcc/manual/03-21-entorno.md) | Texto completo según la cola, bloques 0165–0167; cotejo HTML realizado; revisión humana pendiente |
| 3.22 — [Cabeceras precompiladas](../../laboratorios/gentoo/aula-gcc/manual/03-22-cabeceras-precompiladas.md) | Texto completo según la cola, bloque 0168; cotejo HTML realizado; revisión humana pendiente |
| 3.23 — [Módulos de C++](../../laboratorios/gentoo/aula-gcc/manual/03-23-modulos-cpp.md) | Texto completo según la cola, bloques 0169–0170; cotejo HTML realizado; revisión humana pendiente |

## Anexos y documentos complementarios del manual

| Documento | Acceso directo |
|---|---|
| GPLv3, traducción informativa no oficial | [Preámbulo y secciones 0–2](../../laboratorios/gentoo/aula-gcc/manual/gpl-traduccion-0370.md) · [Secciones 3–7 (inicio)](../../laboratorios/gentoo/aula-gcc/manual/gpl-traduccion-0371.md) · [Secciones 7–12](../../laboratorios/gentoo/aula-gcc/manual/gpl-traduccion-0372.md) · [Secciones 13–17 y aplicación](../../laboratorios/gentoo/aula-gcc/manual/gpl-traduccion-0373.md) |
| Colaboradores | [Bloque 0377](../../laboratorios/gentoo/aula-gcc/manual/colaboradores-0377.md) · [0378](../../laboratorios/gentoo/aula-gcc/manual/colaboradores-0378.md) · [0379](../../laboratorios/gentoo/aula-gcc/manual/colaboradores-0379.md) · [0380–0381](../../laboratorios/gentoo/aula-gcc/manual/colaboradores-0380-0381.md) |
| Control de licencia | [Auditoría GFDL](../../laboratorios/gentoo/aula-gcc/manual/auditoria-gfdl.md) |

Las traducciones adicionales GPLv3 y GFDL no sustituyen los originales ingleses. La sección invariante inglesa se mantiene sin modificación, identificada como original en la tabla de capítulos.

## Índices consolidados: acceso a cada archivo

| Índice | Partes navegables |
|---|---|
| [Opciones](../../laboratorios/gentoo/aula-gcc/manual/indices-html/opciones.md) | [Parte 1](../../laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-01.md) · [Parte 2](../../laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-02.md) · [Parte 3](../../laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-03.md) · [Parte 4](../../laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-04.md) · [Parte 5](../../laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-05.md) · [Parte 6](../../laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-06.md) |
| [Atributos GNU](../../laboratorios/gentoo/aula-gcc/manual/indices-html/atributos.md) | [Parte 1](../../laboratorios/gentoo/aula-gcc/manual/indices-html/atributos-01.md) |
| [Conceptos y símbolos](../../laboratorios/gentoo/aula-gcc/manual/indices-html/conceptos.md) | [Parte 1](../../laboratorios/gentoo/aula-gcc/manual/indices-html/conceptos-01.md) · [Parte 2](../../laboratorios/gentoo/aula-gcc/manual/indices-html/conceptos-02.md) · [Parte 3](../../laboratorios/gentoo/aula-gcc/manual/indices-html/conceptos-03.md) |

### Concordancia auxiliar de marcadores Texinfo

- [Índice literal de opciones](../../laboratorios/gentoo/aula-gcc/manual/indice-opciones.md): [Parte 1](../../laboratorios/gentoo/aula-gcc/manual/indice-opciones-1.md) · [Parte 2](../../laboratorios/gentoo/aula-gcc/manual/indice-opciones-2.md) · [Parte 3](../../laboratorios/gentoo/aula-gcc/manual/indice-opciones-3.md) · [Parte 4](../../laboratorios/gentoo/aula-gcc/manual/indice-opciones-4.md) · [Parte 5](../../laboratorios/gentoo/aula-gcc/manual/indice-opciones-5.md) · [Parte 6](../../laboratorios/gentoo/aula-gcc/manual/indice-opciones-6.md).
- [Índice literal de atributos](../../laboratorios/gentoo/aula-gcc/manual/indice-atributos.md).
- [Índice literal de conceptos y símbolos](../../laboratorios/gentoo/aula-gcc/manual/indice-conceptos-simbolos.md).
- [Suplemento de recuperación](../../laboratorios/gentoo/aula-gcc/manual/indices-suplemento.md).

Los índices conservan la grafía original de las claves y las referencias documentales. No se declaran traducidas todas las claves conceptuales. La concordancia auxiliar no se suma al recuento de los índices consolidados.

## Unidades de la edición técnica comentada (histórica)

1. [Portada, atribución y nota de licencia](00-portada-y-licencia.md)
2. [Capítulo 1 - Lenguajes de programación soportados por GCC](01-lenguajes-soportados.md)
3. [Capítulo 2 - Estándares de lenguaje soportados por GCC](02-estandares-lenguaje.md)
4. [Capítulo 3 - Opciones de línea de órdenes de GCC: introducción](03-opciones-linea-ordenes-intro.md)
5. [Sección 3.1 - Resumen de opciones, primera parte](04-resumen-opciones-primera-parte.md)
6. [Guía práctica - Compilar C23 con GCC](05-guia-practica-c23-gcc.md)
7. [Sección 3.1 - Diagnósticos y advertencias](06-diagnosticos-y-advertencias.md)
8. [Sección 3.1 - Analizador estático de GCC](07-analizador-estatico.md)
9. [Sección 3.1 - Depuración y optimización](08-depuracion-y-optimizacion.md)
10. [Sección 3.1 - Instrumentación, cobertura y endurecimiento](09-instrumentacion-cobertura-endurecimiento.md)
11. [Sección 3.1 - Preprocesador y dependencias](10-preprocesador-y-dependencias.md)
12. [Sección 3.1 - Ensamblador y enlazador](11-ensamblador-y-enlazador.md)
13. [Sección 3.1 - Directorios, sysroot y búsqueda de recursos](12-directorios-sysroot-busqueda.md)
14. [Sección 3.1 - Convenciones de generación de código](13-convenciones-generacion-codigo.md)
15. [Sección 3.1 - Opciones de desarrollador y objetivos](14-desarrollador-y-objetivos.md)
16. [Sección 3.2 - Fases de compilación y sufijos de archivo](15-fases-y-sufijos.md)
17. [Sección 3.2 - Selección explícita de lenguaje con `-x`](16-seleccion-lenguaje-x.md)
18. [Sección 3.2 - Detener la cadena: `-c`, `-S`, `-E`](17-detener-cadena-c-s-e.md)
19. [Sección 3.2 - Salidas primarias, auxiliares y volcados](18-salidas-dumpbase-dumpdir.md)
20. [Sección 3.2 - Verbosidad, ayuda, wrappers y argumentos desde archivo](19-verbose-help-wrapper-atfile.md)
21. [Sección 3.3 - Compilar programas C++ con GCC y g++](20-compilar-cpp.md)
22. [Sección 3.4 - Dialecto C: `-ansi` y `-std=`](21-dialecto-c-ansi-std.md)
23. [Sección 3.4 - Estándares C y GNU: C90, C99, C11, C17, C23, GNU23](22-estandares-c-gnu.md)
24. [Sección 3.4 - Palabras clave, builtins y entorno hosted/freestanding](23-keywords-builtins-hosted-freestanding.md)
25. [Sección 3.4 - Inline, extensiones, dependencias estructuradas y compatibilidad](24-inline-extensiones-dependencias.md)
26. [Sección 3.4 - Signedness, arrays flexibles y orden escalar en estructuras](25-signedness-flex-arrays-sso.md)

## Alcance e inventario histórico

Las 26 unidades numeradas 00–25 y el [glosario técnico 90](90-glosario-tecnico.md) permanecen disponibles en esta carpeta. El inventario de la entrega 10 enumeraba 42 unidades (00–41); el 27 de noviembre de 2026 se reconstruyeron selectivamente las unidades 21–25. Las unidades comentadas 26–41 no están presentes aquí. Esta ausencia histórica no implica que falten los correspondientes capítulos o secciones en la traducción directa.

| Sección | Unidades comentadas ausentes | Consultar traducción directa vigente |
|---|---|---|
| 3.5 — Dialecto C++ | 26–37 | [Dialecto C++](../../laboratorios/gentoo/aula-gcc/manual/03-05-dialecto-cpp.md) |
| 3.6 — Objective-C y Objective-C++ | 38–40 | [Dialectos Objective-C](../../laboratorios/gentoo/aula-gcc/manual/03-06-dialectos-objc.md) |
| 3.7 — OpenMP y OpenACC | 41 | [OpenMP y OpenACC](../../laboratorios/gentoo/aula-gcc/manual/03-07-openmp-openacc.md) |
| 3.8 y siguientes | Fuera del inventario histórico | [Formato de diagnósticos](../../laboratorios/gentoo/aula-gcc/manual/03-08-formato-diagnosticos.md) y [tabla completa de capítulos y secciones](../../laboratorios/gentoo/aula-gcc/manual/README.md) |

No se requiere reconstruir las antiguas unidades comentadas para completar la cola Texinfo: cualquier ampliación futura de esta edición será material complementario, no una continuación de aquella cola. El [manifiesto de continuidad histórico](../meta/manifiesto-continuidad.md) preserva su inventario y los criterios originales.

## Investigación y cuadernos de trabajo

La investigación derivada de la lectura de GCC no forma parte del texto del manual. Los cuadernos separan documentación, hipótesis, propuestas pendientes y evidencias (D/H/P/E).

- [Cuaderno transversal GCC](../../notas/gcc/README.md) y [cuaderno Gentoo](../../notas/gcc/gentoo.md).
- [Catálogo de 208 fichas](../../notas/gcc/catalogo-fichas.md): 136 transversales y 72 Gentoo; catálogo consolidado, revisión sustantiva pendiente.
- [Índice transversal inicial de aplicabilidad a maGNUx](../../notas/gcc/indice-aplicabilidad.md).
- Cuadernos reservados: [Slackware](../../notas/gcc/slackware.md), [Arch Linux](../../notas/gcc/arch.md) y [LFS](../../notas/gcc/lfs.md).
- [Laboratorio I — Gentoo](../../laboratorios/gentoo/README.md): aplicación experimental independiente del manual.

## Integración experimental y control editorial

- [Adaptación experimental a Gentoo](../../laboratorios/gentoo/aula-gcc/integracion-gentoo.md).
- [Protocolo editorial histórico](../../laboratorios/gentoo/aula-gcc/protocolo-historico.md).
- [Motor de traducción y flujo documental](../../../tools/traduccion-gcc/README.md).

## Recursos y navegación histórica

- [Histórico de entregas](../entregas/README.md): [Entrega 02](../entregas/entrega-02.md) · [Entrega 03](../entregas/entrega-03.md) · [Entrega 04](../entregas/entrega-04.md) · [Entrega 05](../entregas/entrega-05.md) · [Entrega 06](../entregas/entrega-06.md) · [Entrega 07](../entregas/entrega-07.md) · [Entrega 08](../entregas/entrega-08.md) · [Entrega 09](../entregas/entrega-09.md) · [Entrega 10](../entregas/entrega-10.md) · [Entrega 11](../entregas/entrega-11.md).
- [Registro de cambios](../meta/changelog.md)
- [Manifiesto de continuidad](../meta/manifiesto-continuidad.md)
- [Informe histórico de optimización](../meta/informe-optimizacion.md) · [Protocolo de incorporación](../meta/protocolo-incorporacion.md) · [Zona de ampliaciones de la edición comentada](../nuevos/_pendientes/readme.md)
- [Manual oficial GCC 16.1.0 en inglés](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/)

## Criterio editorial y licencia

Se conserva la terminología técnica y la grafía de opciones, herramientas, arquitecturas, ABI, símbolos y código. Las explicaciones se traducen al español; las opciones de GCC no se traducen. El glosario local es un recurso de estudio, no un vocabulario normativo definitivo.

El régimen documental del manual se declara en [edición, atribución y licencia de la traducción directa](../../laboratorios/gentoo/aula-gcc/manual/00-edicion-y-licencia.md), conforme a GFDL 1.3 o posterior y a los avisos originales de la Free Software Foundation. Véase también la [matriz de auditoría GFDL](../../laboratorios/gentoo/aula-gcc/manual/auditoria-gfdl.md). Las traducciones de licencias son informativas y no sustituyen los originales ingleses. No se ha generado un PDF en esta actualización ni se certifica el cumplimiento jurídico integral.

**Continuidad:** el estado vigente se mantiene en el [registro de bloques](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md) y el [programa GCC-R01](../../laboratorios/gentoo/aula-gcc/rectificaciones-r01.md). Este README es una puerta de acceso a la edición directa, la edición comentada anterior y los recursos de investigación, no un segundo registro de traducción.
