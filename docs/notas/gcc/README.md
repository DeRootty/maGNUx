# GCC — notas comunes de investigación

> [Notas de maGNUx](../README.md) · [Documentación](../../README.md) · [Inicio](../../../README.md)

**Primera revisión:** 28 de noviembre de 2026. **Referencia:** GCC 16.1.0, edición española de estudio aún incompleta. Corte documental: commit [942fddf](https://github.com/DeRootty/maGNUx/commit/942fddf67f276789b576868d41418673cdbc6864), antes de abrir este cuaderno; cola procesada 0001–0020 de 383, siguiente 0021. No se modifica la traducción por introducir interpretaciones propias. La [edición y licencia](../../laboratorios/gentoo/aula-gcc/manual/00-edicion-y-licencia.md) rige la obra traducida; estas notas son elaboración independiente de maGNUx, asistida por IA.

## Cuadernos por laboratorio

| Laboratorio | Cuaderno | Estado |
|---|---|---|
| I — Gentoo | [GCC y Gentoo](gentoo.md) | Activo: observaciones y protocolos propuestos. |
| II — Slackware | [GCC y Slackware](slackware.md) | Reservado; preguntas de apertura, sin resultados. |
| III — Arch Linux | [GCC y Arch](arch.md) | Reservado; preguntas de apertura, sin resultados. |
| IV — LFS | [GCC y kernel vanilla](lfs.md) | Reservado; alcance exclusivo del kernel y su arranque elemental. |

## Método y alcance de la lectura

Se recuperaron del repositorio los capítulos 1 y 2, introducción del capítulo 3, secciones 3.1–3.8 y 3.15, índice, registro de bloques y aviso de edición. Se examinó su contenido por unidades y se seleccionaron pasajes útiles para diseñar trazas. Es una revisión temática de las secciones publicadas, **no** un cotejo bilingüe integral ni una certificación de fidelidad de cada frase; las secciones pendientes no se incorporan como si estuvieran traducidas. La edición histórica comentada de GCC no se confunde con esta traducción. No se ha ejecutado ningún ensayo nuevo en esta revisión.

Claves: **D** = mecanismo documentado en el texto consultado; **H** = hipótesis o aplicación propuesta por maGNUx; **E** = evidencia experimental registrada con entorno; **P** = pendiente de verificar. D no significa E. Las fichas por laboratorio usarán estos estados.

## Lectura transversal: qué aporta cada unidad publicada

| ID | Fuente del manual | D — Mecanismo que interesa | H — Pregunta que abre para la investigación |
|---|---|---|---|
| GCC-N01 | [1. Lenguajes](../../laboratorios/gentoo/aula-gcc/manual/01-lenguajes.md) | Frontales específicos, optimizadores compartidos y backend por objetivo. | ¿En qué componente se interpreta una decisión? Distinguir driver, frontal y backend en una traza. |
| GCC-N02 | [2. Estándares](../../laboratorios/gentoo/aula-gcc/manual/02-estandares.md) | Dialecto, entorno alojado/independiente; `__STDC_HOSTED__`; funciones de soporte requeridas incluso en entorno independiente. Incluye C++, Objective-C, COBOL, Go, D, Modula-2 y referencias de otros lenguajes. | ¿Qué contrato de lenguaje y biblioteca asume realmente una unidad? Para C del kernel contrastar requisitos y símbolos, no asumir que freestanding elimina todo soporte externo. Los otros lenguajes se reservan para herramientas que efectivamente los usen. |
| GCC-N03 | [3. Introducción](../../laboratorios/gentoo/aula-gcc/manual/03-introduccion.md) | Fases de procesamiento y argumentos cuya posición importa; opciones positivas y negativas. | Conservar la orden como secuencia de argumentos, no conjunto de flags ni cadena ordenada alfabéticamente. |
| GCC-N04 | [3.1. Resumen](../../laboratorios/gentoo/aula-gcc/manual/03-01-resumen-opciones.md) | Catálogo de familias de opciones y objetivos de máquina. | Inventario de candidatos por fase, lenguaje y triplete; verificar la disponibilidad en la versión efectiva. Un catálogo no es una lista de opciones activas. |
| GCC-N05 | [3.2. Tipo de salida](../../laboratorios/gentoo/aula-gcc/manual/03-02-tipo-salida.md) | `-E`, `-S`, `-c`, `-x`, `-o`, `-v`, `-###`, `--help`, nombres de volcados, `-wrapper`, `@file`, prefijos de ruta. | Capturar intermediarios y órdenes sin confundir ejecución con predicción. Inventariar argumentos de respuesta y evitar colisiones de evidencias. |
| GCC-N06 | [3.3. Compilar C++](../../laboratorios/gentoo/aula-gcc/manual/03-03-compilar-cpp.md) | Los sufijos y `-x` seleccionan lenguaje; `g++` añade el enlace de biblioteca C++ y tiene reglas de entrada propias. | El nombre del ejecutable no basta para deducir lenguaje y dependencias de ejecución. |
| GCC-N07 | [3.4. Dialecto C](../../laboratorios/gentoo/aula-gcc/manual/03-04-dialecto-c.md) | `-std`, `-ffreestanding`, builtins, semántica inline, conversiones vectoriales, signo de char y bitfields, arrays flexibles y orden escalar; `-fdeps-*`. | Separar cambio léxico, semántica y representación/ABI. Contrastar el formato P1689R5 de dependencias con dependencias ordinarias de cabeceras; no tratarlo como extractor de CONFIG_*. |
| GCC-N08 | [3.5. Dialecto C++](../../laboratorios/gentoo/aula-gcc/manual/03-05-dialecto-cpp.md) | ABI, RTTI, excepciones, constexpr, contratos, módulos, CMI, visibilidad, advertencias, volcados de lenguaje. | Clasificar dependencias entre unidades, compatibilidad binaria y obligaciones de ejecución en aplicaciones/herramientas C++; no transportar automáticamente al kernel C. Los contratos de C++ son mecanismos del lenguaje, no contratos de autoridad de maGNUx. |
| GCC-N09 | [3.6. Objective-C/C++](../../laboratorios/gentoo/aula-gcc/manual/03-06-dialectos-objc.md) | Elección de runtime GNU/NeXT, versión ABI, despacho, clases, excepciones y advertencias tardías de selectores. | Registrar runtime y etapa real alcanzada si el corpus estudiado contiene estos lenguajes. No inferir el funcionamiento actual de macOS ni extrapolar al kernel. |
| GCC-N10 | [3.7. OpenMP/OpenACC](../../laboratorios/gentoo/aula-gcc/manual/03-07-openmp-openacc.md) | Selección de objetivos de offload, fallback host, argumentos por objetivo, paralelismo, SIMD y dependencia de pthread. | ¿Qué compilador y objetivo producen cada objeto? Verificar dispositivos reales por separado. No demuestra disponibilidad NPU/IPU, ni habilitación Alfa, ni ejecución de un dominio seL4. |
| GCC-N11 | [3.8. Formato de diagnósticos](../../laboratorios/gentoo/aula-gcc/manual/03-08-formato-diagnosticos.md) | Localización, rutas de eventos, anidamiento, fix-it, parches, SARIF, HTML experimental, cfgs. | ¿Puede normalizarse parte de la evidencia de compilación y enlazarse a órdenes, unidades y artefactos? CFG y diagnóstico son vistas parciales, no una prueba exhaustiva del recorrido ni del comportamiento en ejecución. |
| GCC-N12 | [3.15. Ensamblador](../../laboratorios/gentoo/aula-gcc/manual/03-15-ensamblador.md) | `-Wa,option` divide argumentos por comas; `-Xassembler` pasa uno por invocación. | Rastrear qué argumentos alcanza el ensamblador; el mismo .s puede producir objetos diferentes por opciones posteriores. Distinguir ensamblador real y enlace. |

## Deducción metodológica — una traza no es una equivalencia universal

Una decisión se identifica primero por su intérprete. GCC recibe argumentos, Kconfig resuelve símbolos y dependencias, Kbuild decide unidades y órdenes, y el gestor o receta de construcción decide condiciones y dependencias propias. La relación puede ser muchos-a-muchos, condicional, indirecta o inexistente.

~~~text
decisión solicitada → decisión efectiva → intérprete y versión
 → selección de unidad / cabeceras / argumentos ordenados
 → preprocesado, si procede → frontal / IR → backend
 → ensamblador → objeto → enlace → artefacto
 → prueba funcional (solo cuando el objetivo la requiera)

                    diagnósticos y registros de evidencia
                    se asocian a etapas, no las sustituyen
~~~

Una flag puede seleccionar/eliminar una unidad completa; cambiar macros o cabeceras; alterar semántica sin cambiar el texto preprocesado; alterar generación de código; cambiar únicamente los diagnósticos; modificar empaquetado o dependencias sin llegar al compilador; o no tener efecto en ese contexto. Los archivos .i/.ii son una frontera de observación útil, no el único testigo ni prueba de que todo cambio sea atribuible a la entrada. No se establece una gramática de sistemas ni una ontología definitiva a partir de estas notas.

### GCC-N13 — Proyección preprocesada del kernel particular

**D:** -E materializa el resultado del preprocesador por unidad; Kbuild selecciona unidades según la configuración y las reglas de construcción. **H:** formar un corpus indexado por revisión, configuración, unidad, argumentos efectivos y artefacto, sin confundir todos los .i con el kernel ni concatenarlos para recompilar. **P:** medir la cobertura de captura y contrastar objetos efectivamente incorporados; véanse [G-N11 en Gentoo](gentoo.md) y [la ampliación del autor sobre upstream y Zalbyte](../continuidad-upstream-zalbyte.md).

### GCC-N14 — Compatibilidad declarada y artefactos de xGNUpeD

**H:** la [propuesta /LoaD/](../load-compatibilidad-xgnuped.md) extiende al futuro xGNUpeD la pregunta sobre la relación entre configuración de construcción y artefactos desplegados. Una compilación admite un conjunto delimitado de distribuciones; añadir otra requiere recompilar y adecuar los recursos. **P:** investigar la cadena de herramientas efectiva de xGNUpeD cuando exista el prototipo correspondiente. Si se utiliza Go, no trasladar automáticamente el modelo de preprocesamiento C. Esta hipótesis no adelanta ni sustituye los ensayos GCC/Gentoo.

### GCC-N15 — Fundamento general del kernel y carencias de capacidad

**H:** el kernel compatible con maGNUx deberá proporcionar las condiciones generales de interacción y control requeridas por Zalty; las particularidades de cada distribución corresponden a xGNUpeD y los recursos de /LoaD/. **P:** una vez fijados los requisitos, distinguir las capacidades que se obtienen por configuración de las que exigen extensiones o cambios de fuente; contrastar contra la referencia vanilla mediante la traza de GCC y Kbuild. No se deduce todavía que exista una modificación imprescindible concreta. Véase [nota ROOT/kernel](../kernel-fundamento-magnux.md).

### GCC-N16 — Separar fundamento común y orientación distributiva

**H (autor):** la configuración base global de Linux albergará distribuciones compatibles con maGNUx; las comunidades aportarán a xGNUpeD el factor de compatibilidad y las peculiaridades trasladables. GentooZ es una denominación hipotética, no una adaptación existente. **P:** comparar la configuración y las modificaciones de una distribución con la referencia vanilla y clasificar sus diferencias: capacidad general de ROOT, particularización delegable a COMM, administración correspondiente a ADMIN, dependencia de hardware o incompatibilidad pendiente. No toda opción CONFIG_* es una política trasladable; no se infiere que un kernel genérico pueda sustituir todos los mecanismos particulares. La prueba futura de conmutación mantendrá el kernel y su configuración efectivos constantes. Véase [fundamento general y rectificación del autor](../kernel-fundamento-magnux.md).

### GCC-N17 — Competencia por finalidad, no por procedencia

**H (autor):** lo que solo tenga razón de ser por la filosofía de una comunidad es competencia de xGNUpeD, no del kernel común. **Precisión técnica:** distinguir especificidad distributiva de especificidad de hardware, arquitectura o garantía privilegiada; una contribución de origen comunitario puede implementar un mecanismo general. **P:** para cada diferencia observada en fuentes, parches o CONFIG_*, registrar finalidad, dependencias, mecanismo, autoridad, alternativa y evidencia; contrastar si conserva utilidad al cambiar de filosofía. Los casos mixtos o no resueltos no se clasifican automáticamente. Véase [principio de competencia por finalidad distributiva](../kernel-fundamento-magnux.md#principio-de-competencia-por-finalidad-distributiva). No se declara que exista código particular indebido en Linux sin inspección.

## Prioridad de experimentación

Primero reproducir las fases y argumentos de una unidad pequeña; después comprobar el efecto del dialecto/entorno, seguir una decisión Kconfig, seguir una decisión del gestor de construcción, y por último contrastar diagnósticos estructurados con evidencias independientes. El [cuaderno Gentoo](gentoo.md) concreta las preguntas en ensayos. Los otros cuadernos se desarrollarán con sus propias fuentes cuando llegue su turno.

## Registro evolutivo

- 2026-11-28: revisión inicial de las unidades 1, 2, 3 (introducción), 3.1–3.8 y 3.15. Se fija un esquema de fichas y la prioridad de investigar GCC como instrumento de observación y no como autoridad de interpretación. No se modifica la cola de traducción.
- Próximas lecturas: 3.9 (advertencias), 3.10 (analizador), 3.11–3.14, 3.16 en adelante, y resto del manual cuando estén incorporados. Las referencias a herramientas ya presentes en los experimentos no equivalen a revisión de sus secciones pendientes.
