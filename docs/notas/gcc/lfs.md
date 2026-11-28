# GCC y LFS — cuaderno reservado del laboratorio IV

> [Notas de maGNUx](../README.md) · [Documentación](../../README.md) · [Inicio](../../../README.md) · [Notas comunes GCC](README.md) · [Laboratorio IV](../../laboratorios/lfs/README.md)

**Estado (28-11-2026):** reservado. Alcance exclusivo: Linux vanilla, configuración, compilación del kernel y componentes elementales de arranque. No es una instalación integral de LFS ni una cuarta filosofía distributiva objeto de conmutación.

Preguntas de apertura (H/P, no resultados):
- Elegir y verificar la versión de fuentes vanilla (objetivo propuesto 6.18.65 LTS), procedencia, configuración y cadena GCC/binutils efectivas; separar herramientas host y objetos objetivo.
- Reproducir la observación de una unidad C y una unidad ensambladora, estudiar entorno freestanding y rutinas de soporte (GCC-N02/N07/N12), preservar .config, cabeceras generadas, órdenes y artefactos.
- Evaluar qué configuración puede cambiar una unidad, qué cambia el código y qué depende de los mecanismos de arranque. El éxito de vmlinux no prueba un sistema arrancable ni un sistema de usuario completo.
- Preparar una comparación vanilla de referencia para Gentoo, Slackware y Arch, documentando incompatibilidades y diferencias, sin exigir equivalencia binaria ni transferir resultados.

El libro LFS y las fuentes efectivas se estudiarán cuando se abra el laboratorio. Las [notas comunes](README.md) sirven como guía preliminar de preguntas. No se ha consultado una edición concreta del libro ni ejecutado una compilación o prueba de arranque en esta revisión.
