# Trilobytes

> [Componentes](../README.md) · [Zalty OS](../../readme.md) · [maGNUx](../../../README.md)

Espacio de desarrollo de la coherencia, representación y mediación de sesión. Su transparencia contractual no implica privilegios indiscriminados.

**Estado:** espacio reservado para código fuente; sin implementación añadida en esta incorporación.

## Arranque de sesión, diagnóstico y retorno a ADMIN

El servicio constitutivo **pid 01** abre la sesión ordinaria cuando puede representar con coherencia los estados, capacidades y límites que le han declarado ROOT, COMM y ADMIN. La representación y las comprobaciones básicas no requieren Alfa ni la habilitación de la intermediación. **Intermediar es una capacidad distinta del arranque**: requiere un mandato válido y delegaciones positivas, explícitas y vigentes de las tres autoridades. Una delegación ausente o denegada limita esa capacidad; no equivale por sí sola a un fallo de arranque.

| Resultado | Respuesta |
| --- | --- |
| **Trilobytes listo** | Se abre la sesión ordinaria con las capacidades verificadas y autorizadas. Las no habilitadas no se presentan como disponibles. |
| **Trilobytes no listo, con interfaz básica** | Si dispone de un diagnóstico propio utilizable sin la función que ha fallado, lo presenta sin dar la sesión ordinaria por abierta ni arrogarse autoridad ROOT, COMM o ADMIN. No se presupone un modo de arranque adicional. |
| **Trilobytes sin interfaz utilizable** | [Dernel](../Dernel/README.md) conserva el control desde su interfaz de mantenimiento ADMIN. Queda en éxtasis ante el fallo de Trilobytes y retiene la apertura de sesión y sus dependientes. Si esa interfaz no está disponible, se recurre a la anterior que siga operativa. |

La retención de la sesión no implica detener servicios independientes que puedan seguir operando con seguridad y bajo su contrato. Se aplica la [regla común de dependencias y recuperación](../xMETUpeD/README.md#regla-común-para-los-demonios).

[Referencia conceptual](../../../docs/identidad/08-trilobytes.md) · [Política de licenciamiento](../../../LICENSING-AI.md)
