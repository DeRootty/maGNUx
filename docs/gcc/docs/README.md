# GCC 16.1.0 en español — índice de consulta y edición técnica comentada

> [Portada GCC](../README.md) · [Documentación maGNUx](../../README.md) · [Inicio del repositorio](../../../README.md)

**Estado actualizado: 5 de diciembre de 2026.** Este directorio conserva la primera edición técnica comentada de *Using the GNU Compiler Collection*, para GCC 16.1.0. Es material complementario de estudio, no la traducción directa canónica del manual.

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

## Recursos y navegación histórica

- [Histórico de entregas](../entregas/README.md)
- [Registro de cambios](../meta/changelog.md)
- [Manifiesto de continuidad](../meta/manifiesto-continuidad.md)
- [Manual oficial GCC 16.1.0 en inglés](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/)

## Criterio editorial y licencia

Se conserva la terminología técnica y la grafía de opciones, herramientas, arquitecturas, ABI, símbolos y código. Las explicaciones se traducen al español; las opciones de GCC no se traducen. El glosario local es un recurso de estudio, no un vocabulario normativo definitivo.

El régimen documental del manual se declara en [edición, atribución y licencia de la traducción directa](../../laboratorios/gentoo/aula-gcc/manual/00-edicion-y-licencia.md), conforme a GFDL 1.3 o posterior y a los avisos originales de la Free Software Foundation. Véase también la [matriz de auditoría GFDL](../../laboratorios/gentoo/aula-gcc/manual/auditoria-gfdl.md). Las traducciones de licencias son informativas y no sustituyen los originales ingleses. No se ha generado un PDF en esta actualización ni se certifica el cumplimiento jurídico integral.

**Continuidad:** el estado vigente se mantiene en el [registro de bloques](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md) y el [programa GCC-R01](../../laboratorios/gentoo/aula-gcc/rectificaciones-r01.md). Este README es una puerta de acceso a la edición directa, la edición comentada anterior y los recursos de investigación, no un segundo registro de traducción.
