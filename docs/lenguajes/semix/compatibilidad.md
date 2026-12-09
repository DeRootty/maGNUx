# Compatibilidad semiótica entre realidades materiales

**Precisión 08-12-2026:** [SEMIX es lenguaje que usa un framework de abstracción del metal](README.md); la [máquina semiótica](maquina-semiotica.md) resuelve propiedades pactadas. La equivalencia de capacidades es una hipótesis técnica relativa al objeto y contrato, no una nueva propiedad sistémica ni una simetría universal.

> [SEMIX](README.md) · [Máquina semiótica](maquina-semiotica.md) · [Antecedentes](antecedentes.md)

**Postulado del autor:** por analogía con Wine y Proton, ofrecer compatibilidad sobre hardware heterogéneo, siendo determinante la semiosis y no la arquitectura material para el desarrollo de aplicaciones. Se interpreta como objetivo condicionado a que exista implementación de anfitrión y capacidad suficiente acreditada en cada arquitectura. No se afirma que cualquier binario nativo funcione en cualquier ISA ni que Zalty OS esté portado a todas ellas.

## Doble especialización

Kernel y componentes materiales se especializan según el hardware; las aplicaciones SEMIX abstraen sus particularidades. La semiosis conecta esos extremos. xMETUpeD reconoce capacidades materiales expuestas, COMM y ADMIN constituyen/gestionan las superficies de su competencia y Trilobytes representa las condiciones de sesión. El esfuerzo de adaptar hardware y verificar equivalencias corresponde a ingeniería sistémica, no necesariamente a quien crea una aplicación.

## Equivalencia contractual (hipótesis de ingeniería)

Dos sectores A y B pueden ser compatibles respecto de un objeto O cuando las capacidades que O requiere encuentran en cada sector una implementación que respeta el significado y las condiciones del contrato aplicable y está habilitada para ese sujeto y contexto. La compatibilidad es relativa a O y a la revisión, no equivalencia universal de A y B ni identidad de prestaciones físicas.

Criterios candidatos: significado de Action y Reaction, tipos y unidades, precondiciones, efectos y errores, seguridad y privacidad, restricciones de recursos, temporalidad y calidad si el contrato las exige; identidad y procedencia válidas. Las garantías exigidas no pueden debilitarse silenciosamente. La equivalencia puede ser parcial; la ausencia de capacidad se declara y no se simula éxito. La autorización se comprueba por separado en cada sistema.

| Caso ilustrativo | Comportamiento esperado |
|---|---|
| x86-64 y ARM64 con capacidad de almacenamiento equivalente | mismo objeto portable, adaptadores distintos, resultado según contrato |
| CPU/GPU/NPU con procesamiento de imagen equivalente | selección permitida por contrato, precisión y latencia exigidas verificadas |
| hardware con capacidad insuficiente | rechazo o alternativa expresamente admisible; evidencia de insuficiencia |
| capacidad presente pero permiso revocado | denegación, no confundir con falta de hardware |
| interfaz homónima con semántica distinta | incompatibilidad aunque coincidan identificadores |

La IA sistémica puede diagnosticar insuficiencias y proponer mejoras, pero no sustituir la evidencia ni conceder autoridad. La abstracción puede perder prestaciones especializadas si no se declaran extensiones; elegir perfiles y garantías será objeto de estudio.

No se promete ejecución universal de programas Windows, traducción automática de cualquier binario, emulación de ISA ni un único kernel para todo hardware. Wine/Proton ilustran adaptación de interfaces, no son pruebas de la viabilidad de SEMIX. La máquina semiótica aborda portabilidad de un objeto concebido para su propio estándar, sin impedir líneas futuras de interoperabilidad.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->

## Continuidad de ejecutables convencionales

La [dernelización](../../manifesto/horizonte-dernelizacion.md) complementa la portabilidad SEMIX: un binario no Z puede ser referencia de reporte sistémico sin refactorización previa. No acredita compatibilidad universal.
