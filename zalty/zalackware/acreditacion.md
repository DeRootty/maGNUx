# Matriz de acreditación de Zalackware Rn

> [Zalackware](README.md) · [Método de investigación](../../docs/notas/metodologia-investigacion.md)

**Propuesta de ingeniería asistida, 05-12-2026.** Todas las pruebas de esta matriz están pendientes. La decisión de publicar cada corte pertenece a sus responsables.

| ID | Puerta | Criterio verificable | Artefacto mínimo |
|---|---|---|---|
| Z-S01 | Semilla | Arranca dos veces con fuentes y configuración registradas; login TTY, shell y apagado | consola, manifiesto, configuración |
| Z-S02 | Semilla | Un fallo de raíz o init se distingue de un fallo de login; existe recuperación documentada | traza negativa en VM |
| Z-R101 | R1 | xuped 01 y dependencias propias operan sin COMM, ADMIN ni Trilobytes; dueño efectivo de PID 1 identificado | árbol de procesos, interfaz ROOT |
| Z-R102 | R1 | Cada capacidad piloto se observa, invoca y verifica bajo condiciones legítimas; un rechazo no cambia el estado | ficha, resultado, estado anterior/posterior |
| Z-R103 | R1 | Semiosis mínima válida y retención/mantenimiento ROOT ante fallo | logs de arranque normal y negativo |
| Z-R201 | R2 | guped 01 arranca con política inicial sin Dernel; sincronización de catálogo autenticado no instala paquetes | catálogo, procedencia, hash, rechazo |
| Z-R202 | R2 | Un plan distributivo identifica versiones, dependencias, propietarios de archivos y conflictos; instalación aislada y recuperación | plan, manifiesto, ensayo positivo/negativo |
| Z-R301 | R3 | duped 01 gobierna políticas del motor sin apropiarse de competencias ROOT o COMM | contrato, autorización y denegación |
| Z-R401 | R4 | pid 01 representa estados reales y no anuncia capacidades no concedidas | registro de sesión y restricciones |
| Z-R402 | R4 | Intermediación solo bajo mandato y tres delegaciones válidas; modo sin Alfa sigue viable | pruebas de concesión y denegación |
| Z-C01 | Cierre | Repetición de pruebas previas, límites explícitos y revisión del corpus y de los artefactos | acta de aceptación y release |

Cada resultado se clasificará pendiente, ejecutado con éxito, ejecutado con fallo o no aplicable justificado. No se computan los no aplicables como éxitos. La evidencia negativa se conserva. La licencia sistémica de Zalty no sustituye las licencias de software. No se afirma que estas pruebas agoten todos los criterios del manifiesto.
