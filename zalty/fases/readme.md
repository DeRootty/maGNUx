# Fases de implementación de Zalty OS

> [⬆ Subir a Zalty](../readme.md) · [🏠 Inicio](../../README.md)

Esta hoja de ruta separa lo que puede demostrarse hoy sobre Linux estándar de lo que deberá madurar hacia integración estructural más profunda. El [manifiesto de Zalty OS](../MANIFESTO.md) incorpora el programa distributivo Slackware–Portage como línea experimental complementaria; sus pruebas no sustituyen las del arranque temprano.

Las fases siguientes se conservan como planificación conceptual histórica, no como resultados ni como orden que sustituya a [Zalackware Rn](../zalackware/README.md): semilla Linux vanilla + SysVinit hasta login, contraste de mecanismos existentes y constitución progresiva. Cualquier integración estructural posterior queda condicionada al contraste.

## Fase 1 — Initramfs semiótico compatible

Objetivo: demostrar que un kernel Linux estándar puede participar en una arquitectura semiótica sin ser modificado.

```text
firmware/UEFI
  ↓
bootloader
  ↓
kernel Linux preexistente
  ↓
initramfs experimental
  ↓
contratos y validación temprana
  ↓
/run/maGNUx
  ↓
rootfs real o live
```

## Estructuras clave

```text
/boot/metal
    declara contratos persistentes

/run/maGNUx
    ensaya raíz semiótica viva compatible con Linux

/upLoad
    futura raíz de nodos semióticos kernelizados
```

## Prototipos

| Prototipo | Función |
|---|---|
| [prototipo-hostid-v0.1](../initramfs/prototipo-hostid-v0.1/README.md) | Identidad temprana de host, política de arranque y prueba QEMU. |

## Frase guía

```text
/boot/metal declara.
/run/maGNUx ensaya.
/upLoad integra.
```

## Relación con los grados Rn (05-12-2026)

Las fases y prototipos históricos de esta página no se renumeran ni constituyen acreditación. El nuevo [itinerario público Zalackware](../zalackware/README.md) y su [matriz de aceptación](../zalackware/acreditacion.md) organizan la construcción acumulativa hasta Zalty OS. El [primer corte](../reingenieria/constitucion-userland/01-hito-root.md) reutiliza el estudio de initramfs cuando resulte pertinente.
