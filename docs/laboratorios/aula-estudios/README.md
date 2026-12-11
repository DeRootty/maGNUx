# Aula de Estudios — ingenierías paralelas y no fragmentación sistémica

> [Laboratorios](../README.md) · [Factorización de ingenierías](../../manifesto/horizonte-factorizacion-ingenierias.md) · [SEMIX](../../lenguajes/semix/README.md)

Fecha: 11-12-2026. Catálogo inicial de investigación, no dependencias aprobadas ni equivalencias acreditadas.

## Principio del autor

Evitar la fragmentación sistémica es un pilar de maGNUx. Investigar las ingenierías existentes antes de constituir otras, identificar factores reutilizables y justificar los nuevos. No confundir diversidad de implementaciones con fragmentación innecesaria; el aislamiento requerido por seguridad no es redundancia prescindible. La investigación puede ser distribuida sin fragmentar el resultado.

## Plan de estudios prioritario

[Estudio I — sysXinit: factorización de SysVinit por competencias](sysxinit.md). Primero acreditar la semilla hasta login; después disección, trasplante en cuatro clases y contraste de comportamiento. OpenJDK y los demás referentes permanecen como líneas posteriores o complementarias.

## Referentes ya discutidos

| Referente y fuente primaria | Factor a estudiar | Límite del paralelo |
|---|---|---|
| [Linux](https://github.com/torvalds/linux), [LFS](https://www.linuxfromscratch.org/lfs/), [SysVinit](https://github.com/slicer69/sysvinit), [Slackware](https://www.slackware.com/) | Arranque, ABI, PID 1, login, constitución ROOT | No proporcionan por sí mismos soberanía semiótica |
| [Gentoo/Portage](https://github.com/gentoo/portage), [GCC](https://gcc.gnu.org/) | Construcción, dependencias, configuración, compilación y objetos | No sustituir contratos ni atribuir autoridad al gestor |
| [Nix/NixOS](https://nixos.org/), [Nixpkgs](https://github.com/NixOS/nixpkgs) | Declaración reproducible, generaciones y recuperación | No imponer systemd ni equiparar rollback a reversión de todos los efectos |
| [Kubernetes](https://github.com/kubernetes/kubernetes), [EnvTest](https://book.kubebuilder.io/reference/envtest), [kcp](https://github.com/kcp-dev/kcp) | Observación, admisión, reconciliación, vigencia y colas | No trasladar el ecosistema completo ni confundir estado deseado con autoridad |
| [seL4](https://sel4.systems/) | Capacidades, aislamiento, núcleo de confianza | Verificación de seL4 no acredita maGNUx ni implica ejecución de seL4 en NPU |
| [OpenJDK/HotSpot](https://github.com/openjdk/jdk/tree/master/src/hotspot), [JVMS](https://docs.oracle.com/javase/specs/) | Bytecode, verificación, interpretación, despacho y JIT | JVM convencional no es host soberano ni frontera de seguridad suficiente |
| [Wine](https://gitlab.winehq.org/wine/wine), [Proton](https://github.com/ValveSoftware/Proton) | Compatibilidad de interfaces y binarios | No equivalen a dernelización ni garantizan observación completa |
| [Flatpak](https://github.com/flatpak/flatpak) | Aislamiento, permisos y portales; contraste con Portage | No equiparar distribución de paquetes a soberanía |

## Nuevas preguntas de estudio: host soberano y máquina virtual

Premisas del autor en maduración: xMETUpeD levanta host y tabla inicial en plano; xGNUpeD constituye protección y transforma peer-out-task de bajo nivel; user space invitado; SEMIX soberano en bytecode, compatible en binario con librerías y contratos. La tabla expuesta por Dernel no es requisito de ejecución soberana. No se decide aún si la transformación modifica referencias o código.

### OpenJDK: itinerario inicial

1. Fijar una revisión común y estudiar JVMS: formato class, instrucciones, verificación, enlace y ejecución.
2. Examinar [intérprete](https://github.com/openjdk/jdk/tree/master/src/hotspot/share/interpreter), [cargador y verificador](https://github.com/openjdk/jdk/tree/master/src/hotspot/share/classfile), [runtime](https://github.com/openjdk/jdk/tree/master/src/hotspot/share/runtime) y [implementaciones por CPU](https://github.com/openjdk/jdk/tree/master/src/hotspot/cpu).
3. Distinguir significado de opcode, rutina de despacho, referencia material, código generado y transición a servicios nativos. No asumir que HotSpot cifra interfaces o que su verificador concede autoridad contractual.
4. Contrastar intérprete mínimo y despacho con una transición de referencias simulada: operaciones pendientes, exclusividad, fallo y recuperación. Sin alterar kernel real en esta fase.

### Referentes complementarios propuestos (no estudiados todavía)

- [KVM](https://docs.kernel.org/virt/kvm/index.html) y [QEMU](https://www.qemu.org/docs/master/): separación host/guest, control de memoria y dispositivos; no constituyen por sí mismos una soberanía única.
- [Linux Security Modules](https://docs.kernel.org/security/lsm.html), [seccomp](https://docs.kernel.org/userspace-api/seccomp_filter.html) y [eBPF](https://docs.kernel.org/bpf/): mediación, verificación y límites de ejecución; no equivalen a la máquina SEMIX.
- [WebAssembly](https://webassembly.github.io/spec/core/): otra referencia de bytecode, validación e interfaces de importación; no concede aislamiento absoluto ni acceso soberano al metal.

## Método y evidencia

Aplicar la ficha de factorización existente: necesidad, versión/commit, archivo, entradas/salidas, efectos, equivalencia y diferencia, competencia, licencia, prueba y decisión. Distinguir estudio, adaptación, composición y desarrollo original. Verificar licencias por archivo y dependencias antes de incorporar código; OpenJDK emplea GPLv2 y excepción Classpath donde corresponde, no una licencia uniforme para todo componente. Véase [política IA](../../../LICENSING-AI.md).

Prioridad constitutiva intacta: Linux vanilla + SysVinit hasta login. El catálogo no acredita pruebas ni auditorías, no modifica postulados ni obliga a adoptar tecnologías. Las fuentes externas son puntos de partida; fijar revisiones y verificar rutas antes de ensayar.
