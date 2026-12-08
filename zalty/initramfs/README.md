# Initramfs de Zalty

> [⬆ Subir a Zalty](../readme.md) · [🏠 Inicio](../../README.md)

Esta carpeta concentra los prototipos de arranque temprano de Zalty.

## Función

Históricamente se propuso el initramfs como primer laboratorio práctico de maGNUx porque permite ejecutar lógica de identidad, contrato y validación antes de entregar el control al sistema raíz. Su prioridad actual se precisa abajo.

## Prototipos disponibles

| Prototipo | Estado | Función |
|---|---|---|
| [prototipo-hostid-v0.1](prototipo-hostid-v0.1/README.md) | Experimental | Validación temprana de identidad de host, política de arranque y comunicación inicial. |

## Relación con las fases

Consulta [Fases de implementación](../fases/readme.md) para entender cómo este laboratorio encaja con `/boot/metal`, `/run/maGNUx` y `/upLoad`.

## Precisión de prioridad — 08-12-2026

El laboratorio histórico y sus prototipos se conservan; la formulación de «primer laboratorio práctico» no fija la prioridad vigente de Zalackware. Primero acreditar la semilla Linux vanilla + SysVinit y los objetivos constitutivos de R1; solo después desarrollar una encapsulación semiótica derivada de resultados asequibles. No se exige una variante semiótica de initramfs para cerrar R1. Un initramfs convencional puede emplearse si la semilla lo necesita. [Hito ROOT](../reingenieria/constitucion-userland/01-hito-root.md) · [Encapsulaciones testigo](../zalackware/encapsulaciones-testigo.md).

<!-- magnux:navigation:start -->

**Documentos de esta sección**

- [examples/boot-metal/readme.md](examples/boot-metal/readme.md)
- [modules.d/90zalty-metal/readme.md](modules.d/90zalty-metal/readme.md)
- [readme.md](readme.md)

<!-- magnux:navigation:end -->
