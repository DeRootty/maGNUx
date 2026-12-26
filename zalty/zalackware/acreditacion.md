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
| Z-R402 | R4 | Intermediación solo bajo mandato y tres delegaciones válidas; modo básico sin Alfabeth sigue viable | pruebas de concesión y denegación |
| Z-C01 | Cierre | Repetición de pruebas previas, límites explícitos y revisión del corpus y de los artefactos | acta de aceptación y release |

**Precisión de lectura de Z-R402:** «modo sin Alfa» era la denominación histórica del modo sin IA. Se conserva el mismo requisito de prueba, ahora expresado conforme al Metal User Alfa y al agente Alfabeth. No se convierte una denegación de transparencia en permiso de sesión ni se modifica el criterio de rechazo de Z-R102, pendiente de AX-04.

Cada resultado se clasificará pendiente, ejecutado con éxito, ejecutado con fallo o no aplicable justificado. No se computan los no aplicables como éxitos. La evidencia negativa se conserva. La licencia sistémica de Zalty no sustituye las licencias de software. No se afirma que estas pruebas agoten todos los criterios del manifiesto.

## Ampliación propuesta — servicios 02

| ID | Puerta | Criterio verificable | Artefacto mínimo |
|---|---|---|---|
| Z-R104 | R1 | xuped 02 reconoce revisión contractual vigente y sincroniza catálogo ROOT sin COMM, ADMIN ni sesión | contrato referenciado, log, catálogo, prueba negativa |
| Z-R105 | R1 | rechaza fuente fuera de ámbito y plan revocado; conserva vía básica de recuperación si Zortage falla | estado anterior/posterior, rechazo, recuperación |
| Z-R106 | R1 | revisión material después de cambio autorizado y reconocimiento de contratos revisados | hashes, pruebas de superficie, evidencia de continuidad |
| Z-R203 | R2 | confianza comunicativa autenticada y autorizada; interlocutor autenticado sin contrato es rechazado | traza positiva y negativa sin secretos |
| Z-R204 | R2 | fallo COMM no impide mantenimiento ROOT independiente; no hay escalada interestrato por dependencia | registro de límites y retención |
| Z-R302 | R3 | marco de ingeniería versionado, dependencias y ABI verificadas; cambio de contrato no concede acceso nuevo | plantilla, manifiesto y rechazo |
| Z-R403 | R4 | IDE constituye proyecto de acuerdo con plantilla, deriva contrato y ejecuta bajo alcance habilitado | proyecto, revisión contractual, binario y traza |
| Z-R404 | R4 | derivación no habilitada/revocada se deniega efectivamente en ejecución; despliegue fuera del IDE no es automático | prueba de confinamiento y solicitud de despliegue |

Los ocho criterios adicionales son propuestas de prueba, todos pendientes. [Servicios 02](../components/servicios-02/README.md). Z-R201/202 se interpretan como pruebas del perfil COMM de Zortage; la atribución histórica del motor completo a COMM queda rectificada.

## Precisiones de criterios R1 y contraste R2 — 08-12-2026

Propuestas de prueba complementarias, no sustituyen las puertas Z-S01/02 ni Z-R101–103. La semilla convencional hasta login precede a la mutación. No se exige instalar NixOS o Kubernetes para cerrar R1.

| ID | Puerta | Criterio verificable | Artefacto mínimo |
|---|---|---|---|
| Z-R1-P01 | R1 | ROOT habilitado y terminal propia utilizable sin sesión orgánica previa ni COMM/ADMIN/Trilobytes | traza, identidad y autenticación de prueba |
| Z-R1-P02 | R1 | guped 01 único sucesor constitutivo admisible; sucesor ajeno rechazado sin impedir auxiliares legítimos | configuración, traza positiva y negativa con doble de prueba, sin acreditar R2 |
| Z-R1-P03 | R1 | sucesor ausente, no ejecutable o no listo sin interfaz propia: retención en éxtasis de xMETUpeD; fallo propio distingue mantenimiento ROOT | consola y registro de estados, sin adjudicar al kernel un éxtasis no probado |
| Z-R1-P04 | R1 | PID 1 conserva gestión de hijos, señales y parada; rescate documentado | árbol de procesos y pruebas de parada/recuperación |
| Z-R1-P05 | R1 | factores externos evaluados según necesidad, procedencia, licencia, equivalencia y recurrencia | fichas y decisiones; no exige adopción |
| Z-R2-P01 | Investigación R2 | API/observación/reconciliación experimental sin contenedores obligatorios; autorización y revocación verificadas; medir dependencias | protocolo, resultados y trazas; no es acreditación de R2 |

IDs de propuestas, no contratos ni IDs constitutivos. [Factorización](../../docs/manifesto/horizonte-factorizacion-ingenierias.md). La acreditación parcial no acredita el conjunto; las modificaciones posteriores requieren repetir pruebas afectadas. Publicar evidencia positiva, negativa o inconcluyente conforme a la madurez de la release.

## Artefactos distributivos opcionales — precisión del 08-12-2026

Las [encapsulaciones lúdicas de acreditación](encapsulaciones-testigo.md) derivan de resultados constitutivos ya alcanzados. No son puertas adicionales para R1–R4. Si se decide publicar una imagen, requiere comprobar por separado arranque, manifiesto, aislamiento, cobertura y límites de pruebas, concurrencia juego/test e informe; la puntuación del jugador no es evidencia técnica. Se conserva la matriz vigente y no se marca ningún criterio como satisfecho. [KernelPanicShut](../../docs/arquitectura/kernel-panic-shut.md) es una hipótesis de recuperación basal por contrastar, no un juego ni una prueba superada.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../README.md)

<!-- magnux:navigation:end -->
