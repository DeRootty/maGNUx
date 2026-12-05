# GCC y LFS — cuaderno reservado del laboratorio IV

> [Notas de maGNUx](../README.md) · [Documentación](../../README.md) · [Inicio](../../../README.md) · [Notas comunes GCC](README.md) · [Laboratorio IV](../../laboratorios/lfs/README.md)

**Estado (28-11-2026):** reservado. Alcance exclusivo: Linux vanilla, configuración, compilación del kernel y componentes elementales de arranque. No es una instalación integral de LFS ni una cuarta filosofía distributiva objeto de conmutación.

Preguntas de apertura (H/P, no resultados):
- Elegir y verificar la versión de fuentes vanilla (objetivo propuesto 6.18.65 LTS), procedencia, configuración y cadena GCC/binutils efectivas; separar herramientas host y objetos objetivo.
- Reproducir la observación de una unidad C y una unidad ensambladora, estudiar entorno freestanding y rutinas de soporte (GCC-N02/N07/N12), preservar .config, cabeceras generadas, órdenes y artefactos.
- Evaluar qué configuración puede cambiar una unidad, qué cambia el código y qué depende de los mecanismos de arranque. El éxito de vmlinux no prueba un sistema arrancable ni un sistema de usuario completo.
- Preparar una comparación vanilla de referencia para Gentoo, Slackware y Arch, documentando incompatibilidades y diferencias, sin exigir equivalencia binaria ni transferir resultados.

El libro LFS y las fuentes efectivas se estudiarán cuando se abra el laboratorio. Las [notas comunes](README.md) sirven como guía preliminar de preguntas. No se ha consultado una edición concreta del libro ni ejecutado una compilación o prueba de arranque en esta revisión.

## Referencias de lectura reservadas — 30-11-2026

A partir de los bloques 0127–0150 de GCC 16.1.0, [GCC-N87–N95](README.md), se reservan estas preguntas H/P para el futuro protocolo propio. No se trasladan pruebas de Gentoo, no se abre el laboratorio y no se modifica la prioridad vigente.

- Requisitos de ejecución material (GCC-N87/N94/N95): en el árbol vanilla verificado, distinguir instrucciones emitidas, soporte de hardware, gestión de excepciones y requisitos de modo privilegiado; los casos MIPS/RX/SH son referencias comparativas, no opciones para amd64. No ejecutar erratas ni deshabilitar interrupciones.
- Arranque y enlace (GCC-N90/N93): estudiar en fuentes vanilla los componentes de inicio, símbolos, scripts y reubicaciones de artefactos reales; crt0 de Picolibc o PRU no equivale al arranque del kernel. Contrastar un requisito del cargador con lo que documenta el compilador, sin modificar firmware.
- Configuración y evidencias (GCC-N91/N92/N94): identificar arquitectura, versión y flags efectivas de Kbuild; inspeccionar objetos, atributos, secciones, símbolos y consumidor de metadatos cuando exista. Mantener el alcance exclusivo del kernel y su arranque elemental. No se ha consultado una edición concreta del libro LFS ni ejecutado una compilación.

**E:** sin evidencias experimentales nuevas. Los objetivos y versiones específicos siguen por verificar.

## Referencias reservadas — entrega 0151–0158

[Notas GCC-N96–N99](README.md). **H/P:** GCC-N96/N97/N98/N99: reservar una comparación de la arquitectura base del kernel vanilla con las flags efectivas de Kbuild x86 y las herramientas host; localizar los requisitos de uso de estado extendido CPU/SO y convenciones de compilación en el árbol elegido. Distinguir ISA de usuario y kernel, sin aplicar CFLAGS de usuario al kernel. Los ejemplos SPARC/V850/Visium se conservan como antecedentes comparativos, no instrucciones para amd64.

**E:** sin pruebas nuevas ni apertura del laboratorio; sus propias fuentes, versión y protocolo siguen pendientes.

## Referencias reservadas — recuperación 0159–0328 (04-12-2026)

[Notas GCC-N100–N117](README.md). **H/P:** Limitar al kernel vanilla y arranque elemental. Identificar fuentes, configuración y órdenes Kbuild; distinguir tipos y atributos, restricciones asm, builtins y atomics por arquitectura. Inspeccionar objetos sin ejecutar instrucciones privilegiadas; no aplicar PCH/módulos C++ ni flags de paquetes al kernel por analogía.

**E:** sin pruebas nuevas, sin apertura del laboratorio ni revisión de fuentes distributivas específicas. La traducción continúa en 0329.


## Referencias reservadas — recuperación 0329–0373 (05-12-2026)

[Notas comunes GCC-N118–N135](README.md). **H/P:** reservar contraste propio de Kernel vanilla, Kbuild y herramientas host/objetivo; preservar .config, órdenes, objetos y perfiles si procede; distinguir ABI interna y UAPI. Evaluar cobertura, LTO, semántica y diagnóstico reproducible solo cuando se abra el laboratorio. Registrar procedencia y licencia de artefactos sin confundir la GPL de software y GFDL documental. **E:** sin ensayos, no se trasladan resultados de Gentoo. Cola común atendida hasta 0373, siguiente 0374; traducción íntegra adicional de GPLv3 pendiente.


## Referencia reservada — 0374–0381 (05-12-2026)

[Nota común GCC-N136](README.md). Conservar procedencia, licencias, documentación editable y atribuciones de las fuentes y artefactos específicos cuando se abra el laboratorio. Esta lectura de licencias y colaboradores no justifica nuevos ensayos ni traslada evidencia de otro laboratorio. Cola común atendida hasta 0381, siguiente 0382; cuatro bloques GPLv3 con traducción íntegra adicional pendiente.


## Continuidad editorial — 0383 (05-12-2026)

Cola original común agotada; introducción y reconstrucción provisional de índices publicadas. El cierre editorial y la refundición de cuadernos siguen pendientes. Se mantiene la condición reservada de este laboratorio; sin ensayos nuevos, sin transferir evidencia de Gentoo. Véase [cuaderno transversal](README.md).
