# Horizonte tecnológico — Testigos de ejecución y soberanía mantenible

> [Manifiesto](README.md) · [Hélice y Alfabeth](04-helice-alfa-continuidad.md) · [SEMIX](../lenguajes/semix/README.md)

**Estado:** propuesta de horizonte tecnológico. No describe una implementación ni acredita resultados.

## Acordar qué merece quedar registrado

La soberanía que propone maGNUx incluye la capacidad de mantener un sistema funcional, entender cómo se degrada y comprobar si una intervención prolonga su vida útil. Para ello no basta con registrar más: hay que decidir de antemano qué necesitará saber la siguiente vuelta de la hélice.

SEMIX ofrece a arquitectos e ingenieros un marco común para acordar, desde el arquetipo de una aplicación, un servicio, un demonio, un protocolo o un nodo, **qué puntos de su flujo son críticos para el análisis y el control**. La analogía es el APPCC: se identifica qué puede fallar, dónde se puede observar o controlar y qué testigo permitirá comprobarlo. SEMIX no elige esos puntos ni garantiza que el control funcione.

Cada testigo debe responder a una pregunta de la hélice: qué se esperaba, qué se observó, en qué condiciones y qué referencia permitirá comparar ambos resultados. Si un dato no ayuda a comparar, inferir o decidir en una vuelta posterior, no se registra para este fin.

## Del testigo al mapa de ejecución

La memoria semiótica conserva las relaciones entre **ID** (qué binario o componente intervino), **Action** (qué se intentó bajo qué contrato) y **Reaction** (qué resultado se observó). El Feed ordena esos testimonios en el tiempo. Un éxito comparable puede servir de referencia tanto como una excepción o un fallo. Una partición dedicada es una forma posible de conservar y consultar ese mapa incluso desde un entorno de rescate; no se prescribe un formato de disco.

Esta lectura del testimonio de ejecución no redefine los términos declarados del contrato: la [ficha relacional](../relaciones/ficha.md) separa las condiciones y el resultado esperado de la observación histórica. Un guard puede testimoniar legítimamente una denegación antes de que exista una actuación del kernel; su testigo no es un retorno del motor. Si la actuación comenzó, distinguir los efectos verificados, parciales, recuperados o inciertos. El testigo no concede acceso, no debe revelar datos protegidos y su mera presencia o ausencia no demuestra todos los efectos. [Z-R102](../../zalty/zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026).

## De la inferencia a la siguiente vuelta

Alfabeth puede usar el mapa para proponer una causa y una mejora, dejando explícito lo que la evidencia no permite concluir. El motor de la hélice hace repetibles las comprobaciones acordadas. La autoridad competente decide qué intervención se ensaya; proponerla no autoriza a aplicarla ni a publicarla.

La vuelta siguiente contrasta si la reparación evitó la recurrencia por la misma causa o, cuando el desgaste no puede evitarse, si alargó el intervalo entre fallos comparables o hizo la degradación más gradual y detectable. **SEMIX no evita el fallo: ofrece el marco para acordar los testigos que permiten inferir, intervenir y comprobar.**

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../README.md)

<!-- magnux:navigation:end -->
