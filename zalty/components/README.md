# Zalty OS — Componentes

> [Zalty](../readme.md) · [maGNUx](../../README.md) · [Política de licencia](../../LICENSING-AI.md)

Espacios reservados para el código de los componentes de Zalty OS. maGNUx declara la arquitectura; Zalty integra y ensaya sus componentes. Las carpetas actuales son directorios ordinarios del repositorio maGNUx, no repositorios independientes ni submódulos Git.

| Componente | Ámbito | Estado |
|---|---|---|
| [xMETUpeD](xMETUpeD/README.md) | ROOT, interfaz del kernel | Espacio inicial |
| [xGNUpeD](xGNUpeD/README.md) | COMM | Espacio inicial |
| [Dernel](Dernel/README.md) | ADMIN | Espacio inicial |
| [Trilobytes](Trilobytes/README.md) | Representación y coherencia de sesión | Espacio inicial |

La nomenclatura constitutiva actual es xMETUpeD/xuped 01, xGNUpeD/guped 01, Dernel/duped 01 y Trilobytes/pid 01. Véase [programa de reingeniería de la inicialización](../reingenieria/README.md).

No se declara todavía ninguna implementación, dependencia de compilación o interfaz estable. El arranque experimental existente se conserva en [initramfs](../initramfs/README.md). Cualquier futura migración a repositorios independientes deberá preservar el historial y coordinar la integración con Zalty.
