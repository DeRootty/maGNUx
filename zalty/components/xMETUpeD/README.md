# xMETUpeD

> [Componentes](../README.md) · [Zalty OS](../../readme.md) · [maGNUx](../../../README.md)

Interfaz del ámbito ROOT en la arquitectura maGNUx. No equivale por sí misma al kernel ni implica modificarlo.

El servicio constitutivo propio de xMETUpeD es xuped 01. SysVinit es la primera referencia de reingeniería, junto con otros sistemas init; véase el [programa común](../../reingenieria/README.md).

**Estado:** espacio reservado para código fuente; sin implementación añadida en esta incorporación.

## Salvedad de diseño: semiosis mínima y anclajes en Linux

La primera vía es levantar xMETUpeD sobre el kernel Linux de referencia, sin modificarlo. xMETUpeD aporta la semiosis mínima del ámbito ROOT: interpreta el contrato, invoca las operaciones del kernel a través de sus interfaces y verifica sus resultados. Linux no tiene que interpretar el contrato ni haber sido diseñado para la semiosis.

Esta vía es una hipótesis que se debe comprobar en el equipo y en la fase de arranque o mantenimiento donde haga falta. Solo se estudiará un anclaje en el kernel si se identifica una operación imprescindible que xMETUpeD no pueda realizar, observar o verificar mediante las interfaces existentes en esa fase. La carencia demostrada determinará qué anclaje mínimo se necesita y en qué punto tendría sentido incorporarlo. No se presupone que haga falta modificar Linux ni que sus interfaces actuales basten.

## Protección del arranque: mantenimiento ROOT, éxtasis y pánico

Los servicios y demonios que dependen de la semiosis mínima solo se levantan en el arranque normal cuando xMETUpeD la ha completado. Si la carga no llega a ese punto, importa distinguir quién conserva el control y qué puede hacer:

| Estado | Cuándo se aplica | Qué hace el sistema |
| --- | --- | --- |
| **Mantenimiento ROOT** | xMETUpeD arranca, pero no consigue completar la semiosis mínima. | xMETUpeD abre su interfaz básica de diagnóstico y mantenimiento. Esa interfaz debe poder funcionar sin la semiosis que ha fallado. No se levanta la cadena de servicios que depende de ella. |
| **Éxtasis** | xMETUpeD no llega a arrancar y el kernel aún puede mantener un estado seguro. | El kernel conserva el control y retiene la carga de los servicios dependientes de xMETUpeD. Si existe una vía de diagnóstico o recuperación, debe ser independiente de xMETUpeD. |
| **Pánico** | El kernel no puede sostener ni siquiera un estado seguro. | Se detiene la carga. No se presupone que quede disponible una interfaz de mantenimiento. |

El **éxtasis** es una decisión de protección, no una pérdida de control: el kernel sigue operativo, pero no autoriza el siguiente paso. Es un estado de diseño de maGNUx, no un modo que se dé por implementado en Linux. Esta distinción no altera el orden de trabajo: primero se prueban las interfaces existentes y solo una carencia demostrada justifica estudiar un anclaje.

[Referencia conceptual](../../../docs/arquitectura/08-anillos-anclajes-arranque.md) · [Política de licenciamiento](../../../LICENSING-AI.md)
