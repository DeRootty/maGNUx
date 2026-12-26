# Zalty

> [🏠 Inicio](../README.md) · [📚 Documentación maGNUx](../docs/README.md)

Zalty OS es la identidad a la que aspira la distribución GNU/Linux de maGNUx. [Zalackware Rn](zalackware/README.md) es su identidad pública en construcción, hasta el cierre constitutivo acreditado. Esta precisión del 05-12-2026 no certifica una release.

Zalty no sustituye el manifiesto maGNUx. Su programa experimental aspira a materializarlo, probarlo y someterlo a fricción técnica. La documentación y los artefactos conservados no acreditan por sí mismos su ejecución ni el cierre constitutivo; la semilla convencional es la primera referencia de contraste.

## Índice

| Documento | Función |
|---|---|
| [Zalackware Rn](zalackware/README.md) | Construcción pública y grados de acreditación. |
| [Acreditación de Rn](zalackware/acreditacion.md) | Matriz de pruebas pendientes. |
| [Encapsulaciones testigo](zalackware/encapsulaciones-testigo.md) | Realizaciones lúdicas opcionales, posteriores a la acreditación. |
| [KernelPanicShut](../docs/arquitectura/kernel-panic-shut.md) | Hipótesis de recuperación basal de GRUB. |
| [Constitución LFS–Slackware](reingenieria/constitucion-userland/README.md) | Del kernel al login y primer corte. |
| [Manifiesto de Zalty OS](MANIFESTO.md) | Identidad única, convivencia Slackware–Portage, apertura a Debian y delimitación del mapa conmutativo. |
| [Ecosistema maGNUx y convención Z](ECOSISTEMA-Z.md) | Adhesión voluntaria, identidad comunitaria y compatibilidad acreditada. |
| [Reingeniería de la inicialización](reingenieria/README.md) | Cuatro demonios constitutivos y catálogo abierto de sistemas init. |
| [Fases de implementación](fases/readme.md) | Hoja de ruta experimental. |
| [Initramfs](initramfs/README.md) | Laboratorio de arranque temprano. |
| [Servicios especializados 02](components/servicios-02/README.md) | Zortage, confianza COMM, framework ADMIN y sesión DEV. |
| [Componentes de Zalty OS](components/README.md) | Espacios de desarrollo de xMETUpeD, xGNUpeD, Dernel y Trilobytes. |
| [Identidades y nodos semióticos](identidades_zalty.md) | Relaciones entre ROOT, ADMIN y COMM y ficha conceptual de nodo. |

## Lectura didáctica: el campamento y el nodo

El sitio editorial utiliza un **campamento romano** para explicar Zalty: el fundamento material y su perímetro, la identidad que declara a qué conjunto pertenece, la administración que organiza la operación, la verificación de coherencia y la actividad de quienes lo habitan. Es una **metáfora pedagógica**, no una asignación literal de privilegios o procesos ni una ampliación ya implementada del prototipo.

El ejercicio útil que deriva de ella consiste en **declarar un nodo** antes de integrarlo: qué es, qué hace, con quién se relaciona, qué contrato reclama, cómo se verificaría su procedencia, qué traza deja y cuál es su estado. Después hay que comprobar si esa declaración concuerda con el comportamiento real.

La explicación conceptual y la ficha están desarrolladas en [Emergencia de identidades y nodos semióticos](identidades_zalty.md). La implementación sigue delimitada por las [fases de Zalty](fases/readme.md) y su [laboratorio initramfs](initramfs/README.md).

---

## Relación con maGNUx

```text
maGNUx
→ manifiesto, contrato y arquitectura

Zalty
→ distribución GNU/Linux experimental
```

## Programa experimental del horizonte

La [identidad en transformación](../docs/manifesto/05-horizonte-identidad-temporal.md) define objetivos de contraste, no capacidades ya disponibles: cambio de filosofía Gentoo/Slackware/Arch bajo COMM desde sesión ordinaria, continuidad Alfa/Trilobytes, ventana testigo temporal y evaluación de una posible IPU. Los [cuatro laboratorios](../docs/laboratorios/README.md) preparan el conocimiento. Zalty es el banco de pruebas y puede refutar los postulados de maGNUx; conservar evidencia negativa es parte de su cometido. El prototipo HostID actual no implementa estas transiciones.

## Principio operativo

Zalty debe demostrar primero lo posible sin modificar el kernel Linux. La prioridad vigente es la semilla Linux vanilla + SysVinit hasta login y su evolución hacia xMETUpeD: `/boot/metal/`, `/run/maGNUx`, políticas de arranque y contratos declarativos. El initramfs convencional puede ser necesario para arrancar; el semiótico se deriva posteriormente de resultados acreditados. [Hito ROOT](reingenieria/constitucion-userland/01-hito-root.md).

<!-- magnux:navigation:start -->

**Documentos de esta sección**

- [capacitacion_sistemica.md](capacitacion_sistemica.md)
- [dev/dracut/readme.md](dev/dracut/readme.md)
- [develop/readme.md](develop/readme.md)
- [objetivos_zalty.md](objetivos_zalty.md)
- [presentacion.md](presentacion.md)

<!-- magnux:navigation:end -->
