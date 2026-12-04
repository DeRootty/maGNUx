# xMETUpeD

> [Componentes](../README.md) · [Zalty OS](../../readme.md) · [maGNUx](../../../README.md)

Interfaz del ámbito ROOT en la arquitectura maGNUx. No equivale por sí misma al kernel ni implica modificarlo.

El servicio constitutivo propio de xMETUpeD es xuped 01. SysVinit es la primera referencia de reingeniería, junto con otros sistemas init; véase el [programa común](../../reingenieria/README.md).

**Estado:** espacio reservado para código fuente; sin implementación añadida en esta incorporación.

## Salvedad de diseño: semiosis mínima y anclajes en Linux

La primera vía es levantar xMETUpeD sobre el kernel Linux de referencia, sin modificarlo. xMETUpeD aporta la semiosis mínima del ámbito ROOT: interpreta el contrato, invoca las operaciones del kernel a través de sus interfaces y verifica sus resultados. Linux no tiene que interpretar el contrato ni haber sido diseñado para la semiosis.

Esta vía es una hipótesis que se debe comprobar en el equipo y en la fase de arranque o mantenimiento donde haga falta. Solo se estudiará un anclaje en el kernel si se identifica una operación imprescindible que xMETUpeD no pueda realizar, observar o verificar mediante las interfaces existentes en esa fase. La carencia demostrada determinará qué anclaje mínimo se necesita y en qué punto tendría sentido incorporarlo. No se presupone que haga falta modificar Linux ni que sus interfaces actuales basten.

[Referencia conceptual](../../../docs/arquitectura/08-anillos-anclajes-arranque.md) · [Política de licenciamiento](../../../LICENSING-AI.md)
