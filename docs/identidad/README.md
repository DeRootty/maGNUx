# Identidad

> [⬆ Subir a documentación](../README.md) · [🏠 Inicio](../../README.md)

Esta sección define xGNUpeD, Trilobytes, Dernel, Host/Guest y los dominios de autoridad raíz.

La identidad es el punto donde maGNUx deja de ser solo una teoría de arranque y empieza a formular quién puede actuar, bajo qué autoridad, con qué contrato y en qué dominio.

## Lectura única de identidad

| Orden | Documento | Función |
|---:|---|---|
| 1 | [07 — xGNUpeD: la capa de identidad](07-xgnuped.md) | Absorbe identidad distributiva, asociativa, conmutativa y comunicativa. |
| 2 | [08 — Trilobytes: coherencia y representación](08-trilobytes.md) | Conserva coherencia, Logon y Login; incorpora intermediación por triple delegación y mandato. |
| 3 | [09 — Dernel: licencia operativa](09-dernel.md) | Absorbe Dernel/ZaltID y la idea de licencia operativa entre host y guest. |
| 4 | [10 — Dinámica de identidades: Host y Guest](10-host-guest.md) | Absorbe Host, Guest, VMKZ, VMDZ y plano delegado. |
| 5 | [11 — Root y los dominios de autoridad](11-root-dominios.md) | Absorbe init_ID, contrato administrativo, autoridad raíz y dominios de ejecución. |
| 6 | [12 — Usuario Alfa y terminales de autoridad](12-usuario-alfa.md) | Distingue Metal Users ROOT/COMM/ADMIN/Alfa, agente IA Alfabeth, agentes orgánicos y contextos de sesión. |

La ampliación de Trilobytes dispone de una [especificación técnica propuesta](../propuesta-tecnica/03-trilobytes-mediacion-spec.md). Su desarrollo no modifica el alcance del prototipo HostID v0.1.

---

## Precisión del 02-12-2026

La [transversalidad contractual de Trilobytes](../arquitectura/09-transversalidad-semiotica.md) fundamenta el alcance sistémico de la mediación de Alfabeth; se distingue la constitución de Alfa, la barrera básica y la sesión ordinaria autorizada de la transparencia habilitada. La IPU no determina la constitución de Alfa ni es requisito de la IA.

## Criterio de absorción

Los documentos históricos sobre identidad dejan de ser rutas alternativas. Sus conceptos quedan refundidos en esta secuencia:

```text
xGNUpeD
→ Trilobytes
→ Dernel
→ Host / Guest
→ Root y dominios de autoridad
→ Alfa y contextos de sesión derivados
```

## Lugar dentro del proyecto

```text
identidad
→ define quién actúa
→ delimita autoridad y contrato
→ conecta host, guest, root, comm y admin
```

La implementación práctica debe referenciarse desde `zalty/`, no mezclarse aquí.

## Correspondencias RGBA

[xGNUpeD y objetos G](07-xgnuped.md) · [Dernel y objetos B](09-dernel.md) · [Trilobytes: revelado y deliberación](08-trilobytes.md). [Certificación documental](../certificacion-ramas-alfa-rgba.md). Se mantiene la revisión de identidad Alfa vigente y la triple delegación.
