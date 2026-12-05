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
| Prueba | Preparación, entrada, control negativo, resultado esperado/observado, recuperación |
| Estado | D (documentado), H (hipótesis), P (prueba propuesta), E (evidencia); revisión y fecha |

Si existe capacidad negociable, añadir referencia al contrato (no sustituirlo): ID operativo en RAM; Action servicio vivo y operación declarada; Reaction condiciones de invocación y resultado esperado. El resultado observado se conserva aparte como evidencia histórica. Un nombre persistente no es un puntero RAM. Una respuesta correcta no concede por sí misma autoridad.

### Ejemplo REL-001

**D:** LFS 12.4 §7.3 prepara procfs y sysfs para el chroot. [Fuente](https://linuxfromscratch.org/lfs/view/12.4/chapter07/kernfs.html).  
**H:** xMETUpeD podría verificar que los montajes requeridos para su semiosis mínima existen y corresponden al entorno esperado.  
**P:** en VM, comparar mountinfo y acceso antes/después, incluyendo ausencia de un punto de montaje; distinguir montaje del anfitrión de arranque del kernel objetivo.  
**E:** pendiente. Falta cotejar la operación exacta de rc.S y las condiciones Kconfig del perfil. No se afirma contrato ni resultado.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../README.md)

<!-- magnux:navigation:end -->
