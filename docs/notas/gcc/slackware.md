# GCC y Slackware — cuaderno reservado del laboratorio II

> [Notas de maGNUx](../README.md) · [Documentación](../../README.md) · [Inicio](../../../README.md) · [Notas comunes GCC](README.md) · [Laboratorio II](../../laboratorios/slackware/README.md)

**Estado (28-11-2026):** reservado; no hay ensayos ni revisión específica de Slackware en esta incorporación. El manual GCC de referencia común se estudia en [notas transversales](README.md). No se trasladan los resultados de Gentoo.

Preguntas de apertura (H/P, no resultados):
- Identificar la versión efectiva de GCC/binutils y fuentes de kernel, los SlackBuild y recetas de construcción realmente usados, y su procedencia. Examinar qué variables y opciones son interpretadas por cada receta; no equipararlas a USE de Portage.
- Seguir una decisión de construcción hasta configuración, dependencias, órdenes y artefactos; repetir un control GCC mínimo análogo a G01 solo tras definir su propio protocolo.
- Comparar una variante Kconfig en árboles de construcción aislados con la referencia vanilla y registrar los parches, sin inferir equivalencias distributivas.
- Evaluar las salidas diagnósticas disponibles en el GCC instalado (notas GCC-N11), si procede, con sus límites y versión.

Cada observación futura tendrá una fuente Slackware concreta, versión, hipótesis, ensayo y registro de evidencia. No se ha seleccionado un paquete ni fijado el procedimiento exacto, y no se modifica la prioridad actual de Gentoo.
