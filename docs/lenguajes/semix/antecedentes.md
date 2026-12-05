# Antecedentes técnicos para SEMIX

> [SEMIX](README.md) · [Compatibilidad](compatibilidad.md) · [Programa experimental](programa-experimental.md)

**Contraste documental del 05-12-2026.** Referencias primarias consultadas para orientar hipótesis, no una revisión exhaustiva del estado del arte ni prueba de originalidad.

| Referencia | Qué aporta al estudio | Qué no demuestra |
|---|---|---|
| [POSIX.1-2024 / IEEE 1003.1, Issue 8](https://standards.ieee.org/ieee/1003.1/7700/) | interfaces de servicios, entorno y portabilidad de fuente | portabilidad binaria o semiosis maGNUx |
| [Java Virtual Machine Specification, Java SE 26, §2](https://docs.oracle.com/en/java/javase/26/docs/specs/jvms/jvms-2.html) | formato abstracto independiente de hardware y SO | reconocimiento de los contratos de SEMIX |
| [WineHQ — About](https://www.winehq.org/about) | compatibilidad de aplicaciones Windows sobre sistemas POSIX mediante adaptación | traducción universal entre ISA |
| [Valve — Proton](https://github.com/ValveSoftware/Proton) | compatibilidad para videojuegos Windows en Linux, sobre Wine y componentes adicionales | compatibilidad universal de cualquier aplicación o hardware |
| [WebAssembly](https://webassembly.org/) | formato binario portable y máquina abstracta | herencia del sector observado según maGNUx |
| [WASI — introducción](https://wasi.dev/) y [seguridad](https://wasi.dev/security) | interfaces de sistema normalizadas y capacidades otorgadas por anfitrión | equivalencia contractual ID–Action–Reaction ya resuelta |

La analogía histórica BASIC/Visual Basic/C# se conserva como motivación del autor, no genealogía literal de sustitución: C# y Visual Basic .NET son lenguajes distintos. Java aporta una analogía más directa del estándar y la máquina de ejecución. Wasm/WASI merece contraste particular antes de diseñar otro formato; no se decide reutilizarlo ni descartarlo. Estudiar también lenguajes y sistemas basados en capacidades, contratos y efectos (Pony y otros candidatos), sin afirmar todavía resultados de esa comparación.

La propuesta diferenciadora de SEMIX es combinar la herencia de un sector semiótico durante la ingeniería y compilación con la resolución contractual en ejecución, conforme al arquetipo del objeto. Debe contrastarse con precedentes y alternativas antes de afirmar que constituye un paradigma nuevo.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->
