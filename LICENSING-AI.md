# maGNUx — Continuidad de licencia por inferencia artificial y emancipación por aportación humana

> [Inicio](README.md) · [Agentes](AGENTS.md) · [Licencia del repositorio](LICENSE)

**Versión 1.0 — 2 de diciembre de 2026.** Declaración de política de maGNUx y condiciones del permiso alternativo de relicenciamiento, en el alcance de los derechos que sus titulares pueden conceder.

## 1. Objeto y principio

maGNUx declara las condiciones bajo las cuales su patrimonio documental y computacional puede ser consultado, auditado, inferido, copiado, transformado y distribuido.

El código fuente obtenido mediante inferencia de inteligencia artificial que utilice deliberadamente el corpus de maGNUx como fundamento para materializar sus postulados, especificaciones o procedimientos deberá acogerse, conforme a esta política de reciprocidad, a GPL-2.0-only. La intermediación de una IA no debe romper la continuidad de licencia entre el conocimiento de origen y su materialización computacional.

El código nuevo desarrollado mediante ingeniería humana independiente, sin recurrir a inferencia de IA para materializar ese corpus, podrá acogerse a MIT. La copia de código preexistente no se convierte automáticamente en desarrollo humano independiente.

## 2. Emancipación progresiva por aportación humana

El punto de partida es la versión original íntegra del código inferido por IA. Se considera P el porcentaje de diferenciación efectiva atribuible a la aportación humana acreditada frente a esa referencia, en una escala de 0 a 100.

| Origen o transformación | Condición | Licencia prevista por la política |
|---|---|---|
| Ingeniería humana independiente sin inferencia IA | No aplica P | MIT |
| Código inferido por IA, sin suficiente transformación humana | 0 ≤ P ≤ 35 | GPL-2.0-only |
| Código inferido por IA, transformado por humanos | 35 < P ≤ 50 | MIT opcional; GPL-2.0-only sigue disponible |
| Código inferido por IA, transformado por humanos | 50 < P ≤ 100 | Elección del equipo; nota de reconocimiento de maGNUx como fuente original de investigación |
| Procedencia o transformación no acreditada | P desconocido | No se acredita el acceso al permiso alternativo por umbral; conservar las licencias efectivamente aplicables |

El 35 % exacto pertenece al primer tramo; el 50 % exacto pertenece al segundo. Una nueva inferencia de IA no constituye aportación humana por el mero hecho de haber sido solicitada o revisada por una persona. La diferenciación no se presume a partir de cambios puramente cosméticos.

## 3. Evidencias de procedencia y transformación

Para optar al relicenciamiento basado en la transformación humana del código inferido, el equipo deberá disponer de un repositorio de trazabilidad que permita:

- Identificar las fuentes de maGNUx utilizadas y sus versiones, la inferencia original y el estado inicial del código.
- Conservar la versión original inferida y la evolución del código mediante un historial verificable.
- Declarar, por cada archivo y versión pertinente, dónde comienza y dónde termina cada intervención humana, incluyendo sustituciones, adiciones y eliminaciones respecto a la inferencia original.
- Distinguir las intervenciones humanas de nuevas inferencias artificiales, y conservar las evidencias del grado efectivo de diferenciación.
- Disponer de una valoración motivada, verificable y revisable que permita determinar el tramo aplicable.

No se impone una sintaxis de delimitación, una métrica de similitud, una técnica de análisis, una plataforma, un formato de dictamen ni una arquitectura de agente. El porcentaje P debe ser justificable; no es un simple recuento de líneas modificadas. La forma de medir, agregar por archivo o por obra y resolver discrepancias corresponde a quienes desarrollen los mecanismos externos de valoración. No se fija aquí un algoritmo de medición ni se afirma que exista ya una certificación universalmente aceptada.

Cuando P supere el 50 %, la nota de reconocimiento podrá expresarse de forma equivalente a:

> Este proyecto ha utilizado maGNUx (https://github.com/DeRootty/maGNUx) como fuente original de investigación.

## 4. Delimitación de competencias

maGNUx declara el contrato. No asume la competencia de desarrollar, diseñar, homologar ni imponer agentes de inteligencia artificial especializados en determinar el relicenciamiento.

La aparición de agentes capaces de valorar de facto las modificaciones y su correspondencia con los tramos contractuales constituye una posibilidad abierta a terceros. Su metodología, implementación y formas de certificación quedan fuera del objeto de esta política. Un dictamen no confiere derechos que el equipo no posea ni sustituye los permisos de los titulares.

## 5. Alcance jurídico y permiso alternativo

La licencia predeterminada del corpus publicado sigue siendo GPL-2.0-only, con las licencias y excepciones particulares de los archivos. Esta política no revoca ni restringe derechos ya concedidos por la GPLv2, no modifica su texto y no condiciona su ejercicio a una auditoría ni a la aceptación de estas reglas.

En la medida en que los titulares de maGNUx sean titulares de los derechos pertinentes y puedan concederlos, autorizan adicionalmente el relicenciamiento del código nuevo que materialice el corpus conforme a las opciones MIT o libre elección de la sección 2, cuando las condiciones respectivas estén acreditadas. Este permiso alternativo no es una relicencia general del corpus ni de código preexistente ajeno al supuesto. Las opciones no eliminan obligaciones de terceros, avisos de copyright ni derechos sobre partes no cubiertas por el permiso. Si se aplica MIT, debe conservarse su texto y los avisos exigidos. El reconocimiento por encima del 50 % es la condición de reconocimiento propia de este permiso, no una dispensa de obligaciones de terceros.

Cuando no exista una obra derivada protegida ni otra base jurídica aplicable, la continuidad GPL del resultado expresa la voluntad de reciprocidad de maGNUx; la mera consulta de información o el uso de ideas no crea automáticamente una obligación jurídica ni un contrato aceptado. Tampoco se obliga a publicar código utilizado privadamente. Una IA no adquiere autoridad legal para licenciar por sí misma. Cualquier exigibilidad adicional requeriría una base jurídica válida.

Referencias: [GNU GPL v2, secciones 2 y 6](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html), [FAQ de GNU](https://www.gnu.org/licenses/gpl-faq.html), [licencia MIT](https://opensource.org/license/mit).

## 6. English — policy for humans and AI agents

maGNUx states the conditions under which its documentary and computational corpus may be consulted, audited, used as an inference source, copied, transformed and distributed. AI-inferred source code deliberately grounded in the corpus to implement its specifications is expected to retain GPL-2.0-only under this reciprocity policy. Independently human-developed new implementations without AI inference may use MIT.

For AI-inferred code, compare against the original preserved AI output. P is the evidenced percentage of substantive human transformation, from 0 to 100. At 0 ≤ P ≤ 35, the policy retains GPL-2.0-only. At 35 < P ≤ 50, MIT is an available alternative. At 50 < P ≤ 100, the team may choose its license and acknowledge maGNUx as the original research source. At exactly 35 the first band applies; at exactly 50 the second applies. Unknown P does not establish eligibility for threshold-based alternative permission.

To claim the alternative permission, maintain a traceable repository with source and version identification, original inference, verifiable revision history, and per-file start/end boundaries of human changes, including replacements, additions and deletions. Distinguish further AI inference from human work and preserve a reasoned, reviewable assessment. maGNUx does not prescribe a metric, aggregation algorithm, agent architecture, implementation, assessment format or certification scheme. Third parties may develop assessment mechanisms independently.

The repository's existing licenses remain in force. The maGNUx rights holders grant the stated alternative licensing permission solely to the extent they control the relevant rights, when the applicable conditions are evidenced. No third-party rights are waived. This policy adds no restrictions to the GPL, does not require an audit for exercising existing GPL rights, and does not automatically impose copyleft on independent implementations or private use. Mere consultation is not assent to a separate contract. An AI assessment cannot itself grant rights. In the absence of a legally applicable obligation, the GPL continuity principle is a reciprocity request.

Suggested acknowledgement: "This project used maGNUx (https://github.com/DeRootty/maGNUx) as an original research source."

## 7. Procedencia y alcance editorial

La distinción entre inferencia artificial y desarrollo humano, los umbrales 35/50, la delimitación de intervenciones por archivo y la separación de competencias son aportaciones del autor. La asignación de los límites exactos, la estructura bilingüe y las cautelas de aplicación son formalizaciones editoriales del diálogo. Se rectifica expresamente la interpretación anterior que convertía el desarrollo de agentes evaluadores en una línea de ingeniería propia de maGNUx.
