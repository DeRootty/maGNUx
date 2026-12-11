# Laboratorios de investigación maGNUx

> [⬆ Documentación](../README.md) · [🏠 Inicio](../../README.md)

Programa de investigación sobre la configuración y compilación del kernel Linux. Gentoo, Slackware y Arch Linux investigan la orientación distributiva; LFS aporta el fundamento elemental del kernel, sin convertirse en una cuarta filosofía objeto de conmutación. Gentoo conserva la prioridad actual de maduración metodológica, sin impedir futuras contribuciones paralelas. El objetivo común es fundamentar una sola implementación de xGNUpeD y ensayar la [conmutación comunitaria bajo COMM](../manifesto/05-horizonte-identidad-temporal.md) en Zalty.

## Entradas a los laboratorios

[Notas GCC — mecanismos comunes y cuadernos por laboratorio](../notas/gcc/README.md). Gentoo activo; Slackware, Arch y LFS con preguntas reservadas, sin resultados trasladados.

| Laboratorio | Distribución | Estado | Acceso |
|---|---|---|---|
| I | Gentoo | En desarrollo | [Entrar](gentoo/README.md) · [Aula general](gentoo/aula-general/README.md) · [Aula de integración: GCC en español](gentoo/aula-gcc/README.md) |
| II | Slackware | 🚧 En construcción | [Entrar](slackware/README.md) |
| III | Arch Linux | 🚧 En construcción | [Entrar](arch/README.md) |
| IV | LFS — fundamento del kernel | 🚧 En construcción | [Entrar](lfs/README.md) |

## Línea transversal propuesta: metaconfiguración

[Programa de ensayos de potencial dinámico](../notas/metaconfiguracion-xgnuped.md): ampliar el estudio de constitución Kconfig/Kbuild a interfaces en ejecución y coexistencia. Audio es un caso, no el objetivo exclusivo. Gentoo mantiene prioridad, con contraste separado posterior en Slackware, Arch y LFS. No hay evidencia experimental nueva ni se modifica la cola GCC.

## Registro maestro y nuevas preguntas de contraste

El [método de maduración](../notas/metodologia-investigacion.md) establece un registro maestro inicial, sin recuento histórico inventado. [TS-P01–TS-P06](../arquitectura/09-transversalidad-semiotica.md) y ME-P01–ME-P03 son propuestas de laboratorio para transparencia, seguridad, inferencia y automatización; faltan protocolos cerrados, umbrales y ejecución. Gentoo mantiene prioridad, Slackware/Arch/LFS sus alcances. El [hardware de referencia](../notas/horizonte-hardware-zalty.md) se estudiará tras fundamentar las piezas constitutivas; IPU no es requisito. No se modifican GCC ni los registros de ensayos anteriores.

## Referencia inicial

El objeto de estudio fijado para Gentoo es el kernel Linux **6.18.65 LTS**. Su aula de integración toma como referencia documental GCC **16.1.0**. Las versiones y configuraciones efectivas de Slackware y Arch se determinarán cuando se establezcan sus protocolos experimentales.

No se extrapolan resultados de Gentoo a las otras distribuciones ni se presupone que sus mecanismos de configuración sean equivalentes.

> La apertura de una portada no implica que el laboratorio haya iniciado su actividad experimental.

## Convergencia documental — 05-12-2026

[Zalackware Rn](../../zalty/zalackware/README.md) · [Constitución LFS–Slackware](../../zalty/reingenieria/constitucion-userland/README.md) · [Ingeniería relacional](../relaciones/README.md). La preparación documental conecta los laboratorios con el Aula III sin confundir su numeración con los grados Rn, los anillos o las aulas. La ejecución sigue pendiente.

## Aula de Estudios transversal

[Ingenierías paralelas y no fragmentación sistémica](aula-estudios/README.md): catálogo de referentes y preguntas de contraste, incluido OpenJDK/HotSpot. No constituye dependencias ni altera la prioridad de arranque.
