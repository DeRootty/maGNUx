# Arquitectura

> [⬆ Subir a documentación](../README.md) · [🏠 Inicio](../../README.md)

Esta sección ordena los estratos del sistema, el inicio temprano, el bus de arranque y la relación con capas POSIX.

La arquitectura funciona como puente entre el manifiesto y la identidad operativa: toma la soberanía sistémica y la traduce en fases, capas y contratos.

## Lectura única de arquitectura

| Orden | Documento | Función |
|---:|---|---|
| 1 | [03 — Los tres estratos: ROOT, COMM, ADMIN](03-estratos.md) | Absorbe Host, Guest, VMKZ, VMDZ y la división entre autoridad estructural, comunicación y operación. |
| 2 | [04 — El inicio estratificado del sistema](04-inicio-sistema.md) | Absorbe arranque temprano, protosistema raíz, initramfs, seL4, Hurd e init_ID como hipótesis de autoridad temprana. |
| 3 | [05 — Bus de comunicación de arranque](05-bus-arranque.md) | Absorbe Kommu, identidad comunicativa y mediación temprana entre capas. |
| 4 | [06 — Capas de compatibilidad POSIX](06-capas-posix.md) | Absorbe Linux como kernel modelo, carga del kernel, inits tradicionales y hacks al kernel actual. |
| 5 | [07 — Dominio Alfa y arranque](07-dominio-alfa.md) | Estudia seL4, NPU/GPU, reserva de RAM y contrato de descubrimiento por Linux como horizonte posterior. |
| 6 | [08 — Anillos lógicos, anclajes y modos de arranque](08-anillos-anclajes-arranque.md) | Metal Users, habilitación, anillos y recuperación. |
| 6.1 | [KernelPanicShut](kernel-panic-shut.md) | Recuperación basal de GRUB; hipótesis no implementada. |
| 7 | [09 — Transversalidad contractual, lobbies y polarización semiótica](09-transversalidad-semiotica.md) | Alfa, protección básica de Trilobytes y pruebas propuestas. |

## Criterio de absorción

Los documentos antiguos de arranque, microkernel, Linux, init y hacks dejan de formar una segunda tabla de navegación. Sus conceptos se concentran aquí:

```text
estratos
→ inicio temprano
→ comunicación de arranque
→ compatibilidad POSIX y Linux actual
→ dominio Alfa como hipótesis posterior a HostID v0.1
```

## Lugar dentro del proyecto

```text
arquitectura
→ ordena capas y fases
→ conecta arranque temprano con sistema operativo
→ prepara el paso hacia identidad y Zalty
```

La implementación práctica debe referenciarse desde `zalty/`, no mezclarse aquí.

## Correspondencias RGBA

Los [estratos](03-estratos.md), el [inicio](04-inicio-sistema.md) y el [bus](05-bus-arranque.md) recogen las precisiones recuperadas de la rama RGBA, con las rutas propuestas A/B y la distinción entre persistencia y transporte en ejecución. [Certificación documental](../certificacion-ramas-alfa-rgba.md).

## Materialización de la semiosis

[Resolución peer en xMETUpeD](resolucion-peer.md): semáforos de admisión, atención unitaria de Action, memoria interpretativa y retorno ActionTT a Reaction; desarrollo conceptual del 09-12-2026.
