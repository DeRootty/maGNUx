# GCC y Arch Linux — cuaderno reservado del laboratorio III

> [Notas de maGNUx](../README.md) · [Documentación](../../README.md) · [Inicio](../../../README.md) · [Notas comunes GCC](README.md) · [Laboratorio III](../../laboratorios/arch/README.md)

**Estado (28-11-2026):** reservado; no hay ensayos ni revisión específica de Arch en esta incorporación. El [manual GCC y sus notas comunes](README.md) constituye referencia compartida, no resultado de Arch.

Preguntas de apertura (H/P, no resultados):
- Identificar GCC/binutils, fuentes/parches del kernel, PKGBUILD y makepkg.conf efectivos de la revisión bajo estudio, no solo su versión anunciada. Estudiar qué decisiones de la receta y del entorno llegan a las órdenes reales.
- Distinguir opciones de empaquetado, dependencias de construcción, flags efectivas y selección de objetos; comparar dos compilaciones aisladas a partir de un mismo estado reproducible. No equiparar estas opciones a USE o Kconfig.
- Aplicar las fronteras de observación de GCC (N01–N07/N12), registrar el significado de las diferencias y comprobar la disponibilidad de SARIF/CFG (N11) antes de diseñar instrumentación.
- Comparar con el kernel vanilla de referencia solo cuando se hayan igualado o documentado las diferencias de versión, configuración, fuentes y herramienta.

Cada nota futura se basará en documentación y fuentes específicas de Arch, con pruebas independientes. No se ha fijado un paquete, versión ni protocolo de construcción.
