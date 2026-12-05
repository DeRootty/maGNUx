# Ingeniería relacional de superficies expuestas

> [Documentación](../README.md) · [Kernel](../kernel/superficies-expuestas/README.md) · [Zalackware](../../zalty/zalackware/README.md) · [Componentes](../../zalty/components/README.md)

**05-12-2026.** El autor plantea documentar las superficies que cada entidad consume y expone, para vestir el kernel a medida de cada distribución. La denominación y organización son propuestas del asistente aprobadas como línea de desarrollo, no nuevas capacidades acreditadas.

El patrón se itera: Linux → xMETUpeD → xGNUpeD → Dernel → Trilobytes. Cada etapa conserva su competencia y puede constituir objetos funcionales derivados de recursos inferiores. La secuencia de constitución no implica que toda llamada deba atravesar las capas anteriores. Las rutas directas se justifican y quedan sujetas a autorización; la transparencia de Trilobytes no equivale a autoridad.

| Entidad | Consume | Expone |
|---|---|---|
| Kernel | Hardware y configuración | Interfaces nativas |
| [xMETUpeD](../../zalty/components/xMETUpeD/superficies/README.md) | Interfaces nativas | Interpretación y operaciones ROOT |
| [xGNUpeD](../../zalty/components/xGNUpeD/superficies/README.md) | Capacidades autorizadas | Mediación y patrimonio distributivo |
| [Dernel](../../zalty/components/Dernel/superficies/README.md) | ROOT y COMM según contrato | Administración y políticas |
| [Trilobytes](../../zalty/components/Trilobytes/superficies/README.md) | Declaraciones de las tres autoridades | Representación de sesión y solicitudes |

Tres planos se conectan por identificadores y vínculos, no por duplicación de manuales: documentación original/traducción; interpretación/contrato; implementación/evidencia. [Plantilla de ficha](ficha.md). [Lenguajes y herramientas](../lenguajes/README.md).

## Ejemplos iniciales de trazabilidad

| Cadena | Kernel | Uso convencional | Consumidor candidato | Evidencia |
|---|---|---|---|---|
| REL-001 | KSE-04.02, KSE-06.01 | montaje de /proc y /sys | xMETUpeD | mountinfo, lectura |
| REL-002 | KSE-09.01 | init y scripts | xuped 01 y responsable PID 1 | árbol, señales, wait |
| REL-003 | KSE-12.01 | agetty, login | ROOT y representación según alcance | TTY y autenticación |
| REL-004 | KSE-10.01 | swapon | xMETUpeD | estado antes/después, rechazo |
| REL-005 | KSE-14.01, KSE-15.01 | IPC entre servicios | ROOT/COMM | autenticación y rechazo |
| REL-006 | KSE-04.02, KSE-13.01, KSE-15.01 | motor de repositorios | Zortage/xuped 02, perfil COMM cuando corresponda | catálogo, plan, autorización |

Los IDs KSE remiten al [glosario inicial](../kernel/superficies-expuestas/linux-6.18.66/glosario.md). Las correspondencias son hipótesis, no demostración de contratos. REL-006 no implica que HTTP utilice Netlink para transportar paquetes: Netlink puede servir para descubrir/configurar estado de red; TCP/TLS y DNS son dependencias separadas que se añadirán al inventario.

## Convergencia de aulas

Aula I: compilación, ABI y observabilidad; [GCC](../laboratorios/gentoo/aula-gcc/README.md). Aula II: procedencias, repositorios y paquetes; [motor distributivo](../../zalty/components/xGNUpeD/distribucion.md). Aula III: [constitución y reingeniería](../../zalty/reingenieria/constitucion-userland/README.md). Las tres conservan sus objetivos propios y comparten fichas. Ninguna traducción constituye prueba de implementación.

## Extensión del patrón: servicios 02 y derivación tangencial

[Servicios 02](../../zalty/components/servicios-02/README.md) · [Derivación contractual](derivacion-contractual.md) · [IDE semiótico](../../zalty/components/Trilobytes/ide/README.md). La nueva identificación de Zortage rectifica la atribución inicial del equivalente APT a COMM. La superficie de Zortage es transversal y su origen ROOT.

| Cadena nueva | Consumidor | Objeto | Evidencia propuesta |
|---|---|---|---|
| REL-007 | Zortage | contrato material y patrimonio de mantenimiento | catálogo, plan y revisión vigente |
| REL-008 | capa criptográfica COMM | identidad y relación comunicativa contractual | autenticación y denegación |
| REL-009 | marco ADMIN | superficies, ABI y plantilla versionadas | SDK, compatibilidad y límites |
| REL-010 | IDE en sesión DEV | contrato arquetípico y derivados habilitados | ejecución positiva/negativa y manifiesto |

Son cadenas documentales; se deberán localizar fuentes y superficies concretas antes de acreditarlas.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../README.md)

<!-- magnux:navigation:end -->
