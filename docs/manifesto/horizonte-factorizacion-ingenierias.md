# Horizonte tecnológico — Factorización de ingenierías y no fragmentación constitutiva

> [Manifiesto](README.md) · [Método](../notas/metodologia-investigacion.md) · [Zalackware](../../zalty/zalackware/README.md) · [Inicio](../../README.md)

**Fecha:** 08-12-2026. **Estado:** principio metodológico aprobado; iniciativas abiertas, bocetos e hipótesis no implementadas ni acreditadas. No se fija dependencia tecnológica ni se modifica la prioridad de Linux vanilla + SysVinit.

## Finalidad y participación abierta

Evitar la fragmentación de maGNUx antes de su nacimiento, aprovechando ingenierías existentes y comprobando su adaptabilidad. No fusionar ecosistemas completos ni reinventar lo que ya satisface las necesidades. Se invita a comunidades, investigadores y desarrolladores a estudiar estos y otros referentes. Los resultados propios se publicarán con cada release conforme a su grado de madurez, también cuando sean negativos o inconcluyentes. No se exige que terceros adopten Zalty.

| Iniciativa | Referente | Ámbito predominante |
|---|---|---|
| Constitución contractual del metal | Nix, NixOS/Nixpkgs | R1, xMETUpeD: declaraciones reproducibles, hardware, dependencias, identidad de construcción, generaciones y recuperación |
| Resolución y continuidad semiótica | Kubernetes | R2, xGNUpeD: objetos, observación, negociación, reconciliación, vigencia y comunicación; estudiar competencias ADMIN en R3 |

Slackware/SysVinit sigue siendo la referencia directa de arranque; Gentoo/Portage conserva su papel distributivo. El predominio no implica exclusividad ni compromiso de adopción. R1 contrasta únicamente factores externos pertinentes a ROOT, sin esperar a R2.

## Primos, exponentes y composición

**Postulado del autor:** detectar factores de las ingenierías de referencia, determinar si sus primos constituyentes admiten un exponente reproducible, requieren otro exponente o exigen un primo fundamental nuevo. En ese último caso maGNUx deberá constituirlo y justificarlo.

**I/P — vocabulario de trabajo:** factor = unidad funcional delimitada por entradas, salidas, efectos y condiciones; primo = unidad no descomponible en unidades pertinentes al objetivo y granularidad escogidos; exponente = multiplicidad observada o necesaria bajo una unidad de medida explícita (no líneas de código ni frecuencia por defecto). Primo constitucional = factor propio propuesto por insuficiencia demostrable de alternativas o composiciones existentes. Un factor puede ser implementado una vez e instanciado varias veces, o requerir independencia por seguridad. La repetición no prueba necesidad; un mismo nombre no prueba equivalencia.

La analogía con MCD (factores comunes con menor exponente) y mcm (todos los factores con mayor exponente) orienta la búsqueda de mínimos y amplitud de composición, pero no constituye un cálculo hasta definir equivalencia, unidad, multiplicidades y operaciones. No se afirma factorización única ni se han medido exponentes. No se elimina un mecanismo por redundancia aparente si sostiene aislamiento, autoridad o recuperación.

Ficha candidata: ID de investigación, necesidad/release, proyecto/versión/commit/ruta, unidad y condiciones, dependencias, recurrencia y método de medida, equivalencias y diferencias, competencia, licencia y avisos, decisión (reproducir/adaptar/recomponer/constituir/descartar), evidencia, límites y regresiones. No altera ID–Action–Reaction ni asigna IDs constitutivos.

## R1: estudiar Slackware y SysVinit primero

NixOS usa systemd; la instalación kubeadm habitual configura kubelet mediante systemd, pero Kubernetes no exige universalmente ese init. No son implementaciones de SysVinit. Comparar funciones equivalentes en sus ámbitos, no forzar dependencias. NixOS ofrece precedentes de módulos, derivaciones, almacén, generaciones y pruebas reproducibles; el retorno de generación no revierte necesariamente datos mutables. Kubernetes ofrece declaración de estado, observación, reconciliación y vigencia, normalmente sobre un sistema anfitrión ya constituido.

La semilla Linux vanilla + SysVinit hasta login precede a la disección. Examinar init.c, inittab, scripts rc.S/rc.M efectivos, getty/login/sulogin y dependencias, distinguiendo PID 1 de auxiliares. Respawn, reinicio de servicios y reconciliación son candidatos comparables, no equivalentes. El objetivo R1 es especializar SysVinit hacia xMETUpeD: terminal ROOT autónoma, contratos materiales, único sucesor constitutivo guped 01. [Hito ROOT](../../zalty/reingenieria/constitucion-userland/01-hito-root.md).

## R2: desnudar la maquinaria API y de reconciliación

Kubernetes es un referente paradigmático, no una dependencia aprobada. [EnvTest](https://book.kubebuilder.io/reference/envtest) permite ensayar API server y etcd sin kubelet ni controller-manager; no es un sistema de producción y faltan automatismos de control. [kcp](https://docs.kcp.io/kcp/main/concepts/apis/) es otro antecedente de API desacoplada de cargas convencionales; no se afirma que sea mínimo para maGNUx.

| Factor candidato | Referencia | Contraste |
|---|---|---|
| Declaración y observación | spec/status, CRD | separar contrato de estado observado y evidencia |
| Identidad y revisión | metadata, etcd | no sustituir Host ID ni Metal Users |
| Observación y solicitudes | Watch, informers, workqueues | latencia, pérdidas, repetición y límites |
| Reconciliación | controllers/operators | no confundir estado deseado con permiso |
| Vigencia | Leases | ausencia de señal no demuestra apagado |
| Admisión | autorización, admission | identidad autenticada no concede competencia |

Maqueta de laboratorio candidata: API server + etcd + controlador propio, sin scheduler, kubelet, kube-proxy ni contenedores obligatorios. Después contrastar una API más pequeña o una implementación independiente. No se decide conservar etcd, CRD, formato, lenguaje, API ni topología. COMM debe constituirse localmente antes de ADMIN y sin red externa; Dernel configura los demonios después, sin absorber ni conceder competencias ajenas.

Ensayos propuestos: objeto contractual mínimo; persistencia y revisión; observación y reconciliación autorizada; revocación y denegación; pérdida de disponibilidad de un host; recuperación; medición de memoria, CPU, tiempos, dependencias y recurrencias. Comparar con alternativas mínimas y registrar resultados. No se ha compilado ni ejecutado la maqueta.

## Licencias y procedencia

Licencias generales de los repositorios de referencia (verificar por archivo, versión, dependencias y avisos antes de incorporar): [Nix](https://github.com/NixOS/nix) LGPL-2.1-or-later; [Nixpkgs](https://github.com/NixOS/nixpkgs) MIT para sus archivos propios; [Kubernetes](https://github.com/kubernetes/kubernetes) Apache-2.0. No se atribuye MIT a todos los paquetes que Nixpkgs distribuye. GPL-2.0-only no es compatible con Apache-2.0 para una obra derivada combinada bajo GPLv2 ([ASF](https://apache.org/licenses/GPL-compatibility.html)). MIT suele permitir incorporación conservando avisos; LGPL-2.1 contempla conversión a GPLv2 en su sección 3, sujeta a condiciones y verificación. No se relicencia código ajeno por inferencia o porcentaje humano.

Distinguir estudio de ideas, implementación original, adaptación de código y uso de servicios independientes. La reimplementación de principios no autoriza copiar expresión protegida ni elimina otras obligaciones. Registrar procedencia y revisar compatibilidad antes de incorporar. [Política de IA](../../LICENSING-AI.md). No se ha incorporado código de terceros.

## Fuentes de partida (fijar revisiones antes de ensayar)

- [SysVinit](https://github.com/slicer69/sysvinit), [LFS](https://www.linuxfromscratch.org/lfs/).
- [NixOS manual](https://nixos.org/manual/nixos/stable/), [módulos](https://nix.dev/tutorials/module-system/), [pruebas VM](https://nix.dev/tutorials/nixos/integration-testing-using-virtual-machines).
- [Controllers](https://kubernetes.io/docs/concepts/architecture/controller/), [CRD](https://kubernetes.io/docs/concepts/extend-kubernetes/api-extension/custom-resources/), [Leases](https://kubernetes.io/docs/concepts/architecture/leases/), [Server-Side Apply](https://kubernetes.io/docs/reference/using-api/server-side-apply/), [kubeadm/kubelet](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/kubelet-integration/), [EnvTest](https://book.kubebuilder.io/reference/envtest), [kcp](https://github.com/kcp-dev/kcp).

La investigación puede distribuirse sin fragmentar la arquitectura resultante. La acreditación de una release depende de sus objetivos y pruebas, no de la cantidad de factores externos incorporados.
