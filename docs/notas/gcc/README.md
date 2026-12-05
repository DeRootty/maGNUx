# GCC — notas comunes de investigación

> [Notas de maGNUx](../README.md) · [Documentación](../../README.md) · [Inicio](../../../README.md)

**Primera revisión:** 28 de noviembre de 2026. **Referencia:** GCC 16.1.0, edición española de estudio aún incompleta. Corte documental: commit [942fddf](https://github.com/DeRootty/maGNUx/commit/942fddf67f276789b576868d41418673cdbc6864), antes de abrir este cuaderno; cola procesada 0001–0020 de 383, siguiente 0021. No se modifica la traducción por introducir interpretaciones propias. La [edición y licencia](../../laboratorios/gentoo/aula-gcc/manual/00-edicion-y-licencia.md) rige la obra traducida; estas notas son elaboración independiente de maGNUx, asistida por IA.

[Catálogo consolidado de 208 fichas](catalogo-fichas.md) · [Índice transversal inicial de aplicabilidad a maGNUx](indice-aplicabilidad.md).

## Cuadernos por laboratorio

| Laboratorio | Cuaderno | Estado |
|---|---|---|
| I — Gentoo | [GCC y Gentoo](gentoo.md) | Activo: observaciones y protocolos propuestos. |
| II — Slackware | [GCC y Slackware](slackware.md) | Reservado; preguntas de apertura y referencias de lectura, sin resultados. |
| III — Arch Linux | [GCC y Arch](arch.md) | Reservado; preguntas de apertura y referencias de lectura, sin resultados. |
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

### GCC-N18 — Política de diagnósticos y conformidad (3.9, 0021–0022)

**D:** las opciones específicas prevalecen sobre las generales; a igual especificidad prevalece la última y los pragmas actúan como si estuvieran al final. `-Werror=foo` habilita `-Wfoo`; `-Wno-error=foo` no lo habilita. `-Wall` y `-Wextra` no abarcan todas las advertencias. `-pedantic-errors` no equivale a `-Werror=pedantic`; `-fpermissive` rebaja algunos diagnósticos obligatorios. Algunas advertencias dependen de la optimización y pueden producir falsos positivos; una opción negativa desconocida puede no producir diagnóstico.
**H:** para LinuxZ y xGNUpeD.environment, la política de aceptación debe declarar versión, dialecto, objetivo, orden efectivo, excepciones y justificación; no imponer globalmente -Werror o -Wpedantic a Linux ni confundir advertencias con violaciones de competencia. 
**P:** comparar unidades aisladas con opciones específicas y generales, pragmas y niveles de optimización; conservar orden, diagnóstico y retorno. No hay ensayo ejecutado.

### GCC-N19 — ABI y psABI como puntos de contraste de compatibilidad (3.9, 0022–0023)

**D:** -Wabi y -Wpsabi advierten sobre potenciales incompatibilidades; el manual admite omisiones y falsos positivos. -Wpsabi está activa por defecto e informa sobre cambios específicos del procesador, como alineación y paso de argumentos. -Wabi puede afectar alias de compatibilidad de C++ según sus parámetros.
**H:** interés teórico alto para diferenciar arquitectura, ABI, interfaz kernel–usuario y contratos semióticos; interés práctico alto para xGNUpeD.environment. La ausencia de avisos no acredita compatibilidad binaria; la ABI interna del kernel no se presupone estable ni se confunde con UAPI. 
**P:** registrar triplete, arquitectura, compilador, versión de ABI cuando corresponda, símbolos y layout; comparar interfaces documentadas con pruebas reales. No extender conclusiones C++ a Linux C sin evidencia.

### GCC-N20 — Cobertura, seguridad y límites de la evidencia (3.9, 0023–0024)

**D:** los avisos de cobertura distinguen perfiles incompatibles, límites de términos o rutas e inconsistencias de líneas; algunos son errores por defecto. Las advertencias de formato tienen niveles y heurísticas dependientes de optimización; -ffreestanding y -fno-builtin cambian comprobaciones sin atributos explícitos. -Wnull-dereference depende de -fdelete-null-pointer-checks. -Winfinite-recursion y -Wanalyzer-infinite-recursion no usan la misma implementación.
**H:** interés académico alto para trazabilidad, seguridad, estabilidad y evidencia Alfa. Registrar qué no se analizó y por qué; no confundir cobertura incompleta, diagnóstico ausente o advertencia silenciada con garantía. Los diagnósticos son observaciones estáticas, no telemetría de ejecución ni veredictos de autoridad.
**P:** extender los diseños G01/G04 con pruebas aisladas de formatos, atributos y cobertura según soporte real, sin ejecutar ejemplos inseguros. Conservar código de retorno y distinguir evidencia negativa de falta de instrumento.

### Índice de relevancia maGNUx — criterio acumulativo

Por indicación del autor (29-11-2026), se registrará durante la traducción la relevancia académica teórica y práctica de cada unidad para LinuxZ, xGNUpeD.environment (banco de acoplamiento ROOT–COMM), RAM semiótica, compatibilidad comunitaria, Alfa y continuidad. Al concluir la traducción se refundirán las fichas en un índice transversal con sección fuente, alcance, aplicabilidad, prueba y estado de evidencia. No es todavía un estándar obligatorio para comunidades; los requisitos se separarán de recomendaciones e hipótesis. No se restringe la traducción a las secciones relevantes.

Fuente de esta entrega: [3.9 parcial, bloques 0021–0024](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), líneas 6566–7531; edición española asistida, cotejo HTML y revisión humana pendientes.

### GCC-N21 — Endurecimiento efectivo, atributos y ciclo de vida de memoria (3.9, 0025–0026 y 0028)

**D:** `-Whardened` advierte de opciones del conjunto de `-fhardened` que no se habilitan; no es una verificación exhaustiva del endurecimiento. `-Wno-ignored-attributes` controla la advertencia cuando se descarta un atributo; `-Wmissing-attributes` detecta atributos ausentes en declaraciones relacionadas y el texto distingue `-Wattribute-alias=2`. `-Wmismatched-dealloc` estudia la correspondencia asignación/desasignación, incluidas asociaciones expresadas mediante el atributo malloc; `-Wuse-after-free=1/2/3` diferencia usos incondicionales, condicionales y comparaciones de igualdad de punteros indeterminados. El original aconseja usar desplazamientos en memoria asignada en lugar de punteros que deban ajustarse después de una reasignación. `-Wuninitialized` y `-Winit-self` tienen condiciones distintas y resultados dependientes del contexto y, para la primera, de la optimización.
**H:** interés teórico y práctico alto para estudiar la vigencia de referencias, el ciclo de vida de recursos y las garantías declaradas frente a las efectivas en el acoplamiento ROOT–COMM. La RAM semiótica podría requerir identidades y referencias revocables independientes de una dirección concreta; esto es una hipótesis de diseño maGNUx, no una propiedad acreditada por GCC. Un desplazamiento no proporciona por sí solo aislamiento ni legitimidad.
**P:** comparar declaraciones y atributos realmente admitidos en unidades C aisladas, registrar diagnósticos y versiones, y contrastar el uso de referencias y su invalidación mediante pruebas seguras de ciclo de vida. No aplicar -fhardened indiscriminadamente al kernel; comprobar las opciones efectivas de Kbuild y el soporte del compilador. No ejecutar ejemplos con comportamiento indefinido.

### GCC-N22 — Flujo de control, semántica y estados explícitos (3.9, 0025–0027)

**D:** `-Wimplicit-fallthrough=n` tiene niveles 0–5, acepta distintos comentarios o atributos y, en el nivel 5, solo atributos; `-Wswitch-enum` advierte de enumeradores omitidos incluso con default, a diferencia de `-Wswitch`. `-Wswitch-unreachable` distingue declaraciones de sentencias inalcanzables; `-Wreturn-mismatch` y `-Wreturn-type` tienen condiciones dependientes del lenguaje. `-Wsequence-point` distingue reglas de secuenciación y cambios de dialecto; `-Wshift-overflow` depende del nivel y estándar.
**H:** interés alto para estudiar máquinas de estados de demonios, transiciones de contratos y funciones de control. Una advertencia puede señalar una transición omitida, pero una enumeración cubierta o una anotación fallthrough no demuestran la corrección del protocolo ni su autoridad. No confundir secuenciación de expresiones C con orden de memoria entre hilos.
**P:** ensayar en C los niveles de fallthrough, estados enumerados con y sin default y diagnósticos de retorno y desplazamientos, sin ejecutar casos indefinidos. Comparar opciones y dialecto efectivos.

### GCC-N23 — Trazabilidad de cabeceras, perfiles y código sin uso (3.9, 0026–0028)

**D:** `-Wmissing-include-dirs` advierte de directorios de inclusión inexistentes, y `-Wno-missing-profile` controla avisos sobre datos ausentes al usar -fprofile-use. `-Wmultistatement-macros` distingue la apariencia del código de su flujo tras expandir macros. Las variantes `-Wunused*` diferencian funciones, parámetros, resultados y variables; los niveles de -Wunused-but-set-variable y -Wunused-const-variable no tienen idéntico alcance. `-Wno-unused-result` suprime la comprobación correspondiente a warn_unused_result. 
**H:** interés alto para el atlas de CONFIG_*, el seguimiento de fuentes y la evidencia de compilación. Que un objeto aparezca como no utilizado no demuestra que sea bloatware arquitectónico ni que su exclusión sea segura en otra configuración. Una supresión deliberada debe poder explicarse y no sustituye la trazabilidad.
**P:** reproducir diferencias de macro antes y después del preprocesado, parámetros y cabeceras en unidades de prueba, y comprobar qué perfiles y diagnósticos existen en la cadena real. Mantener separada la decisión de Kconfig/Kbuild de las optimizaciones y diagnósticos de GCC.

Fuente de esta entrega: [3.9 parcial, bloques 0025–0028](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), líneas 7532–8556; cotejo HTML y revisión humana pendientes. No se declaran nuevos resultados experimentales.

### GCC-N24 — Modelos de memoria, visibilidad y supuestos de optimización (3.9, 0029)

**D:** `-Wno-invalid-memory-model` controla diagnósticos de argumentos inválidos de consistencia de memoria en operaciones atómicas; la forma positiva está activa por defecto. Las operaciones de almacenamiento citadas admiten relaxed, release y sequentially consistent. `-Wmaybe-uninitialized` requiere optimización y puede producir falsos negativos; `-Wstrict-aliasing=n` depende de -fstrict-aliasing y distingue el trabajo del frontal y backend. `-Wstrict-overflow=n` solo advierte de determinadas optimizaciones que presuponen ausencia de desbordamiento con signo indefinido.
**H:** relevancia teórica y práctica muy alta para el banco xGNUpeD.environment: distinguir validez de una operación atómica, orden y visibilidad entre participantes, vigencia de referencias y protocolo semiótico. Un argumento de memoria válido no prueba ausencia de carreras, atomicidad de una transacción de varias operaciones ni corrección del contrato. El modelo de memoria de Linux y sus primitivas no se deducen del modelo C11; estudiar el LKMM y las interfaces efectivas por separado. El aliasing estricto tampoco equivale a aislamiento de dominios.
**P:** registrar dialecto y flags efectivas, contrastar advertencias de modelos válidos e inválidos en unidades C sin ejecutar los casos inválidos. Estudiar posteriormente sincronización con pruebas controladas y herramientas apropiadas al modelo de memoria que corresponda. No introducir cambios de flags de aliasing o desbordamiento en el kernel sin verificar las reglas y motivos de Kbuild.

### GCC-N25 — Tamaño de objetos, fronteras y asignación (3.9, 0030–0031)

**D:** `-Wstringop-overflow=1..4` corresponde a cuatro tipos de Object Size Checking; no son cuatro niveles de una protección universal. Las funciones de memoria como memcpy usan tipo cero según el texto. `-Wstringop-overread` y `-Wstringop-truncation` examinan riesgos distintos; `nonstring` distingue secuencias de bytes de cadenas terminadas. `-Wstrict-flex-arrays` y `-Warray-bounds` dependen del tratamiento de arrays finales y de las opciones de optimización. `-Walloc-size`, `-Walloc-zero`, `-Walloc-size-larger-than` y `-Walloca-larger-than` permiten estudiar insuficiencia, cero, magnitud y límites de asignación. `-Wcannot-profile` informa de instrumentación solicitada que no pudo aplicarse.
**H:** interés muy alto para representar objetos de RAM semiótica con identidad, extensión, tipo de acceso y ciclo de vida verificables. El tamaño de un objeto, el tamaño del respaldo material y la cuota de un dominio son magnitudes distintas. Las advertencias no son un mecanismo de autorización, ni sustituyen comprobaciones de tamaño en interfaces, límites de memoria o aislamiento respaldado por ROOT.
**P:** comparar arrays finales [], [0], [1] en unidades aisladas, registrar nivel, optimización y compilador; estudiar límites de asignadores anotados y conversiones de tamaño sin ejecutar accesos indebidos. Comparar objetos, subobjetos y contratos de longitud. Documentar carencias de instrumentación y no interpretar la ausencia de advertencia como una certificación.

### GCC-N26 — Contratos de tipos, integridad de interfaces y representación del código (3.9, 0032)

**D:** `-Warray-parameter=n` distingue formas inconsistentes de declaración y puede contribuir a diagnósticos de límites; `-Wattribute-alias=2` señala atributos del alias más restrictivos que los del destino, complementando -Wmissing-attributes. Las conversiones incompatibles de punteros y enteros reciben error por defecto en C99 y posteriores, con opciones que cambian su severidad. `-Wbidi-chars` distingue controles bidireccionales sin pareja, todos los controles y UCN; el orden lógico y el visual pueden diferir. `-Wduplicated-cond` y `-Wduplicated-branches` identifican determinadas redundancias de control.
**H:** interés alto para verificar los puntos de acoplamiento ROOT–COMM y la integridad de los fuentes. La declaración de un tipo o atributo de GCC es un contrato de lenguaje/compilador, no una autorización maGNUx. Una interfaz visual puede inducir una interpretación distinta del orden lógico; esta analogía con el revelado de Trilobytes no demuestra equivalencia entre ambos ámbitos.
**P:** contrastar declaraciones de interfaces de prueba, tipos y atributos en unidades de compilación separadas, junto con análisis de bytes y representación de fuentes. Conservar evidencia de diagnósticos y excepciones justificadas; no confundir una rama repetida con bloatware arquitectónico.

Fuente de esta entrega: [3.9 parcial, bloques 0029–0032](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), líneas 8557–9521; cotejo HTML y revisión humana pendientes. No se declaran nuevos resultados experimentales.

### GCC-N27 — Presupuestos de pila, procedencia y límites de memoria (3.9, 0033–0034)

**D:** `-Wframe-larger-than=byte-size` estima el tamaño del marco de pila de modo aproximado y no conservador, sin incluir alloca, VLA y construcciones relacionadas. `-Wstack-usage=byte-size` utiliza una estimación conservadora que sí incluye esas asignaciones; distingue uso estático, dinámico acotado y dinámico no acotado, en concordancia con -fstack-usage. `-Wfree-nonheap-object` advierte de ciertas liberaciones de objetos ajenos al heap o punteros no devueltos por el asignador correspondiente. `-Wzero-length-bounds` contempla solapamientos con miembros del mismo objeto. `-Wtrampolines` informa de trampolines para funciones anidadas que en muchos objetivos requieren pila ejecutable. `-Wno-tsan` suprime advertencias de características no admitidas por ThreadSanitizer; el manual señala la limitación relativa a std::atomic_thread_fence.
**H:** relevancia muy alta para el acoplamiento ROOT–COMM y la futura RAM semiótica: distinguir presupuesto solicitado, estimación por función, consumo material real, extensión y procedencia de una referencia. Un límite de pila por función no garantiza el presupuesto de toda una cadena de llamadas ni constituye una cuota contractual. La procedencia de un puntero en C no equivale por sí misma a la legitimidad maGNUx. Las advertencias de TSan no demuestran ausencia de carreras ni avalan su uso en todos los entornos.
**P:** comparar -Wframe-larger-than, -Wstack-usage y artefactos .su en unidades C aisladas con asignaciones estáticas y dinámicas acotadas; verificar objetivo y optimización y contrastar el soporte de Kbuild. Examinar trampolines y permisos del artefacto sin ejecutar código inseguro ni modificar políticas de seguridad. Registrar diagnósticos de liberación impropia mediante compilación, no ejecución.

### GCC-N28 — Selección condicional, procedencia de macros y cabeceras (3.9, 0033 y 0035)

**D:** `-Wundef` advierte de identificadores indefinidos evaluados en #if, que se sustituyen por cero. `-Wexpansion-to-defined` detecta usos no portables de defined surgidos por expansión. `-Wunused-macros` no abarca macros incorporadas, de línea de órdenes ni de archivos incluidos; puede informar como no usada una macro referenciada exclusivamente en ramas omitidas. `-Wsystem-headers` cambia el tratamiento diagnóstico de las cabeceras del sistema; -Wall no basta para advertir de pragmas desconocidos en ellas. `-Wcomment`, `-Wtrigraphs` y `-Wno-endif-labels` cubren otros aspectos de interpretación del fuente.
**H:** relevancia muy alta para el mapa de CONFIG_*, Kconfig/Kbuild y xGNUpeD.environment. La ausencia de una macro, su valor cero, su existencia con otro valor y una rama omitida no son estados equivalentes. #if definido por Kbuild, comprobaciones mediante defined y opciones -D/-U se investigarán sobre las órdenes reales. No inferir bloatware ni eliminar capacidades de otras configuraciones a partir de -Wunused-macros. No activar -Wundef globalmente sin estudiar las convenciones del árbol y su política de avisos.
**P:** ampliar G01/G02 con casos controlados de identificador indefinido, definido a cero, definido a uno, definiciones en cabecera y línea de órdenes, y ramas inactivas. Conservar comando, macros, dependencias, .i y diagnósticos; verificar la procedencia de cada definición y diferenciar selección de unidades Kbuild de selección de ramas por el preprocesador.

### GCC-N29 — Compatibilidad temporal, alcance y conversión de tipos (3.9, 0033–0034 y 0036)

**D:** las advertencias de compatibilidad C90/C99/C11/C23/C2Y y C++ distinguen generaciones de los estándares, extensiones y severidad. -Wshadow distingue ocultación global, local y de tipos compatibles. -Wcast-qual, -Wcast-align y su variante strict, -Wcast-function-type y -Wwrite-strings diagnostican distintos problemas de calificación, alineación y conversión; sus condiciones no son idénticas. -Wfloat-equal aborda comparaciones de aproximaciones y -Wtype-limits compara con límites de tipos.
**H:** interés alto para la continuidad de LinuxZ y la compatibilidad entre comunidades. Registrar la versión del lenguaje, arquitectura y ABI, y distinguir portabilidad del fuente, compatibilidad binaria y compatibilidad contractual. Los calificadores de C no son permisos ROOT; una conversión que silencia un aviso no acredita la seguridad del acceso. Las tolerancias de observación de Alfa requieren un modelo de medición propio, no se deducen de -Wfloat-equal.
**P:** contrastar dialectos, conversiones y alineación con compilaciones aisladas y examinar resultados y diagnósticos; no ejecutar ejemplos de comportamiento indefinido. Documentar las limitaciones de -Wcast-function-type para no interpretar el silencio como prueba de compatibilidad de interfaces.

Fuente de esta entrega: [3.9 parcial, bloques 0033–0036](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), invoke.texi 9522–10229 e inclusión cppwarnopts.texi 1–87; cotejo HTML y revisión humana pendientes. No se declaran nuevos resultados experimentales.

### GCC-N30 — Reproducibilidad, vigencia de referencias y conversión de valores (3.9, 0037)

**D:** `-Wdate-time` advierte sobre las macros __TIME__, __DATE__ y __TIMESTAMP__, que pueden impedir compilaciones idénticas bit a bit. `-Wdangling-pointer=1/2` distingue usos incondicionales y condicionales de referencias a objetos automáticos cuya vida útil ha terminado, e incluye ciertos escapes de direcciones. `-Wconversion`, `-Wsign-conversion`, `-Wfloat-conversion` y los diagnósticos de enumeraciones distinguen pérdidas de valor, signo, precisión y tipo.
**H:** interés alto para la reproducibilidad de LinuxZ y la RAM semiótica. Una fecha incorporada al binario no es una prueba de su procedencia; separar metadatos de construcción y contenido determinista. La coincidencia bit a bit bajo entradas equivalentes no prueba por sí sola corrección, seguridad ni legitimidad. Una dirección conservada no implica que siga vigente el objeto o una autorización para usarlo.
**P:** comparar artefactos de dos compilaciones aisladas con entradas y entorno registrados, controlar macros temporales y cambios de ruta; verificar opciones y soporte efectivo del compilador. Compilar (sin ejecutar) casos de referencias caducadas y conversiones. No silenciar advertencias mediante conversiones explícitas sin justificar la semántica y los límites.

### GCC-N31 — Medida de objetos, comprobación de interfaces y preprocesado (3.9, 0038–0039)

**D:** `-Wsizeof-array-div`, `-Wsizeof-pointer-div`, `-Wsizeof-pointer-memaccess` y los diagnósticos de memset distinguen tamaño del puntero, tamaño del objeto y número de elementos. `-Waddress` identifica determinados usos sospechosos de expresiones de dirección, con excepciones. `-Wbuiltin-declaration-mismatch` advierte de ciertas incompatibilidades de declaraciones de funciones incorporadas. `-Wheader-guard`, `-Wstrict-prototypes`, `-Wmissing-prototypes`, `-Wmissing-variable-declarations` y `-Wmissing-declarations` cubren condiciones distintas de las cabeceras, prototipos y declaraciones. Las advertencias tienen límites, y el dialecto puede modificar su alcance.
**H:** interés muy alto para el atlas de CONFIG_* y los puntos de acoplamiento de xGNUpeD.environment. La referencia, la extensión y el tipo de un objeto son propiedades distintas; una declaración visible no demuestra que la implementación esté enlazada, exportada o autorizada. Identificar con evidencias separadas declaración, definición, selección por Kbuild, enlace y exposición efectiva.
**P:** preparar unidades C aisladas con prototipos, definiciones y cabeceras correspondientes, errores deliberados de guards y tamaños de objetos; registrar diagnósticos, .i, símbolos y artefactos. No ejecutar accesos inválidos. Contrastar interfaces internas y UAPI por separado; no extrapolar la ABI de un lenguaje o compilador al contrato semiótico.

### GCC-N32 — Disposición física, aliasing contractual e identidad textual (3.9, 0040)

**D:** `-Wpacked`, `-Wpacked-not-aligned`, `-Wpadded` y los diagnósticos de compatibilidad de campos de bits informan de cuestiones de disposición, alineación y cambios entre versiones. `-Wrestrict` detecta determinados alias y solapamientos, especialmente con optimización. `-Wnormalized=none/id/nfc/nfkc` controla advertencias de normalización Unicode; la forma NFC es predeterminada. `-Winline` depende de heurísticas; `-Wodr` se refiere a infracciones de la regla de definición única durante LTO. Las advertencias sobre OpenMP/OpenACC no acreditan el rendimiento real.
**H:** interés alto para la compatibilidad de estructuras y la memoria semiótica. No confundir disposición física con esquema lógico, ni normalización textual con identidad o autoridad. Reordenar campos o aplicar packed puede alterar ABI, alineación o rendimiento; no hacerlo automáticamente para reducir tamaño. restrict es un compromiso del lenguaje, no una barrera de seguridad. NFC/NFKC no resuelven todos los caracteres visualmente confundibles.
**P:** comparar sizeof, _Alignof, offsetof y representación de estructuras de prueba por objetivo y compilador; conservar resultados y comprobar límites de los diagnósticos. Probar normalización con entradas aisladas y conservar representación en bytes; no cambiar identificadores del corpus automáticamente. Estudiar LTO, símbolos y declaraciones en su sección correspondiente. Queda abierta la entrada sobre tamaño de interferencia al comenzar 0041.

Fuente de esta entrega: [3.9 parcial, bloques 0037–0040](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), invoke.texi 10230–11246; cotejo HTML y revisión humana pendientes. No se declaran nuevos resultados experimentales.

### GCC-N33 — Interferencia de caché, ajuste al silicio y estabilidad ABI (3.9, 0041)

**D:** las constantes C++17 std::hardware_destructive_interference_size y std::hardware_constructive_interference_size sirven para organizar la disposición de clases. El ejemplo usa alignas para separar dos objetos atómicos y evitar compartición falsa. Sus valores en GCC dependen del ajuste -mtune (o -mcpu); el manual exige coherencia de ajuste en las unidades que dependan de su compatibilidad ABI y desaconseja usar estas constantes en interfaces con exigencia de ABI estable.
**H:** relevancia teórica y práctica muy alta para el acoplamiento ROOT–COMM y la concurrencia de dominios. La separación lógica de objetos no implica separación de líneas de caché; dos objetos independientes pueden competir por recursos materiales de coherencia. La separación física de líneas tampoco constituye aislamiento, reserva de caché ni autoridad contractual. LinuxZ podría especializar internamente la disposición de datos según hardware, sin variar de manera incompatible interfaces compartidas entre unidades o comunidades. No deducir de un ejemplo C++ la política de compilación del kernel C.
**P:** preparar un ensayo comparativo en userland con dos contadores atómicos de hilos distintos, disposición adyacente y separada, fijación de afinidad, registro de topología, tamaño de línea, opciones de GCC y cargas. Medir repeticiones, tiempo y contadores de rendimiento si están disponibles; comparar con el caso de control y declarar limitaciones. Examinar sizeof, alignof y offsetof bajo diferentes ajustes antes de inferir compatibilidad. Ningún ensayo ejecutado.

### GCC-N34 — Capacidad solicitada, transformación efectiva y límites dinámicos (3.9, 0041–0042)

**D:** -Wvector-operation-performance avisa de operaciones no implementadas mediante SIMD y distingue implementaciones por partes, en paralelo mediante escalares más anchos y como un escalar. -Wdisabled-optimization advierte de pasadas solicitadas que no se realizan. -Wvla-larger-than depende de límites y optimización; un VLA pequeño conocido puede transformarse en array ordinario. -Wvla-parameter detecta determinadas incoherencias entre declaraciones y accesos. -Wvolatile-register-var señala que volatile no inhibe todas las optimizaciones pertinentes. -Wstack-protector solo actúa cuando -fstack-protector está activa. -Wno-lto-type-mismatch controla diagnósticos interunidad con -flto; -Wno-designated-init suprime ciertos avisos sobre inicializadores posicionales.
**H:** relevancia alta para LinuxZ, xGNUpeD.environment y Alfa. Distinguir capacidad física declarada, selección de compilación, transformación efectivamente realizada y prestación observada. Una instrucción SIMD o una advertencia no demuestra rendimiento, disponibilidad ni cumplimiento del contrato; volatile no equivale a sincronización. Una optimización no realizada puede constituir evidencia contextual, pero no acredita por sí sola insuficiencia del hardware. Diferenciar garantías de tipos y orden de campos de las autorizaciones semióticas.
**P:** comparar código y ensamblador de unidades aisladas con flags de objetivo, VLA y diagnósticos de protección, y documentar las condiciones reales. Examinar LTO e inicializadores designados en pruebas independientes de interfaces. No modificar flags globales del kernel por deducción del manual.

Fuente de esta entrega: [3.9, bloques 0041–0042](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), invoke.texi 11247–11528. Sección completa según la cola; cotejo HTML, revisión humana y experimentos pendientes.

### GCC-N35 — Límites de la observación, ciclo de vida y fronteras de confianza (3.10, 0043)

**D:** -fanalyzer realiza ejecución simbólica guiada por cobertura; el original declara explícitamente que no es sólido ni completo y admite falsos positivos y negativos. En esta versión solo es adecuado para C y requiere soporte habilitado al configurar GCC. -Wanalyzer-symbol-too-complex y -Wanalyzer-too-complex permiten advertir de pérdidas de precisión o de exploración incompleta que por defecto pueden ser silenciosas. La optimización puede eliminar comprobaciones antes de que el analizador las observe. Las entradas incluyen doble liberación, fuga de descriptores, fase de vida incorrecta, discordancia de modos de acceso y exposición de información; el diagnóstico de copia no inicializada a través de una frontera de confianza exige un plugin que defina la función de copia.

**H:** relevancia muy alta para el análisis del acoplamiento ROOT–COMM y la RAM semiótica. Una traza simbólica de GCC no equivale a la traza operativa efectiva ni a Reaction; la ausencia de advertencia no demuestra satisfacción contractual. Distinguir límite de observación de incumplimiento observado. La liberación de recursos y las fases de vida de descriptores aportan referencias para investigar los ciclos de vida del ID material y del Token, sin equipararlos. La evidencia histórica debe poder conservarse sin perpetuar la ocupación material ni exponer datos sensibles. Las fronteras de confianza requieren definición y contraste; no deducir garantías de autoridad a partir de un atributo o aviso. La valoración por Trilobytes o Alfa debe distinguir evidencia, hipótesis y falta de observabilidad. Estas son hipótesis de investigación, no cambios constitutivos del manifiesto.

**P:** preparar unidades C aisladas con asignación/liberación correcta, doble liberación, fuga de descriptor, comprobación NULL tardía y variantes de complejidad. Comparar -fanalyzer con y sin los avisos de complejidad y con -O0/-O2; registrar versión, soporte configurado, órdenes, diagnósticos, tiempo y límites. No ejecutar rutas inválidas. Estudiar por separado las fronteras de confianza y la necesidad de plugins. No convertir -fanalyzer en un flag global de Kbuild sin pruebas de coste y utilidad.

Fuente: [3.10 parcial, bloque 0043](../../laboratorios/gentoo/aula-gcc/manual/03-10-analisis-estatico.md), invoke.texi 11529–11772. No hay resultados experimentales nuevos; revisión humana y cotejo HTML pendientes.

### GCC-N36 — Terminación, legitimidad de uso y vida útil (3.10, 0044–0046)

**D:** las advertencias del analizador distinguen descriptores no comprobados, cerrados o de tipo incorrecto; liberación incompatible, fugas, punteros a marcos caducados y accesos fuera de límites. El diagnóstico de bucle infinito exige falta de trabajo externamente visible, ausencia de salida y confianza suficiente; el de recursión utiliza una heurística sobre cambios del estado de memoria. Las comprobaciones de datos no fiables incluyen tamaños y desplazamientos. El manual enumera funciones cuyo comportamiento está incorporado al analizador.
**H:** relevancia muy alta para el ID, el Token y la conclusión administrativa. Una identidad histórica no acredita la vigencia de su respaldo material ni de la autorización para utilizarlo. Una operativa puede estar activa sin progresar; una variación del estado tampoco demuestra que vaya a concluir. La estimación de conclusión del Dernel debería distinguir estado observado, expectativa contractual y liberación efectivamente confirmada por ROOT/COMM. Separar ausencia de autorización, falta de capacidad, defecto de ejecución y agotamiento material. No derivar de estas advertencias una política de seguridad ya implementada.
**P:** ensayos C aislados de vida útil, cierre, fuga, límites y terminación; registrar diagnósticos y condiciones de optimización. No ejecutar casos de comportamiento indefinido. En el futuro banco de acoplamiento, contrastar solicitudes, concesiones, revocaciones y reutilización de recursos; mantener evidencia de las transiciones sin conservar referencias operativas caducadas.

### GCC-N37 — Representación, reducción y observabilidad de la traza (3.10, 0047)

**D:** el analizador puede resumir llamadas, filtrar rutas no factibles, fusionar estados semejantes, purgar estados considerados irrelevantes y ocultar eventos; dispone de controles de verbosidad, reconstrucción tras inlining y volcados de grafos y rutas.
**H:** relevancia muy alta para Reaction, feed, tablas del Dernel y valoración por Trilobytes/Alfa. Una vista reducida de la traza no equivale a la historia completa. Dos estados materialmente semejantes no son necesariamente equivalentes bajo contratos distintos. Cualquier futura política de reducción histórica debe preservar las relaciones necesarias para justificar identidades, conclusiones, valoración y posibles recuperaciones, con límites explícitos; el grafo simbólico de GCC no es el feed operativo de maGNUx. Distinguir factibilidad de una ruta, ejecución efectiva y satisfacción contractual.
**P:** contrastar diagnósticos y grafos con niveles de verbosidad, controles de fusión/purga y visibilidad de cabeceras; registrar coste y diferencias. Proponer pruebas de pérdida de información y reconstrucción en xGNUpeD.environment sin identificar todavía su mecanismo con el analizador. No adoptar opciones de depuración globales para Kbuild.

Fuente: [3.10 parcial, bloques 0044–0047](../../laboratorios/gentoo/aula-gcc/manual/03-10-analisis-estatico.md), invoke.texi 11773–12752. Revisión humana y cotejo HTML pendientes; no hay ensayos nuevos.

### GCC-N38 — Volcados internos, formatos evolutivos y límites de observación (3.10, 0048)

**D:** -fdump-analyzer-json produce una representación JSON comprimida de los componentes internos; su formato puede cambiar. -fdump-analyzer-state-purge anota qué estado se purgará en cada nodo. -fdump-analyzer-supergraph muestra los grafos de flujo de control en distintas etapas del análisis, con un conjunto de volcados sujeto a cambios. -fdump-analyzer-untracked emite advertencias internas para desarrolladores.
**H:** interés alto para la persistencia histórica de Reaction y el mapa administrativo del Dernel. Una representación interna de diagnóstico no debe confundirse con un contrato de intercambio estable ni con la historia operativa real. Como propuesta derivada, distinguir los esquemas persistentes versionados de las vistas de diagnóstico evolutivas, y registrar explícitamente qué información se pierde al reducir estados. Los datos no observados no son automáticamente recursos libres ni prueba de incumplimiento.
**P:** dentro de G04, comparar JSON y DOT generados para una unidad C de control y documentar versión, opciones, fase y campos disponibles. Antes de diseñar importadores, comprobar compatibilidad de formatos y conservación de relaciones; no tratar el JSON interno como API estable.

Fuente: [3.10, bloque 0048](../../laboratorios/gentoo/aula-gcc/manual/03-10-analisis-estatico.md), invoke.texi 12753–12778. Sección completa según la cola; revisión y cotejo HTML pendientes. No se han ejecutado ensayos.

### GCC-N39 — Identidad, ubicación y observabilidad bajo optimización (3.11, 0049–0050)

**D:** -g permite depurar código optimizado; variables declaradas pueden desaparecer, sentencias desplazarse o no ejecutarse. -Og puede mejorar la depuración respecto de no solicitar optimización. -fvar-tracking calcula ubicaciones de variables, y -fvar-tracking-assignments intenta preservar anotaciones durante las transformaciones. Las vistas de ubicación pueden distinguir puntos del programa sin instrucciones correspondientes; su exactitud depende de capacidades del ensamblador y de estimaciones del compilador.
**H:** interés alto para RAM semiótica y la relación ID–Action–Reaction. La identidad de una entidad, su ubicación física y su representación observable no son equivalentes. Los metadatos de depuración son una correspondencia parcial entre fuente y artefacto, no una prueba de ejecución ni de cumplimiento de contrato. No confundir el alcance de una observación con el de la autoridad ROOT o COMM.
**P:** comparar una unidad C con -g -O0, -g -Og y -g -O2; examinar ubicaciones, líneas y variables optimizadas mediante GDB y herramientas ELF/DWARF. Registrar versión, opciones y límites; no inferir de una sola vista la trayectoria real.

### GCC-N40 — Presupuesto y procedencia de la observabilidad (3.11, 0049–0051)

**D:** DWARF, BTF, CTF y otros formatos tienen capacidades y dependencias diferentes. -gprune-btf, los niveles de depuración, eliminación de símbolos/tipos y selección de estructuras reducen información; -gsplit-dwarf separa información, -gz la comprime según soporte, -fdebug-prefix-map transforma rutas y -grecord-gcc-switches registra determinadas opciones en DW_AT_producer.
**H:** para el diseño de xGNUpeD.environment conviene distinguir información suprimida de información comprimida, externalizada o nunca emitida. La observabilidad tiene costes y requiere procedencia; preservar identidad y relaciones necesarias para valoración, diagnóstico y posible recuperación no obliga a almacenar todo el estado. Una vista reducida no certifica que lo omitido carezca de significado contractual. No equiparar formatos de depuración con el formato de RAM semiótica.
**P:** comparar tamaños y contenido de secciones, conservar artefactos asociados y verificar consumidores compatibles; contrastar rutas remapeadas y opciones registradas con órdenes de construcción reales. Proponer pruebas de BTF solo cuando el objetivo y las herramientas lo permitan. No adoptar opciones globales para Kbuild sin validación.

Fuente: [3.11, bloques 0049–0051](../../laboratorios/gentoo/aula-gcc/manual/03-11-depuracion.md), invoke.texi 12779–13306. Sección completa según la cola; revisión y cotejo HTML pendientes. No se han ejecutado ensayos.

### GCC-N41 — Niveles de optimización y selección efectiva de pasadas (3.12, 0052)

**D:** GCC diferencia niveles de optimización por coste de compilación, tamaño, rendimiento y depuración. El conjunto efectivo depende del objetivo y de la configuración; -Q --help=optimizers permite consultar los indicadores. Con -O0 y -Og se omiten pasadas aunque determinados indicadores estén habilitados. -Ofast renuncia al cumplimiento estricto de estándares; -Oz puede aumentar las instrucciones ejecutadas para reducir bytes codificados.
**H:** para LinuxZ, distinguir configuración solicitada, indicador habilitado, pasada efectivamente ejecutada, transformación producida y prestación medida. No convertir un nivel de optimización en política universal de especialización; mayor rendimiento nominal no implica menor consumo ni cumplimiento contractual. La compatibilidad material y semántica debe verificarse por objetivo y carga.
**P:** extender G01 con una matriz de niveles y opciones, -Q --help=optimizers, volcados de pasadas y comparación de artefactos, tamaño, coste de compilación y rendimiento repetido en programas válidos. Contrastar las órdenes efectivas de Kbuild antes de proponer cambios.

### GCC-N42 — Identidad, equivalencia y vida útil bajo transformación (3.12, 0053–0055)

**D:** -finline-functions puede eliminar la emisión independiente de funciones static; -fipa-sra transforma parámetros y agregados. -fmerge-all-constants puede fusionar variables cuya identidad de ubicación debe ser distinta según C/C++, produciendo comportamiento no conforme. -fno-lifetime-dse controla optimizaciones relacionadas con vida útil de objetos C++. -fgcse y DSE eliminan redundancias y escrituras; -fdelete-null-pointer-checks depende de supuestos sobre acceso a dirección cero. -ffp-contract puede fusionar operaciones de coma flotante.
**H:** relevancia muy alta para la individuación contractual de Reaction: igualdad de valor, equivalencia computacional, identidad del objeto y significado contractual no son equivalentes. Preservar el identificador histórico no legitima reutilizar un puntero caducado. Una Action atómica no debe presumirse idéntica a una instrucción, llamada ni escritura material; si el contrato exige una observación intermedia, la implementación deberá hacerla observable con mecanismos válidos del lenguaje y del sistema. La optimización especulativa del compilador no es la valoración especulativa de un Token.
**P:** comparar símbolos, direcciones de objetos y representaciones de código en unidades controladas, y estudiar vida útil sin ejecutar comportamiento indefinido. Contrastar resultados numéricos con y sin contracción cuando proceda. No recomendar -fmerge-all-constants ni -Ofast indiscriminadamente.

### GCC-N43 — Presión de recursos, planificación y rematerialización (3.12, 0053–0055)

**D:** la evitación de bloqueos por store forwarding, la expansión de operaciones de cadena, la asignación IRA/LRA y la planificación de instrucciones dependen del objetivo, los registros disponibles, la presión y los costes estimados. LRA puede recalcular un valor en vez de cargar un pseudorregistro derramado; deshabilitar la compartición de ranuras de pila aumenta los marcos. La selección de instrucciones CRC depende del polinomio y soporte material.
**H:** interés alto para LinuxZ y xGNUpeD.environment: distinguir capacidad disponible de coste de utilización y de interferencia; una representación semiótica no exige un respaldo material inmutable. Recalcular y recuperar un dato no son necesariamente equivalentes en presencia de efectos externos o exigencias históricas. Las métricas de presión del compilador no equivalen a las tablas de asignación del Dernel.
**P:** contrastar ensamblador, tamaños de pila y costes bajo variantes controladas de objetivo y optimización; estudiar cuándo la transformación cambia la observabilidad. Registrar hardware, GCC y condiciones, sin extrapolar resultados de userland a Kbuild.

Fuente: [3.12 parcial, bloques 0052–0055](../../laboratorios/gentoo/aula-gcc/manual/03-12-optimizacion.md), invoke.texi 13307–14326. Revisión humana y cotejo HTML pendientes; no hay ensayos nuevos.

### GCC-N44 — Planificación, dependencias y presupuestos de recursos (3.12, 0056–0057)

**D:** las opciones de planificación distinguen pasadas anteriores y posteriores a la asignación de registros, presión de registros, ruta crítica, dependencias, frecuencia y movimientos especulativos. El manual declara experimental la planificación por superbloques, porque los modelos de CPU pueden ser insuficientes. -fconserve-stack intenta reducir uso de pila incluso a costa de velocidad; -fipa-pta puede aumentar excesivamente tiempo y memoria de compilación. -fsemantic-interposition distingue la posibilidad de sustituir símbolos de los supuestos de equivalencia de semántica y efectos.
**H:** interés alto para LinuxZ y xGNUpeD.environment. La planificación del compilador, la planificación de tareas del kernel y la negociación de operativas semióticas son problemas distintos. Ruta crítica y presión son referencias para estudiar continuidad y previsión, no una arquitectura de feed ni un criterio de autoridad. Una estimación del modelo no equivale a capacidad efectiva. La sustitución de una implementación requiere preservar sus obligaciones observables, no solo el nombre de la interfaz.
**P:** registrar objetivos, flags efectivos, dependencias y artefactos de planificación; comparar coste, tamaño y uso de pila en unidades de control. Estudiar interposición en un DSO de userland sin extrapolar sus garantías a la interfaz kernel–COMM.

### GCC-N45 — Parcheo en vivo y alcance de las dependencias (3.12, 0057–0058)

**D:** -flive-patching limita optimizaciones interprocedimentales para facilitar el parcheo en vivo. El manual define funciones afectadas por las optimizaciones que utilizan el cuerpo o información de otra función; sus llamadores y clones pueden requerir cambios coordinados. Los niveles inline-clone e inline-only-static deshabilitan grupos diferentes de indicadores. La opción no es compatible con -flto.
**H:** relevancia muy alta para la hélice de continuidad y la evolución de LinuxZ. Cambiar una unidad declarada puede requerir cambiar el conjunto de artefactos afectados por optimizaciones; el alcance de una actualización no se deduce únicamente de la identidad nominal de la función. Diferenciar dependencia de compilación, dependencia operativa y dependencia contractual. El soporte de compilación para parcheo no garantiza que un parche pueda aplicarse de forma segura, que los estados sean compatibles ni que Reaction permita revertirlo. ROOT permanece fuera de la garantía de rollback semiótico.
**P:** preparar unidades C con llamadas, clonación y expansión en línea; comparar ambos niveles de parcheo y las dependencias observables con volcados y símbolos. Investigar por separado las condiciones reales de livepatch de Linux, sincronización, consistencia y compatibilidad de estado antes de proponer políticas de actualización. No aplicar flags globales ni ejecutar parcheos en el sistema activo.

### GCC-N46 — Paralelismo, representación y observabilidad de estados (3.12, 0058–0059)

**D:** Graphite transforma representaciones y analiza dependencias; -floop-parallelize-all no verifica rentabilidad. -ftree-parallelize-loops admite número fijo de hilos en compilación o selección en ejecución mediante OMP_NUM_THREADS, según la documentación de esta versión. -ftree-scev-cprop puede sustituir el cálculo iterativo por el valor final; -fstore-merging combina escrituras. -ftrivial-auto-var-init distingue representación binaria de interpretación numérica, mantiene diagnósticos de falta de inicialización explícita y documenta excepciones.
**H:** relevancia muy alta para RAM semiótica. Posibilidad de paralelizar no implica rentabilidad, autorización ni capacidad disponible. La igualdad del resultado final no acredita que se hayan materializado estados intermedios; cualquier obligación de traza debe tener una implementación observable compatible con el lenguaje y sus optimizaciones. Inicializar físicamente un patrón no constituye por sí mismo un dato semánticamente válido ni una operativa autorizada. Distinguir memoria material inicializada, identidad concedida y contrato satisfecho.
**P:** comparar bucles secuenciales y paralelos, perfiles de CPU/memoria, volcados SSA y ensamblador; comprobar resultados válidos y registrar dependencias. Contrastar patrones de inicialización y diagnósticos con ejemplos seguros. No ejecutar comportamiento indefinido. La entrada de inicialización continúa en 0060.

Fuente: [3.12 parcial, bloques 0056–0059](../../laboratorios/gentoo/aula-gcc/manual/03-12-optimizacion.md), invoke.texi 14327–15283. Revisión humana y cotejo HTML pendientes; no hay ensayos nuevos.

### GCC-N47 — Coste previsto, observación y concurrencia (3.12, 0060–0061)

**D:** -fvect-cost-model distingue modelos de rentabilidad y comprobaciones en ejecución; -fprefetch-loop-arrays puede mejorar o empeorar código según su estructura. -fno-guess-branch-probability separa heurísticas del perfil y de probabilidades declaradas. -fstrict-aliasing y su extensión IPA restringen accesos según tipos, no según autoridad. -fallow-store-data-races permite introducir carreras en escrituras sin probar ausencia de acceso concurrente.
**H:** interés muy alto para LinuxZ y las tablas del Dernel. Diferenciar estimación, observación y garantía; una optimización rentable bajo una carga no garantiza rentabilidad bajo otra. La igualdad del valor escrito no equivale a ausencia de efectos concurrentes. Los límites de representación y acceso del lenguaje no son contratos semióticos, pero condicionan su implementación. No considerar -Ofast ni la introducción de carreras compatibles por defecto con la coexistencia de semioses.
**P:** contrastar modelos de vectorización y disposición del código en unidades de control; registrar comprobaciones de alineación, dependencias, perfiles y resultados repetidos. Estudiar concurrencia con programas válidos y mecanismos de sincronización, sin ejecutar casos de carrera deliberadamente indefinidos. Medir antes de proponer políticas de flags.

### GCC-N48 — LTO: composición, visibilidad y continuidad de artefactos (3.12, 0062–0063)

**D:** -flto agrega representaciones GIMPLE de objetos participantes y permite optimización interprocedimental entre unidades e incluso lenguajes distintos. El complemento del enlazador informa sobre símbolos accesibles desde fuera. El manual especifica reglas de combinación de flags, requisitos de coincidencia ABI, diagnósticos de tipos incompatibles, estricta compatibilidad de versión del bytecode, limitaciones de portabilidad entre anfitriones y dependencias de la cadena de herramientas. Los objetos fat permiten enlace LTO y convencional; los no fat requieren herramientas compatibles. El particionado y el LTO incremental permiten distintos compromisos de construcción y caché; el límite de entradas de caché es flexible.
**H:** relevancia muy alta para el acoplamiento ROOT–COMM y la hélice de continuidad. La unidad de fuente, de optimización, de enlace y de autorización pueden diferir. La composición técnica de representaciones no constituye integración contractual. La visibilidad para el optimizador no equivale a autorización de uso. La compatibilidad del código objeto final y la de sus representaciones intermedias deben evaluarse por separado. Una caché reutilizable de compilación no es evidencia histórica de una operativa consumida ni una reserva administrativa garantizada. No inferir que LTO permite integrar componentes arbitrarios o que el compilador verifica el cumplimiento de los contratos maGNUx.
**P:** ampliar G01 con dos unidades C y una biblioteca estática; comparar enlaces normales y LTO, fat/no fat, símbolos y secciones ELF, órdenes de compilación y enlace, versiones y plugin. Probar particiones y caché incremental solo con soporte comprobado, registrar tamaño, tiempo y corrección de resultados. La mezcla de lenguajes requiere toolchain y bibliotecas de ejecución correspondientes; no implica que Go o Rust participen automáticamente en GCC LTO. No trasladar flags a Kbuild sin verificar soporte, restricciones y efectos.

Fuente: [3.12 parcial, bloques 0060–0063](../../laboratorios/gentoo/aula-gcc/manual/03-12-optimizacion.md), invoke.texi 15284–16150. Revisión humana y cotejo HTML pendientes; no hay ensayos nuevos.

### GCC-N49 — Realimentación, representatividad y evidencia de ejecución (3.12, 0064–0066)

**D:** -fprofile-correction utiliza heurísticas para corregir incoherencias de contadores; -fprofile-partial-training evita aplicar realimentación a funciones no ejecutadas durante el entrenamiento. -fprofile-use exige perfiles previos y diagnostica incompatibilidades o ausencias. AutoFDO usa perfiles por muestreo; el manual incluye perf y create_gcov. -fbranch-probabilities vincula los recuentos con la estructura del código generado y exige coherencia de fuente y opciones.
**H:** relevancia muy alta para Alfa, Reaction y la continuidad. Distinguir evidencia recogida, muestra, estimación corregida y expectativa. Una ruta no observada no equivale a una ruta inexistente, ilegítima o prescindible; esto es especialmente importante cuando cambian hardware y cargas. Una corrección heurística no debe sustituir silenciosamente la evidencia original. La historia de ejecuciones anteriores puede orientar futuras decisiones, sin constituir garantía de suficiencia ni cumplimiento. No equiparar perfiles PGO con feed o valoración semiótica.
**P:** comparar compilaciones de control, PGO con entrenamiento representativo y parcial, y perfiles por muestreo si el hardware y herramientas lo permiten. Registrar fuente, versión, configuración, carga, procedencia de perfiles, cobertura y resultados. Conservar evidencia sin procesar separada de correcciones y valoraciones. No se han ejecutado ensayos.

### GCC-N50 — Garantías aritméticas y significado contractual del resultado (3.12, 0064–0065)

**D:** -fexcess-precision distingue precisión excedente y tipos semánticos; -ffast-math y -funsafe-math-optimizations permiten transformaciones que pueden apartarse de requisitos IEEE/ISO. Reasociación, recíprocos, signo de cero, infinitos, NaN, redondeo y excepciones tienen consecuencias específicas; -frounding-math y -fsignaling-nans se documentan como experimentales, sin garantía completa de inhibir optimizaciones pertinentes.
**H:** interés muy alto para Action, Reaction y valoración contractual. El valor esperado debe interpretarse bajo las reglas numéricas aplicables, incluidas tolerancias cuando procedan; no confundir equivalencia algebraica con equivalencia computacional. La precisión material adicional no implica por sí sola conformidad con un tipo o contrato. Una optimización que acelera una operación puede alterar obligaciones observables. No se propone imponer aritmética estricta universal ni elegir -Ofast de manera global.
**P:** contrastar resultados de unidades válidas con precisión excedente, redondeo y opciones matemáticas; comparar representaciones, excepciones y condiciones de ejecución. Definir controles y límites antes de evaluar rendimiento. No extrapolar a operaciones de kernel sin verificar restricciones de arquitectura y contexto.

### GCC-N51 — Materialización, granularidad y limpieza de recursos (3.12, 0066)

**D:** -fmalloc-dce puede eliminar asignaciones cuyo retorno solo se libera o compara con NULL según el nivel; -fmove-loop-stores cambia el momento de escrituras; -ffunction-sections/-fdata-sections y --gc-sections permiten cambios de disposición y eliminación durante enlace, con compromisos de tamaño y coste. -fsection-anchors comparte puntos de direccionamiento; -fzero-call-used-regs puede mitigar ciertas fugas a través de registros o ataques ROP.
**H:** relevancia muy alta para RAM semiótica. Una petición declarada en fuente no demuestra que haya existido una concesión material en ejecución; registrar la concesión del Host ID requiere observar el mecanismo real. La liberación de un recurso y el saneamiento de su contenido son operaciones distintas; conservar evidencia histórica tampoco requiere conservar datos sensibles residuales. La granularidad del enlazador y la granularidad de autoridad no son equivalentes. El saneamiento de determinados registros no constituye una garantía universal de confidencialidad.
**P:** comparar artefactos y trazas de asignaciones observables/no observables, secciones y símbolos, y efectos de opciones de saneamiento en unidades aisladas. Registrar costes y alcance. No modificar Kbuild ni ejecutar casos inválidos. Investigar separadamente mecanismos de liberación y aislamiento antes de diseñar el prototipo.

Fuente: [3.12, bloques 0064–0066](../../laboratorios/gentoo/aula-gcc/manual/03-12-optimizacion.md), invoke.texi 16151–16818. Sección completa según la cola; revisión humana y cotejo HTML pendientes. No se han ejecutado ensayos.

### GCC-N52 — Cobertura, reconstrucción y límites de observación (3.13, 0067–0068)

**D:** -fprofile-arcs instrumenta arcos fuera del árbol de expansión del grafo; -fcondition-coverage registra efectos independientes de términos booleanos; -fpath-coverage registra rutas primas y abandona la instrumentación de funciones cuyo número estimado de rutas supera el límite (250000 por defecto). El perfil se guarda en .gcda y las notas de cobertura en .gcno; la optimización modifica la correspondencia con el fuente. Se pueden seleccionar y excluir archivos.
**H:** interés muy alto para Reaction y el feed. Un contador agregado no conserva necesariamente el orden, la identidad de cada acontecimiento ni su relación contractual. Reconstruir recuentos a partir de una observación parcial no equivale a reconstruir la historia íntegra. La ausencia de registro puede indicar ausencia de instrumentación, no ausencia de actividad. La evidencia semiótica debe declarar alcance, método y límites de observación. No identificar la cobertura de GCC con la RAM semiótica.
**P:** comparar cobertura de arcos, condiciones y rutas en programas pequeños con controles de secuencia; registrar los archivos, versión, flags y exclusiones. Contrastar el coste de instrumentación y la pérdida de información, sin convertir la cobertura en garantía de corrección.

### GCC-N53 — Persistencia, atomicidad y reproducibilidad de la evidencia (3.13, 0067–0068)

**D:** -fprofile-info-section permite registrar punteros a información de perfiles en una sección para entornos freestanding sin depender de constructores/destructores o E/S de libc; se documenta un flujo serializable mediante gcov-tool merge-stream. -fprofile-update distingue single, atomic y prefer-atomic; la atomicidad es de mejor esfuerzo, depende del hardware/libatomic, y dos operaciones atómicas de 32 bits no garantizan una actualización indivisible de un contador de 64 bits. El fin de vida de hilos también condiciona la integridad. -fprofile-reproducible=parallel-runs sacrifica calidad de ciertos datos para reproducibilidad independiente del orden de transmisión.
**H:** relevancia muy alta para el demonio de coherencia e integridad y las tablas del Dernel. La integridad del mecanismo que genera evidencia no se deduce de la integridad de la operación observada. Distinguir atomicidad material, atomicidad de una actualización compuesta, coherencia de una instantánea y conclusión contractual. La persistencia debe tener un procedimiento de conclusión verificable y no depender exclusivamente de recursos cuya liberación administra. Un perfil reproducible no es necesariamente una historia reproducible ni fiel a cada evento. La propuesta no fija mecanismos de persistencia ni privilegios del demonio.
**P:** probar generación de perfiles en programas de control monohilo y multihilo con join, comprobar capacidad atómica efectiva y comparar datos por proceso, orden y condiciones. Investigar separadamente la modalidad freestanding antes de cualquier ensayo de arranque o kernel. Registrar avisos y costes; no aplicar flags globales.

### GCC-N54 — Detección, contención y continuidad ante fallos (3.13, 0068–0070)

**D:** ASan, KASAN, HWASAN, MemTag, TSan, LSan, UBSan y ShadowCallStack tienen ámbitos, requisitos y combinaciones diferentes. MemTag es probabilístico; ShadowCallStack requiere condiciones de ABI y soporte de ejecución. La comprobación de ciertos pares de punteros está deshabilitada por defecto en ejecución. -fsanitize-recover puede permitir que el programa siga ejecutándose y termine con éxito aunque se hayan emitido diagnósticos; exige soporte de compilador y biblioteca de ejecución. -fsanitize-trap puede prevalecer sobre recuperación y producir terminación fatal sin libubsan en los casos admitidos.
**H:** relevancia muy alta para xGNUpeD.environment y la continuidad ante excepciones. Distinguir detección, notificación, contención, continuación, restauración de estado y satisfacción contractual. Continuar tras un error no equivale a repararlo; un código de salida cero no acredita por sí solo el cumplimiento. La persistencia de un diagnóstico no garantiza rollback, especialmente de efectos externos. La selección de observadores debe respetar soporte material, ABI y competencia de ROOT; no confundir etiquetas hardware de memoria con Tokens semióticos.
**P:** contrastar instrumentación en unidades pequeñas aisladas, registrar versiones, combinaciones admitidas, diagnósticos, códigos de salida y coste. Estudiar KASAN y demás mecanismos del kernel por separado en un entorno desechable y autorizado, nunca en el sistema activo. No desactivar ASLR como política ni fijar flags de producción a partir de ejemplos.

Fuente: [3.13 parcial, bloques 0067–0070](../../laboratorios/gentoo/aula-gcc/manual/03-13-instrumentacion.md), invoke.texi 16819–17723. Revisión humana y cotejo HTML pendientes; no hay ensayos nuevos.

### GCC-N55 — Integridad de trayectoria y redundancia de comprobación (3.13, 0071)

**D:** -fcf-protection verifica destinos de transferencias de control según modos branch/return/full; check comprueba coherencia de valores en el enlace LTO. -fharden-compares y -fharden-conditional-branches verifican condiciones inversas en pruebas que sobreviven a GIMPLE. -fharden-control-flow-redundancy registra entradas a bloques mediante booleanos y verifica compatibilidad con el grafo de flujo de control en puntos de comprobación; los modos de excepción, retorno y noreturn determinan su alcance. -fhardened agrupa opciones de seguridad que pueden cambiar por versión y no sustituye opciones ya especificadas.
**H:** relevancia muy alta para el demonio de coherencia e integridad. Una trayectoria compatible con el grafo de control compilado no acredita satisfacción contractual: distinguir validez de la transferencia, coherencia de ruta, evidencia temporal y legitimidad semiótica. Una comprobación en un punto de salida no equivale a observación íntegra de cada transición. La redundancia de verificación puede ser útil si las comprobaciones tienen alcance y fallos diferenciados; no asumir independencia por duplicación. Estas ideas no fijan una arquitectura ni una política global de endurecimiento.
**P:** comparar código y volcados de unidades de control con opciones individuales y combinaciones admitidas; documentar alcance, exclusiones, coste, dependencias de arquitectura, versión y ABI. Examinar --help=hardened y las opciones efectivas antes de plantear cambios en Kbuild; no inferir soporte hardware CET solo por aceptación del indicador.

### GCC-N56 — Gobierno material, límites y saneamiento de pila (3.13, 0071–0072)

**D:** los protectores de pila consideran objetos realmente materializados; -fstack-check genera código que permite al sistema operativo o runtime observar la extensión, sin efectuar por sí mismo la comprobación. -fstack-clash-protection depende de soporte del objetivo y páginas de guarda. -fsplit-stack permite pilas discontinuas, con restricciones de interoperabilidad. Los modos strub tienen distintas condiciones de viabilidad; at-calls modifica interfaces, internal las preserva a cambio de eficiencia.
**H:** relevancia muy alta para ROOT–COMM y RAM semiótica. Distinguir declaración de límite, mecanismo de observación y autoridad que hace efectivo el límite. La discontinuidad de respaldo material no obliga a dividir una identidad semiótica, pero exige verificar dependencias. Liberación y saneamiento siguen siendo operaciones distintas; conservar evidencia no implica conservar el contenido residual. El modo de saneamiento puede afectar al contrato de interfaz, no solo al coste.
**P:** inspeccionar prólogos, marcos, secciones y compatibilidad de opciones en unidades de control; estudiar por separado las garantías del kernel y del runtime. Verificar soporte efectivo antes de usar strub o split-stack y no alterar el sistema activo.

### GCC-N57 — Puntos de anclaje, identidad de función y conclusión observada (3.13, 0072–0073)

**D:** -fvtable-verify construye estructuras de verificación antes de main con diferencias respecto a la inicialización de bibliotecas; sus registros de depuración se añaden a archivos existentes. -finstrument-functions introduce llamadas al entrar y salir incluso de funciones expandidas inline; la dirección del lugar de llamada no siempre está disponible. -finstrument-functions-once admite carreras en su implementación y garantiza llamadas emparejadas salvo que no se alcance la salida, con los límites por proceso/hilo del manual. -fpatchable-function-entry reserva NOP y registra puntos en __patchable_function_entries; depende de objetivo, arquitectura y permisos del segmento.
**H:** interés muy alto para xGNUpeD.environment, Action y Reaction. Un acontecimiento conceptual puede tener un punto de observación aunque no exista como llamada material independiente. Una entrada observada sin salida no demuestra por sí sola conclusión, fallo ni liberación; puede indicar operativa en curso, ausencia de observación o terminación anómala. Los puntos de instrumentación reservados son candidatos a estudiar como anclajes técnicos, no nodos semióticos constituidos ni autorización para modificar código. Registrar procedencia y fronteras de ejecución de logs acumulados; conservar la diferencia entre identidad de función, actividad contractual y soporte de instrumentación.
**P:** comparar funciones inline/noinline con instrumentación de entrada/salida en programas de control y exclusiones explícitas; inspeccionar ELF y secciones de puntos reservados sin realizar parcheos en ejecución. Estudiar terminaciones normales y registros incompletos sin confundirlos con pruebas de rollback. Verificar compatibilidad de la cadena de herramientas y coste.

Fuente: [3.13, bloques 0071–0073](../../laboratorios/gentoo/aula-gcc/manual/03-13-instrumentacion.md), invoke.texi 17724–18275. Sección completa según la cola; revisión humana y cotejo HTML pendientes. No se han ejecutado ensayos.

### GCC-N58 — Declaración, selección y dependencias de preprocesamiento (3.14, 0074–0075)

**D:** -D y -U se procesan en orden; -imacros y -include se procesan después, con todos los primeros antes de los segundos. -M/-MM y -MD/-MMD distinguen la generación de dependencias, su alcance y la compilación. -MG trata cabeceras ausentes como generadas y suprime el error correspondiente; -MP añade objetivos ficticios. El tipo de delimitador de #include no determina por sí solo si la cabecera figura con -MM.
**H:** interés muy alto para LinuxZ. El orden de interpretación de declaraciones puede alterar la configuración efectiva. Una dependencia declarada, registrada o anticipada no demuestra que exista el recurso ni que se haya incorporado al artefacto. Distinguir dependencia de fuente, de construcción y de operativa contractual. Las macros de GCC no equivalen a símbolos Kconfig ni a contratos de xGNUpeD.
**P:** extender G01/G02 con variaciones controladas de -D/-U/-imacros/-include y comparación de .i, .d, órdenes y objetos. Contrastar -M/-MM, -MD/-MMD y PCH, y verificar por separado existencia de cabeceras y selección de unidades Kbuild.

### GCC-N59 — Tokenización léxica, procedencia y presupuesto de observación (3.14, 0075–0077)

**D:** -fpreprocessed suprime operaciones de preprocesamiento; -fdirectives-only permite separar el tratamiento de directivas de la expansión de macros. -ftrack-macro-expansion ofrece tres niveles de seguimiento de ubicación, con pérdida de precisión o mayor consumo de memoria. -fmacro-prefix-map cambia rutas observables; -finput-charset y los conjuntos de ejecución distinguen codificaciones. -fpch-deps amplía las dependencias observadas de cabeceras precompiladas. -dM/-dD/-dN/-dI/-dU y -fdebug-cpp proporcionan vistas diferentes de macros, inclusiones y mapas de ubicación.
**H:** relevancia muy alta para el estudio de identidad y procedencia. El token léxico de CPP es una unidad de representación de código, no el Token ID–Action–Reaction de RAM semiótica. Sirve como referencia para investigar cómo una transformación conserva o reduce información sobre el origen. Identidades semióticas distintas no deberían colapsarse por compartir una ubicación observable. El nivel de detalle de la evidencia tiene un coste material; la reducción debe declarar sus pérdidas. Una ruta remapeada no equivale a ubicación original.
**P:** comparar salida preprocesada, mapas y diagnósticos con niveles 0/1/2 y los volcados pertinentes; medir memoria y registrar orden, versión, rutas y codificaciones. Comprobar qué datos desaparecen con cada vista. No inferir un formato de RAM semiótica de mecanismos léxicos.

### GCC-N60 — Interfaces intermediadas y separación de etapas (3.14, 0078)

**D:** -Wp elude la interpretación del controlador y utiliza una interfaz directa no documentada y cambiante; el manual aconseja evitarlo cuando sea posible. -Xpreprocessor transmite opciones específicas; -no-integrated-cpp separa preprocesamiento y compilación mediante dos invocaciones del frontal, y permite procesamiento adicional mediante -B o -wrapper.
**H:** interés alto para xGNUpeD.environment. Distinguir paso directo de información, mediación interpretativa y separación de etapas. El acceso a una interfaz técnica no otorga por sí solo competencia para alterar una operativa contractual. Una etapa separada puede facilitar la observación, sin garantizar estabilidad de interfaces ni equivalencia de todos los artefactos. No identificar al controlador GCC con xGNUpeD.
**P:** contrastar órdenes efectivas del controlador y salidas de preprocesamiento integrado/separado en unidades pequeñas; documentar versiones y alcance de interfaces, sin introducir opciones globales en Kbuild.

Fuente: [3.14, bloques 0074–0078](../../laboratorios/gentoo/aula-gcc/manual/03-14-preprocesador.md), invoke.texi 18276–18336 y cppopts.texi 1–636 en el punto de inclusión. Sección completa según la cola; revisión y cotejo HTML pendientes. No se han ejecutado ensayos.

### GCC-N61 — Enlace incremental y continuidad de representaciones (3.16, 0079)

**D:** -flinker-output distingue exec, dyn, pie, rel y nolto-rel. rel conserva y preoptimiza el código intermedio; con -ffat-lto-objects también produce código para un enlace posterior no LTO. nolto-rel fuerza generación de código y elimina la representación intermedia para optimizaciones posteriores. El enlace incremental mixto requiere GNU Binutils 2.44 o posterior según el manual; si algún objeto no permite LTO, el plugin advierte y adopta nolto-rel.
**H:** interés muy alto para LinuxZ y la hélice de continuidad. Un artefacto utilizable en el presente no conserva necesariamente las capacidades de transformación futuras de sus componentes. Distinguir continuidad de ejecución, continuidad de construcción y conservación de representaciones intermedias. La pérdida de capacidad de optimización posterior no equivale por sí sola a incumplimiento contractual. La decisión debe contrastarse con el alcance real de cada artefacto y la compatibilidad de herramientas.
**P:** comparar enlace parcial de unidades pequeñas LTO/no LTO, rel/nolto-rel, archivos .a y objetos fat/no fat; inspeccionar secciones ELF, símbolos, avisos y resultado. Verificar versión de Binutils y plugin antes de experimentar; no extrapolar a Kbuild.

### GCC-N62 — Autonomía, dependencias implícitas y compatibilidad de ejecución (3.16, 0079–0080)

**D:** -nostartfiles, -nodefaultlibs, -nolibc y -nostdlib excluyen componentes diferentes. El compilador puede seguir generando referencias a memcmp, memset, memcpy, memmove y subrutinas de libgcc. El manual distingue PIE dinámico, PIE estático y enlace estático; el orden de bibliotecas influye en la resolución de símbolos. Los modos de libgcc y las bibliotecas de sanitizadores y C++ permiten elegir enlaces estáticos o compartidos selectivamente. La propagación de excepciones entre bibliotecas exige condiciones específicas de soporte.
**H:** relevancia muy alta para el acoplamiento ROOT–COMM y xGNUpeD.environment. La exclusión de una biblioteca no elimina necesariamente la necesidad funcional que satisfacía. Diferenciar independencia de una implementación concreta, autonomía de construcción y autonomía operativa. Un binario estático no queda por ello fuera de la dependencia del kernel, ABI o recursos materiales. La relación técnica de enlace no otorga autoridad semiótica. Antes de plantear un entorno propio, identificar servicios de arranque, soporte de lenguaje y obligaciones de interfaz que siguen siendo necesarios.
**P:** registrar órdenes efectivas, símbolos indefinidos, segmentos, dependencias dinámicas y puntos de entrada de unidades C de control; comparar exclusiones de bibliotecas y modos de enlace soportados. Verificar proveedores alternativos de funciones necesarias en un entorno freestanding aislado, sin ejecutar binarios incompletos ni modificar el arranque activo.

### GCC-N63 — Disposición, exposición y resolución de símbolos (3.16, 0080–0081)

**D:** -e especifica el punto de entrada, -T selecciona un script del enlazador, -u fuerza la resolución de un símbolo mediante módulos de biblioteca, -rdynamic amplía la tabla dinámica de símbolos y -s elimina información de símbolos y reubicación según la descripción del manual. -Xlinker y -Wl transmiten argumentos al enlazador; ciertas opciones se pasan sin interpretación de GCC.
**H:** interés alto para el inventario de puntos de anclaje y la distinción entre identidad semiótica y ubicación material. La presencia o exportación de un símbolo no equivale a permiso de invocación ni a contrato vigente. Un punto de entrada material no constituye por sí mismo una autoridad. La disposición del binario y la información disponible para observarlo son dimensiones diferenciables. Un mapa de enlace describe la construcción, no las tablas administrativas de memoria semiótica del Dernel.
**P:** comparar mapas de enlace, símbolos y secciones con opciones admitidas; identificar qué información conserva el artefacto y qué evidencia externa se necesita. Contrastar scripts en programas de control sin modificar el kernel ni su cargador.

Fuente: [3.16, bloques 0079–0081](../../laboratorios/gentoo/aula-gcc/manual/03-16-enlace.md), invoke.texi 18363–18831. Sección completa según la cola; revisión y cotejo HTML pendientes. No se han ejecutado ensayos.

### GCC-N64 — Prioridad de búsqueda, procedencia y clasificación de recursos (3.17, 0082–0083)

**D:** -iquote, -I, -isystem y -idirafter configuran ámbitos y prioridades distintos. La búsqueda entre comillas incluye primero el directorio del archivo actual. La duplicación de un directorio de sistema mediante -I no altera su clasificación ni posición normal. -nostdinc excluye los directorios estándar de cabeceras; #embed no tiene directorios predeterminados.
**H:** interés alto para LinuxZ y /LoaD/. Existencia, localización, selección, procedencia y legitimidad contractual de un recurso son dimensiones diferentes. La prioridad de búsqueda no confiere autoridad semiótica; una sustitución de cabecera puede modificar la construcción sin modificar su nombre de inclusión. Conviene estudiar resolución determinista y registro del proveedor efectivo de cada recurso, sin equiparar el mecanismo de inclusión de GCC a /LoaD/ ni deducir su política de resolución.
**P:** comparar cabeceras homónimas en directorios controlados con -I/-iquote/-isystem/-idirafter, ambas formas de include y -nostdinc; registrar órdenes, salidas -E/-H y dependencias. Comprobar la resolución de #embed en una unidad compatible con la versión instalada. No sustituir cabeceras del sistema activo.

### GCC-N65 — Raíz lógica, cadena de herramientas y límites de aislamiento (3.17, 0083–0084)

**D:** --sysroot cambia la raíz lógica de búsqueda de cabeceras y bibliotecas; -isysroot afecta solo a las cabeceras salvo Darwin, y puede coexistir con --sysroot para separar ambas búsquedas. El soporte de bibliotecas depende del enlazador. -B selecciona prefijos de ejecutables y se traduce también en opciones de búsqueda de bibliotecas y cabeceras; existen rutas de reserva y reglas específicas para libgcc.a. -no-canonical-prefixes conserva determinadas formas de rutas. -iplugindir es una opción interna transmitida por el controlador.
**H:** interés muy alto para xGNUpeD.environment, /LoaD/ y coexistencia de semioses. Una raíz lógica de resolución de recursos no constituye aislamiento de ejecución ni una autoridad sobre el host. La independencia de un entorno de construcción exige contrastar la procedencia de herramientas, cabeceras y bibliotecas efectivamente seleccionadas, no solo el prefijo declarado. La equivalencia de dos rutas requiere identificar sus destinos y contexto de resolución; la identidad semiótica no debe reducirse a una cadena de ruta. No identificar sysroot con /boot/metal, /LoaD/ ni una VM.
**P:** preparar dos árboles de prueba no privilegiados, inspeccionar órdenes del controlador (-###), rutas de búsqueda (-print-search-dirs y -v), resolución de libgcc y archivos de cabecera; contrastar --sysroot, -isysroot y -B con herramientas conocidas y registrar cualquier resolución fuera del árbol esperado. Verificar soporte del enlazador y separar este ensayo de pruebas de aislamiento real con mecanismos del kernel. No alterar rutas de producción ni introducir flags globales.

Fuente: [3.17, bloques 0082–0084](../../laboratorios/gentoo/aula-gcc/manual/03-17-directorios.md), invoke.texi 18832–18940 y cppdiropts.texi 1–200 en su punto de inclusión. Sección completa según la cola; revisión y cotejo HTML pendientes. No se han ejecutado ensayos.

### GCC-N66 — Vida útil, reutilización y cierre de recursos (3.18, 0085–0087)

**D:** -fstack-reuse permite reutilizar almacenamiento de variables y temporales cuyos intervalos de vida no se solapan. -fexceptions, -fnon-call-exceptions y las tablas de desenrollado tienen alcances y requisitos distintos. -fdelete-dead-exceptions permite eliminar ciertas instrucciones. STB_GNU_UNIQUE puede impedir la descarga de DSO mediante dlclose. Los trampolines de heap no tienen garantizada su liberación correcta en la secuencia setjmp/asignación/longjmp descrita.
**H:** relevancia muy alta para RAM semiótica, Host ID y Reaction. Terminar una actividad, abandonar su ámbito, desenrollar la pila, descargar un módulo y liberar efectivamente sus recursos son hechos diferenciables. La ubicación reutilizada no acredita continuidad de identidad ni validez de referencias previas. Una transferencia de control a un estado anterior no garantiza restauración de recursos ni reversión de efectos. Las tablas de desenrollado no constituyen una historia contractual. No se propone sustituir el modelo de vida útil de C/C++ ni extender artificialmente referencias caducadas.
**P:** comparar artefactos de programas válidos con intervalos de vida no solapados, tablas de desenrollado y símbolos; estudiar cargas y descargas de bibliotecas en procesos aislados, registrando referencias y condiciones. Examinar los ejemplos de uso fuera de ámbito sin ejecutarlos. Verificar soporte y condiciones antes de experimentar con trampolines, sin habilitar memoria ejecutable como política global.

### GCC-N67 — Convenciones binarias, visibilidad y acoplamiento (3.18, 0085–0087)

**D:** -fpcc-struct-return/-freg-struct-return, -fshort-enums, -fshort-wchar, -fpack-struct y -fleading-underscore pueden producir incompatibilidad binaria. -fcommon altera resolución de definiciones tentativas. -fpic/-fPIC, -fpie/-fPIE, GOT y PLT condicionan reubicación y resolución de símbolos; -fno-plt cambia el mecanismo y momento de resolución. Las opciones de registro fijo, destruido o preservado por llamadas dependen de la arquitectura y convenciones de ejecución. -ftls-model tiene modelos y optimizaciones diferentes. El manual considera la visibilidad de símbolos parte del contrato de interfaz de la API; -fvisibility tiene excepciones y condiciones de interoperabilidad.
**H:** relevancia muy alta para LinuxZ y xGNUpeD.environment. La coincidencia del nombre o firma fuente de una función no garantiza que dos artefactos puedan intercambiar datos correctamente. Distinguir contrato de interfaz fuente, convenio binario y contrato semiótico operativo. Una identidad semiótica no exige ubicación inmutable; la resolución material debe mantenerse válida bajo las convenciones aplicables. Visibilidad de símbolos no equivale a permiso ni aislamiento de seguridad. Antes de diseñar el acoplamiento ROOT–COMM, inventariar interfaces y obligaciones ABI reales; no presuponer un convenio nuevo ni imponer flags globales.
**P:** comparar sizeof, alineación, offsets, símbolos, llamadas, reubicaciones y dependencias de unidades de control; estudiar bibliotecas PIC y visibilidad explícita. No ejecutar combinaciones ABI incompatibles. Registrar objetivo, versiones y flags efectivos, utilizando -frecord-gcc-switches cuando esté soportado y conservando órdenes externas: los comentarios de -fverbose-asm no constituyen formato estable para máquinas.

### GCC-N68 — Granularidad material, atomicidad y representación (3.18, 0088)

**D:** -fstrict-volatile-bitfields intenta accesos de la anchura del tipo y alineación natural, con excepciones que pueden producir varios accesos; la ABI determina el valor predeterminado. -fsync-libcalls controla el uso de funciones __sync fuera de línea para implementar __atomic. -fzero-init-padding-bits distingue garantías standard, unions y all, y se refiere a inicializadores de variables automáticas. Las reglas de desbordamiento de -ftrapv/-fwrapv y -fwrapv-pointer condicionan transformaciones (0085).
**H:** relevancia muy alta para ROOT, drivers y RAM semiótica. Distinguir granularidad lógica del dato, anchura del acceso físico, atomicidad y efectos sobre regiones adyacentes; una escritura de un campo no implica necesariamente un único acceso ni una operación atómica. La igualdad de miembros de un agregado no implica igualdad de toda su representación binaria; inicializar relleno no equivale a sanear el almacenamiento al liberarlo. Los contratos de ejecución deben contemplar las restricciones materiales que sean pertinentes, sin desplazar a COMM responsabilidades de acceso a periféricos que corresponden al kernel. No deducir una política universal para volatile ni MMIO.
**P:** inspeccionar código generado para campos de bits y agregados en RAM ordinaria, comprobar anchura, alineación y relleno mediante mecanismos válidos del lenguaje; contrastar soporte atómico efectivo y documentación de la arquitectura antes de estudiar drivers. No acceder a registros reales de periféricos ni ejecutar comportamientos indefinidos. Medir costes y registrar límites.

Fuente: [3.18, bloques 0085–0088](../../laboratorios/gentoo/aula-gcc/manual/03-18-generacion-codigo.md), invoke.texi 18941–19713. Sección completa según la cola; revisión y cotejo HTML pendientes. No se han ejecutado ensayos.

### GCC-N69 — Observación por etapas y ámbito de los identificadores (3.19, 0089–0091)

**D:** los números de pasada de los volcados reflejan el orden de registro en el gestor de pasadas, no necesariamente el de ejecución; pueden cambiar entre versiones. -fdump-passes indica pasadas activadas/desactivadas según las opciones actuales. Los volcados RTL, IPA y de árboles ofrecen vistas distintas; algunas opciones generan siempre archivos vacíos y otras ignoran detalles no aplicables. -fdump-ipa-clones documenta creación y eliminación de nodos, con identificadores únicos únicamente dentro de la unidad de compilación o del análisis de programa completo, posiblemente distintos entre fases.
**H:** relevancia muy alta para Reaction, feed y la continuidad. Un identificador debe interpretarse junto a su ámbito y vigencia; un orden de registro no equivale a una cronología efectiva. Distinguir identidad histórica de numeración interna reutilizable y distinguir estructura de dependencias de sucesión temporal. El análisis del grafo de clones puede orientar el estudio del alcance de actualizaciones, pero no acredita por sí solo sus efectos ni sus garantías operativas.
**P:** registrar versión, objetivo, órdenes, nombres de pasadas, identificadores y alcance; comparar volcados de unidades pequeñas bajo distintas opciones y, cuando proceda, LTO. Contrastar la presencia, contenido y orden de archivos sin inferir cronología solo de su numeración. No modificar el kernel activo.

### GCC-N70 — Evidencia, granularidad y procedencia de valoraciones (3.19, 0090–0091)

**D:** -fdump-statistics distingue contadores agregados por función o unidad y eventos detallados. -fopt-info distingue optimizaciones efectuadas, omitidas y notas; cada pasada selecciona información relevante. Solo un nombre de archivo de salida es admitido y puede sobrescribirse al compilar varias unidades. -fsave-optimization-record emite JSON comprimido experimental con metadatos de perfil medido o estimado, cadena de expansión en línea, ubicaciones, categorías y pasada emisora.
**H:** relevancia muy alta para Alfa, Trilobytes y el demonio de coherencia e integridad. Una evidencia requiere procedencia, ámbito, naturaleza (observada o inferida) y reglas de conservación. No equiparar mensajes del compilador con historia de ejecución de un programa ni con Reaction. El formato interno experimental no debe convertirse sin contraste en un contrato persistente de intercambio. Una valoración puede considerar una estimación, pero esta no debe perder su condición de estimación al persistirse.
**P:** comparar informes de optimización textuales y JSON con perfiles disponibles/no disponibles, contabilizar alcance y coste, conservar salidas por unidad y evitar sobrescrituras; contrastar metadatos y esquema efectivo de la versión. No asumir cobertura exhaustiva de todas las optimizaciones ni fijar aún un esquema de RAM semiótica.

### GCC-N71 — Comprobación de coherencia, reproducibilidad y coste de observar (3.19, 0092)

**D:** -fchecking activa comprobaciones internas y su nivel 2 puede afectar a la generación de código. -fcompare-debug realiza dos compilaciones y compara el RTL final, por defecto conmutando la información de depuración; la segunda conserva salidas separadas. -fdump-noaddr y -fdump-unnumbered permiten reducir diferencias de representación; -frandom-seed controla determinados nombres y marcas; -save-temps conserva intermedios. -time registra tiempo de CPU de usuario y sistema por subproceso, no tiempo de pared. Las opciones de habilitar/deshabilitar pasadas están destinadas a depurar GCC, no a establecer una política ordinaria de optimización.
**H:** relevancia muy alta para el laboratorio Gentoo y la hélice de continuidad. La comprobación de coherencia puede modificar el proceso observado: distinguir coste de la actividad, coste de observarla y efecto de instrumentarla. Normalizar representaciones facilita compararlas, pero exige conservar el original y declarar lo descartado; la igualdad del RTL final no prueba igualdad binaria o equivalencia contractual universal. La reproducibilidad depende de condiciones y procedencia, no de una semilla aislada.
**P:** ampliar G01/G04 con compilaciones de control, -fcompare-debug, -save-temps y comparación de artefactos; registrar tiempo CPU y tiempo de pared por separado, versiones y opciones efectivas. Conservar originales y normalizaciones separadas. Reservar la modificación explícita de pasadas a pruebas aisladas de depuración de GCC, no Kbuild.

Fuente: [3.19 parcial, bloques 0089–0092](../../laboratorios/gentoo/aula-gcc/manual/03-19-desarrolladores.md), invoke.texi 19714–20840. Revisión humana y cotejo HTML pendientes; no se han ejecutado ensayos.

### GCC-N72 — Presupuesto acotado y coste de infraestructura (3.19, 0093)

**D:** -ftime-report informa del tiempo de las pasadas; -ftime-report-details separa el tiempo de infraestructura. La representación SARIF/JSON puede cambiar y sus valores pueden diferir de stderr debido al punto de emisión. -fmem-report y sus variantes informan de asignación permanente de memoria, no de todo el consumo del proceso. -fstack-usage distingue static, dynamic bounded y dynamic sin cota de compilación; en este último caso la cifra solo representa la parte acotada. Los informes LTO son dependientes de versión.
**H:** relevancia muy alta para el Dernel, Alfa y las tablas de asignación. Distinguir consumo conocido, cota superior válida bajo condiciones y componente no acotado por el mecanismo de análisis. Una cifra parcial no representa capacidad total ni autoriza a tratar lo no cuantificado como cero. El coste de infraestructura debe distinguirse del coste de la actividad. El uso de pila por función no constituye una cota global del proceso, ni del grafo de llamadas, ni de la RAM semiótica.
**P:** extender G01/G04 con -ftime-report, -ftime-report-details, -fmem-report y -fstack-usage en unidades pequeñas válidas; registrar calificadores, alcance, objetivo, versión y condiciones; contrastar tiempo CPU/elapsed y pico de memoria mediante medidas independientes. No sumar cifras de pila sin analizar llamadas, recursión y concurrencia. No fijar una política de reservas a partir de estos informes.

### GCC-N73 — Base de compatibilidad y perfil efectivo de construcción (3.19, 0093–0094)

**D:** -fmultiflags permite seleccionar TFLAGS mediante specs por multilib, construyendo bibliotecas para bases portables aun cuando el compilador tenga valores predeterminados más exigentes; el controlador descarta el indicador tras procesar su self spec. Las opciones -print-multi-*, -print-file-name, -print-prog-name, -print-search-dirs, -print-sysroot, -dumpmachine, -dumpversion, -dumpfullversion y -dumpspecs permiten consultar aspectos diferentes de la configuración. Las consultas de biblioteca y programa no constituyen una compilación o enlace efectivo.
**H:** relevancia muy alta para LinuxZ, /LoaD/ y la coexistencia de semioses. Diferenciar base de compatibilidad de las dependencias, perfil de construcción de la aplicación y capacidades efectivamente disponibles al ejecutar. Una especialización del compilador no implica que deba especializarse toda la infraestructura de bibliotecas. El mecanismo multilib es una referencia técnica, no el modelo distributivo de xGNUpeD ni una prueba de aislamiento o autoridad. Distinguir proveedor que se seleccionaría del proveedor efectivamente utilizado.
**P:** inventariar el GCC de Gentoo con consultas no modificadoras de versión completa, objetivo, specs, multilib, rutas y biblioteca de soporte; contrastarlas con órdenes y artefactos reales de unidades de control. Estudiar -fmultiflags solo en una construcción aislada del compilador cuando proceda, sin reconstruir la toolchain de producción.

### GCC-N74 — Parámetros de heurística y estabilidad contractual (3.19, 0093–0094)

**D:** -fprofile-report informa de coherencia del perfil estimado y efectos de pasadas. Los contadores de depuración delimitan intervalos de invocaciones. --param permite ajustar límites y heurísticas internos; sus nombres y significados pueden cambiar sin aviso, y el manual desaconseja depender de sus ajustes para compilar correctamente.
**H:** interés muy alto para Alfa y la hélice de continuidad. Distinguir parámetro de ajuste, regla de corrección y obligación contractual. Una interfaz uniforme de configuración no garantiza estabilidad del significado de sus parámetros. Una evaluación de insuficiencia debe indicar versión, ámbito, supuestos y naturaleza de la medida; no elevar umbrales heurísticos de GCC a contratos operativos de maGNUx.
**P:** inventariar parámetros y soporte de la versión instalada, contrastar variantes aisladas de compilación con controles de corrección y medir efectos; no trasladar --param ni contadores de depuración a flags globales de Portage o Kbuild. No ejecutar pruebas sobre el kernel activo.

Fuente: [3.19, bloques 0093–0094](../../laboratorios/gentoo/aula-gcc/manual/03-19-desarrolladores.md), invoke.texi 20841–21144. Sección completa según la cola; revisión y cotejo HTML pendientes. No se han ejecutado ensayos.

### GCC-N75 — Arquitectura habilitada, ajuste y selección efectiva de capacidades (3.20, 0095–0098)

**D:** en AArch64, -march determina instrucciones que pueden emitirse; -mtune ajusta rendimiento y -mcpu combina ambos, con precedencia de las opciones específicas. Los modificadores pueden implicar otros y el último contradictorio prevalece. Algunas extensiones solo habilitan instrucciones en el ensamblador. -moutline-atomics selecciona auxiliares con LSE o carga/almacenamiento exclusivos en ejecución para la ISA base compatible. -msve-vector-bits=scalable permite código independiente de longitud vectorial. Los mecanismos para erratas Cortex-A53 se aplican en fases distintas: generación de código y enlace.
**H:** relevancia muy alta para LinuxZ. Distinguir capacidad física detectada, capacidad reconocida por herramientas, autorización para emitir instrucciones, selección efectiva en ejecución y coste observado. La especialización por ISA no equivale al ajuste de rendimiento ni al recorte del corpus legítimo del kernel. Una alternativa compatible seleccionada en ejecución puede ser preferible a una especialización irreversible de todo el binario; no constituye por sí misma mediación semiótica. No deducir que aceptar un indicador habilita el hardware ni que una extensión declarada ha sido utilizada.
**P:** contrastar en compilación cruzada AArch64, si la toolchain está disponible, unidades de control con -march/-mtune/-mcpu y sus modificadores, inspeccionar macros, órdenes y ensamblador; comprobar dependencias de extensiones y auxiliares LSE. Ejecutar solo en hardware o emulación compatibles e identificar las limitaciones de esta última. No aplicar flags AArch64 al portátil x86 ni modificar Kbuild.

### GCC-N76 — Recurso material, convenciones y estado operativo del dispositivo (3.20, 0098–0099)

**D:** Epiphany permite limitar el banco de registros, ajustar desplazamientos de pila y modos de FPU; ciertos cambios afectan a la ABI y ciertas aproximaciones pueden alterar resultados. AMD GCN distingue objetivos GPU concretos y familias genéricas, con niveles de soporte experimental. -mgang-private-size reserva LDS; los modos SRAM-ECC y XNACK del código deben corresponder al modo del dispositivo, y algunos pueden configurarse por proceso.
**H:** relevancia muy alta para ROOT, Alfa y xGNUpeD.environment. La identidad del dispositivo, su conjunto de capacidades, su estado de configuración y las convenciones del artefacto son dimensiones diferentes. La disponibilidad de instrucciones matriciales o vectoriales no acredita disponibilidad de NPU, ni que pueda arrancarse seL4 en una GPU/NPU. Una reserva de memoria local de acelerador no equivale a RAM semiótica. La coexistencia de semioses exige verificar modos compatibles y recursos realmente concedidos.
**P:** inventariar capacidades y modos mediante interfaces documentadas del kernel y herramientas de cada arquitectura; comparar compilación genérica/específica de GPU solo con soporte comprobado. Registrar arquitectura objetivo, toolchain, runtime y condiciones de dispositivo; distinguir compilación, carga y ejecución correctas. No cambiar firmware, controladores ni modos de dispositivo del sistema activo.

### GCC-N77 — Especificidad de interfaz, contexto y responsabilidades por fase (3.20, 0099–0102)

**D:** ARC permite seleccionar extensiones de multiplicadores, FPU, bancos de registros, anchura del contador de bucles y registros salvados automáticamente en interrupciones; ciertas opciones se transmiten al ensamblador o enlazador y otras cambian generación de código o macros. -mvolatile-cache distingue accesos cacheados y elusión de caché en ARC. ARM distingue ABI soft, softfp y hard; las dos últimas pueden usar instrucciones hardware, pero softfp conserva las convenciones soft-float y hard utiliza convenciones de FPU. Las extensiones ARM se procesan en orden y las negativas deshabilitan dependencias.
**H:** relevancia muy alta para el acoplamiento ROOT–COMM. La utilización de una capacidad material no determina por sí sola el convenio de intercambio entre componentes. El contexto preservado en una interrupción depende del procesador y de la configuración, y no constituye una historia semiótica ni una garantía de recuperación. El significado de un modificador puede depender de la arquitectura. El inventario LinuxZ debe distinguir competencia del kernel, configuración de herramientas, interfaz binaria y contrato operativo.
**P:** preparar atlas por arquitectura de opciones, fase, dependencias, ABI, macros, restricciones, documentación y evidencia; ensayar únicamente en toolchains y objetivos compatibles, inspeccionando artefactos sin ejecutar combinaciones incompatibles. Estudiar preservación de contexto e interrupciones con documentación del kernel y arquitectura antes de formular anclajes ROOT–COMM. No extrapolar la semántica de volatile/caché de ARC a otras arquitecturas ni modificar dispositivos reales.

Fuente: [3.20 parcial, bloques 0095–0102](../../laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md), invoke.texi 21145–23395. AArch64, Adapteva Epiphany, AMD GCN y ARC completos según esta secuencia; ARM parcial. Revisión humana y cotejo HTML pendientes; no se han ejecutado ensayos.

### GCC-N78 — Capacidades declaradas y condiciones de activación (3.20, 0103–0106)

**D:** en ARM las extensiones dependen de la CPU y de -march/-mcpu; -mfpu y -mfloat-abi condicionan la emisión efectiva de instrucciones. -mtune no altera el ajuste por los modificadores de extensión. -mpure-code excluye datos constantes de secciones de código bajo condiciones específicas. Las protecciones PACBTI pueden utilizar el espacio NOP arquitectónico para compatibilidad con hardware anterior; activar BTI en ejecución requiere que todo el código de la aplicación satisfaga al menos la condición de compilación descrita. Las erratas requieren mitigaciones específicas.
**H:** relevancia muy alta para LinuxZ y la continuidad. Una capacidad admitida por el compilador, presente en el hardware, emitida en el artefacto y activa en ejecución no son la misma cosa. La compatibilidad con generaciones anteriores puede coexistir con garantías adicionales condicionadas a hardware y configuración. La garantía de un conjunto de componentes puede depender de condiciones compartidas de todos ellos, no únicamente de las del componente principal. No equiparar PACBTI con contratos semióticos.
**P:** contrastar en toolchains ARM disponibles las macros, instrucciones, atributos ELF, opciones de arquitectura y de coma flotante; examinar requisitos de las protecciones sin ejecutar código incompatible. Registrar condiciones de activación y alcance; no modificar Kbuild ni el sistema activo.

### GCC-N79 — Soporte integral, identidad y presupuestos de dispositivos (3.20, 0106–0109)

**D:** -mmcu identifica una ISA o un dispositivo AVR; el soporte integral requiere specs, código de arranque, cabecera y biblioteca del dispositivo; GCC proporciona los specs, mientras que los otros elementos proceden de AVR-LibC o atpack. El catálogo generado avr-mmcu.texi distingue 17 familias, memoria de programa, RAM y bancos de registros; avr1 solo se admite para ensamblador. -nodevicespecs transfiere al usuario la responsabilidad de proporcionar opciones apropiadas a los subprocesos. -nodevicelib omite una biblioteca que contiene funciones esenciales de arranque desde AVR-LibC v2.3. -mno-call-main presupone que main no retorna; -mno-interrupts no admite interrupciones hardware; -mint8 reduce tamaño pero no cumple el estándar C.
**H:** interés muy alto para el inventario de compatibilidad de LinuxZ y /LoaD/. Reconocer la identidad de un dispositivo no equivale a disponer de todo lo necesario para operarlo. Una reducción de dependencias o de código puede trasladar responsabilidades o eliminar garantías funcionales; debe evaluarse frente al contrato requerido. El catálogo de arquitecturas y dispositivos es evidencia de soporte declarado del compilador, no prueba de ejecución ni de idoneidad para maGNUx. No inferir que AVR deba alojar xGNUpeD o Alfa.
**P:** preparar inventario de toolchain cruzada, familias ISA, dispositivos y procedencia/versiones de sus elementos de soporte; comprobar artefactos y mapas de enlace en entornos aislados si se dispone de herramientas. No aplicar opciones AVR al host ni modificar firmware. Preservar el carácter generado y la procedencia del catálogo.

### GCC-N80 — Contexto de direccionamiento, invariantes y responsabilidad de arranque (3.20, 0109–0110)

**D:** en AVR la relajación de saltos ocurre en enlace, por lo que ensamblador y ejecutable pueden diferir. EIND amplía el direccionamiento de código indirecto; el compilador presupone que su valor no cambia y no lo guarda/restaura en prólogos o epílogos. El enlazador genera stubs bajo condiciones documentadas. RAMP permite formar direcciones más anchas en dispositivos compatibles, con reglas de inicialización, preservación y restauración; GCC no admite RAM superior a 64 KiB para AVR según el manual. Las macros de arquitectura y dispositivo dependen de -mmcu y algunas no se definen cuando solo se selecciona una ISA.
**H:** relevancia alta para ROOT–COMM y RAM semiótica. Una dirección puede requerir un contexto de interpretación material que no está íntegramente contenido en el valor del puntero. Distinguir identidad lógica, representación de referencia, resolución efectiva, y condiciones que deben permanecer invariantes. Conservar un registro de contexto no implica preservar la historia de la operativa. El código de arranque puede establecer precondiciones que el compilador presupone pero no garantiza por sí solo. No identificar EIND, RAMP o stubs con Tokens ni con el demonio de coherencia e integridad.
**P:** inspeccionar ejemplos originales y artefactos de control AVR, con toolchain adecuada, macros, mapas de enlace, secciones y stubs; contrastar responsabilidades del compilador, enlazador y runtime. No ejecutar ejemplos de direcciones no simbólicas no admitidas ni alterar registros o firmware reales.

Fuente: [3.20 parcial, bloques 0103–0110](../../laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md), invoke.texi 23396–24664, inclusión avr-mmcu.texi 1–83. ARM completo, AVR parcial. Revisión humana y cotejo HTML pendientes; no se han ejecutado ensayos.

### GCC-N81 — Identificación, revisión de silicio y responsabilidades de soporte (3.20, 0111–0114)

**D:** las macros AVR describen características deducidas del objetivo y de opciones de compilación; determinadas opciones internas comunican specs y compilador y no son ajustes de optimización. Blackfin permite seleccionar revisión de silicio y soluciones para erratas; admite bibliotecas compartidas basadas en ID en un entorno sin gestión de memoria virtual, con condiciones de enlace y modelos de ejecución multinúcleo. CRIS distingue comprobaciones de alineación atómica de llamadas de biblioteca; C-SKY distingue opciones que afectan a la ABI y a la posibilidad de depuración y backtrace.
**H:** interés muy alto para Host ID, LinuxZ y xGNUpeD.environment. La identidad de modelo no determina por sí sola la revisión de silicio, capacidades efectivas, mitigaciones necesarias ni soporte de ejecución. Una referencia por ID puede ser un mecanismo técnico de resolución, sin semántica contractual. Omitir mecanismos de soporte traslada responsabilidades y puede invalidar garantías de observación; no equiparar IDs de bibliotecas Blackfin a Tokens ni extrapolar su modelo de memoria al host.
**P:** extender el inventario de capacidades con revisión, opciones efectivas, requisitos de biblioteca, runtime y arranque, y distinción entre simulación y hardware; contrastar macros y artefactos de control mediante toolchains adecuadas. No modificar firmware o kernel activo.

### GCC-N82 — Composición de entornos, ABI y precisión diagnóstica (3.20, 0114–0117)

**D:** Cygwin/MinGW distingue macros de preprocesador, selección de CRT, objeto de arranque, subsistema PE y enlace; cambiar CRT puede requerir reconstruir la CRT completa. Darwin distingue objetos de arquitectura única y composición de objetos fat por herramientas de Apple, y modos específicos de construcción del kernel. DEC Alpha distingue niveles de precisión de trampa por programa, función e instrucción; la asistencia por software puede facilitar la localización, sin garantizar recuperación. El acceso a datos y los modelos de memoria imponen límites de representación.
**H:** relevancia muy alta para /LoaD/, Reaction y el demonio de coherencia e integridad. La identificación de una plataforma mediante macros no demuestra que su runtime, ABI y recursos estén constituidos. El nivel de resolución diagnóstica no equivale a capacidad de restaurar estados, ni identificar una instrucción equivale a determinar qué Action contractual estaba en curso. La precisión requerida para observar un fallo y la requerida para recuperarse de él pueden ser diferentes. No identificar objetos fat con semioses simultáneas ni DEC Alpha con el agente Alfa.
**P:** registrar diferencias de objetos, convenciones y entornos de soporte mediante inspección de artefactos cruzados; estudiar excepciones y diagnóstico en unidades de control válidas, sin provocar fallos del kernel. Documentar alcance y coste de la evidencia.

### GCC-N83 — eBPF, perfiles de ejecución y atomicidad material (3.20, 0117–0118)

**D:** el backend eBPF distingue versiones ISA v1–v4, límites de marco dependientes del kernel, operaciones atómicas y CO-RE con BTF. El compilador advierte que versiones ISA nuevas pueden no ser admitidas por todos los kernels; superar el umbral de expansión de memops puede causar error porque BPF no admite llamadas a bibliotecas convencionales. GNU/Linux distingue glibc, uClibc, musl y Bionic, y efectos separados de compilación/enlace de -mandroid. En HPPA el soporte atómico mediante libcalls con bloqueo no hace atómicos los almacenamientos ordinarios respecto a esas operaciones.
**H:** relevancia muy alta para el atlas ROOT–COMM y xGNUpeD.environment. eBPF es candidato técnico de observación y acoplamiento bajo condiciones de soporte y permisos del kernel, no una capa de autoridad autónoma; CO-RE no garantiza universalidad de ejecución, suficiencia del verificador ni autorización. Una familia de kernel puede sostener entornos de runtime diferenciados, pero su coexistencia requiere compatibilidad efectiva de interfaces y recursos. Distinguir atomicidad material, garantías de sincronización y unidad Action; el comportamiento atómico depende de los participantes y mecanismos compatibles.
**P:** inventariar configuración BPF/BTF, versiones ISA, límites, capacidades y permisos del host Gentoo sin cambiar su configuración; diseñar pruebas de compilación e inspección de BPF aisladas, registrar resultado del verificador cuando sea posible y autorizado. Comparar perfiles de bibliotecas y ABI mediante artefactos de control; no habilitar flags globales, cargar programas privilegiados ni modificar el kernel activo. No extrapolar mecanismos atómicos de HPPA a otras arquitecturas.

Fuente: [3.20 parcial, bloques 0111–0118](../../laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md), invoke.texi 24665–27025. Revisión humana y cotejo HTML pendientes; no se han ejecutado ensayos.

### GCC-N84 — Parámetros efectivos, restricciones y especulación material (3.20, 0119–0120)

**D:** en HPPA las opciones -mgnu-ld y -mhp-ld modifican los parámetros transmitidos, no el ejecutable del enlazador elegido; -munix modifica interfaces, predefiniciones, arranque y comportamiento de biblioteca; -static puede producir un binario dinámico por una dependencia de HP-UX. IA-64 documenta planificación especulativa de datos/control y comprobaciones correspondientes; distingue prioridades de planificación y límites estrictos mediante -msched-max-memory-insns y -msched-max-memory-insns-hard-limit. Los registros fijos quedan fuera del asignador.
**H:** relevancia muy alta para trazabilidad de LinuxZ y tablas de asignación. Distinguir herramienta efectiva, parámetros y artefacto resultante, así como una preferencia de planificación de una restricción efectiva. Una dependencia puede obligar a un resultado distinto del que sugiere el nombre de una opción. Especulación microarquitectónica/compilador y comprobación posterior constituyen un antecedente técnico, no equivalencia con la expectativa contractual de Reaction. Un límite de agrupación de instrucciones no es un presupuesto ADMIN.
**P:** registrar órdenes, ejecutables, opciones normalizadas, símbolos y dependencias de artefactos de control; comparar preferencias y restricciones solo en toolchains que las admitan. No cambiar el kernel ni aplicar opciones HPPA/IA-64 al host.

### GCC-N85 — Canonización de opciones, interoperabilidad y evidencia de flujo (3.20, 0121–0122)

**D:** LoongArch documenta la derivación ordenada por el controlador de -msimd a partir de -mlasx/-mlsx y sus formas negativas, con dependencias entre extensiones. -mexplicit-relocs y -mrelax dependen de capacidades del ensamblador; el acceso directo a símbolos externos se restringe a entornos sin enlace dinámico. -mannotate-tablejump produce una sección que correlaciona una instrucción y su tabla de saltos, utilizada por objtool del kernel Linux para analizar el flujo de control. M32C utiliza pseudorregistros basados en memoria, con coste y acuerdo de compilación entre módulos; M32R distingue modelos de alcance, secciones y umbrales.
**H:** relevancia muy alta para xGNUpeD.environment y el demonio de coherencia e integridad. Una solicitud puede sufrir normalización y resolución de dependencias antes de convertirse en configuración efectiva. La evidencia añadida deliberadamente para otra herramienta puede permitir relacionar objetos que no se explican por sí solos; la anotación estática no acredita ejecución real, cumplimiento contractual ni historial de Reaction. La memoria puede respaldar una abstracción de recurso sin adquirir por ello nueva autoridad o identidad semiótica.
**P:** inspeccionar secuencias de opciones y estados efectivos, reubicaciones, secciones y anotaciones mediante toolchain LoongArch disponible; contrastar el consumo real de anotaciones por objtool en un árbol Linux apropiado y aislado. No afirmar soporte de la arquitectura en el host ni modificar Kbuild sin evidencia.

### GCC-N86 — Compatibilidad por fase, arranque y capacidad de resolución (3.20, 0123–0126)

**D:** M680x0/ColdFire exige coherencia entre arquitectura y CPU, y distingue emulación, convenciones de llamada, alineación y tamaño de GOT/TLS. MicroBlaze selecciona archivos de arranque distintos para ejecutable, depuración, carga por bootloader y aplicaciones sin vectores. MIPS distingue compatibilidad de código comprimido/no comprimido, variantes o32 FPXX/FP64A, restricciones de GOT y ABI de objetos reubicables frente a ABI del ejecutable; -mno-float afirma ausencia de operaciones y puede seleccionar bibliotecas sin soporte de coma flotante. Las codificaciones NaN heredada/IEEE 754-2008 atribuyen sentidos inversos a un bit del significando final.
**H:** relevancia muy alta para /LoaD/, continuidad y RAM semiótica. Compatibilidad de una referencia, del enlace y del ejecutable son condiciones distintas; admitir dos combinaciones por separado no garantiza admitir su composición. El arranque establece responsabilidades de transferencia de control que no pueden inferirse solo del nombre de la aplicación. La misma representación binaria puede tener interpretación diferente bajo convenciones incompatibles; distinguir significado convencional de legitimidad contractual. Un presupuesto o una afirmación de ausencia de uso no demuestra que la operativa real los respete. No identificar GOT, pseudorregistros o representaciones NaN con Tokens.
**P:** preparar matriz de versiones, ISA, convenciones de llamada, objetos y bibliotecas de control; inspeccionar símbolos, reubicaciones, arranque y metadatos de artefactos sin ejecutar combinaciones incompatibles. Contrastar el soporte de hardware y emulación y documentar las condiciones de cada prueba. No alterar firmware ni kernel activo.

Fuente: [3.20 parcial, bloques 0119–0126](../../laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md), invoke.texi 27026–29287. MIPS parcial. Revisión humana y cotejo HTML pendientes; no se han ejecutado ensayos.

### Recuperación de la evaluación experimental (30-11-2026; bloques 0127–0150)

Se reabre exclusivamente la lectura experimental de los mecanismos del manual para los laboratorios existentes. Se han consultado los 24 fragmentos de la rama de exportación, incluida la documentación generada de RISC-V, y sus puntos de aplicación; corte de la traducción [ad0b1d7](https://github.com/DeRootty/maGNUx/commit/ad0b1d7e7813c469dfdb5be3ebd815aebb1244a1). No es revisión bilingüe integral ni certificación de fidelidad de cada frase. H identifica preguntas contrastables de laboratorio, no nuevos postulados de maGNUx. No se altera el manifiesto, la arquitectura ni el manual; los laboratorios II–IV conservan su condición de reservados. El objetivo inicial Gentoo es amd64, por lo que las opciones de otros objetivos no deben trasladarse al host. E: sin nuevas evidencias experimentales.

### GCC-N87 — Direccionamiento, barreras y responsabilidades del sistema (3.20, 0127–0129)

**D:** MIPS: -mextern-sdata, -G y -mgpopt implican condiciones sobre la ubicación de datos definidos en otras unidades; -mexplicit-relocs depende de GAS. -mcode-readable restringe los accesos emitidos a secciones ejecutables; -mstrict-align puede ser necesario para un kernel que emula accesos desalineados. En R10000, -mfix-r10000 trata erratas de ll/sc según revisión; -mr10k-cache-barrier trata efectos de accesos especulativos abortados y presupone regiones cuya seguridad debe garantizar el kernel. -msynci puede no invalidar todas las cachés de instrucciones en SMP. -mrelax-pic-calls depende del ensamblador/enlazador y alcance del destino.

**H (pregunta experimental):** ¿Qué requisito corresponde a la generación de código, cuál al ensamblador/enlazador y cuál al sistema en ejecución? ¿Cómo cambia la evidencia al variar una sola opción?

**P:** Extender G01/G02 con inspección de órdenes, secciones, reubicaciones y desensamblado de objetos de control, si existe toolchain MIPS. Registrar revisión y condiciones uniprocesador/SMP. No provocar erratas, DMA, trampas o fallos de caché; no trasladar esas opciones a amd64.

**Fuentes Texinfo GCC 16.1.0:** [0127](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0127-03-20-invoke.texi) · [0128](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0128-03-20-invoke.texi) · [0129](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0129-03-20-invoke.texi). Revisión temática, sin resultado experimental.

### GCC-N88 — Selección de dispositivo y procedencia de datos de configuración (3.20, 0129–0131)

**D:** MN10300 ofrece -mreturn-pointer-on-d0 y -mno-crt0; MN10300 y Moxie documentan opciones de arranque/relajación. MSP430 -mmcu selecciona macro, ISA y script de enlace; devices.csv amplía la tabla incorporada y se busca por -I/-L, MSP430_GCC_INCLUDE_DIR y directorio de toolchain, por ese orden. Un directorio encontrado por la segunda o tercera vía se añade a rutas de cabeceras y bibliotecas. El manual diferencia código de multiplicación en línea y llamada de biblioteca, y contempla avisos de conflictos MCU. NDS32 ofrece selección de conjunto de registros, CPU, extensiones y modelos de código.

**H (pregunta experimental):** ¿Se puede reconstruir el resultado de una selección de dispositivo a partir de sus archivos de entrada y precedencias, sin confundir el nombre solicitado con las capacidades observadas?

**P:** En G01 usar únicamente un compilador cruzado disponible: conservar el catálogo y su hash, rutas, macros, -###, script y símbolos del objeto. Si se ensaya precedencia, usar directorios de prueba separados, sin sustituir el catálogo instalado. Reservar la parte de arranque a LFS como lectura comparativa, no receta del kernel.

**Fuentes Texinfo GCC 16.1.0:** [0129](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0129-03-20-invoke.texi) · [0130](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0130-03-20-invoke.texi) · [0131](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0131-03-20-invoke.texi). Revisión temática, sin resultado experimental.

### GCC-N89 — Descarga a aceleradores y frontera entre generación y ejecución (3.20, 0131–0132)

**D:** Nvidia PTX distingue arquitectura objetivo y versión ISA, pila nativa frente a pila explícita por warp (-msoft-stack), y ejecución uniforme SIMT (-muniform-simt). -mgomp activa ambas opciones y selecciona una variante multilib. El manual documenta condiciones de soporte de alloca y VLA para pila nativa. OpenRISC distingue división, multiplicación y coma flotante por software o hardware; PDP-11 distingue tamaños de int y convenciones.

**H (pregunta experimental):** ¿Qué artefacto corresponde al host, al objetivo y a la biblioteca? ¿Puede una opción transformar la selección de runtime sin acreditar ejecución en el dispositivo?

**P:** Reutilizar G-N09: inventariar objetivos y multilib, comparar órdenes y artefactos de usuario solamente si están disponibles. No ejecutar código PTX sin dispositivo y runtime apropiados; no identificar offload con NPU/IPU ni activar flags en el kernel.

**Fuentes Texinfo GCC 16.1.0:** [0131](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0131-03-20-invoke.texi) · [0132](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0132-03-20-invoke.texi). Revisión temática, sin resultado experimental.

### GCC-N90 — Arranque mínimo, bibliotecas y convenciones de llamada (3.20, 0132–0133)

**D:** Picolibc --crt0 selecciona variantes none/minimal/hosted/semihost; --oslib=semihost aporta servicios básicos para emulador/depurador. Sus variantes printf/scanf reducen prestaciones según configuración. En PRU, -minrt elimina soporte de inicializadores estáticos y constructores, pero el compilador aún puede generarlos; main debe ajustarse al arranque mínimo. -mabi=ti y -mabi=gnu difieren en punteros, retorno indirecto y campos de bits; ciertas construcciones provocan error con la implementación TI.

**H (pregunta experimental):** ¿Qué obligaciones pasan al código de inicio o a una biblioteca al cambiar el entorno de ejecución? ¿Qué evidencia distingue una reducción de tamaño de la supresión de una capacidad necesaria?

**P:** Para G01 y futura referencia LFS, inspeccionar símbolos indefinidos, entrada, secciones y bibliotecas de ejemplos aislados, verificando el runtime elegido. No confundir crt0 de aplicaciones con el arranque de Linux; no ejecutar firmware ni combinaciones ABI incompatibles.

**Fuentes Texinfo GCC 16.1.0:** [0132](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0132-03-20-invoke.texi) · [0133](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0133-03-20-invoke.texi). Revisión temática, sin resultado experimental.

### GCC-N91 — Resolución de ISA, perfil, CPU, ajuste y extensiones (3.20, 0133–0140)

**D:** RISC-V distingue -march, -mabi, -misa-spec, -mcpu y -mtune: el ejemplo rv64ifd permite distintas convenciones de llamada, sin cambiar necesariamente el conjunto F/D generado. -march=unset elimina la elección previa explícita; si no hay -march se usa -mcpu, y este no sustituye -march ni -mtune. GCC incorpora dependencias de extensiones definidas en las especificaciones. Los ficheros de extensiones/CPU/ajuste son catálogos de la edición; incluyen versiones, extensiones atómicas, privilegio y traducción de memoria (p. ej., smepmp, svadu y svade). -Os utiliza el ajuste de coste size sin sustituir la información de canalización.

**H (pregunta experimental):** ¿Qué parte de la selección se deduce, cuál se impone y cuál depende de la versión? ¿Qué evidencia permite distinguir ISA disponible para el código de ABI y de características reales del silicio?

**P:** Prioridad G01: comparar órdenes, macros, atributos ELF y ensamblador con una variable cada vez, si se dispone de GCC RISC-V. Contrastar -march/-mcpu/-mtune y un caso documentado de dependencia de extensión. No inferir disponibilidad efectiva de hardware a partir del catálogo; no ejecutar objetos cruzados en amd64. G02/G03 solo después de comprobar el intérprete real de cada decisión.

**Fuentes Texinfo GCC 16.1.0:** [0133](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0133-03-20-invoke.texi) · [0134](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0134-03-20-riscv-ext.texi) · [0135](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0135-03-20-riscv-ext.texi) · [0136](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0136-03-20-invoke.texi) · [0137](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0137-03-20-riscv-mcpu.texi) · [0138](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0138-03-20-invoke.texi) · [0139](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0139-03-20-riscv-mtune.texi) · [0140](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0140-03-20-invoke.texi). Revisión temática, sin resultado experimental.

### GCC-N92 — Alineación, modelos de código, protección de pila y presupuestos de recursos (3.20, 0140–0142)

**D:** RISC-V -mpreferred-stack-boundary exige coherencia de los módulos y bibliotecas; -mcmodel diferencia regiones de direccionamiento, y medany no garantiza el enlace correcto como PIE o biblioteca PIC. -mriscv-attribute incorpora información adicional a objetos ELF; la guarda TLS de pila requiere registro y desplazamiento explícitos para el kernel. -mrvv-vector-bits distingue un mínimo escalable de un tamaño exacto. RL78 documenta elección de periférico/instrucciones de multiplicación e interrupciones. PowerPC -mcpu activa opciones dependientes de versión, no necesariamente todas las capacidades físicas; -mquad-memory-atomic exige 64 bits, -msecure-plt/-mbss-plt tienen permisos distintos, y -mminimal-toc intercambia espacio de tabla por código más grande/lento.

**H (pregunta experimental):** ¿Se mantienen las interfaces al modificar alineación, modelo de código o elección de CPU? ¿Puede observarse la diferencia entre una restricción de representación y una optimización?

**P:** En G01 inspeccionar .o, atributos, secciones, relocaciones y tamaño con variantes compatibles; en G02 leer las flags reales de protección de pila antes de proponer una variante. No imponer valores de registro/desplazamiento, modificar permisos de memoria o mezclar ABI. No interpretar tamaño de TOC como consumo total de RAM.

**Fuentes Texinfo GCC 16.1.0:** [0140](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0140-03-20-invoke.texi) · [0141](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0141-03-20-invoke.texi) · [0142](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0142-03-20-invoke.texi). Revisión temática, sin resultado experimental.

### GCC-N93 — Reubicación, enlace, ABI y dependencia de herramientas (3.20, 0143–0146)

**D:** PowerPC -mrelocatable requiere que el cargador reubique .got2 y las posiciones de .fixup; exige coherencia de los objetos enlazados, mientras -mrelocatable-lib mantiene otra alineación de pila. -meabi y -msdata seleccionan convenciones y secciones con incompatibilidades expresas. -mgnu-attribute registra variaciones ABI; -mpltseq depende de ELFv2/PowerPC32 y enlazadores adecuados, e impide combinar determinados objetos -mbss-plt. -mtls-markers anota llamadas para facilitar optimización de TLS por el enlazador. -mpcrel exige modelo medio y direccionamiento con prefijo; -mprivileged permite emitir código para estado privilegiado.

**H (pregunta experimental):** ¿Qué garantiza el compilador, qué debe resolver el enlazador o cargador y qué condición de ejecución sigue sin probarse? ¿Puede distinguirse una incompatibilidad de objetos de un fallo de enlace?

**P:** Usar objetos controlados y, cuando proceda, enlace aislado con la misma ABI y bibliotecas verificadas; registrar secciones .fixup, .got2, atributos, relocaciones y símbolos. Si falta toolchain PowerPC, diferir. El código privilegiado generado no confiere privilegios de ejecución.

**Fuentes Texinfo GCC 16.1.0:** [0143](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0143-03-20-invoke.texi) · [0144](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0144-03-20-invoke.texi) · [0145](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0145-03-20-invoke.texi) · [0146](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0146-03-20-invoke.texi). Revisión temática, sin resultado experimental.

### GCC-N94 — Evidencia estática para instrumentación y límites de seguridad (3.20, 0141–0148)

**D:** PowerPC -mprofile-kernel sitúa mcount antes del prólogo con -pg; -msplit-patch-nops diferencia puntos de entrada. RX -mallow-string-insns permite instrucciones que pueden precargar datos y no son seguras para ciertos accesos a registros E/S; GCC no detecta fiablemente todos los casos. S/390 distingue backchain, pila compacta y compatibilidad de llamada, con combinación no admitida de backchain/packed-stack/hard-float. -mhotpatch reserva NOP; -mstack-protector-guard-record genera __stack_protector_loc junto a guarda global, -mindirect-branch-table genera tablas de ubicaciones parcheadas y -mrecord-mcount genera __mcount_loc.

**H (pregunta experimental):** ¿Cómo vincular una opción de instrumentación con instrucciones, secciones y puntos de intervención verificables? ¿Qué diferencia hay entre metadatos estáticos y evidencia de ejecución?

**P:** Prioridad G02/G04: contrastar en objetos no instalados las secciones y las instrucciones mediante readelf/objdump; verificar fuente, opción, símbolo y desplazamiento. Si se inspecciona el kernel, buscar el consumidor real en el árbol efectivo. No hacer hotpatch, probar mitigaciones mediante ataques ni acceder a MMIO; ninguna anotación prueba que ocurrió una ejecución o garantiza seguridad.

**Fuentes Texinfo GCC 16.1.0:** [0141](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0141-03-20-invoke.texi) · [0142](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0142-03-20-invoke.texi) · [0146](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0146-03-20-invoke.texi) · [0147](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0147-03-20-invoke.texi) · [0148](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0148-03-20-invoke.texi). Revisión temática, sin resultado experimental.

### GCC-N95 — Atomicidad, modo de ejecución, bibliotecas y memoria compartida (3.20, 0149–0150)

**D:** SH -matomic-model distingue none (llamadas de biblioteca), soft-gusa/soft-tcb (soporte del manejo de interrupciones/excepciones y un solo núcleo), soft-imask (privilegiado y mononúcleo), hard-llcs (SH4A, apto para multinúcleo). El ancho atómico nativo condiciona la emulación de anchos menores. -musermode limita código privilegiado donde existe ese modo; la invalidación de caché de instrucciones tiene restricciones. Solaris -mimpure-text permite determinadas reubicaciones pero provoca copia en escritura; SPARC -msoft-float cambia la convención de llamadas y necesita bibliotecas compatibles.

**H (pregunta experimental):** ¿Qué condiciones materiales y de ejecución hacen válida una secuencia atómica? ¿Qué significa compartir código o memoria cuando el enlazador o la carga aplican reubicaciones?

**P:** Estudio documental y comparación estática de objetos SH solo con toolchain adecuada, sin deshabilitar interrupciones, cambiar permisos ni ejecutar código privilegiado. Reservar a LFS el contraste entre primitivas del kernel vanilla, ABI y soporte de hardware; no equiparar los modelos SH al LKMM ni extrapolar Solaris/SPARC a Linux amd64.

**Fuentes Texinfo GCC 16.1.0:** [0149](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0149-03-20-invoke.texi) · [0150](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0150-03-20-invoke.texi). Revisión temática, sin resultado experimental.

**Entrega 0151–0158 (30-11-2026):** revisión de los ocho fragmentos, cuyos hashes de blob coinciden con la exportación. Traducción en [044323c](https://github.com/DeRootty/maGNUx/commit/044323c2b2df431c362309359aea4143f0f226ed). SPARC, System V, V850, VAX, Visium, VMS y VxWorks completos según la cola; x86 parcial. Se priorizan los mecanismos x86 aplicables al entorno amd64, sin nuevas hipótesis del manifiesto. E: sin ensayos nuevos.

### GCC-N96 — ABI, modelos de memoria y límites materiales en SPARC/V850 (3.20, 0151–0153)

**D:** SPARC -mfaster-structs cambia la alineación en contra de la ABI; -mstd-struct-return comprueba discrepancias de tamaño en modo de 32 bits. -mptr32/-mptr64 afectan al tamaño del puntero, no a la ABI completa; -mmemory-model expresa default/rmo/pso/tso/sc según el campo `PSTATE.MM`. V850 distingue áreas de datos de capacidad limitada, macros de objetivo y convenciones RH850/GCC (retorno, paso de estructuras y CALLT). VAX distingue formatos D_floating/G_floating; Visium distingue registros accesibles en modo usuario/supervisor; VxWorks separa kernel/RTP y selección de runtime SMP según versión.

**H (pregunta experimental):** ¿Cómo se distingue un requisito de interfaz, representación, capacidad de área y modo de ejecución de una mera optimización?

**P:** Lectura comparativa para G01/G02 y LFS. Solo si hay toolchain apropiada, inspeccionar macros, secciones, alineación y convenciones en objetos aislados; no ejecutar código incompatible, cambiar registros de control ni aplicar las opciones de estos objetivos a amd64. No equiparar SPARC TSO ni otros modelos a LKMM.

**Fuentes Texinfo GCC 16.1.0:** [0151](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0151-03-20-invoke.texi) · [0152](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0152-03-20-invoke.texi) · [0153](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0153-03-20-invoke.texi). Revisión temática; sin resultado experimental.

### GCC-N97 — x86: ISA mínima, optimización y selección efectiva de procesador (3.20, 0154–0156)

**D:** En x86 -march permite emitir instrucciones que quizá no existan en otras CPU; normalmente implica -mtune salvo excepciones. Los niveles x86-64-v2/v3/v4 de la psABI usan ajuste genérico por defecto y admiten un -mtune específico. -march=native selecciona las extensiones admitidas por la máquina de compilación; -mtune=native ajusta el código dentro de la ISA seleccionada. El catálogo incluye alias, familias y extensiones; lujiazui documenta AVX/F16C no activadas por motivos de rendimiento. -mtune=generic/intel depende de la versión; no existen -march=generic ni -march=intel.

**H (pregunta experimental):** ¿Qué parte de la diferencia entre dos objetos se debe a ISA, cuál a la planificación y cuál a la versión efectiva de GCC?

**P:** Prioridad alta para G01/G03: realizar pares de compilación con ISA fija y ajuste variable, y con ajuste fijo e ISA variable. En un directorio aislado registrar gcc -v, -dumpmachine, -###, -Q --help=target si está disponible, macros, .i, GIMPLE/RTL cuando proceda y .s/.o. Comparar lscpu/flags visibles en la máquina o VM con las opciones observadas; no afirmar que el catálogo detecta el hardware real. No trasladar -march=native indiscriminadamente al kernel o a paquetes destinados a otras máquinas.

**Fuentes Texinfo GCC 16.1.0:** [0154](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0154-03-20-invoke.texi) · [0155](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0155-03-20-invoke.texi) · [0156](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0156-03-20-invoke.texi). Revisión temática; sin resultado experimental.

### GCC-N98 — x86: extensiones, detección y selección por unidad (3.20, 0156–0158)

**D:** El manual exige archivos separados por arquitectura cuando una aplicación detecta CPU en ejecución y señala que la unidad de detección no debe compilarse con las opciones de extensiones. -msse4 activa SSE4.1/4.2, no SSE4A. El catálogo distingue AVX/AVX2/AVX-512/AVX10, XSAVE y variantes, SGX, PKU, instrucciones de caché, criptografía, AMX y APX; algunas opciones documentan solo intrínsecos, otras instrucciones y generación de código. El soporte declarado por GCC no acredita permiso ni disponibilidad de estado extendido en ejecución.

**H (pregunta experimental):** ¿Puede verificarse la separación entre código base, variante especializada y detector antes de ejecutar el programa?

**P:** G01: construir objetos separados de una operación sencilla con ISA base y una extensión confirmada por el compilador; comprobar símbolos, desensamblado y macros. Mantener el detector en ISA base. Variantes superiores pueden inspeccionarse estáticamente si el ensamblador las soporta; no ejecutarlas sin comprobar CPU y soporte del SO. G02: inspeccionar la configuración y las reglas x86 de Kbuild respecto al uso de estado de registros y no añadir flags al kernel. No convertir soporte AMX/APX, SGX o PKU en afirmación de capacidad disponible o garantía de seguridad.

**Fuentes Texinfo GCC 16.1.0:** [0156](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0156-03-20-invoke.texi) · [0157](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0157-03-20-invoke.texi) · [0158](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0158-03-20-invoke.texi). Revisión temática; sin resultado experimental.

### GCC-N99 — x86: representación numérica, alineación y contratos binarios (3.20, 0158–0158)

**D:** -mfpmath selecciona 387, SSE o ambos (experimental); temporales x87 de 80 bits pueden producir diferencias de resultados y AVX cambia las instrucciones emitidas. -msoft-float puede seguir emitiendo códigos de operación por la convención de retorno; las bibliotecas requeridas no forman parte de GCC según la nota. -malign-double cambia layout respecto a la ABI x86-32. -m96bit-long-double/-m128bit-long-double cambian almacenamiento/alineación sin añadir precisión sobre x87 de 80 bits; -mlong-double-64/80/128 cambia tipos/convenciones según ABI.

**H (pregunta experimental):** ¿Cómo distinguir tamaño de almacenamiento, precisión aritmética, alineación y convención de llamada sin confundirlos con compatibilidad funcional?

**P:** G01: inspeccionar sizeof, _Alignof, offsetof válido y macros de float.h en programas de control sin interfaces incompatibles; comparar -mfpmath=sse/387 solo si la herramienta y el objetivo los admiten, con fuentes y optimización fijas. Para cambios de ABI, compilar objetos sin enlazar con bibliotecas ni módulos de ABI diferente; no ejecutar combinaciones incompatibles. G02/G03: registrar opciones efectivas y separar kernel de aplicaciones de usuario.

**Fuentes Texinfo GCC 16.1.0:** [0158](https://github.com/DeRootty/maGNUx/blob/export-gcc-16.1.0-pendientes/01-pendientes/03-20/0158-03-20-invoke.texi). Revisión temática; sin resultado experimental.


### Recuperación temática de los bloques 0159–0328 — 04-12-2026

Corte de partida [b7bf50e](https://github.com/DeRootty/maGNUx/commit/b7bf50e73ac2e8ec60c379d7e20a24e044bb97d6), con 325 bloques registrados. Se recupera el tramo 0159–0325 y se añaden referencias a 0326–0328 incorporados en esta actualización. Las fichas siguientes son una evaluación temática de los pasajes traducidos y su organización; no un cotejo frase a frase de todos los bloques. **D** identifica contenido documentado en el manual español de trabajo, todavía pendiente de la revisión indicada por el registro; **H/P** es inferencia y propuesta de prueba; **E** no aporta nueva evidencia de ejecución. Los intervalos se solapan donde una sección comienza dentro de un bloque. No se declaran postulados nuevos.

### GCC-N100 — ABI, pila e instrumentación x86; otros objetivos (0159–0164)

**D:** Las opciones -mregparm, -mabi, -mstackrealign, -mpreferred-stack-boundary, -mfentry, -mrecord-mcount y -mstack-protector-guard cambian convenciones o artefactos bajo condiciones del objetivo. Los apartados restantes incluyen otros sistemas y arquitecturas.

**H/P:** Separar ABI de selección ISA, de ajuste de CPU y de instrumentación. Comparar objetos aislados de un programa C mínimo, con una sola variante y sin enlazar ABI incompatibles. Registrar argumentos efectivos, símbolos, secciones, prólogo y reubicaciones. No habilitar instrucciones o mecanismos de protección no verificados.

**Fuente:** [manual, bloque(s) 0159–0164](../../laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N101 — Entorno efectivo y reproducibilidad (0165–0167)

**D:** La precedencia de opciones de búsqueda, variables y configuración del compilador, CPATH, COMPILER_PATH, LIBRARY_PATH, locales, TMPDIR y SOURCE_DATE_EPOCH documenta entradas externas a la unidad de traducción.

**H/P:** Comparar dos entornos controlados con gcc -v/-###, -E -dM, -M y hashes; localizar qué decisión altera resolución de cabecera, herramienta, diagnóstico o marca temporal. No tratar SOURCE_DATE_EPOCH como garantía universal de reproducibilidad.

**Fuente:** [manual, bloque(s) 0165–0167](../../laboratorios/gentoo/aula-gcc/manual/03-21-entorno.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N102 — Identidad de cabecera y validez de caché (0168)

**D:** GCC busca .gch antes de la cabecera correspondiente y puede ignorarla si no satisface sus condiciones de uso.

**H/P:** Construir una PCH en un directorio aislado, variar una macro o una opción, observar -H, -Winvalid-pch y los artefactos. Probar si la identidad de la dependencia requiere hash, dialecto, objetivo y opciones además del nombre.

**Fuente:** [manual, bloque(s) 0168](../../laboratorios/gentoo/aula-gcc/manual/03-22-cabeceras-precompiladas.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N103 — Interfaces compiladas y asignación de módulos (0169–0170)

**D:** El soporte de módulos G++ es incompleto; requiere -fmodules, introduce CMI, asignadores y dependencias de importación.

**H/P:** Si la versión efectiva soporta el ejemplo, comparar un módulo mínimo y su importador; registrar grafo de compilación, CMI, caché y objetos. No identificar una CMI con un contrato semiótico ni usar el asignador como autoridad de permisos.

**Fuente:** [manual, bloque(s) 0169–0170](../../laboratorios/gentoo/aula-gcc/manual/03-23-modulos-cpp.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N104 — Comportamiento dependiente de la implementación (0171–0175)

**D:** El capítulo 4 documenta decisiones de C sobre tipos, enteros, coma flotante, representación, layout, punteros y entorno. El capítulo 5 documenta comportamiento de C++ admitido condicionalmente y excepciones.

**H/P:** Inventariar versión, objetivo, macros y ABI; medir sizeof, _Alignof/alignof, límites y layout con ejemplos definidos. No ejecutar comportamiento indefinido. Separar semántica del estándar, elección de implementación y resultado observado. Consultar también el capítulo 5.

**Fuente:** [manual, bloque(s) 0171–0175](../../laboratorios/gentoo/aula-gcc/manual/04-comportamiento-c.md) y [capítulo 5](../../laboratorios/gentoo/aula-gcc/manual/05-comportamiento-cpp.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N105 — Tipos, representación y espacios de direcciones (0176–0182)

**D:** 6.1–6.3 documentan tipos numéricos adicionales, estructuras/arrays y espacios de direcciones con nombre dependientes del objetivo.

**H/P:** Comparar aceptación de tipos y extensiones con dialecto estricto y GNU; observar tamaño, alineación y layout. En objetivos especiales limitarse a compilación cruzada verificada; no deducir capacidades físicas de una declaración de tipo.

**Fuente:** [manual, bloque(s) 0176–0182](../../laboratorios/gentoo/aula-gcc/manual/06-extensiones-c.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N106 — Atributos de GCC y condiciones declaradas (0182–0215)

**D:** 6.4 reúne atributos comunes y específicos del objetivo, entre ellos access, aligned, alloc_size, btf_decl_tag, cleanup, constructor, format, interrupt, naked y no_sanitize.

**H/P:** Clasificar cada atributo como requisito, información para diagnóstico, efecto en layout, generación o metadatos. Contrastar dos funciones aisladas con y sin atributo, inspeccionar diagnóstico, objeto y símbolos. Un atributo no es una concesión ROOT ni prueba de ejecución segura.

**Fuente:** [manual, bloque(s) 0182–0215](../../laboratorios/gentoo/aula-gcc/manual/06-extensiones-c.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N107 — Pragmas, TLS, offload, inline y volatile (0215–0219)

**D:** 6.5–6.10 describen directivas, almacenamiento por hilo, OpenMP/OpenACC, funciones en línea y semántica de accesos volatile.

**H/P:** Contrastar alcance de pragmas, TLS en ELF y salida de inline/volatile bajo dos optimizaciones. No equiparar volatile a atomicidad o barrera de sincronización; offload requiere evidencia de runtime/dispositivo. Mantener el estudio del kernel separado del userland.

**Fuente:** [manual, bloque(s) 0215–0219](../../laboratorios/gentoo/aula-gcc/manual/06-extensiones-c.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N108 — Ensamblador en línea y restricciones de operandos (0219–0264)

**D:** 6.11 incluye asm básico y extendido, restricciones por máquina, clobbers, modificadores y variables de registro; la inclusión md.texi amplía las restricciones de objetivos.

**H/P:** Compilar ejemplos no privilegiados con restricciones y clobbers documentados, examinar .s/.o y diagnósticos. No ejecutar instrucciones especiales; comprobar restricciones de la arquitectura efectiva. Una barrera de compilador no sustituye una barrera material.

**Fuente:** [manual, bloque(s) 0219–0264](../../laboratorios/gentoo/aula-gcc/manual/06-extensiones-c.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N109 — Extensiones sintácticas y semánticas (0264–0269)

**D:** 6.12–6.13 recogen extensiones a la sintaxis y semántica C.

**H/P:** Seleccionar construcciones representativas, probar aceptación con opciones ISO/GNU y comparar representación intermedia. Registrar qué depende del dialecto y qué es conducta definida por GCC. No generalizar a otros compiladores.

**Fuente:** [manual, bloque(s) 0264–0269](../../laboratorios/gentoo/aula-gcc/manual/06-extensiones-c.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N110 — Builtins de biblioteca y aritmética (0270–0275)

**D:** 7.1–7.2 recogen funciones de biblioteca, formatos numéricos, operaciones de bits, inversión de bytes, CRC y aritmética con comprobación de desbordamiento.

**H/P:** Contrastar builtins con funciones de biblioteca y sus variantes -fno-builtin cuando proceda; revisar instrucciones emitidas, símbolos externos y casos límite definidos. No interpretar ausencia de llamada externa como garantía de coste o latencia.

**Fuente:** [manual, bloque(s) 0270–0275](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N111 — Pila, saltos, llamadas y direcciones de retorno (0276–0278)

**D:** 7.3–7.8 documentan operaciones sobre pila, saltos no locales, construcción de llamadas, retorno/marco, borrado interno y vectores.

**H/P:** Delimitar las precondiciones de ABI y vida de objetos. Inspeccionar código de funciones simples, sin saltar a direcciones arbitrarias, alterar pilas ni ejecutar interfaces internas del compilador. Los punteros no son identidades persistentes.

**Fuente:** [manual, bloque(s) 0276–0278](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N112 — Modelo de memoria y tamaño de objetos (0279–0282)

**D:** 7.9 documenta __atomic y las primitivas heredadas __sync; 7.10 trata tamaño de objetos y refuerzo, y 7.11 asignación/desasignación C++.

**H/P:** Comparar objetos generados con órdenes de memoria válidos y comprobar si hay llamadas de soporte. Proponer un test de mensajes entre hilos con atomics C bien definidos. Contrastar __builtin_object_size con tamaños conocidos/desconocidos, sin provocar accesos fuera de rango. No confundir orden, atomicidad, coherencia, persistencia o autoridad.

**Fuente:** [manual, bloque(s) 0279–0282](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N113 — Builtins generales y observabilidad (0283–0286)

**D:** 7.12 reúne otras funciones integradas y 7.13 inicia las específicas de objetivo.

**H/P:** Clasificar las que permiten consultar propiedades en compilación, transmitir hipótesis al optimizador o producir instrucciones. Comparar resultados de compilación y diagnósticos; no convertir supuestos del compilador en hechos del sistema.

**Fuente:** [manual, bloque(s) 0283–0286](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N114 — Especialización por arquitectura I (0286–0291)

**D:** 7.13.1–7.13.12 abarcan AArch64, Alpha, ARC, Arm/ACLE, AVR, Blackfin, BPF, FR-V e inicio LoongArch.

**H/P:** Catalogar objetivo, flags, firma, precondiciones y resultado emitido. Para BPF distinguir objeto y metadatos de verificación/carga efectiva. No ejecutar instrucciones privilegiadas ni asumir disponibilidad en amd64.

**Fuente:** [manual, bloque(s) 0286–0291](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N115 — Especialización vectorial y DSP (0292–0307)

**D:** LoongArch SX/ASX, MIPS DSP, pares de precisión simple, Loongson y MSA, además de otras funciones MIPS.

**H/P:** Comparar tipo vectorial, tamaño, alineación, mapeo de intrínseca e instrucción en fuentes y objetos de objetivo correspondiente. Las tablas de firmas son evidencia documental, no prueba de ejecución o portabilidad.

**Fuente:** [manual, bloque(s) 0292–0307](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N116 — Objetivos especializados y transacciones PowerPC (0307–0323)

**D:** MSP430, NDS32, Nvidia PTX, PowerPC básico/AltiVec/VSX, HTM, AMO y MMA documentan capacidades muy distintas.

**H/P:** Separar generación de código, disponibilidad real, contexto de ejecución y fallback; catalogar la transacción material frente al contrato maGNUx. No trasladar transacciones, matrices o intrínsecas de GPU a otra arquitectura ni inferir soporte NPU.

**Fuente:** [manual, bloque(s) 0307–0323](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N117 — PRU, RISC-V, CORE-V y RX (0324–0328)

**D:** Las funciones específicas PRU, RISC-V/CORE-V y RX asocian firmas a instrucciones y restricciones particulares. Se completó CORE-V SIMD y RX en este corte; algunas funciones RX afectan registros de control y estado.

**H/P:** Preparar una ficha de trazabilidad firma–ISA–opción–objeto con toolchain cruzada y un control de rechazo en amd64. No ejecutar intrínsecas de control ni transferir sus semánticas a ROOT. Conservar discrepancias del original como cuestiones editoriales.

**Fuente:** [manual, bloque(s) 0324–0328](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md); [registro Texinfo](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md). **E:** pendiente.

### GCC-N118 — Transacciones, registros y capacidades específicas (0329–0332)

**D:** El cierre de las funciones específicas incluye S/390 System z, SH, SPARC VIS y TI C6X. Las transacciones de hardware distinguen abortos, reintentos y escrituras no transaccionales; SH expone registros de contexto.

**H/P:** Contrastar por objetivo la documentación de la ISA, la firma y el código emitido sin ejecutar instrucciones de control. Distinguir una transacción de memoria de la negociación contractual y del rollback documental de maGNUx. No inferir disponibilidad por la mera presencia de la intrínseca.

**Fuente:** [capítulo 7, desde 0329](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md#bloque-0329). **E:** pendiente.

### GCC-N119 — Detección de CPU, HTM y protección del flujo de control (0333–0337)

**D:** El capítulo 7 concluye con funciones de x86, detección de CPU/capacidades, memoria transaccional y protección del flujo de control.

**H/P:** Comparar compilación para un objetivo fijo con consulta de capacidades en ejecución, incluyendo un control negativo. Registrar CPU, versión, flags, sistema operativo y objeto. Una capacidad declarada por el compilador no prueba autorización ni disponibilidad efectiva; la protección de flujo no equivale a integridad global.

**Fuente:** [capítulo 7](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md). **E:** pendiente.

### GCC-N120 — Identidad y enlace de entidades C++ (0338–0342)

**D:** El capítulo 8 trata acceso volatile, punteros restringidos, enlace difuso, instanciación de plantillas, atributos, versiones múltiples y rasgos de tipos.

**H/P:** Proponer unidades de traducción mínimas para distinguir identidad de símbolo, linkage, visibilidad, instanciación y selección de versión. Comparar objetos, símbolos y relocalizaciones con el ejecutable final. No equiparar identidad de una entidad C++ con HostID ni inferir sincronización de volatile.

**Fuente:** [capítulo 8](../../laboratorios/gentoo/aula-gcc/manual/08-extensiones-cpp.md). **E:** pendiente.

### GCC-N121 — Orden de inicialización y API activa de Objective-C (0343)

**D:** 9.1–9.2 distinguen la API moderna y tradicional del runtime, y los métodos +load y +initialize. El orden entre clases hermanas no se garantiza y parte del runtime puede no estar preparada durante +load.

**H/P:** Estudiar el patrón de precondiciones y dependencias de inicialización con un programa aislado que registre eventos; contrastarlo con el estudio de SysVinit únicamente como analogía, no como equivalencia entre runtime de lenguaje y PID 1. No convertir una observación en una garantía que la documentación niega.

**Fuente:** [capítulo 9, bloque 0343](../../laboratorios/gentoo/aula-gcc/manual/09-caracteristicas-objc.md#bloque-0343). **E:** pendiente.

### GCC-N122 — Codificación de tipos, ABI y representación (0344)

**D:** 9.3 documenta codificaciones, calificadores, offsets de parámetros y diferencias históricas con NeXT.

**H/P:** Contrastar las cadenas de tipo con objetos de la arquitectura efectiva; registrar tamaño de puntero, offsets, runtime y versión. No convertir una representación de ABI en identidad del silicio.

**Fuente:** [9.3](../../laboratorios/gentoo/aula-gcc/manual/09-caracteristicas-objc.md#bloque-0344). **E:** pendiente.

### GCC-N123 — Ciclo de vida y sincronización (0345–0346)

**D:** 9.4–9.9 describen recolección, cadenas constantes, alias, excepciones, sincronización y detección de mutaciones.

**H/P:** Diferenciar existencia, referencias, gestión de vida y exclusión mutua. Proponer pruebas aisladas de mutación y liberación de bloqueo ante excepción; no extrapolar mecanismos históricos de GC ni confundir una mutación detectada con la integridad semiótica.

**Fuente:** [9.4–9.9](../../laboratorios/gentoo/aula-gcc/manual/09-caracteristicas-objc.md#bloque-0345). **E:** pendiente.

### GCC-N124 — Resolución dinámica y reenvío (0347)

**D:** 9.10 distingue búsqueda del método, llamada indirecta, registro dinámico y hook de reenvío.

**H/P:** Registrar selector, resultado de resolución y llamada efectiva en un programa aislado. Estudiar como analogía de mediación, no como prueba de ID–Action–Reaction ni como autorización contractual. Diferenciar el fallo de resolución de un resultado de ejecución.

**Fuente:** [9.10](../../laboratorios/gentoo/aula-gcc/manual/09-caracteristicas-objc.md#bloque-0347). **E:** pendiente.

### GCC-N125 — Compatibilidad binaria y fronteras de la interoperabilidad (0348)

**D:** El capítulo 10 distingue ABI, conformidad, convenciones de llamada, interoperabilidad, capacidad de llamada mutua y características definidas por la implementación. La biblioteca C++ añade sus propias condiciones de compatibilidad.

**H/P:** Para las propiedades conmutativa y distributiva de maGNUx, usar la ABI como criterio técnico parcial de compatibilidad, no como prueba de legitimidad o de contrato semiótico. Contrastar dos unidades C/C++ con toolchains compatibles y controles negativos; registrar headers, objetos, bibliotecas y enlazador. No mezclar bibliotecas incompatibles en un sistema operativo activo.

**Fuente:** [capítulo 10](../../laboratorios/gentoo/aula-gcc/manual/10-compatibilidad-binaria.md#bloque-0348). **E:** pendiente.

### GCC-N126 — Cobertura de bloques, ramas, condiciones y caminos (0349–0350)

**D:** 11.1–11.2 distinguen cobertura de ejecución, ramas, condiciones y caminos; gcov exporta contadores y datos JSON. El manual recomienda desactivar optimización para la lectura por líneas.

**H/P:** Contrastar una unidad mínima con condiciones independientes y ramas no ejecutadas; conservar fuente, flags, .gcno, .gcda y JSON. Separar cobertura de corrección: ejecutar todas las ramas no demuestra ausencia de errores. Comprobar los nombres reales de campos antes de diseñar un consumidor.

**Fuente:** [capítulo 11](../../laboratorios/gentoo/aula-gcc/manual/11-gcov.md#bloque-0349). **E:** pendiente.

### GCC-N127 — Límites de la evidencia de cobertura (0351–0353)

**D:** gcov distingue bloques, ramas, retornos, MC/DC y caminos; los contadores son acumulativos. La optimización, el inlining y la eliminación de cuerpos afectan la interpretación de líneas. __gcov_reset y __gcov_dump delimitan regiones observadas.

**H/P:** Contrastar -O0 y -O2 sobre un mismo fuente con pruebas constantes, conservar los artefactos independientes por construcción y registrar cuándo se reinician los contadores. Distinguir cobertura de código generado y cobertura del texto fuente; no deducir continuidad semiótica ni ausencia de fallos por recuentos.

**Fuente:** [capítulo 11, 0351–0353](../../laboratorios/gentoo/aula-gcc/manual/11-gcov.md#bloque-0351). **E:** pendiente.

### GCC-N128 — Reubicación y trazabilidad del perfil (0354)

**D:** .gcno describe grafos y líneas; .gcda registra recuentos de ejecución. El formato JSON es la interfaz recomendada para consumidores. GCOV_PREFIX y GCOV_PREFIX_STRIP permiten reubicar la salida.

**H/P:** Contrastar ejecución en directorios separados con identificación inequívoca de fuente, objeto, perfil y configuración. No acumular datos de versiones distintas; registrar las condiciones de exportación e importación.

**Fuente:** [11.4–11.5](../../laboratorios/gentoo/aula-gcc/manual/11-gcov.md#bloque-0354). **E:** pendiente.

### GCC-N129 — Instrumentación sin inicialización global ni filesystem (0354–0355)

**D:** El original describe -fprofile-info-section, la sección .gcov_info, los símbolos de inicio/fin, KEEP, libgcov y la serialización a través de un flujo fiable. Advierte que el volcado antes de inicializar los datos y la puesta a cero por código instrumentado pueden tener comportamiento indefinido.

**H/P:** Ensayo de laboratorio en un directorio aislado, primero en entorno alojado conforme al tutorial y después, si procede, en un entorno freestanding controlado. Comparar mapa de enlace, símbolos, flujo de bytes y reconstrucción del perfil. Identificar cuándo la evidencia es válida. Para xMETUpeD y el estudio de SysVinit, considerar el patrón como posibilidad de observación temprana, sin asumir compatibilidad directa con Linux ni convertirlo en contrato ROOT. No modificar el arranque real, el firmware ni el kernel en esta fase.

**Fuente:** [11.6 y tutorial](../../laboratorios/gentoo/aula-gcc/manual/11-gcov.md#bloque-0354), [precauciones](../../laboratorios/gentoo/aula-gcc/manual/11-gcov.md#bloque-0355). **E:** pendiente.

## Prioridad de experimentación

Primero reproducir las fases y argumentos de una unidad pequeña; después comprobar el efecto del dialecto/entorno, seguir una decisión Kconfig, seguir una decisión del gestor de construcción, y por último contrastar diagnósticos estructurados con evidencias independientes. El [cuaderno Gentoo](gentoo.md) concreta las preguntas en ensayos. Los otros cuadernos se desarrollarán con sus propias fuentes cuando llegue su turno.

## Registro evolutivo

- 2026-11-28: revisión inicial de las unidades 1, 2, 3 (introducción), 3.1–3.8 y 3.15. Se fija un esquema de fichas y la prioridad de investigar GCC como instrumento de observación y no como autoridad de interpretación. No se modifica la cola de traducción.
- 2026-11-29: incorporados bloques 0021–0024 de 3.9; notas GCC-N18–N20, sin nuevos resultados experimentales. Cola 0001–0024 de 383, siguiente 0025.
- 2026-11-29: incorporados bloques 0025–0028 de 3.9; notas GCC-N21–N23. Cola 0001–0028 de 383, siguiente 0029. No se han ejecutado ensayos.
- 2026-11-29: incorporados bloques 0029–0032 de 3.9; notas GCC-N24–N26. Cola 0001–0032 de 383, siguiente 0033. No se han ejecutado ensayos.
- Incorporados bloques 0033–0036 de 3.9; notas GCC-N27–N29. Cola 0001–0036 de 383, siguiente 0037. No se han ejecutado ensayos.
- Incorporados bloques 0037–0040 de 3.9; notas GCC-N30–N32. Cola 0001–0040 de 383, siguiente 0041. No se han ejecutado ensayos.
- Incorporados bloques 0041–0042; cerrada la sección 3.9 según la cola. Notas GCC-N33–N34. Cola 0001–0042 de 383, siguiente 0043. No se han ejecutado ensayos.
- Incorporado bloque 0043, inicio de 3.10. Nota GCC-N35; cola 0001–0043 de 383, siguiente 0044. Sin nuevos ensayos.
- Incorporados bloques 0044–0047. Notas GCC-N36–N37; cola 0001–0047 de 383, siguiente 0048. Sin nuevos ensayos.
- Incorporado bloque 0048; cerrada la sección 3.10 según la cola. Nota GCC-N38; cola 0001–0048 de 383, siguiente 0049. Sin nuevos ensayos.
- Incorporados bloques 0049–0051; cerrada la sección 3.11 según la cola. Notas GCC-N39–N40; cola 0001–0051 de 383, siguiente 0052. Sin nuevos ensayos.
- Incorporados bloques 0052–0055; notas GCC-N41–N43; cola 0001–0055 de 383, siguiente 0056. Sin nuevos ensayos.
- Incorporados bloques 0056–0059; notas GCC-N44–N46; cola 0001–0059 de 383, siguiente 0060. Sin nuevos ensayos.
- Incorporados bloques 0060–0063; notas GCC-N47–N48; cola 0001–0063 de 383, siguiente 0064. Sin nuevos ensayos.
- Incorporados bloques 0064–0066; cerrada la sección 3.12 según la cola. Notas GCC-N49–N51; cola 0001–0066 de 383, siguiente 0067. Sin nuevos ensayos.
- Incorporados bloques 0067–0070; notas GCC-N52–N54; cola 0001–0070 de 383, siguiente 0071. Sin nuevos ensayos.
- Incorporados bloques 0071–0073; cerrada la sección 3.13 según la cola. Notas GCC-N55–N57; cola 0001–0073 de 383, siguiente 0074. Sin nuevos ensayos.
- Incorporados bloques 0074–0078; cerrada la sección 3.14 según la cola, incluida cppopts.texi. Notas GCC-N58–N60; cola 0001–0078 de 383, siguiente 0079. Sin nuevos ensayos.
- Incorporados bloques 0079–0081; cerrada la sección 3.16 según la cola. Notas GCC-N61–N63; cola 0001–0081 de 383, siguiente 0082. Sin nuevos ensayos.
- Incorporados bloques 0082–0084; cerrada la sección 3.17 según la cola, incluida cppdiropts.texi. Notas GCC-N64–N65; cola 0001–0084 de 383, siguiente 0085. Sin nuevos ensayos.
- Incorporados bloques 0085–0088; cerrada la sección 3.18 según la cola. Notas GCC-N66–N68; cola 0001–0088 de 383, siguiente 0089. Sin nuevos ensayos.
- Incorporados bloques 0089–0092; notas GCC-N69–N71; cola 0001–0092 de 383, siguiente 0093. Sin nuevos ensayos.
- Incorporados bloques 0093–0094; cerrada la sección 3.19 según la cola. Notas GCC-N72–N74; cola 0001–0094 de 383, siguiente 0095. Sin nuevos ensayos.
- Incorporados bloques 0095–0102; notas GCC-N75–N77; cola 0001–0102 de 383, siguiente 0103. Sin nuevos ensayos.
- Incorporados bloques 0103–0110; notas GCC-N78–N80; cola 0001–0110 de 383, siguiente 0111. ARM completo, AVR parcial. Sin nuevos ensayos.
- Incorporados bloques 0111–0118; notas GCC-N81–N83; cola 0001–0118 de 383, siguiente 0119. HPPA parcial. Sin nuevos ensayos.
- Incorporados bloques 0119–0126; notas GCC-N84–N86; cola 0001–0126 de 383, siguiente 0127. MIPS parcial. Sin nuevos ensayos.
- Actualización exclusivamente editorial: bloques 0127–0134 publicados; cola 0001–0134 de 383, siguiente 0135 (RISC-V, smepmp). No se añaden notas ni inferencias conceptuales; GCC-N86 permanece como última observación. Sin nuevos ensayos.
- Actualización exclusivamente editorial: bloques 0135–0142 publicados; cola 0001–0142 de 383, siguiente 0143 (IBM RS/6000 y PowerPC, -mpe). GCC-N86 permanece como última observación; sin nuevas inferencias ni ensayos.
- Actualización exclusivamente editorial: bloques 0143–0150 publicados; cola 0001–0150 de 383, siguiente 0151 (SPARC, -msoft-quad-float). GCC-N86 permanece como última observación; sin nuevas inferencias ni ensayos.
- Recuperada la evaluación experimental de 0127–0150: GCC-N87–N95 y G-N40–G-N45; referencias de lectura reservadas en Slackware, Arch y LFS. No se introducen nuevos postulados ni se ejecutan ensayos. La cola de traducción no cambia: 0150/0383, siguiente 0151.
- Incorporados bloques 0151–0158; GCC-N96–N99 y G-N46–G-N49; referencias de lectura reservadas en Slackware, Arch y LFS. Cola 0001–0158 de 383, siguiente 0159 (x86, -malign-data=type). Sin nuevos ensayos ni postulados arquitectónicos.
- Próximas lecturas: resto de 3.20 y secciones posteriores, y resto del manual cuando estén incorporados. Las referencias a herramientas ya presentes en los experimentos no equivalen a revisión de sus secciones pendientes.

- 2026-12-04: recuperación temática GCC-N100–N117 para 0159–0328 (incluidos 167 bloques de desfase y 3 nuevos). Cola 0001–0328 de 383, siguiente 0329; no nuevos ensayos ni validación lingüística íntegra.

- 2026-12-05: recuperación temática GCC-N118–N121 para 0329–0343; cola 0001–0343 de 383, siguiente 0344. Sin ensayos ni nuevos postulados.

- 2026-12-05: GCC-N122–N124, bloques 0344–0347, capítulo 9 completo según cola. Cola 0347/0383, siguiente 0348; sin ensayos nuevos.

- 2026-12-05: GCC-N125, bloque 0348; cola 0348/0383, siguiente 0349. Sin ensayos nuevos.

- 2026-12-05: GCC-N126, bloques 0349–0350, cola 0350/0383, siguiente 0351; sin ensayos nuevos.

- 2026-12-05: GCC-N127, bloques 0351–0353, cola 0353/0383, siguiente 0354; sin ensayos nuevos.

- 2026-12-05: GCC-N128–N129, bloques 0354–0355, capítulo 11 completo según cola. Cola 0355/0383, siguiente 0356; sin ensayos nuevos.

### GCC-N130 — Perfiles fuera de línea y comparación de artefactos (0356–0357)

**D:** [gcov-tool](../../laboratorios/gentoo/aula-gcc/manual/12-gcov-tool.md) combina perfiles con pesos, reconstruye histogramas y procesa flujos gcfn/gcda; overlap compara distribuciones normalizadas de aristas. [gcov-dump](../../laboratorios/gentoo/aula-gcc/manual/13-gcov-dump.md) permite volcado estable. El resumen CRC32 puede variar por orden de lista; no equivale a firma de integridad contractual.

**H/P:** evaluar perfiles de distintos escenarios y registrar procedencia, pesos, binario y condiciones; no confundir similitud de perfiles con equivalencia semiótica ni una cobertura alta con acreditación. **E:** pendiente.

### GCC-N131 — Inspección de objetos LTO (0358)

**D:** [lto-dump](../../laboratorios/gentoo/aula-gcc/manual/14-lto-dump.md) ofrece símbolos, objetos, árboles, estadísticas GIMPLE y cuerpos de funciones. **H/P:** investigar su utilidad para comparar construcciones de un mismo proyecto arquetipado; información estática no acredita permisos efectivos ni portabilidad de binario. No presupone un backend SEMIX ni una representación portable GIMPLE. **E:** pendiente.

- 2026-12-05: GCC-N130–N131, bloques 0356–0358; capítulos 12–14 completos según cola, 0358/0383, siguiente 0359. Sin ensayos nuevos.

### GCC-N132 — Fronteras de interoperación y bibliotecas (0359–0361)

**D:** [15.1–15.7.1](../../laboratorios/gentoo/aula-gcc/manual/15-problemas-gcc.md) distingue fallos de GCC, incompatibilidades ABI, cabeceras corregidas, bibliotecas y optimización. Cabeceras y símbolos homónimos no garantizan comportamiento equivalente. **H/P:** registrar toolchain, headers efectivos, biblioteca, alineación y ABI por objetivo; no inferir que compatibilidad técnica implica equivalencia contractual. Las afirmaciones históricas requieren contraste antes de ensayarse. **E:** pendiente.

- 2026-12-05: GCC-N132, 0359–0361, cola 0361/0383, siguiente 0362. Sin ensayos.

### GCC-N133 — Semántica, alcance y diagnósticos (0362–0364)

**D:** [15.7.2–15.9](../../laboratorios/gentoo/aula-gcc/manual/15-problemas-gcc.md) presenta resolución de nombres dependientes, duración de temporales, asignación de bases virtuales, efectos laterales y distinción entre advertencias y errores. El texto conserva referencias históricas que requieren contrastarse con el dialecto actual.

**H/P:** para SEMIX especificar cuándo se vincula una referencia heredada, cuándo debe resolverse en ejecución y qué errores son fatales, sin equiparar búsqueda de nombres C++ con herencia semiótica. Diferenciar diagnóstico, denegación contractual y resultado observado. Diseñar casos mínimos que distingan una capacidad ausente, una revocada y un proveedor incompatible; no permitir que una advertencia sustituya la denegación efectiva. **E:** pendiente; ninguna nueva decisión de arquitectura.

- 2026-12-05: GCC-N133, 0362–0364; capítulo 15 completo según cola, 0364/0383, siguiente 0365. Sin ensayos.


### GCC-N134 — Diagnóstico reproducible y relación con upstream (0365–0367)

**D:** [Capítulo 16](../../laboratorios/gentoo/aula-gcc/manual/16-comunicacion-errores.md) distingue fallos del compilador de defectos o comportamiento no definido del programa, y remite a la base de errores; [17](../../laboratorios/gentoo/aula-gcc/manual/17-obtener-ayuda.md) y [18](../../laboratorios/gentoo/aula-gcc/manual/18-contribuir-gcc.md) separan ayuda, modificación y contribución. **H/P:** registrar entradas, herramienta, versión, estándar, argumentos, diagnóstico, retorno y resultado esperado/observado; reducir el caso antes de atribuir un fallo a GCC, un adaptador o un contrato maGNUx. Consultar procedimientos upstream antes de enviar informes; no transmitir datos privados ni equiparar diagnóstico a evidencia de autoridad. **E:** pendiente.

### GCC-N135 — Patrimonio documental, procedencia y licencias (0368–0373)

**D:** el original de [Funding](../../laboratorios/gentoo/aula-gcc/manual/originales/Funding-Free-Software.md) distingue aportaciones al desarrollo común; el [original GPLv3](../../laboratorios/gentoo/aula-gcc/manual/originales/gpl_v3.texi) distingue fuente, objeto y condiciones de transmisión. **H/P:** conservar originales, procedencias, versiones y avisos en el patrimonio de Zortage; no inferir licencias de un artefacto solo por su compilador, ni alterar la política maGNUx mediante una nota editorial. Distinguir traducción, guía y texto vinculante. **E:** ninguna auditoría jurídica ni prueba nueva.

- 2026-12-05: GCC-N134–N135, cola 0373/0383 atendida; GPL íntegra en inglés, traducción adicional completa pendiente. Continúa 0374.


### GCC-N136 — Continuidad de patrimonio, documentación y reconocimiento (0374–0381)

**D:** [GFDL 1.3](../../laboratorios/gentoo/aula-gcc/manual/gfdl-informativa.md), especialmente secciones 1, 4 y 8, distingue copia transparente, historial, avisos, atribuciones, secciones invariantes y traducción adicional. La [lista de colaboradores de GCC](../../laboratorios/gentoo/aula-gcc/manual/colaboradores.md) reconoce aportes a frontales, backends, bibliotecas, adaptación a objetivos, herramientas, mantenimiento, documentación y pruebas, sin constituir una matriz exhaustiva de competencias. **H/P:** registrar procedencias y atribuciones por revisión en Zortage y preservar artefactos editables e historial de modificaciones; diseñar un índice transversal que separe contribución de origen, interpretación asistida, protocolo y evidencia. Verificar los avisos aplicables a cada obra y no confundir GPL de software y GFDL documental. La lista histórica no acredita las competencias actuales de ninguna persona ni obliga a trasladar mecanismos. **E:** sin pruebas nuevas ni certificación jurídica.

- 2026-12-05: GCC-N136, bloques 0374–0381; 381/383 atendidos; cuatro GPLv3 con traducción íntegra adicional pendiente. Continúa 0382.


## Continuidad editorial — corte 0383 (05-12-2026)

Cola original de GCC 16.1.0 agotada (383/383 atendidos). Se publica la [introducción general](../../laboratorios/gentoo/aula-gcc/manual/introduccion-general.md) y el [apéndice de índices](../../laboratorios/gentoo/aula-gcc/manual/indices.md), con reconstrucción provisional de 6443 ocurrencias y 5962 claves. La recuperación de marcadores no equivale a cobertura certificada ni a un índice transversal de ingeniería maGNUx. No surge una ficha experimental nueva: GCC-N136 es la última ficha numerada. Pendientes: traducción adicional íntegra GPLv3, cotejo Texinfo/HTML, revisión humana, licencia y auditoría de navegación; refundición integral de cuadernos e índice de aplicabilidad a maGNUx tras cierre editorial. Sin nuevos ensayos ni nueva evidencia experimental.
