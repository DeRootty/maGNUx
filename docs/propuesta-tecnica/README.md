# Propuesta técnica

> [⬆ Subir a documentación](../README.md) · [🏠 Inicio](../../README.md)

Esta sección abre la lectura técnica de maGNUx. Su función es condensar la hipótesis general en una forma evaluable: qué declara maGNUx, qué problema intenta resolver y qué piezas técnicas necesitaría para madurar.

## Lectura única de propuesta técnica

| Orden | Documento | Función |
|---:|---|---|
| 1 | [maGNUx — Propuesta técnica introductoria](00-resumen-ejecutivo.md) | Absorbe el manifiesto histórico, la confianza cero, el arranque soberano y el marco del primer prototipo. |
| 2 | [Especificación técnica: xGNUpeD](01-xgnuped-spec.md) | Absorbe la necesidad de identidad temprana, distribución, kernel y cierre del arranque. |
| 3 | [Especificación técnica: Dernel](02-dernel-spec.md) | Absorbe Dernel/ZaltID, contrato operativo y licencia entre host y guest. |

## Ampliación posterior a v0.1

[03 — Trilobytes: legitimación e intermediación computacional](03-trilobytes-mediacion-spec.md) especifica el futuro agente Go, su doble función (coherencia e intermediación), la triple delegación positiva ROOT/COMM/ADMIN, el mandato de representación, la revocación y las pruebas propuestas. Es un borrador arquitectónico, no un componente implementado en Zalty.

[04 — Alfa: telemetría viva y evidencia para versiones](04-alfa-observabilidad-spec.md) convierte el [artículo helicoidal](../manifesto/04-helice-alfa-continuidad.md) en ensayos de observabilidad activa, logs reproducibles y realimentación DevOps/SRE. No altera el alcance de Zalty/HostID v0.1.

---

## Documentación provisional en revisión

La [certificación documental](../certificacion-ramas-alfa-rgba.md) enlaza y conserva la [especificación provisional de sesión RGBA](04-sesion-rgba-spec.md), el [ADR-0001](adr-0001-composicion-rgba.md) y la [matriz histórica de refundición](matriz-refundicion-rgba.md). Sus ejemplos, decisiones técnicas propuestas y pruebas no ejecutadas no se confunden con la especificación vigente ni constituyen aprobación de implementación.

## Nuevas precisiones constitutivas, pendientes de especificación

[Anillos, anclajes e instancias administrativas](../arquitectura/08-anillos-anclajes-arranque.md) y [metaconfiguración](../notas/metaconfiguracion-xgnuped.md) delimitan futuras extensiones de las especificaciones. No se modifica el ABI ni los criterios del prototipo v0.1.

## Refundición constitutiva del 02-12-2026

La [definición vigente](../arquitectura/09-transversalidad-semiotica.md) distingue arranque, protección, transparencia y emergencia de Alfa; el [método de investigación](../notas/metodologia-investigacion.md) incorpora propuestas TS-P01–06 y ME-P01–03. IPU queda como [horizonte tecnológico](../notas/horizonte-hardware-zalty.md), no condición de activación. No se aprueba una API ni se alteran los criterios del prototipo HostID v0.1.

## Criterio de absorción

Los documentos históricos dejan de ser entradas alternativas de lectura. Sus conceptos quedan refundidos en esta secuencia:

```text
problema general
→ identidad temprana
→ licencia operativa
→ prototipo verificable
```

## Lugar dentro del proyecto

```text
propuesta técnica
→ traduce el manifiesto en una hipótesis evaluable
→ prepara el paso hacia arquitectura, identidad y Zalty
```

La implementación práctica debe referenciarse desde `zalty/`, no mezclarse aquí.