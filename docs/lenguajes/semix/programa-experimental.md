# SEMIX — programa de contraste, no implementación

> [SEMIX](README.md) · [Máquina semiótica](maquina-semiotica.md) · [GCC](../../laboratorios/gentoo/aula-gcc/README.md) · [Zalackware](../../../zalty/zalackware/README.md)

**P:** propuesta de ingeniería, todas las pruebas pendientes. No añade una dependencia SEMIX a la constitución R1–R4 ni exige implementar una máquina semiótica para cerrar Zalty OS. Se mantiene la prioridad de completar GCC y constituir la semilla LFS–Slackware.

| ID | Ensayo | Evidencia mínima |
|---|---|---|
| SX-P01 | definir operación y resultado abstractos, dos proveedores simulados, un contrato permitido y otro denegado | ficha ID–Action–Reaction y pruebas positivas/negativas |
| SX-P02 | plantilla de aplicación frente a servicio sistémico con igual necesidad material | ámbitos distintos, dependencias y decisiones explícitas |
| SX-P03 | traducir expresión mínima a una vía existente (C u otra evaluada), heredar sector versionado | fuente, artefacto, toolchain, revisión y errores de compilación |
| SX-P04 | ejecutar operación por dos adaptadores en aislamiento, probar permiso revocado y recurso ausente | resultados y fallos diferenciados, ausencia de efectos no autorizados y evidencia legítima según el alcance |
| SX-P05 | comparar representación portable existente (Wasm/WASI) con requisitos semióticos | matriz de suficiencia, carencias y coste de extensión |
| SX-P06 | ejecutar el mismo objeto portable en dos ISA con anfitriones compatibles, cuando estén disponibles | hash idéntico del objeto, configuraciones, resultados contractuales y límites |
| SX-P07 | comparar operación tradicional autorizada con operación heredada | dependencias específicas, permisos y diferencia de portabilidad |
| SX-P08 | probar cambio de sector/revisión y proveedor con igual nombre pero garantía inferior | detección de incompatibilidad, rechazo o migración explícita |
| SX-P09 | separar construcción, ejecución en IDE, acreditación y autorización de incorporación | trazabilidad de cuatro decisiones y patrimonio destino |

En los casos negativos, diferenciar la resolución contractual de una respuesta del instrumento invocado. Contrastar estado y efectos protegidos, posible divulgación y registro por separado; si la revocación ocurre después de iniciar la actuación, conservar evidencia de sus efectos y límites de recuperación. [Z-R102](../../../zalty/zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026). No se presupone que los adaptadores ya implementen estas condiciones.

Una simulación no acredita dos arquitecturas físicas; una recompilación de fuente no demuestra portabilidad del mismo binario. Registrar diferencias de ISA, endianidad, anchura, representación de datos, ABI, dependencias y requisitos de recursos cuando correspondan. Evaluar coste, latencia y recuperación sin prometer equivalencia de rendimiento.

## Convergencia de aulas

Aula I GCC: frontends, tipos, compilación, enlace, ABI, representación intermedia, símbolos, observabilidad; no decidir que GCC deba alojar el compilador SEMIX. Aula II: procedencias, versiones, dependencias y patrimonios bajo Zortage. Aula III: reconstrucción del sistema, superficies expuestas y verificación efectiva de capacidades. El paso a diseño formal de lenguaje requiere primero resultados del piloto y contraste de antecedentes.

**E:** ninguna prueba ejecutada en este corte. La cola GCC permanece en su registro editorial.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->

## Contraste de dureza semiótica — 12-12-2026

Propuesta autorizada para publicación; ensayos pendientes. Ampliar SX-P05 a JVM/ART, además de Wasm/WASI. Realizar la misma práctica ID–Action–Reaction con requisitos equivalentes en (A) motor existente sin modificar, lógica y bibliotecas de aplicación; (B) motor existente adaptado; (C) motor experimental SEMIX, cuando exista. Registrar también mediación del host y mecanismos externos, sin atribuir al motor garantías de otra capa. No exigir construir C si A o B satisfacen los requisitos.

| Dimensión | Evidencia candidata |
|---|---|
| Lógica auxiliar | Código, dependencias y configuración adicionales |
| Legitimidad contractual | Permiso, denegación y revocación verificables |
| Reaction | Fidelidad, procedencia y contraste con testigos independientes |
| Elusión | Pruebas negativas de rutas alternativas, incluyendo código nativo cuando proceda |
| Coste | Recursos, latencia, complejidad y mantenimiento |

Fijar versiones, operación, entorno y criterios de aceptación antes de comparar; no confundir cantidad de código con seguridad ni ausencia de elusión observada con prueba universal. La dureza debe demostrarse, no inferirse de la antigüedad o propósito original del motor. No se fija métrica agregada ni umbral; no hay resultados. [Ruta Android/Kotlin](../../laboratorios/aula-estudios/README.md).
