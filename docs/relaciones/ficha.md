# Plantilla de ficha relacional

> [Relaciones](README.md) · [Método de investigación](../notas/metodologia-investigacion.md)

**Propuesta editorial.** Usar una ficha por operación o capacidad discreta; evitar inflar el contrato ID–Action–Reaction con metadatos editoriales.

| Campo | Contenido |
|---|---|
| Identificador documental | REL/KSE y revisión; no es el ID vivo en RAM |
| Fuente | Proyecto, versión, commit, archivo/rango, licencia, enlace de traducción |
| Naturaleza | Construcción, declarativa, observable, operativa o configuración |
| Disponibilidad | Kconfig, hardware, fase, dependencias, versión, ABI particular |
| Entrada y salida | Operación, tipos, unidades, errores, efectos, permisos |
| Consumo convencional | LFS, Slackware: programa, script, línea y versión |
| Competencia | Responsable material, mediador, administrador y observador; justificar |
| Exposición | Consumidor autorizado, precondiciones y límites |
| Implementación | Lenguaje, compilador, biblioteca, ABI, artefacto |
| Prueba | Preparación, entrada, control negativo, estado y efectos protegidos, resultado esperado/observado, testigos y recuperación comprobada |
| Estado | D (documentado), H (hipótesis), P (prueba propuesta), E (evidencia); revisión y fecha |

Si existe capacidad negociable, añadir referencia al contrato (no sustituirlo): ID operativo en RAM; Action servicio vivo y operación declarada; Reaction condiciones de invocación y resultado esperado. El resultado observado se conserva aparte como evidencia histórica. Un nombre persistente no es un puntero RAM. Una respuesta correcta no concede por sí misma autoridad.

**Condición documental del contraste (AX-05):** los campos de esta ficha permiten justificar el contrato instrumental de una operación delimitada, no suplirlo con una conjetura. Registrar el dictamen documental por afirmación, fuente y perfil; separar lo que falta o está indeterminado de la evidencia de ejecución y de la clasificación D/H/P/E. Véase [método de investigación](../notas/metodologia-investigacion.md#condicion-documental-ax-05). No se añade un campo obligatorio al contrato vivo ID–Action–Reaction.

Para una denegación, identificar qué no debe cambiar ni hacerse accesible como resultado de la operación no autorizada, y qué efectos de protección o auditoría se permiten por su propio contrato. Distinguir rechazo previo de fallo parcial o posterior, y comprobar los efectos de una actuación iniciada antes de declarar recuperación. No inventar Reaction del motor cuando no fue invocado. [Z-R102](../../zalty/zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026).

### Ejemplo REL-001

**D:** LFS 12.4 §7.3 prepara procfs y sysfs para el chroot. [Fuente](https://linuxfromscratch.org/lfs/view/12.4/chapter07/kernfs.html).  
**H:** xMETUpeD podría verificar que los montajes requeridos para su semiosis mínima existen y corresponden al entorno esperado.  
**P:** en VM, comparar mountinfo y acceso antes/después, incluyendo ausencia de un punto de montaje; distinguir montaje del anfitrión de arranque del kernel objetivo.  
**E:** pendiente. Falta cotejar la operación exacta de rc.S y las condiciones Kconfig del perfil. No se afirma contrato ni resultado.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../README.md)

<!-- magnux:navigation:end -->
