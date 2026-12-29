# Composiciones candidatas y relaciones DER

> [Índice](../README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

Las siguientes relaciones son hipótesis I/H y no implican composición técnica directa de VLAN, MACsec, Team o HSR/PRP. Parten de analogías documentadas entre sensibilidades; primero contrastar cada factor delimitado, luego diseñar un caso conjunto si existe instrumento y necesidad compatible. No se constituye ningún primo ni se afirma equivalencia del comportamiento entre proveedores.

## CIE-DER-0001

**Nombre:** admisión, actuación diferida y observación del efecto.

- [FIE-DER-0001](../factores/FIE-DER-0001.md) — autoridad sobre recursos compartidos.
- [FIE-DER-0003](../factores/FIE-DER-0003.md) — temporalidad de acción, reacción y efecto.
- [FIE-DER-0007](../factores/FIE-DER-0007.md) — identidad nominal y condiciones de admisión.

**Tipo y motivo:** posible composición, no dependencia confirmada. La autoridad de admisión, el significado de la entrada admitida y la culminación material de un efecto pueden corresponder a estados distintos. Una futura maqueta podría distinguirlos explícitamente sobre un recurso compartido y una operación diferida, sin asignar competencias ni elegir mecanismo. Comparar factores aislados; después plantear interacción con admisión válida e inválida, cancelación, observación intermedia y protección del recurso. Estudiar posibles efectos de la composición en continuidad, autoridad y coste.

**Estado:** candidato I/H, protocolo conjunto pendiente, cero ejecuciones. No se presupone que los tres proveedores Linux formen una sola cadena ni que valga para toda operación del kernel.

## CIE-DER-0002

**Nombre:** estado de recurso, restitución y retirada material.

- [FIE-DER-0004](../factores/FIE-DER-0004.md) — ausencia, valor, representación.
- [FIE-DER-0005](../factores/FIE-DER-0005.md) — vida lógica y material.
- [FIE-DER-0006](../factores/FIE-DER-0006.md) — validación y restitución.

**Tipo y motivo:** posible composición, no equivalencia. Diferenciar el estado expuesto, el objeto real y su vida puede evitar deducir restitución universal desde un error o desde una vista sin entradas. Plantear contraste combinado en una maqueta controlada solo después de disponer de evidencia individual, definir cuándo se observa un recurso y qué efecto se considera revertido. Incluir concurrencia, errores, retirada y verificación de efectos no autorizados en el ámbito fijado.

**Estado:** candidato I/H, sin acuerdo de diseño ni protocolo, cero ejecuciones. No se presupone interconexión de las estructuras privadas de VLAN/MACsec, borrado seguro ni imposición de un mecanismo de gestión de referencias.

## Criterio transversal

Registrar relación, dirección, granularidad, justificación, alternativa, evidencia y límites. Conservar resultados negativos e incompatibilidades. Si otro ámbito reutiliza una sensibilidad, referenciar su ID original y justificar el uso, sin que madurez o éxito se transfieran automáticamente.
