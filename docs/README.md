# Documentación maGNUx

> [🏠 Inicio](../README.md)

Este índice concentra la lectura principal del proyecto. La documentación queda organizada como una sola ruta, con varios niveles de profundidad.

La documentación nueva funciona como columna vertebral. Los conceptos del corpus anterior quedan absorbidos dentro de los documentos principales, evitando dos navegaciones paralelas.

[Glosario introductorio](glosario-introductorio.md) · [Contraste externo asistido por IA](notas/contraste-externo-ia-20261215.md).

## Lectura principal única

El resumen ejecutivo permite una primera orientación; las especificaciones iniciales se ofrecen como consulta, no como conocimientos previos exigidos. Para adquirir los fundamentos, se continúa con el manifiesto y la hipótesis central, el arquetipado, el método y la base axiomática; con esas referencias se vuelve a las especificaciones y se estudia la arquitectura antes de pasar al ensayo en Zalty.

El lector puede contrastar la arquitectura objetivo con las capacidades nativas descritas en el [inventario de superficies expuestas de Linux](kernel/superficies-expuestas/README.md). La [base de idoneidad instrumental](manifesto/base-axiomatica-idoneidad-instrumental.md) es el puente entre esas referencias y la experiencia: los antecedentes de arranque soberano conservados al final del índice son modelos de diseño, no constataciones de funciones ya implantadas.

La numeración es editorial y local a cada índice. Las ampliaciones temáticas se ordenan como 4.1, 4.2, 4.3… (antes bis, ter, quater); no son números de archivo, anillos, PIDs, releases ni IDs de rectificación. Se mantienen los números de los apartados principales y las rutas históricas.

| Orden | Plano | Entrada | Función |
|---:|---|---|---|
| 1 | Propuesta técnica | [Resumen ejecutivo](propuesta-tecnica/00-resumen-ejecutivo.md) | Presenta el problema, la hipótesis y el prototipo viable. |
| 2 | Propuesta técnica | [Especificación xGNUpeD](propuesta-tecnica/01-xgnuped-spec.md) | Formaliza la capa de identidad temprana. |
| 3 | Propuesta técnica | [Especificación Dernel](propuesta-tecnica/02-dernel-spec.md) | Formaliza la licencia operativa entre host y guest. |
| 3.1 | Propuesta técnica | [Alfa: observabilidad y evidencia](propuesta-tecnica/04-alfa-observabilidad-spec.md) | Fuentes vivas, pruebas y logs reproducibles para DevOps/SRE. |
| 4 | Manifiesto | [Manifiesto](manifesto/01-manifiesto.md) | Expone la razón de ser del proyecto. |
| 5 | Manifiesto | [Hipótesis central](manifesto/02-hipotesis-central.md) | Declara la soberanía sistémica como problema de arranque. |
| 6 | Manifiesto | [Horizonte tecnológico — Arquetipar sistemas operativos](manifesto/horizonte-arquetipado.md) | Organiza las siete dimensiones, el boceto y la maqueta y su continuidad por convolución. |
| 6.1 | Horizonte | [Hélice, Alfa y evidencia del sistema vivo](manifesto/04-helice-alfa-continuidad.md) | Continuidad y realimentación por evidencia. |
| 6.2 | Horizonte | [Identidad en transformación e IPU](manifesto/05-horizonte-identidad-temporal.md) | Horizonte de conmutación y ventana testigo. |
| 6.3 | Horizonte | [Testigos de ejecución y soberanía mantenible](manifesto/horizonte-testigos-semix.md) | Evidencia de ejecución y mantenimiento. |
| 6.4 | Horizonte | [Soberanía intercomputacional: monarquía y federación](manifesto/horizonte-soberania-intercomputacional.md) | Redes y política contractual. |
| 6.5 | Horizonte | [Factorización de ingenierías y no fragmentación constitutiva](manifesto/horizonte-factorizacion-ingenierias.md) | NixOS y Kubernetes; investigación por release. |
| 6.6 | Horizonte | [Método de investigación y maduración](notas/metodologia-investigacion.md) | Arquetipado, acreditación y camino crítico. |
| 6.6.1 | Método | [Base axiomática de idoneidad instrumental](manifesto/base-axiomatica-idoneidad-instrumental.md) | Fija el comportamiento esperado de los instrumentos y cómo contrastarlo antes de atribuir desviaciones a la ingeniería. |
| 6.7 | Horizonte | [SEMIX y máquina semiótica](lenguajes/semix/README.md) | Lenguaje y horizonte de compatibilidad. |
| 6.8 | Horizonte | [Alfabeth: el ábaco semiótico y el nudo gordiano](manifesto/horizonte-alfabeth-hal9000.md) | Curiosidad divulgativa; no requisito. |
| 6.9 | Horizonte | [Soberanía contributiva y reciprocidad económica](manifesto/03-reciprocidad-economica-computacional.md) | Hipótesis de financiación verificable. |
| 7 | Arquitectura | [Estratos](arquitectura/03-estratos.md) | Ordena ROOT, COMM y ADMIN. |
| 8 | Arquitectura | [Inicio del sistema](arquitectura/04-inicio-sistema.md) | Describe la transición desde metal hacia sistema. |
| 8.1 | Arquitectura | [Anillos y modos de arranque](arquitectura/08-anillos-anclajes-arranque.md) | Metal Users y habilitación por estrato. |
| 8.2 | Arquitectura | [KernelPanicShut](arquitectura/kernel-panic-shut.md) | Recuperación basal de GRUB; hipótesis. |
| 8.3 | Implementación | [xMETUpeD y hito ROOT](../zalty/reingenieria/constitucion-userland/01-hito-root.md) | Especialización de SysVinit. |
| 9 | Arquitectura | [Bus de arranque](arquitectura/05-bus-arranque.md) | Explica la comunicación temprana. |
| 10 | Arquitectura | [Capas POSIX](arquitectura/06-capas-posix.md) | Sitúa compatibilidad, Linux e init tradicionales. |
| 10.1 | Arquitectura | [Dominio Alfa y arranque](arquitectura/07-dominio-alfa.md) | Investiga seL4 en RAM, NPU/GPU y descubrimiento por Linux. |
| 11 | Identidad | [xGNUpeD](identidad/07-xgnuped.md) | Define identidad distributiva, conmutativa, asociativa y comunicativa. |
| 12 | Identidad | [Trilobytes](identidad/08-trilobytes.md) | Integra coherencia, logon, login y legitimación orgánica. |
| 13 | Identidad | [Dernel \|\| Kernel](identidad/09-dernel.md) | Licencia operativa, relación entre kernel, host y guest, y acceso a la dernelización. |
| 14 | Identidad | [Host y Guest](identidad/10-host-guest.md) | Refunde Host, Guest, VMKZ, VMDZ y plano delegado. |
| 15 | Identidad | [Root y dominios](identidad/11-root-dominios.md) | Delimita dominios raíz, autoridad y administración. |
| 15.1 | Identidad | [Alfa y roles en sesión](identidad/12-usuario-alfa.md) | Distingue Metal Users, Alfa y Alfabeth, agentes y contextos de sesión. |
| 16 | Filosofía | [Unix y GNU](filosofia/12-filosofia-unix-gnu.md) | Integra filosofía Unix, GNU, GPL y C como medio sistémico. |
| 17 | Filosofía | [Hormiguero](filosofia/13-hormiguero.md) | Usa la metáfora orgánica para explicar nodos, comunidad y coordinación. |
| 18 | Filosofía | [Hardware](filosofia/14-hardware.md) | Relaciona hardware presente, futuro, ISA y capacidades del kernel. |
| 19 | Filosofía | [Hoja de maduración](filosofia/15-hoja-maduracion.md) | Ordena fases, límites y transición hacia prototipo. |
| 20 | Implementación | [Zalty](../zalty/readme.md) | Presenta la distribución GNU/Linux experimental. |
| 20.1 | Implementación | [Zalackware Rn](../zalty/zalackware/README.md) | Grados y programa de constitución. |
| 20.2 | Implementación | [Acreditación](../zalty/zalackware/acreditacion.md) | Matriz de pruebas pendientes. |
| 20.3 | Horizonte distributivo | [Encapsulaciones lúdicas R1–R4](../zalty/zalackware/encapsulaciones-testigo.md) | Artefactos derivados, no requisitos. |
| 20.4 | Implementación | [Servicios 02](../zalty/components/servicios-02/README.md) | Servicios especializados. |
| 21 | Implementación | [Initramfs de Zalty](../zalty/initramfs/README.md) | Sitúa el laboratorio de arranque temprano. |
| 22 | Implementación | [Prototipo HostID v0.1](../zalty/initramfs/prototipo-hostid-v0.1/README.md) | Primer ensayo técnico de identidad temprana. |
| 23 | Herramientas GNU | [Portal GCC](gcc/README.md) · [Manual directo](laboratorios/gentoo/aula-gcc/manual/README.md) · [Índices](laboratorios/gentoo/aula-gcc/manual/indices-html/README.md) | Traducción directa de GCC 16.1.0 y edición comentada histórica. |
| 23.1 | Laboratorios | [Índice de laboratorios](laboratorios/README.md) | Gentoo en desarrollo; Slackware, Arch Linux y LFS en construcción. |
| 24 | Manifiesto | [Epílogo y notas](manifesto/EPILOGO.md) | Genealogía, aportaciones y derivas; documento abierto. |
| 24.1 | Notas | [Registro de rectificaciones (RRPAC)](notas/registro-rectificaciones-rrpac.md) | Registro histórico y vigente de rectificaciones y precisiones. |
| 24.2 | Notas | [Registro permanente de pendientes](notas/PENDIENTES.md) | Hipótesis, decisiones y tareas abiertas. |

## Consolidación del 01-12-2026

[Anillos, anclajes y modos de arranque](arquitectura/08-anillos-anclajes-arranque.md) · [Metaconfiguración y potencial dinámico de xGNUpeD](notas/metaconfiguracion-xgnuped.md). Postulados y contraste provisional, con separación de evidencias.

## Refundición constitutiva del 02-12-2026

[Transversalidad, lobbies y Alfa](arquitectura/09-transversalidad-semiotica.md) · [Metodología y registro maestro](notas/metodologia-investigacion.md) · [Hardware de referencia e IPU](notas/horizonte-hardware-zalty.md). Definiciones vigentes, antecedentes preservados y pruebas propuestas.

## Secciones principales

| Sección | Función |
|---|---|
| [Propuesta técnica](propuesta-tecnica/README.md) | Síntesis ejecutiva y primeras especificaciones. |
| [Manifiesto](manifesto/README.md) | Declaración de intención, soberanía e hipótesis central. |
| [Epílogo y notas](manifesto/EPILOGO.md) | Memoria del avance orgánico y notas de investigación abiertas. |
| [Arquitectura](arquitectura/README.md) | Modelo de capas, arranque y compatibilidad. |
| [Identidad](identidad/README.md) | Autoridad, identidad y dominios orgánicos/técnicos. |
| [Filosofía](filosofia/README.md) | Marco cultural, hardware y maduración. |
| [GCC ES Técnico](gcc/README.md) | Portal de la traducción directa de GCC 16.1.0 y de la guía comentada histórica. |
| [Laboratorios de investigación](laboratorios/README.md) | Gentoo, Slackware, Arch Linux y LFS (kernel). |
| [Ingeniería emergente](ingenieria-emergente/README.md) | Registro de factores y propuestas del asistente, rama de investigación independiente; no modifica el manifiesto. |
| [Corpus absorbido](legacy/README.md) | Mapa de documentos históricos absorbidos por la lectura principal. |

## Base constitutiva de la Commonwealth del silicio

El manifiesto se amplía con el [Volumen I histórico](manifesto/volumen-i-britania-roma-commonwealth.md) y el [Volumen II constitutivo](manifesto/volumen-ii-commonwealth-del-silicio.md). Este último conserva el antecedente conceptual de las tres autoridades, los modos de mantenimiento y Trilobytes. La [constitución vigente](manifesto/01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios) distingue cuatro dominios funcionales sobre el kernel instrumental.

## Soberanía contributiva y auditoría de ramas

El [artículo académico del manifiesto](manifesto/03-reciprocidad-economica-computacional.md) propone financiar el software libre mediante contratos, evidencias y valoración revisable, distinguiendo la historia de la esclavitud colonial del voluntariado informático. La [auditoría de ramas](gestion-ramas.md) aclara qué integra ya master y por qué deben conservarse las ramas de archivo.

## Ampliación oficial: Trilobytes

La [descripción de Trilobytes](identidad/08-trilobytes.md) mantiene su función de coherencia de sesión y añade la representación contractual de intereses. La [especificación de legitimación e intermediación](propuesta-tecnica/03-trilobytes-mediacion-spec.md) formaliza la triple delegación positiva ROOT/COMM/ADMIN y el mandato para intermediación, no para el arranque básico ni la sesión ordinaria autorizada. Alfa existe sin Alfabeth; estas capacidades son propuestas, no una implementación acreditada de Zalty.

---

## Refundición documental Alfa y RGBA

[Certificación de las ramas y trazabilidad](certificacion-ramas-alfa-rgba.md). El [modelo ecológico de origen](manifesto/04-modelo-ecologico-rgba.md), su [ADR](propuesta-tecnica/adr-0001-composicion-rgba.md), [especificación provisional](propuesta-tecnica/04-sesion-rgba-spec.md) y [matriz histórica](propuesta-tecnica/matriz-refundicion-rgba.md) se conservan como antecedentes, sujetos al corpus vigente. No constituyen una lectura canónica alternativa ni resultados de implementación.

## Continuidad helicoidal y evidencia Alfa

La [séptima dimensión](manifesto/horizonte-arquetipado.md) continúa en el [artículo de Alfa](manifesto/04-helice-alfa-continuidad.md). La [identidad](identidad/12-usuario-alfa.md), el [dominio de arranque](arquitectura/07-dominio-alfa.md) y el [contrato DevOps](propuesta-tecnica/04-alfa-observabilidad-spec.md) desarrollan sus consecuencias en distintos planos. **Esta hipótesis no está implementada en HostID v0.1.**

---

## Estado del trabajo publicado

[Manual GCC 16.1.0: índice y estado](laboratorios/gentoo/aula-gcc/manual/README.md) · [Registro de 383 bloques](laboratorios/gentoo/aula-gcc/manual/registro-bloques.md) · [GCC-R01](laboratorios/gentoo/aula-gcc/rectificaciones-r01.md) · [Cuaderno GCC](notas/gcc/README.md) · [Gentoo](notas/gcc/gentoo.md). [Auditoría de publicación y ramas](gestion-ramas.md) · [Árbol del repositorio](../TREE.md).

## Política de navegación

Las [notas de investigación](notas/README.md) complementan el epílogo y los laboratorios. [GCC: notas comunes y por laboratorio](notas/gcc/README.md).

Consulta [NAVIGATION.md](NAVIGATION.md) para el patrón de enlaces internos.

## Criterio de esta refundición

```text
La ruta nueva ordena.
El corpus antiguo se absorbe.
La navegación única sustituye a las rutas paralelas.
```

Los documentos históricos pueden permanecer en el repositorio durante la transición, pero dejan de ser la ruta recomendada de lectura.

## Programa 05-12-2026

[Ingeniería relacional](relaciones/README.md) · [Superficies Linux 6.18.66](kernel/superficies-expuestas/README.md) · [Lenguajes y cadenas](lenguajes/README.md) · [Zalackware Rn](../zalty/zalackware/README.md).

## Servicios especializados y derivación contractual (05-12-2026)

[Corpus de servicios 02](../zalty/components/servicios-02/README.md) · [Derivación tangencial](relaciones/derivacion-contractual.md) · [Sesión DEV](../zalty/components/Trilobytes/ide/README.md).

## SEMIX y registro permanente

[SEMIX](lenguajes/semix/README.md) · [Máquina semiótica](lenguajes/semix/maquina-semiotica.md) · [Compatibilidad](lenguajes/semix/compatibilidad.md) · [Ámbitos de ingeniería](../zalty/components/Dernel/zamework/ambitos-ingenieria.md) · [Registro de pendientes](notas/PENDIENTES.md).

<!-- magnux:navigation:start -->

**Documentos de esta sección**

- [about/author.md](about/author.md)
- [contractAdmin.md](contractAdmin.md)
- [distro.md](distro.md)
- [GNUpeD.md](GNUpeD.md)
- [Hurd.MD](Hurd.MD)
- [init_pid1/README.md](init_pid1/README.md)
- [intelASMx86_64.md](intelASMx86_64.md)
- [intro.md](intro.md)
- [ISOC23.md](ISOC23.md)
- [kernel/README.md](kernel/README.md)
- [kernelConfigCaps.md](kernelConfigCaps.md)
- [lookingfor.md](lookingfor.md)
- [riscv.md](riscv.md)
- [sovereignBoot.md](sovereignBoot.md)
- [sysEntity.md](sysEntity.md)
- [sysKing.md](sysKing.md)

<!-- magnux:navigation:end -->
