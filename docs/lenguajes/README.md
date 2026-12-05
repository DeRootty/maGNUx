# Lenguajes y cadenas de herramientas

> [Relaciones](../relaciones/README.md) · [GCC](../laboratorios/gentoo/aula-gcc/README.md)

**Estado:** criterios de investigación, no asignación obligatoria. El autor da protagonismo a Go por la continuidad local/nube y el carácter intercomunitario. C y Rust son candidatos; C++ queda sujeto a justificación técnica.

| Lenguaje | Hipótesis de uso | Condiciones que se medirán | Referencia inicial |
|---|---|---|---|
| C | arranque temprano y estudio de SysVinit, UAPI | ELF, libc, tamaño, dependencias, señales, fallos | [GCC](../laboratorios/gentoo/aula-gcc/manual/README.md) |
| Go | servicios COMM, concurrencia, gestión distributiva y local/nube | runtime, CGO, DNS, sockets, TLS, huella y arranque | [Go docs](https://go.dev/doc/) |
| Rust | componentes críticos y control de recursos | std/no_std, FFI, unsafe, memoria, errores | [Rust docs](https://doc.rust-lang.org/) |
| C++ | bibliotecas y necesidades específicas | ABI, runtime, excepciones, dependencias | [GCC: compatibilidad binaria](../laboratorios/gentoo/aula-gcc/manual/10-compatibilidad-binaria.md) |

GCC no cubre automáticamente todos los frontales o toolchains de Go y Rust. Registrar versión y target del compilador, libc/loader, bibliotecas y flags, no deducir compatibilidad por compartir lenguaje. Go y Rust pueden interactuar con Linux desde userland sin modificar el kernel; su idoneidad antes de login o dentro del initramfs requiere mediciones.

**P:** implementar una misma operación inocua (lectura de mountinfo, consulta de credenciales de un socket local y manejo de error) en candidatos seleccionados; comparar dependencias, pruebas, mantenimiento, tamaño, arranque y consumo de recursos. No introducir una nueva dependencia en ROOT antes de comprobar que funciona en su fase. Para código inferido por IA aplicar la [política del corpus](../../LICENSING-AI.md) sin alterar licencias de terceros.

**E:** pendiente. No se ha elegido el lenguaje definitivo de ningún componente.

## Marco de ingeniería y binario arquetipado

[Zamework](../../zalty/components/Dernel/zamework/README.md) · [IDE semiótico](../../zalty/components/Trilobytes/ide/README.md) · [Derivación tangencial](../relaciones/derivacion-contractual.md). El contrato y el arquetipo orientan selección de cabeceras, bibliotecas, toolchain, ABI y opciones de compilación/enlace. Registrar símbolos, dependencias, ELF y manifiesto es candidato a evidencia de construcción; no demuestra por sí solo confinamiento o autorización en ejecución. No se fija lenguaje ni formato de manifiesto.

## SEMIX — horizonte de programación por herencia semiótica

[SEMIX](semix/README.md) · [Máquina semiótica](semix/maquina-semiotica.md) · [Compatibilidad entre arquitecturas](semix/compatibilidad.md) · [Antecedentes](semix/antecedentes.md) · [Programa experimental](semix/programa-experimental.md). Denominación aprobada por el autor; estándar, compilador y runtime aún no definidos. Se preserva la investigación de lenguajes tradicionales y la separación entre ingeniería de aplicaciones y servicios sistémicos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../README.md) · [Índice de sección](../README.md)

<!-- magnux:navigation:end -->
