# Preguntas de laboratorio DER

> [Índice](../README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

Preguntas de ensayo P: ninguna ejecución, protocolo completo ni umbral aceptado. Las preguntas no autorizan iniciar la ejecución; no se modifican los procedimientos de laboratorio vigentes. Antes de diseñar, aplicar AX-05, verificar perfil (incluidos recursos, dependencias y autoridad), preparar controles y fijar criterios previos. La semilla y la prioridad de arranque conservan su orden.

Cada propuesta compara el contrato de origen en perfiles identificados de los dos cortes cuando resulte posible, con baseline, caso normal, negativo, límites, efectos observables y dependencia del instrumento. No usar datos de producción, no atribuir observaciones a causas sin controles ni certificar éxito por ausencia de error.

## PLE-DER-0001

**Factor:** [FIE-DER-0001 — Autoridad en vínculos y objetos compartidos](../factores/FIE-DER-0001.md). **Estado:** propuesta preliminar P, no ejecutada.

Contrastar autorización y rechazo para pares de namespaces/credenciales, observar solo efectos atribuibles en el ámbito protegido, incluir casos negativos, referencias y rollback.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** Separar autoridad nominal de autoridad material; no asignar ningún dominio maGNUx.

## PLE-DER-0002

**Factor:** [FIE-DER-0002 — Granularidad direccional de la acción](../factores/FIE-DER-0002.md). **Estado:** propuesta preliminar P, no ejecutada.

Comparar cuatro estados RX/TX, setter agregado, transiciones parciales, tráfico de ambos sentidos, observación y eventos.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** Una representación agregada puede ocultar estados parciales; no convertir la conjunción de team en regla universal.

## PLE-DER-0003

**Factor:** [FIE-DER-0003 — Separación temporal de acción, reacción y efecto](../factores/FIE-DER-0003.md). **Estado:** propuesta preliminar P, no ejecutada.

Registrar orden de eventos, llamada/retorno, observaciones intermedias y efecto final en ambos cortes; contrastar cambios rápidos y baja, con controles de cancelación y ausencia de plazo garantizado.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** No atribuir una nueva semántica de Reaction ni un tiempo real certificado.

## PLE-DER-0004

**Factor:** [FIE-DER-0004 — Distinción entre ausencia, valor y residuo material](../factores/FIE-DER-0004.md). **Estado:** propuesta preliminar P, no ejecutada.

Comparar alta de no-cero, puesta a cero, cero inexistente, lectura simultánea y baja; medir representaciones observadas, resultado, error de reserva y vida de nodo, con perfil fijado.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** No imponer que toda ausencia de contrato sea semánticamente cero.

## PLE-DER-0005

**Factor:** [FIE-DER-0005 — Vida lógica y vida material de un recurso](../factores/FIE-DER-0005.md). **Estado:** propuesta preliminar P, no ejecutada.

Comparar última referencia, baja y descarga con actividad controlada y observación autorizada no invasiva; registrar cuándo deja de estar disponible y cuándo se confirma liberación, errores y recursos.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** No acreditar destrucción segura de secretos ni establecer competencia criptográfica.

## PLE-DER-0006

**Factor:** [FIE-DER-0006 — Separación de validación, actuación y restitución](../factores/FIE-DER-0006.md). **Estado:** propuesta preliminar P, no ejecutada.

Comparar cambios individuales y combinados válidos/inválidos, retorno y estado final software, observación intermedia y, si perfil autorizado lo permite, efectos externos. Registrar si se puede atribuir cada observación.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** Una restauración de memoria no prueba rollback del mundo externo.

## PLE-DER-0007

**Factor:** [FIE-DER-0007 — Identidad nominal frente a semántica admitida](../factores/FIE-DER-0007.md). **Estado:** propuesta preliminar P, no ejecutada.

Contrastar combinación protocolo/interlink válido, ausente, inexistente e igual a esclavo con permisos y configuración fijados, registrar rechazo y estado, clientes compatibles.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** No convertir una ampliación de Linux en permiso de maGNUx.

## PLE-DER-0008

**Factor:** [FIE-DER-0008 — Continuidad condicionada por memoria y caducidad](../factores/FIE-DER-0008.md). **Estado:** propuesta preliminar P, no ejecutada.

Contrastar orden, repetición, reordenamiento, caducidad, evicción y reinicio; correlacionar decisión y entrega bajo límites conocidos; medir falsos negativos/positivos dentro del mecanismo estudiado, no prometer ausencia de pérdida.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** No identificar deduplicación de paquetes con soberanía o continuidad semiótica.

## PLE-DER-0009

**Factor:** [FIE-DER-0009 — Materialidad del proveedor y equivalencia de observables](../factores/FIE-DER-0009.md). **Estado:** propuesta preliminar P, no ejecutada.

Comparar misma intención de control en simulador y proveedor real si autorizado, correlacionar retorno, configuración observable y efecto externo. Éxito del contraste: distinguir de forma reproducible el estado simulado del efecto observado. Fallo: confusión de observables; inconclusión si no hay perfil físico o control independiente.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** No atribuir idoneidad universal ni que un resultado simulado carezca de valor; no trasplantar proveedor o política.

## PLE-DER-0010

**Factor:** [FIE-DER-0010 — Progreso condicionado por señal explícita de reanudación](../factores/FIE-DER-0010.md). **Estado:** propuesta preliminar P, no ejecutada.

En perfiles controlados, comparar cola con buffers, agotada, recuperación espontánea y wakeup autorizado; observar evento, actividad, latencia, continuidad y CPU. Éxito: distinguir mecanismos de reintento y despertar; fallo: no progreso en condición esperada; inconclusión: no hay control de eventos o perfil reproducible.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** No prometer progreso ilimitado o garantía temporal; no fijar estrategia de Dernel ni ejecutar el ensayo.

## PLE-DER-0011

**Factor:** [FIE-DER-0011 — Efecto constitutivo de la negociación y consulta de capacidades](../factores/FIE-DER-0011.md). **Estado:** propuesta preliminar P, no ejecutada.

Proponer una matriz de secuencias en entorno de laboratorio autorizado: creación sin consulta, consulta previa, selección explícita de versión, capacidades soportadas/no seleccionadas y consulta cuya copia al usuario falla; observar versión efectiva, estado tras fallo, respuesta y disponibilidad comprobable. Éxito del contraste: distinguir de modo reproducible consulta pasiva de acto constitutivo y soporte de habilitación. Inconclusión si no se controla el estado por cada sesión o perfil; fallo si la evidencia confunde estado con retorno. Para docencia, partir de leer/seleccionar, pasar a transición y terminar en testigo independiente.

**Precondiciones pendientes de cierre:** fuente, versión, perfil, entorno, autoridad, variables, controles, límites y umbrales. **Resultado:** no disponible. **Criterio de interpretación:** No derivar política de Dernel, no prometer compatibilidad, aislamiento o atomicidad; no atribuir a todas las consultas efecto constitutivo ni ejecutar ensayos.

Una eventual ejecución se documentará bajo un EIE único con vínculo muchos a muchos a las propuestas y factores; conservar resultados negativos e inconcluyentes. [Evidencias](../evidencias/README.md).
