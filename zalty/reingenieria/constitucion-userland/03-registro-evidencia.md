# Registro de evidencias de la constitución progresiva

> [Protocolo de semilla](02-protocolo-semilla.md) · [Fichas relacionales](../../../docs/relaciones/ficha.md) · [Acreditación](../../zalackware/acreditacion.md)

**Plantilla propuesta; no hay resultados.** Conservar una instancia por ejecución, sin reemplazar los registros fallidos.

| Campo | Valor a completar |
|---|---|
| Identificador de ejecución y fecha UTC | — |
| Operador y revisión del corpus | — |
| Ensayo y grado objetivo | — |
| Fuentes, licencias, commits y hashes | — |
| Configuración VM / hardware | — |
| Toolchain, libc, cabeceras, opciones | — |
| .config, kernel, rootfs, initramfs y sus hashes | — |
| Programa efectivo, PID/PPID, credenciales | — |
| Superficies utilizadas (KSE / REL) | — |
| Precondiciones, estado inicial y ámbito protegido en caso de denegación | — |
| Referencia de la expectativa: operación, fuente/versión, alcance, configuración, precondiciones y límites | — |
| Dictamen documental AX-05, justificación, lagunas/discrepancias y comprobación pendiente si procede | — |
| Comando/entrada y código de retorno | — |
| Resultado esperado y observado | — |
| Evidencia (consola, logs, traza, manifiesto) | — |
| Control negativo: decisión, efectos protegidos, testigo autorizado y recuperación comprobada si procede | — |
| Diferencia respecto al corte previo | — |
| Estado y revisión de aceptación | pendiente |

La evidencia puede contener rutas, nombres de usuario, identificadores materiales o credenciales. Antes de publicar, eliminar secretos y datos no necesarios; conservar hashes y un registro de la redacción sin falsear resultados. El estado esperado no se presenta como observado. Un fallo sin diagnóstico es un resultado válido de investigación, no una acreditación.

La [suficiencia documental](../../../docs/notas/metodologia-investigacion.md#condicion-documental-ax-05) se valora independientemente del resultado de ejecución, por expectativa y perfil. Si no puede establecerse la garantía aplicable, documentar insuficiencia o indeterminación; identificar la exploración y no clasificarla como conformidad o incumplimiento no demostrado. Una fuente suficiente para formular la expectativa no convierte un ensayo pendiente en evidencia. No se crea otra puerta Rn ni se modifica Z-R102.

En pruebas de rechazo, registrar por separado la decisión de admisión, la eventual invocación al motor, el resultado y los efectos efectivamente observados, incluidos los parciales o de protección legítima. Ante ausencia de datos, no afirmar que nada ocurrió. Identificar las actuaciones concurrentes relevantes y el alcance de la recuperación; conservar la incertidumbre si no se puede atribuir un efecto. [Precisión Z-R102](../../zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026). Son datos del registro de pruebas, no nuevos campos de ID–Action–Reaction.

## Registro maestro inicial

| Ensayo | Estado | Evidencia |
|---|---|---|
| SEED-P01 a SEED-P08 | pendiente | no ejecutados |
| Z-S01 y Z-S02 | pendiente | ninguna imagen |
| R1–R4 y cierre | pendiente | consultar matriz |

Mantener un registro independiente por perfil; las conclusiones de una VM no se generalizan automáticamente al hardware físico ni a otra identidad distributiva.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
