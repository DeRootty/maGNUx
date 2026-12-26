# GCC ES Técnico MD

**Continuidad desde el 15-12-2026:** [Política de versiones estables y registro de ediciones](meta/versiones-estables.md). GCC 16.1.0 permanece como base documental; 16.2.0 es la siguiente actualización pendiente, no una edición española ya publicada.

> [Documentación maGNUx](../README.md) · [Inicio del repositorio](../../README.md)

Portal de acceso a la traducción directa de GCC 16.1.0 y a la edición técnica comentada histórica.

Esta estructura sustituye el modelo de entregas completas duplicadas por un modelo mantenible:

```text
docs/
    edición técnica comentada anterior y su índice de consulta

entregas/
    histórico resumido de cada entrega

meta/
    changelog, manifiesto y protocolo editorial

nuevos/_pendientes/
    zona de entrada para ampliaciones futuras antes de consolidarlas
```

## Lectura principal

**Referencia documental vigente:** [Manual GCC 16.1.0 en español](../laboratorios/gentoo/aula-gcc/manual/README.md), en el [Aula de integración](../laboratorios/gentoo/aula-gcc/README.md). La cola de 383 bloques está agotada y los [índices oficiales están consolidados](../laboratorios/gentoo/aula-gcc/manual/indices-html/README.md), con 7.269 ocurrencias. La certificación editorial sigue pendiente según [GCC-R01](../laboratorios/gentoo/aula-gcc/rectificaciones-r01.md). Los archivos de esta carpeta se preservan como edición técnica comentada anterior y no se contabilizan como traducción completa.

Para consultar esta edición anterior:

- [Índice de unidades disponibles en español](docs/README.md)
- [Glosario técnico](docs/90-glosario-tecnico.md)
- [Manual oficial GCC 16.1.0 (inglés)](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/)

Las unidades comentadas 00–25 y el glosario están disponibles en esta carpeta. Las antiguas unidades 26–41 no están presentes aquí; su inventario se conserva como histórico y el índice remite a las secciones ya publicadas en español de la edición directa. No son bloques pendientes de la cola Texinfo.

## Documentos meta

- [Changelog consolidado](meta/changelog.md)
- [Manifiesto de continuidad](meta/manifiesto-continuidad.md)
- [Protocolo de incorporación documental](meta/protocolo-incorporacion.md)
- [Informe de optimización documental](meta/informe-optimizacion.md)

## Histórico de entregas

Las carpetas antiguas `gcc-es-tecnico-md-entrega-XX/` contenían copias completas o parciales de la documentación. En esta versión optimizada, cada entrega queda representada por un resumen histórico en:

- [Histórico de entregas](entregas/README.md)

## Ampliaciones futuras

Las ampliaciones de la edición comentada (no las rectificaciones del manual directo, que se rigen por el protocolo del Aula GCC) deben entrar primero por la [zona de pendientes](nuevos/_pendientes/readme.md):

```text
nuevos/_pendientes/
```

Después se decide si son capítulos nuevos, ampliaciones de capítulos existentes, entradas de glosario o notas meta.

## Aplicación experimental

El [Laboratorio I — Gentoo](../laboratorios/gentoo/README.md) utiliza esta documentación para estudiar la cadena flag → cabeceras → fuente preprocesada → compilador → objeto. Los experimentos son originales y se mantienen fuera del manual.

**Aplicación de AX-05:** 383 bloques atendidos y 7.269 ocurrencias HTML consolidadas son indicadores editoriales de la edición 16.1.0, no garantías del compilador instalado ni prueba de traducción certificada. Para cada expectativa experimental fijar la edición y apartado de referencia, `gcc -v`, objetivo, dialecto, opciones, fase de compilación, cabeceras, bibliotecas, herramientas auxiliares, entradas y límites pertinentes; contrastar contra la revisión efectivamente empleada. La especificación de una opción no garantiza una secuencia exacta de instrucciones si esa secuencia no forma parte del contrato. Si el manual y el ejecutable pertenecen a distintas revisiones, no extrapolar la garantía sin comprobar su aplicabilidad. [Método de contraste documental](../notas/metodologia-investigacion.md#condicion-documental-ax-05) · [G01: observación histórica con GCC 14.2.0-19 en Debian, no con GCC 16.1.0 en Gentoo](../laboratorios/gentoo/01-traza-gcc.md). La certificación GCC-R01 y el diferencial hacia 16.2.0 mantienen sus estados.

<!-- magnux:navigation:start -->

**Documentos de esta sección**

- [meta/comparacion-16.1.0-16.2.0.md](meta/comparacion-16.1.0-16.2.0.md)

<!-- magnux:navigation:end -->
