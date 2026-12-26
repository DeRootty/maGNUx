# Zalackware — identidad pública en construcción

> [Zalty](../readme.md) · [Manifiesto](../MANIFESTO.md) · [Reingeniería](../reingenieria/README.md) · [Relaciones](../../docs/relaciones/README.md) · [Inicio](../../README.md)

**Fecha:** 05-12-2026. **Estado:** denominación y programa aprobados por el autor; no hay una imagen Zalackware acreditada ni publicada en este corte.

## Identidad y propósito

Zalackware es la versión de estudio y construcción —el «Frankenstein» del autor— que aspira a ser Zalty OS. Se reconstruye una base de filosofía Slackware mediante el método de LFS, inicialmente hasta login TTY reproducible. Se estudia el kernel Linux vanilla y las interfaces efectivamente consumidas; solo tras comprender la constitución tradicional se interviene. Slackware es semilla, LFS método, maGNUx patrón arquitectónico. No se afirma filiación oficial con esas comunidades ni se adopta sin contraste toda su configuración.

<a id="referencia-metodológica--24-12-2026"></a>

Esta semilla es la primera aplicación experimental de la [base axiomática de idoneidad instrumental](../../docs/manifesto/base-axiomatica-idoneidad-instrumental.md): estudiar qué puede esperarse de Linux vanilla y SysVinit bajo condiciones identificadas, observar el arranque convencional y disponer de una referencia para contrastar las intervenciones posteriores. No se presupone que los instrumentos sean perfectos en la práctica ni se anticipan competencias o acreditaciones.

## Madurez pública Rn

El autor aprueba la nomenclatura Zalackware R1, R2, … Rn. Rn mide el grado de constitución funcional acreditado, no una versión de paquete ni un número de PID o de privilegio físico. Los anillos lógicos publicados conservan sus índices 0–3.

| Publicación | Anillo lógico | Componente acumulado | Servicio constitutivo | Condición de salida |
|---|---:|---|---|---|
| Semilla, sin grado R | — | Linux + SysVinit + userland | PID 1 convencional | Login TTY y recuperación reproducibles |
| Zalackware R1 | 0 | xMETUpeD / ROOT / Rootland | xuped 01 | Semiosis mínima, autonomía ROOT y Zortage/xuped 02 |
| Zalackware R2 | 1 | xGNUpeD / COMM / Commland | guped 01 | Mediación, perfil COMM de Zortage y confianza criptográfica |
| Zalackware R3 | 2 | Dernel / ADMIN / Adminland | duped 01 | Gobierno administrativo y marco de ingeniería contractual |
| Cierre R4 | 3 | Trilobytes / Alfa / Userland | pid 01 | Representación coherente, sesión DEV y verificación integral |
| Zalty OS | conjunto | Sistema constituido | cuatro constitutivos y especializados según alcance | Cierre acreditado conforme al alcance declarado |

R4 designa la fase de cierre y transición de identidad; no se declara que exista una release intermedia ni que baste con arrancar los cuatro servicios. El alcance acreditado debe indicar expresamente propiedades no activas (por ejemplo conmutación en identidad única), límites y configuración. Las versiones R1–R3 se proyectan descargables por terceros con sus instrucciones y evidencias. La continuidad de Zalackware como banco permanente después del cierre es propuesta de ingeniería, no obligación nueva.

## Publicación y acreditación

Cada grado tiene dos progresos independientes: documental y funcional. Una ficha traducida no es una prueba ni una implementación. Se requiere manifiesto de fuentes y hashes, configuración, receta reproducible, artefactos arrancables y sus sumas, condiciones de uso, resultados positivos y negativos, límites, licencias y recuperación. No se exige igualdad binaria bit a bit sin haber definido y probado reproducibilidad. El perfil de máquina virtual no acredita automáticamente hardware físico.

Los ensayos del corte anterior deben repetirse en el siguiente sin regresiones no explicadas. La liberación de una imagen requiere revisión de evidencia, no solo el nombre de la rama. El registro de cambios conserva la autoría de propuestas y decisiones. [Matriz de aceptación](acreditacion.md).

## Itinerario de trabajo

- [Constitución progresiva LFS–Slackware](../reingenieria/constitucion-userland/README.md).
- [Superficies expuestas de Linux](../../docs/kernel/superficies-expuestas/README.md).
- [Primer hito R1](../reingenieria/constitucion-userland/01-hito-root.md).
- [Perfil distributivo COMM R2](../components/xGNUpeD/distribucion.md).
- [Relaciones y lenguajes](../../docs/relaciones/README.md).

No se modifica el estado de traducción GCC ni se anticipa la acreditación de una versión.

## Material de laboratorio

[Protocolo de semilla](../reingenieria/constitucion-userland/02-protocolo-semilla.md) · [Registro de evidencia](../reingenieria/constitucion-userland/03-registro-evidencia.md). No hay imágenes descargables todavía.

## Desarrollo de los servicios especializados

[Corpus de servicios 02](../components/servicios-02/README.md). La incorporación documental amplía el programa experimental: Zortage nace en R1; R2 incorpora su perfil COMM y la capa criptográfica; R3 el marco de ingeniería; R4 la sesión DEV y la ejecución arquetipada en el IDE. Los criterios ampliados son propuestos y pendientes, no requisitos ya satisfechos ni asignación definitiva de pid 02.

## Encapsulaciones testigo — horizonte distributivo del 08-12-2026

El autor propone que cada Rn pueda ofrecer un artefacto descargable autónomo, construido a partir de su ingeniería acreditada: juego en primer plano, pruebas de las competencias de la release en segundo plano e informe independiente. [Colección R1–R4](encapsulaciones-testigo.md): hardware, comunicación/criptografía, contratos/cuentas y sesiones/IA/delegación. La ingeniería de initramfs semiótico y los juegos son realizaciones posteriores opcionales, no puertas de acreditación de Rn. No hay nuevas imágenes disponibles. [Recuperación basal](../../docs/arquitectura/kernel-panic-shut.md).
