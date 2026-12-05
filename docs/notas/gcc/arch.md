# GCC y Arch Linux — cuaderno reservado del laboratorio III

> [Notas de maGNUx](../README.md) · [Documentación](../../README.md) · [Inicio](../../../README.md) · [Notas comunes GCC](README.md) · [Laboratorio III](../../laboratorios/arch/README.md)

**Estado (28-11-2026):** reservado; no hay ensayos ni revisión específica de Arch en esta incorporación. El [manual GCC y sus notas comunes](README.md) constituye referencia compartida, no resultado de Arch.

Preguntas de apertura (H/P, no resultados):
- Identificar GCC/binutils, fuentes/parches del kernel, PKGBUILD y makepkg.conf efectivos de la revisión bajo estudio, no solo su versión anunciada. Estudiar qué decisiones de la receta y del entorno llegan a las órdenes reales.
- Distinguir opciones de empaquetado, dependencias de construcción, flags efectivas y selección de objetos; comparar dos compilaciones aisladas a partir de un mismo estado reproducible. No equiparar estas opciones a USE o Kconfig.
- Aplicar las fronteras de observación de GCC (N01–N07/N12), registrar el significado de las diferencias y comprobar la disponibilidad de SARIF/CFG (N11) antes de diseñar instrumentación.
- Comparar con el kernel vanilla de referencia solo cuando se hayan igualado o documentado las diferencias de versión, configuración, fuentes y herramienta.

Cada nota futura se basará en documentación y fuentes específicas de Arch, con pruebas independientes. No se ha fijado un paquete, versión ni protocolo de construcción.

## Referencias de lectura reservadas — 30-11-2026

A partir de los bloques 0127–0150 de GCC 16.1.0, [GCC-N87–N95](README.md), se reservan estas preguntas H/P para el futuro protocolo propio. No se trasladan pruebas de Gentoo, no se abre el laboratorio y no se modifica la prioridad vigente.

- Configuración de compilación (GCC-N91/N92): al abrir el laboratorio, identificar PKGBUILD/makepkg.conf y versión del compilador, distinguir flags solicitadas, efectivas y capacidades del objetivo; comparar macros y atributos si aplica.
- Compatibilidad de paquetes (GCC-N90/N93/N95): examinar cambios documentados de ABI y runtime, dependencias de binutils y bibliotecas, orden de enlace y artefactos de un paquete elegido. No afirmar que una compilación exitosa prueba compatibilidad de ejecución.
- Instrumentación (GCC-N94): estudiar solo en artefactos de una construcción aislada el soporte real de secciones y símbolos de perfilado. No se ha consultado un PKGBUILD concreto ni ejecutado pruebas.

**E:** sin evidencias experimentales nuevas. Los objetivos y versiones específicos siguen por verificar.

## Referencias reservadas — entrega 0151–0158

[Notas GCC-N96–N99](README.md). **H/P:** GCC-N97/N98: reservar inspección de PKGBUILD/makepkg.conf y flags efectivas para distinguir la arquitectura mínima de la optimización; comprobar metadatos de un paquete y variantes por unidad si existen. GCC-N99: investigar compatibilidad ABI de una interfaz documentada sin mezclar objetos incompatibles. No se afirma una política actual de Arch sin consultar sus fuentes.

**E:** sin pruebas nuevas ni apertura del laboratorio; sus propias fuentes, versión y protocolo siguen pendientes.

## Referencias reservadas — recuperación 0159–0328 (04-12-2026)

[Notas GCC-N100–N117](README.md). **H/P:** Seleccionar PKGBUILD/makepkg.conf de una revisión real, contrastar entorno y opciones efectivas, dependencias de módulos/cabeceras si las hay y ABI de los artefactos. Proponer un control reproducible de builtins y atomics sin afirmar políticas actuales de Arch ni transferir evidencia.

**E:** sin pruebas nuevas, sin apertura del laboratorio ni revisión de fuentes distributivas específicas. La traducción continúa en 0329.


## Referencias reservadas — recuperación 0329–0373 (05-12-2026)

[Notas comunes GCC-N118–N135](README.md). **H/P:** reservar contraste propio de PKGBUILD/makepkg.conf y versión efectiva de la toolchain; separar diagnóstico, ABI, perfiles y metadatos del paquete. Evaluar cobertura, LTO, semántica y diagnóstico reproducible solo cuando se abra el laboratorio. Registrar procedencia y licencia de artefactos sin confundir la GPL de software y GFDL documental. **E:** sin ensayos, no se trasladan resultados de Gentoo. Cola común atendida hasta 0373, siguiente 0374; traducción íntegra adicional de GPLv3 pendiente.


## Referencia reservada — 0374–0381 (05-12-2026)

[Nota común GCC-N136](README.md). Conservar procedencia, licencias, documentación editable y atribuciones de las fuentes y artefactos específicos cuando se abra el laboratorio. Esta lectura de licencias y colaboradores no justifica nuevos ensayos ni traslada evidencia de otro laboratorio. Cola común atendida hasta 0381, siguiente 0382; cuatro bloques GPLv3 con traducción íntegra adicional pendiente.


## Continuidad editorial — 0383 (05-12-2026)

Cola original común agotada; introducción y reconstrucción provisional de índices publicadas. El cierre editorial y la refundición de cuadernos siguen pendientes. Se mantiene la condición reservada de este laboratorio; sin ensayos nuevos, sin transferir evidencia de Gentoo. Véase [cuaderno transversal](README.md).
