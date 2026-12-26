# Método de maduración científica, técnica y automatización evolutiva

> [⬆ Notas](README.md) · [📚 Documentación](../README.md) · [🏠 Inicio](../../README.md)

**Fecha:** 02-12-2026. **Estado:** método aprobado para el trabajo documental; hipótesis de automatización evolutiva y programa experimental sin resultados nuevos. [Epílogo](../manifesto/EPILOGO.md).

## 1. Del recorrido humano al procedimiento reproducible

El autor propone caminar «a patita» una y otra vez por el proceso de investigación hasta reconocer qué partes son discretas, repetitivas, formalizables y automatizables. La repetición permite descubrir regularidades y límites; no demuestra por sí sola que una operación sea correcta o que una máquina la ejecute mejor. El propósito es reducir el fallo, hacer reproducible el recorrido y abrir la posibilidad de que las máquinas propongan mejoras a sus propios mecanismos.

La coherencia estructural de competencias discretas permite deducir nuevas partes o especializaciones de un sistema. Es distinta de la concurrencia temporal de condiciones tecnológicas y de su viabilidad económica. [Horizonte de hardware](horizonte-hardware-zalty.md). Las máquinas de Turing son un modelo formal de computación; las realizaciones especializadas podrían ser procedimientos de software, máquinas de estados o circuitos dedicados. No toda operación discreta es computable, toda recurrencia es automatizable de forma útil ni toda automatización mejora un sistema. Las condiciones, entradas, salidas, invariantes, tratamiento de fallos y criterios de aceptación deben quedar explícitos.

~~~text
Hipótesis → fundamentación → postulado / pregunta de laboratorio
          → referencia instrumental → diseño → ejecución → evidencia (positiva, negativa, inconcluyente)
          → contraste y reproducción → integración o revisión del corpus
          → formalización de regularidades → automatización contrastada
          → observación de ejecución → propuestas de mejora → nuevo ciclo
~~~

No es un embudo lineal: un postulado arquitectónico expresa una decisión de diseño, no la conclusión de una prueba; una prueba negativa puede obligar a corregir hipótesis o delimitar una teoría. El corpus teórico no es una colección de éxitos sino un cuerpo de relaciones y límites fundamentados, capaz de orientar y explicar el comportamiento de un sistema. El número de pruebas no sustituye calidad, independencia, cobertura, reproducibilidad ni capacidad explicativa. Una hipótesis con fuentes documentales sigue siendo hipótesis; una prueba propuesta no es evidencia.

<a id="referencia-metodológica--24-12-2026"></a>

Al trasladar el arquetipo a una maqueta que emplea herramientas ya existentes, la primera referencia del ensayo es lo que se espera de esos instrumentos. La [base axiomática de idoneidad instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md) desarrolla esta parte del método: separar actuación, mando y condición, formular expectativas antes de ejecutar, caracterizar el instrumento cuando sea viable y contrastar la mecánica teorizada con la observada. Así una discrepancia no se atribuye de antemano ni a nuestra ingeniería ni a la herramienta. Se trata de asunciones revisables, no de garantías comprobadas o competencias asignadas.

<a id="condicion-documental-ax-05"></a>

**Condición transversal de suficiencia documental (AX-05, I/P — 26-12-2026).** Para cada afirmación instrumental que se pretenda someter a contraste, registrar una referencia que permita a un tercero identificar y revisar la expectativa **antes** de observar el resultado. No es una octava asunción ni una exigencia de documentación perfecta o exhaustiva. La unidad de evaluación es la afirmación delimitada y su perfil, no el manual, el proyecto o el instrumento entero.

| Dimensión de contraste | Comprobación documentable |
|---|---|
| Fuente y versión | Enlace o artefacto identificable, edición/revisión exacta, sección, símbolo o archivo y rango pertinentes; distinguir el original, traducción, código, norma, inferencia y evidencia. |
| Alcance | Instrumento y operación, plataforma, arquitectura, ABI/API, fase, recurso o tipo de entrada; distinguir lo especificado de aquello solo observado o deducido. |
| Configuración y dependencias | Perfil al que se aplica la expectativa: opciones, hardware, software, bibliotecas y configuración relevantes; diferenciar configuración prevista y efectiva, cuando corresponda. |
| Precondiciones y garantías | Entradas válidas, estado inicial, autoridad, condiciones de validez y efecto/resultado esperado, incluidos errores y controles pertinentes; indicar qué fuente sustenta cada expectativa. |
| Límites y salvedades | Casos no cubiertos, excepciones, discrepancias entre fuentes, traducción pendiente, tolerancia y límites de observación. Identificar lo desconocido y la comprobación que permitiría aclararlo. |

El dictamen documental se registra por afirmación y revisión: **suficiente para formular la expectativa delimitada** cuando esos campos pueden justificarse (un campo inaplicable lleva justificación); **insuficiente** si falta información decisiva y se identifica qué falta; **indeterminado** si el alcance o las fuentes aplicables resultan ambiguos o contradictorios y aún no permiten resolver la expectativa. No rellenar mediante suposición un campo decisivo. Un análisis estático o un ensayo exploratorio pueden aportar datos para resolver esos estados, sin convertir la falta de especificación en defecto del instrumento. Vincular el dictamen con su evidencia documental y anotar qué permitiría revisarlo. Si aparece nueva información, conservar las revisiones y reevaluar de forma explícita.

El dictamen es independiente del estado editorial (inventario, traducción, cotejo, certificación) y del resultado experimental (pendiente, positivo, negativo o inconcluyente). La suficiencia documental no acredita que el comportamiento se materialice; la falta de una prueba de ejecución no invalida por sí sola una expectativa bien fundada. Una observación exploratoria tampoco demuestra conformidad o incumplimiento de una garantía indeterminada; si hay evidencia parcial, delimitar qué se ha podido observar. No se modifica la matriz Rn ni se introduce una puerta adicional de acreditación.

Aplicaciones: [superficies Linux](../kernel/superficies-expuestas/README.md), [GCC ES Técnico](../gcc/README.md), [ficha relacional](../relaciones/ficha.md) y [protocolo de la semilla Zalackware](../../zalty/reingenieria/constitucion-userland/02-protocolo-semilla.md). La comprobación de AX-05 y los casos de contraste quedan en [NA-0081](notas-del-asistente.md#na-0081--ax-05-suficiencia-documental-del-contraste).

## 2. Dos ejes de clasificación

Se conserva la clasificación documental existente de cada cuaderno (D, H, P, E y las convenciones del epílogo, incluida R). No se cambia retroactivamente el significado de sus siglas. Para el registro maestro se proponen campos explícitos, no una escala única:

| Tipo de entrada | Etiqueta nueva (campo tipo) | Significado |
|---|---|---|
| Hipótesis | H | Pregunta o explicación susceptible de contraste. |
| Fundamentación | D | Fuente primaria o secundaria identificada y contrastada en su alcance. |
| Postulado del autor | A | Decisión arquitectónica; no prueba de viabilidad. |
| Inferencia asistida | I | Deducción o propuesta derivada, atribuida separadamente. |
| Procedimiento experimental | P | Prueba propuesta o diseñada; sin resultado implícito. |
| Evidencia | E | Artefacto y resultado de ejecución, con condiciones y límites. |
| Integración teórica | T | Decisión fundamentada de integrar, delimitar o rectificar el corpus. |

En otro campo se conserva el grado de recuperación y atribución de fuentes del epílogo; R señala recuperación parcial pendiente de corroboración, no un tipo de hipótesis. Las etiquetas nuevas no elevan automáticamente entradas antiguas ni sustituyen los identificadores GCC/Gentoo ni la distinción de evidencia histórica. La autoría y el estado de validación son campos separados.

Aplicadas a la [idoneidad instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md), estas distinciones impiden convertir una referencia técnica de Linux en prueba de maGNUx, o una fuente compilable, un ejemplo de salida o un plan de ensayo en evidencia E. La referencia de Linux describe sus medios; la asunción instrumental fija qué se espera de ellos; el postulado y la propuesta expresan lo que se quiere contrastar. Solo el resultado observado de una ejecución con condiciones identificadas acredita aquello que efectivamente se ensayó. Una divergencia no se atribuye de antemano al instrumento ni a la composición propia.

En un control negativo, la condición esperada no es inmovilidad global del sistema sino ausencia atribuible de efectos no autorizados en el ámbito protegido, con evidencia y medidas de protección previstas por separado. Fijar ese ámbito y sus controles antes del ensayo; una coincidencia de instantáneas no acredita por sí sola ausencia de efectos transitorios o de divulgación. Distinguir rechazo de admisión, fallo durante actuación e incertidumbre, sin corregir resultados retrospectivamente. [Precisión de Z-R102](../../zalty/zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026).

Las inferencias ad hoc del asistente se registran en [Notas del asistente](notas-del-asistente.md), con puntos de conexión, origen, estado y rectificaciones. Este cuaderno complementa el registro maestro; no sustituye el juicio de aceptación del autor.

## 3. Registro maestro inicial

El registro siguiente es un **índice inicial de líneas de investigación**, no inventario exhaustivo de ensayos históricos ni certificación de teoría. Los IDs M-xx son referencias editoriales nuevas. Cada línea puede contener varios ensayos; no se suma una fila como un ensayo. No se contabiliza un ensayo sin identificador, protocolo y artefacto.

| ID | Línea / postulado o hipótesis | Fundamento disponible | Pruebas propuestas / referencia | Estado inicial de este registro |
|---|---|---|---|---|
| M-01 | Transversalidad, lobbies y barrera de coherencia | [Anillos](../arquitectura/08-anillos-anclajes-arranque.md), [definición](../arquitectura/09-transversalidad-semiotica.md) | TS-P01–03, TS-P06 | A/P; sin nueva E |
| M-02 | Polarización y fundamento sistémico de Alfa | [Transversalidad](../arquitectura/09-transversalidad-semiotica.md), [evidencia Alfa](../propuesta-tecnica/04-alfa-observabilidad-spec.md) | TS-P04–05 | A/H/P; sin nueva E |
| M-03 | Coexistencia y metaconfiguración del mismo kernel | [Nota técnica](metaconfiguracion-xgnuped.md) | Programa A/B/A y concurrencia | A/D/P; sin nueva E |
| M-04 | Continuidad, suficiencia y ventana testigo | [Hélice](../manifesto/04-helice-alfa-continuidad.md), [horizonte](../manifesto/05-horizonte-identidad-temporal.md) | Z-H existentes; observabilidad | H/P; sin nueva E |
| M-05 | Automatización especializada de recorridos de ingeniería | Este método; [laboratorios](../laboratorios/README.md) | ME-P01–03 | A/H/P; sin nueva E |
| M-06 | Especialización identitaria / IPU | [Horizonte de hardware](horizonte-hardware-zalty.md) | Z-H06 como pregunta futura condicionada | H de horizonte; sin nueva E |
| M-07 | Trazabilidad de constitución del kernel | [Cuadernos GCC](gcc/README.md), [Gentoo](../laboratorios/gentoo/README.md) | G01–G04; conservar IDs existentes | D/P según cuadernos; sin recuento nuevo |

Un registro de prueba individual deberá relacionar: ID estable, hipótesis/postulado y referencias exactas (versión/commit), autoría, procedimiento y prerequisitos, versión del protocolo, criterios y umbrales previos, controles, datos/artefactos y hashes cuando proceda, entorno y configuración, resultado y limitaciones, ejecución/reproducción, revisión y decisión de incorporación al corpus con justificación. No se requiere aquí formato de base de datos ni API. Un mismo artefacto puede respaldar más de una hipótesis; se cuentan identificadores únicos y se mantiene la relación muchos a muchos.

| Indicador para futuras revisiones | Regla de cómputo | Valor de esta actualización |
|---|---|---|
| Pruebas postuladas | IDs de preguntas experimentales distintas | Sin censo global |
| Pruebas diseñadas | Protocolos completos, versionados y con criterio previo | Sin censo global |
| Pruebas ejecutadas | Ejecuciones con evidencia recuperable; distinguir IDs de ensayos y repeticiones | 0 nuevas |
| Pruebas reproducidas independientemente | Replicaciones revisadas, con condiciones y discrepancias | 0 nuevas |
| Resultados favorables, refutaciones e inconcluyentes | Clasificar por hipótesis y alcance, no por deseo del autor | 0 nuevos |
| Pruebas incorporadas al corpus teórico | IDs cuya evidencia ha pasado una decisión de revisión T | 0 nuevas |

No implica que el repositorio no contenga trabajos o evidencias anteriores; no se ha auditado aquí el censo histórico. No se introduce una tasa artificial de madurez ni se da por formalizado un corpus integral. Conservar evidencia negativa y registrar cambios de criterio en vez de reetiquetar resultados antiguos.

## 4. De la investigación manual a Alfa

**Postulado del autor:** el recorrido que hoy hacemos manualmente constituye la referencia del conocimiento que se quiere hacer automatizable; en la formulación inicial Alfa designaba una IA sistémica capaz de inferir desde el metal por contratos y semiosis. La precisión del 08-12 denomina Alfabeth al agente IA y Alfa al Metal User ordinario. La metodología define las condiciones de investigación de esa capacidad inferencial: discriminar conocimiento, hipótesis, prueba, evidencia e insuficiencia de información.

**Propuesta asistida:** separar automatización operativa (ejecución de procedimientos definidos) y automatización evolutiva (observación de recurrencias, propuestas de mejora y generación de preguntas de contraste). La segunda no es autorización automática para modificar su código, contratos, privilegios, política, firmware o criterios de aceptación. Mantener separación entre proponente, verificador y autoridad competente; validar fuera del ámbito que propone cuando sea necesario. Los cambios candidatos se ensayan con recursos y mandato autorizados, control de versiones, evidencia reproducible, límites de impacto y mecanismos de restitución. No se presume que Alfa pueda cambiar autónomamente su propia constitución.

La polarización semiótica y la transparencia de Trilobytes permiten orientar las inferencias hacia ámbitos y relaciones legitimados; el proceso de investigación aporta criterios para contrastar y abstenerse. [Definición constitutiva](../arquitectura/09-transversalidad-semiotica.md). La hélice de continuidad incluye, por tanto, el aprendizaje sobre los métodos empleados para mejorar el sistema, no solo el cambio de versión del sistema.

## 5. Pruebas de método (P)

- ME-P01: elegir una tarea ya recorrida manualmente, por ejemplo inventario y verificación de un artefacto de compilación o navegación documental; especificar entradas, salidas, invariantes y fallos. Comparar procedimiento manual y automatizado con casos normales, ambiguos y negativos, medir reproducibilidad, errores, coste y tiempo. No seleccionar solo casos favorables.
- ME-P02: en un entorno de ensayo y con datos controlados, registrar observaciones de un procedimiento repetitivo y generar una propuesta de mejora; separar evidencia, hipótesis y cambio candidato. Comparar con referencia humana y criterios prefijados. Verificar que la máquina puede declarar insuficiencia y que no puede aplicarse una modificación sin autorización.
- ME-P03: someter una propuesta de mejora a validación independiente, casos de regresión, rollback cuando sea posible y revisión del corpus. Incluir mejora falsa o perjudicial para demostrar rechazo. Medir beneficio y daño, no únicamente velocidad.

Los IDs y las métricas son propuestas; faltan protocolos cerrados, umbrales y ejecución. Gentoo mantiene prioridad metodológica; Slackware, Arch y LFS conservan sus alcances y no reciben resultados extrapolados. El trabajo GCC continúa como corpus separado; no se cambia su cola por esta aprobación.

**maGNUx declara; Zalty ensaya; la evidencia corrige; el corpus madura.**

## 6. No fragmentación constitutiva y factorización por release — 08-12-2026

**Principio aprobado por el autor:** maGNUx promueve el estudio, disección, factorización y adaptación de ingenierías existentes para evitar la proliferación innecesaria de mecanismos funcionalmente equivalentes y preservar la coherencia de su arquetipo antes de materializarlo. La incorporación se condiciona a adaptabilidad arquitectónica, legitimidad contractual, compatibilidad de licencias y acreditación experimental.

El arquetipado produce un boceto; arquitectar el boceto produce una maqueta; programarla permite experimentar y acreditar el conjunto o sus partes, pulirlas y ponerlas en marcha cuando proceda. No se confunde funcionamiento con conformidad. La evidencia puede revisar cualquier fase, incluido el fundamento.

La factorización es un instrumento, no un objetivo autónomo. El autor propone estudiar los factores de ingenierías externas según las necesidades de cada release, contrastar si sus primos constituyentes admiten un exponente reproducible, si requieren otro exponente o si es preciso constituir un primo fundamental propio de maGNUx. Las definiciones operativas y las métricas son todavía propuestas de investigación. Se estudian factores reutilizables antes de introducir código nuevo, sin eliminar separaciones necesarias para seguridad, competencias o recuperación.

Las iniciativas de NixOS (especificaciones contractuales del metal) y Kubernetes (semiosis, especialmente xGNUpeD) se abren a investigadores y comunidades interesados, sin exigir adopción de Zalty OS. Los resultados propios se publicarán conforme a la madurez de cada release, distinguiendo hipótesis, experimentos, resultados negativos o inconcluyentes y acreditaciones. No se exige concluir ambas investigaciones para acreditar R1. No se promete calendario ni reutilización de código ajeno.

[Programa de factorización e iniciativas abiertas](../manifesto/horizonte-factorizacion-ingenierias.md) · [Arquetipado](../manifesto/horizonte-arquetipado.md) · [Primer hito ROOT](../../zalty/reingenieria/constitucion-userland/01-hito-root.md).

## 7. Preservación del camino crítico y encapsulación posterior — 08-12-2026

**Rectificación de prioridad del autor:** no convertir una consecuencia tecnológica inferida en un nuevo objetivo previo. Primero alcanzar los objetivos constitutivos de la release, experimentar y acreditar; después encapsular los resultados asequibles. El initramfs semiótico y los videojuegos de diagnóstico son realizaciones distributivas opcionales, no requisitos de R1 ni de releases posteriores. El uso de initramfs convencional cuando sea necesario sigue permitido. Conservar propuestas en el horizonte y reabrirlas cuando sus fundamentos sean acreditables. La hélice no justifica reiniciar indefinidamente el camino crítico. [Colección distributiva](../../zalty/zalackware/encapsulaciones-testigo.md).

## Estabilidad del ensayo y contraste externo — 15-12-2026

Fijar protocolo, fuentes, configuración y criterios antes de ejecutar; separar nuevas inferencias del ensayo activo. Toda revisión de criterio se versiona, justifica y contrasta de nuevo cuando proceda. No congelar el vocabulario de investigación ni convertir horizontes en requisitos. La revisión asistida por otra IA es contraste documental, no acreditación independiente de ejecución ni autoridad constitutiva. [Registro del contraste](contraste-externo-ia-20261215.md).
