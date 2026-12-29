# Método transversal de factorización y composición

> [Índice](README.md) · [Ingeniería emergente](README.md) · [Inicio de maGNUx](../../README.md)

## Fundamentos y unidad de estudio

El [horizonte de factorización](../manifesto/horizonte-factorizacion-ingenierias.md) establece el principio del autor de identificar factores de las ingenierías existentes, estudiar sus primos y exponentes, y constituir un primo propio solo cuando se justifique su necesidad. Este documento desarrolla un **método de trabajo I/P**, no añade un axioma ni redefine esos términos.

- **Factor candidato:** unidad funcional delimitada por entradas, salidas, efectos y condiciones, a una granularidad y necesidad declaradas. Puede ser una capacidad, mecanismo de restricción, regla de admisión, representación, ciclo de vida u operación instrumental. No es automáticamente un primo.
- **Primo:** unidad no descomponible en unidades pertinentes al objetivo y granularidad escogidos. Su condición requiere contraste, no se presume.
- **Exponente:** multiplicidad observada o necesaria bajo una unidad de medida explícita. No usar número de archivos, llamadas o instancias por defecto. Registrar medida, ámbito y condiciones antes de comparar. Los exponentes quedan indeterminados en la apertura.
- **Primo constitucional propio:** candidato a constituir únicamente ante una insuficiencia demostrable de alternativas y composiciones existentes. La justificación y la incorporación requieren decisión del autor.

La analogía factorial no supone factorización única, equivalencia algebraica, MCD/mcm calculables ni adopción de subsistemas completos. Una coincidencia de nombre, ABI o fin no prueba equivalencia de capacidades. El aislamiento requerido por seguridad, autoridad o continuidad no es redundancia eliminable.

## Secuencia de maduración

| Paso | Producto | Control |
|---|---|---|
| Detectar | Observación de sensibilidad y referencia fijada | Diferenciar hecho documentado D, deducción I y pregunta H. |
| Delimitar | Factor candidato FIE | Necesidad, alcance, entradas, salidas, autoridad, efectos, estado, temporalidad, precondiciones, recursos, daños posibles y límites. No asignar una competencia maGNUx. |
| Comparar | Relaciones justificadas | Alternativas, equivalencia parcial, dependencia, conflicto, composición candidata. No duplicar factores por nombres o ámbitos. |
| Proponer | Pregunta de laboratorio PLE | Diseñar más tarde el protocolo completo: perfil, controles, métricas, umbrales previos, reversibilidad, autorizaciones. No contar propuesta como ejecución. |
| Contrastar individualmente | Evidencia EIE con alcance | Fijar baseline y variar una condición cuando proceda; casos normales, negativos y límites. Separar ausencia de evidencia de refutación. |
| Combinar | Composición candidata CIE | Seleccionar interacciones justificadas; contrastar comportamiento aislado frente a combinado, ordenar dependencias y medir efectos de interacción. No inferir independencia ni probar todas las combinaciones sin necesidad. |
| Decidir | Valoración revisable | Reproducir, adaptar, recomponer, constituir, descartar o mantener indeterminado conforme a evidencia, arquitectura, licencia y decisión del autor. |

## Relaciones y reutilización transversal

La identidad de un factor se conserva aun si se usa en otro ámbito. En el registro, la relación muchos a muchos tiene tipo: requiere, restringe, posible equivalencia, posible composición, incompatibilidad, especialización o uso transversal. Toda relación tiene dirección cuando proceda, justificación, evidencia y estado. Un candidato puede dividirse con nuevos IDs y relación «derivado de», o quedar sustituido preservando el anterior. No duplicar ni borrar su historial.

Separar capacidad, autoridad, recurso, contexto, observación, continuidad y efectos. En un contraste combinado registrar tanto los resultados individuales como la interacción; la suma de dos ensayos positivos no acredita la composición. El diseño factorial de experimentos puede emplearse con niveles y controles explícitos cuando sea pertinente; no confundirlo con la analogía conceptual de factorización ni imponerlo a toda prueba.

## Suficiencia y evidencia

Aplicar la [condición documental AX-05](../notas/metodologia-investigacion.md#condicion-documental-ax-05) por afirmación y perfil: fuente, alcance, configuración, expectativas, autoridad, límites. Un reactivo de laboratorio no es evidencia E; solo una ejecución recuperable, con protocolo y entorno fijados, puede recibir ese estado en su alcance. Conservar los resultados favorables, negativos e inconcluyentes, revisiones y rectificaciones. Si cambia un criterio, documentar la revisión antes de repetir.

[Plantillas](plantillas/README.md) · [Gobierno](gobierno.md) · [Ámbitos](ambitos/README.md).
