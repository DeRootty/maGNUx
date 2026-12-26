# Propuesta técnica

> [⬆ Subir a documentación](../README.md) · [🏠 Inicio](../../README.md)

Esta sección abre la lectura técnica de maGNUx. Su función es condensar la hipótesis general en una forma evaluable: qué declara maGNUx, qué problema intenta resolver y qué piezas técnicas necesitaría para madurar.

Las especificaciones son propuestas de contraste, no pruebas superadas. Se interpretan con la [base de idoneidad instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md): distinguir el soporte nativo, la expectativa de laboratorio, el diseño propuesto y el resultado efectivamente observado.

## Lectura única de propuesta técnica

| Orden | Documento | Función |
|---:|---|---|
| 1 | [maGNUx — Propuesta técnica introductoria](00-resumen-ejecutivo.md) | Absorbe el manifiesto histórico, la confianza cero, el arranque soberano y el marco del primer prototipo. |
| 1.1 | [xMETUpeD / xuped 01: interfaz ROOT](../../zalty/components/xMETUpeD/README.md) · [Primer hito ROOT](../../zalty/reingenieria/constitucion-userland/01-hito-root.md) | Semiosis mínima sobre Linux, contratos materiales, mantenimiento y habilitación de COMM. |
| 2 | [Especificación técnica: xGNUpeD](01-xgnuped-spec.md) | COMM: identidad sistémica, levantamiento distributivo, demonios de negociación, constitución de Commland y preparación de Adminland; HostID v0.1 como antecedente. |
| 3 | [Especificación técnica: Dernel](02-dernel-spec.md) | ADMIN/Adminland: configuración, contrato operativo y licencia; preparación de Userland. Política v0.1 como antecedente. |
| 4 | [Trilobytes: legitimación e intermediación](03-trilobytes-mediacion-spec.md) | Constitución de Alfa/Userland; borrador de intermediación, revocación y pruebas. |
| 4.1 | [Alfa: telemetría viva y evidencia](04-alfa-observabilidad-spec.md) | Propuesta de observabilidad y realimentación. |

## Ampliación posterior a v0.1

[03 — Trilobytes: legitimación e intermediación computacional](03-trilobytes-mediacion-spec.md) especifica el futuro agente Go, su doble función (coherencia e intermediación), la triple delegación positiva ROOT/COMM/ADMIN, el mandato de representación, la revocación y las pruebas propuestas. Es un borrador arquitectónico, no un componente implementado en Zalty.

[04 — Alfa: telemetría viva y evidencia para versiones](04-alfa-observabilidad-spec.md) convierte el [artículo helicoidal](../manifesto/04-helice-alfa-continuidad.md) en ensayos de observabilidad activa, logs reproducibles y realimentación DevOps/SRE. No altera el alcance de Zalty/HostID v0.1.

---

## Documentación provisional en revisión

La [certificación documental](../certificacion-ramas-alfa-rgba.md) enlaza y conserva la [especificación provisional de sesión RGBA](04-sesion-rgba-spec.md), el [ADR-0001](adr-0001-composicion-rgba.md) y la [matriz histórica de refundición](matriz-refundicion-rgba.md). Sus ejemplos, decisiones técnicas propuestas y pruebas no ejecutadas no se confunden con la especificación vigente ni constituyen aprobación de implementación.

## Nuevas precisiones constitutivas, pendientes de especificación

[Anillos, anclajes e instancias administrativas](../arquitectura/08-anillos-anclajes-arranque.md) y [metaconfiguración](../notas/metaconfiguracion-xgnuped.md) delimitan futuras extensiones de las especificaciones. El [resumen ejecutivo](00-resumen-ejecutivo.md) integra la precedencia de xMETUpeD sobre xGNUpeD; se conservan el ABI y los criterios históricos del prototipo v0.1.

## Refundición constitutiva del 02-12-2026

La [definición vigente](../arquitectura/09-transversalidad-semiotica.md) distingue arranque, protección, constitución de Alfa, sesión ordinaria autorizada, transparencia e intermediación de Alfabeth; el [método de investigación](../notas/metodologia-investigacion.md) incorpora propuestas TS-P01–06 y ME-P01–03. IPU queda como [horizonte tecnológico](../notas/horizonte-hardware-zalty.md), no condición de activación. No se aprueba una API ni se alteran los criterios del prototipo HostID v0.1.

## Criterio de absorción

Los documentos históricos dejan de ser entradas alternativas de lectura. Sus conceptos quedan refundidos en esta secuencia:

```text
problema general
→ semiosis mínima ROOT / xMETUpeD
→ identidad y constitución distributiva COMM / xGNUpeD
→ licencia y configuración ADMIN / Dernel
→ representación y sesión / Trilobytes
→ pruebas por estrato
```

## Lugar dentro del proyecto

```text
propuesta técnica
→ traduce el manifiesto en una hipótesis evaluable
→ prepara el paso hacia arquitectura, identidad y Zalty
```

La implementación práctica debe referenciarse desde `zalty/`, no mezclarse aquí.