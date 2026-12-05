# GCC y Slackware — cuaderno reservado del laboratorio II

> [Notas de maGNUx](../README.md) · [Documentación](../../README.md) · [Inicio](../../../README.md) · [Notas comunes GCC](README.md) · [Laboratorio II](../../laboratorios/slackware/README.md)

**Estado (28-11-2026):** reservado; no hay ensayos ni revisión específica de Slackware en esta incorporación. El manual GCC de referencia común se estudia en [notas transversales](README.md). No se trasladan los resultados de Gentoo.

Preguntas de apertura (H/P, no resultados):
- Identificar la versión efectiva de GCC/binutils y fuentes de kernel, los SlackBuild y recetas de construcción realmente usados, y su procedencia. Examinar qué variables y opciones son interpretadas por cada receta; no equipararlas a USE de Portage.
- Seguir una decisión de construcción hasta configuración, dependencias, órdenes y artefactos; repetir un control GCC mínimo análogo a G01 solo tras definir su propio protocolo.
- Comparar una variante Kconfig en árboles de construcción aislados con la referencia vanilla y registrar los parches, sin inferir equivalencias distributivas.
- Evaluar las salidas diagnósticas disponibles en el GCC instalado (notas GCC-N11), si procede, con sus límites y versión.

Cada observación futura tendrá una fuente Slackware concreta, versión, hipótesis, ensayo y registro de evidencia. No se ha seleccionado un paquete ni fijado el procedimiento exacto, y no se modifica la prioridad actual de Gentoo.

## Referencias de lectura reservadas — 30-11-2026

A partir de los bloques 0127–0150 de GCC 16.1.0, [GCC-N87–N95](README.md), se reservan estas preguntas H/P para el futuro protocolo propio. No se trasladan pruebas de Gentoo, no se abre el laboratorio y no se modifica la prioridad vigente.

- SlackBuild y entorno efectivo (GCC-N88/N91/N92): comprobar en la receta seleccionada qué CFLAGS, CPPFLAGS, LDFLAGS, arquitectura y selección de herramientas llegan al comando; conservar argumentos ordenados, macros y artefactos. No presuponer semántica USE.
- ABI y bibliotecas (GCC-N90/N93/N95): si una receta real cambia ABI, biblioteca, modelo de código o configuración de enlace, estudiar dos construcciones aisladas compatibles; registrar símbolos y reubicaciones, sin extrapolar flags PowerPC/SH/SPARC a amd64.
- Instrumentación (GCC-N94): verificar disponibilidad del GCC efectivo y consumidor de metadatos antes de plantear un ensayo. No se ha consultado un SlackBuild concreto ni ejecutado pruebas.

**E:** sin evidencias experimentales nuevas. Los objetivos y versiones específicos siguen por verificar.

## Referencias reservadas — entrega 0151–0158

[Notas GCC-N96–N99](README.md). **H/P:** GCC-N97/N98: reservar comparación de arquitectura base y ajuste de CPU en un SlackBuild real cuando se abra el laboratorio. Registrar receta, variables y órdenes, macros y objetos; no asumir que el paquete debe usar -march=native ni que los binarios especializados son portables. GCC-N96/N99: contrastar ABI y bibliotecas efectivas en construcciones aisladas; sin trasladar resultados de Gentoo.

**E:** sin pruebas nuevas ni apertura del laboratorio; sus propias fuentes, versión y protocolo siguen pendientes.

## Referencias reservadas — recuperación 0159–0328 (04-12-2026)

[Notas GCC-N100–N117](README.md). **H/P:** Seleccionar SlackBuild real y capturar entorno, flags, opciones de arquitectura y ABI; comprobar si usa PCH/módulos o atributos, sin dar por hecho su uso. Reservar un control de builtins/atomics en un programa separado y documentar herramientas y objetos; no trasladar resultados de Gentoo.

**E:** sin pruebas nuevas, sin apertura del laboratorio ni revisión de fuentes distributivas específicas. La traducción continúa en 0329.


## Referencias reservadas — recuperación 0329–0373 (05-12-2026)

[Notas comunes GCC-N118–N135](README.md). **H/P:** reservar contraste propio de SlackBuild y receta efectiva, biblioteca/cabeceras, símbolos, perfiles y artefactos; separar el fallo de la receta del fallo del compilador. Evaluar cobertura, LTO, semántica y diagnóstico reproducible solo cuando se abra el laboratorio. Registrar procedencia y licencia de artefactos sin confundir la GPL de software y GFDL documental. **E:** sin ensayos, no se trasladan resultados de Gentoo. Cola común atendida hasta 0373, siguiente 0374; traducción íntegra adicional de GPLv3 pendiente.


## Referencia reservada — 0374–0381 (05-12-2026)

[Nota común GCC-N136](README.md). Conservar procedencia, licencias, documentación editable y atribuciones de las fuentes y artefactos específicos cuando se abra el laboratorio. Esta lectura de licencias y colaboradores no justifica nuevos ensayos ni traslada evidencia de otro laboratorio. Cola común atendida hasta 0381, siguiente 0382; cuatro bloques GPLv3 con traducción íntegra adicional pendiente.


## Continuidad editorial — 0383 (05-12-2026)

Cola original común agotada; introducción y reconstrucción provisional de índices publicadas. El cierre editorial y la refundición de cuadernos siguen pendientes. Se mantiene la condición reservada de este laboratorio; sin ensayos nuevos, sin transferir evidencia de Gentoo. Véase [cuaderno transversal](README.md).
