# Hardware de referencia, especialización discreta y horizonte tecnológico de Zalty

> [⬆ Notas](README.md) · [📚 Documentación](../README.md) · [🏠 Inicio](../../README.md)

**Fecha:** 02-12-2026. **Estado:** horizonte del autor y propuesta de ingeniería, no compromiso industrial, adquisición ni plan de fabricación.

## 1. Coherencia estructural, concurrencia y economía

El autor distingue la deducción estructural de nuevas partes a partir de competencias discretas de la viabilidad económica de su materialización. La analogía del puente ilustra un ingeniero que anticipa una transformación estructural (por ejemplo, hacia una catenaria) a partir de las tendencias de carga asociadas al desarrollo industrial. No presupone que toda carga exija esa solución ni que la ingeniería informática carezca siempre de consecuencias humanas. La analogía distingue anticipación de necesidad, evolución de condiciones y decisión económica; no constituye un cálculo estructural real.

En maGNUx se pretende formalizar competencias, reconocer recurrencias y estudiar la especialización de operaciones antes tratadas de modo generalizado. El autor anticipa que la concurrencia de competencias discretas coherentes se manifestará con el tiempo; el momento vendrá marcado por el mercado y su demanda. Esta es una expectativa estructural del autor, no una fecha, prueba de inevitabilidad industrial ni demostración de rentabilidad. La formalización y la tecnología disponible deben contrastarse sin confundir la posibilidad técnica con la viabilidad económica.

## 2. Rectificación del horizonte IPU

La IPU (Identity Processing Unit, denominación de trabajo) es una de las especializaciones que se vislumbran en el horizonte de maGNUx. No es requisito para la mediación de Alfabeth, ni condición material obligatoria para Alfa como Metal User ordinario, ni una unidad cuyo diseño industrial deba emprender ahora Zalty. El alcance sistémico de la mediación se deriva de [Trilobytes y la semiosis contractual](../arquitectura/09-transversalidad-semiotica.md); Alfa no depende de que esa mediación esté habilitada. NPU, GPU, CPU, seL4 u otros soportes son medios candidatos, con condiciones verificables.

La hipótesis previa de una función especializada de registro, procedencia, identidad y continuidad se conserva como posible dirección de estudio, no como una especificación cerrada de lo que sería la IPU. Una implementación puede ser software, lógica dedicada o tecnología futura; no se presupone chip, ISA, interfaz, calendario, fabricante ni nombre comercial exclusivo. No hay necesidad de que Alfa demuestre una carencia de hardware para justificar la deducción estructural inicial. Una evidencia futura puede contrastar, modificar o refutar la conveniencia de la especialización. Solo una concurrencia tecnológica y económica justificada habilitaría plantear su materialización industrial.

La [formulación anterior](https://github.com/DeRootty/maGNUx/blob/ec2355b1c2c5ed41c1b7c3f92158def2b36fc43c/docs/manifesto/05-horizonte-identidad-temporal.md) subordinaba el modo ordinario futuro de Alfa a soporte IPU. Esa regla queda rectificada, no se conserva como requisito vigente. Se preservan las preguntas sobre continuidad de identidad, testigo temporal, garantías y comparación de costes. El ensayo Z-H06 solo sería pertinente cuando existan operaciones formalizadas y una hipótesis concreta de especialización que comparar, no una obligación de simular un chip inexistente.

## 3. Una plataforma de referencia antes de generalizar

**Aportación del autor:** una vez fundamentadas y contrastadas las piezas constitutivas, considerar hardware concreto para maquetar Zalty y, a partir de esa experiencia, vislumbrar equipos con Zalty OS de serie. No se selecciona hardware ahora.

**Propuesta asistida, no compromiso:** 

| Etapa | Finalidad | Condición de avance |
|---|---|---|
| I. Hardware comercial de laboratorio | Acotar variables, estudiar y reproducir constitución/contratos/continuidad. | Fundamentos y protocolos identificados; plataforma recuperable. |
| II. Plataforma de referencia Zalty | Definir configuración reproducible, compatibilidad y perfiles de prueba. | Evidencia de funcionamiento, recuperación, mantenimiento y límites. |
| III. Eventual equipo con Zalty OS de serie | Materializar un producto mantenible y soportado, posiblemente con un OEM/ODM. | Madurez de Zalty y justificación técnica, económica, de soporte y demanda. |

El hardware de referencia debe orientarse por los postulados y las pruebas, sin convertir un equipo particular en la definición de maGNUx. Posibles criterios de selección: documentación y soporte Linux, firmware/arranque trazables, recuperación y consola, CPU y memoria suficientes, IOMMU cuando se requiera, almacenamiento y controladores, acceso a recursos heterogéneos si el ensayo lo necesita, disponibilidad y coste total de mantenimiento. No se impone ISA x86_64 a toda implementación ni NPU/GPU/IPU a la primera maqueta. Los laboratorios existentes conservan sus referencias. En las primeras etapas, reproducibilidad y control importan más que potencia máxima.

El paso a un producto requeriría evaluar además actualización y soporte, seguridad, garantías, suministro, accesibilidad y condiciones regulatorias pertinentes. No se aprueba compra, fabricante, presupuesto ni fecha. No se presume que un equipo preinstalado deba contener silicio propio. Las evidencias de Alfa podrían informar futuras decisiones de ingeniería, sin convertir las sugerencias del observador en autoridad ni en una predicción de mercado.

## 4. Regla de continuidad

El [método de investigación](metodologia-investigacion.md) permite identificar operaciones discretas, formalizar criterios, repetir pruebas y estudiar su automatización. La especialización se evalúa por comportamiento, coste, consumo, garantías, interfaces, dependencias y mantenimiento; no por novedad. Los resultados se integran en el corpus solo con evidencia pertinente y decisión trazable. La hipótesis de IPU permanece en el horizonte, sin condicionar el desarrollo presente de maGNUx/Zalty.
