# Especificación técnica: xGNUpeD / COMM y antecedente HostID

**Prevalencia terminológica del 08-12-2026:** [definiciones vigentes de las cuatro propiedades](../identidad/07-xgnuped.md). Las expresiones históricas «compatibilidad conmutativa» y «conmutación de distribuciones» describen perfiles admitidos y posibles focos de intervención, no la definición general de conmutativa. La compatibilidad con comunidades sobre el kernel común corresponde al objetivo distributivo. La exclusión inicial de conmutación entre perfiles no significa prohibición de todo mantenimiento o escalado autorizado. No se altera el conjunto experimental, sus recursos /LoaD/ ni se da por demostrada la compatibilidad.

> [⬆ Subir a sección](README.md) · [📚 Índice docs](../README.md) · [🏠 Inicio](../../README.md)

**Estado:** Borrador técnico v0.2, delimitación constitutiva revisada 07-12-2026  
**Ámbito constitutivo:** `rcomm` (COMM) / Commland / `dercommtty` (sobre recursos de ROOT)  
**Precedencia:** después de xMETUpeD y su semiosis mínima comprobada, antes del Dernel  
**Implementación inicial histórica:** ensayo HostID v0.1 en initramfs; no equivale a guped 01  

---

## En pocas palabras

xGNUpeD es el estrato COMM que constituye la identidad sistémica y levanta la distribución sobre la semiosis mínima de ROOT. No declara por sí solo la raíz material del Host ni gobierna el kernel.

## Delimitación vigente de COMM (07-12-2026)

[xMETUpeD / xuped 01](../../zalty/components/xMETUpeD/README.md) custodia el fundamento ROOT, interpreta los contratos materiales, invoca las interfaces de Linux y verifica resultados. Solo después de comprobar la semiosis mínima se habilita el tramo de [xGNUpeD / guped 01](../../zalty/components/xGNUpeD/README.md). La identidad de la máquina y la del sistema articulado no son dos credenciales soberanas; la primera es fundamento que consume la segunda. El reparto exacto de campos, identificadores y ABI todavía se debe formalizar.

| Competencia | Límite técnico |
|---|---|
| Identidad distributiva, asociativa, conmutativa y comunicativa | Articula información material y distributiva con procedencia y contrato; no inventa la identidad física ni autoriza recursos ROOT. |
| Levantamiento de la distribución | Opera sobre recursos legítimos de ROOT y las compatibilidades declaradas en /LoaD/; conmutación inicialmente inactiva en Zalackware. |
| Demonios de negociación | COMM los levanta con las condiciones iniciales necesarias sin depender circularmente de Dernel; ADMIN los configura después. |
| Preparación del paso a ADMIN | Comprueba las precondiciones y entrega identidad y condiciones a Dernel; no constituye Adminland ni concede licencia ADMIN. |
| Mantenimiento y retención | Si guped 01 falla, usa mantenimiento COMM si disponible; de otro modo xMETUpeD retiene el paso. La actividad no concede competencia; la invocación queda sometida a contrato. |

Criterios candidatos: guped 01 debe iniciar sin Dernel cuando ROOT ha acreditado sus precondiciones; distinguir datos desconocidos de declaraciones verificadas, negociar dentro de su competencia y comprobar el rechazo de acciones no autorizadas. Debe conservar evidencia de fallos y no bloquear el mantenimiento ROOT. Véanse [anillos y anclajes](../arquitectura/08-anillos-anclajes-arranque.md) y [acreditación Zalackware R2](../../zalty/zalackware/acreditacion.md). Estas condiciones no acreditan implementación.

## Antecedente experimental: HostID v0.1

Las secciones siguientes conservan la especificación del laboratorio anterior, incluidos sus nombres C, flujo de initramfs, política, códigos de retorno y criterios históricos. Sus ejemplos mezclan información material, distributiva y de continuidad; no establecen el reparto vigente de autoridad. No se ha aprobado una nueva API ni se ha modificado el código.

En el prototipo v0.1, esa función se concreta como **HostID**:

```text
HostID
→ representación mínima y verificable de la identidad del Host
generada o leída durante initramfs
antes de entregar control al sistema raíz ordinario.
```

La especificación no intenta cerrar todo xGNUpeD. Define el subconjunto mínimo que puede probarse ahora. La arquitectura objetivo le atribuye el levantamiento de la distribución y la constitución de Commland, preparando el paso a Dernel. HostID es un ensayo parcial de identidad, no una implementación del dominio COMM completo. El espacio de usuario temprano de initramfs no equivale al Userland definitivo de maGNUx.

---

## Objetivo técnico

El objetivo es producir una estructura de identidad capaz de responder:

1. qué Host está arrancando;
2. qué kernel lo sostiene;
3. qué distribución o linaje lo interpreta;
4. en qué contexto arranca;
5. qué política mínima se aplica;
6. qué eventos tempranos se registran;
7. qué integridad puede verificarse antes de continuar.

---

## No objetivos

xGNUpeD / HostID v0.1 no debe:

- gestionar servicios;
- reemplazar init;
- montar el sistema raíz final por sí solo;
- autenticar usuarios;
- implementar Trilobytes;
- modificar el kernel;
- prometer seguridad criptográfica completa;
- requerir hardware especializado.

---

## Posición en el arranque

```text
firmware
  ↓
bootloader
  ↓
kernel
  ↓
initramfs
  ↓
xGNUpeD / HostID
  ↓
boot-validator
  ↓
Dernel policy
  ↓
switch_root / pivot_root
```

---

## Modelo de identidad

La identidad xGNUpeD se compone de cuatro propiedades, ya definidas conceptualmente en `docs/identidad/07-xgnuped.md`.

Aquí se expresan como requisitos técnicos.

| Propiedad | Requisito técnico mínimo |
|---|---|
| Identidad distributiva | Registrar distribución, kernel, build o linaje base. |
| Identidad asociativa | Registrar relación con comunidad, repositorio, perfil o actualización. |
| Identidad conmutativa | Detectar contexto: bare metal, VM, contenedor, modo rescate o desconocido. |
| Identidad comunicativa | Emitir eventos tempranos estructurados y verificables. |

---

### Una identidad, cuatro propiedades

La nomenclatura «identidad distributiva/asociativa/conmutativa/comunicativa» procede del corpus original. La adaptación editorial del sitio aclara que se trata de **cuatro propiedades que concurren en una identidad del Host**, no de cuatro credenciales soberanas independientes. Se conservan los nombres de las estructuras C por compatibilidad documental.

Los indicadores del ejemplo TOML de esta especificación son declaraciones de estado; por sí solos **no constituyen pruebas criptográficas ni acreditan que una propiedad se haya validado**. En una implementación futura, la comprobación deberá vincular cada valor con su fuente, la política aplicable y su resultado de verificación.

---

## Horizonte de compatibilidad compilada

El requisito mínimo de detección de contexto del prototipo no agota la propiedad conmutativa de xGNUpeD. Según la [precisión constitutiva sobre /LoaD/](../notas/load-compatibilidad-xgnuped.md), una compilación futura declarará el conjunto distributivo admitido y su correspondencia con los recursos de compatibilidad desplegados. Ampliar el conjunto exige una nueva compilación y la actualización coherente de esos recursos. Las estructuras HostID que siguen no implementan todavía dicho requisito; se mantiene abierta la representación técnica y la validación. Cada aporte comunitario deberá ajustarse al contrato de capacidades del kernel común; no se admitirá una compatibilidad mediante una modificación distributiva unilateral del kernel. Se estudiará la separación entre política de integración bajo COMM y mecanismos de ejecución y garantías bajo ROOT. Véase [fundamento general](../notas/kernel-fundamento-magnux.md).

## Estructuras de datos propuestas

### Contexto del Host

```c
typedef enum {
    HOST_BARE_METAL = 0,
    HOST_VM         = 1,
    HOST_CONTAINER  = 2,
    HOST_RESCUE     = 3,
    HOST_UNKNOWN    = 255
} host_context_t;
```

### Identidad distributiva

```c
typedef struct {
    char distro_id[64];
    char distro_version[64];
    char kernel_version[64];
    char machine_id[64];
    unsigned char install_hash[32];
} distributive_id_t;
```

### Identidad asociativa

```c
typedef struct {
    char profile_id[64];
    char repository_id[64];
    unsigned int update_seq;
    unsigned char community_sig[64];
} associative_id_t;
```

### Evento temprano

```c
typedef enum {
    BOOT_EVENT_INFO    = 0,
    BOOT_EVENT_WARN    = 1,
    BOOT_EVENT_ERROR   = 2,
    BOOT_EVENT_DENY    = 3,
    BOOT_EVENT_ACCEPT  = 4
} boot_event_type_t;

typedef struct {
    unsigned long long timestamp_ns;
    unsigned char stage;
    boot_event_type_t type;
    char component[32];
    char message[160];
} boot_event_t;
```

### Identidad completa del Host

```c
#define XGNUPED_MAGIC 0x474E5558u /* GNUX */
#define XGNUPED_VERSION 1
#define XGNUPED_BOOT_LOG_SIZE 256

typedef struct {
    unsigned int magic;
    unsigned int version;
    distributive_id_t distributive;
    associative_id_t associative;
    host_context_t context;
    boot_event_t boot_log[XGNUPED_BOOT_LOG_SIZE];
    unsigned int boot_log_idx;
    unsigned char checksum[32];
} host_identity_t;
```

---

## Fuentes de datos v0.1

En initramfs, xGNUpeD / HostID puede obtener información desde:

| Dato | Fuente tentativa |
|---|---|
| Kernel | `/proc/version`, `uname`, cmdline. |
| Distro | `/etc/os-release` si está disponible en initramfs o declaración en `/boot/metal`. |
| Máquina | `/etc/machine-id`, DMI, fallback generado. |
| Contexto VM | `/sys/class/dmi/id/*`, CPUID, heurísticas simples. |
| Política | `scripts/policy.conf` o futuro `/boot/metal/policy.toml`. |
| Eventos | reloj monotónico, secuencia interna, early-comm. |

La especificación debe permitir fallback: si un dato no existe, se declara como `unknown`, no se inventa.

---

## Salidas esperadas

El prototipo debe producir, como mínimo:

```text
/run/maGNUx/host-id
/run/maGNUx/boot-events.log
/run/maGNUx/host-identity.toml
```

En fases tempranas, si `/run/maGNUx` aún no existe, puede usarse un destino provisional:

```text
/dev/shm/maGNUx/host-id
/tmp/maGNUx/host-id
```

pero el objetivo de Zalty debe ser `/run/maGNUx`.

---

## Formato TOML mínimo

```toml
[host]
id = "unknown-or-generated"
context = "bare-metal"
kernel = "6.x"
distro = "zalty"
policy = "default"

[identity]
distributive = true
associative = true
commutative = true
communicative = true

[status]
valid = true
checksum = "sha256:..."
```

---

## Interfaz C mínima

```c
int xgnuped_init(host_identity_t *out);
int xgnuped_detect_context(host_identity_t *id);
int xgnuped_load_distributive(host_identity_t *id);
int xgnuped_load_associative(host_identity_t *id);
int xgnuped_log_event(host_identity_t *id, boot_event_type_t type, const char *component, const char *message);
int xgnuped_calculate_checksum(host_identity_t *id);
int xgnuped_verify_integrity(const host_identity_t *id);
int xgnuped_write_report(const host_identity_t *id, const char *path);
```

---

## Códigos de retorno

| Código | Significado |
|---:|---|
| `0` | Identidad generada y verificada. |
| `1` | Identidad generada con campos desconocidos. |
| `2` | Fallo de integridad no fatal. |
| `10` | No se pudo crear salida. |
| `20` | Política incompatible. |
| `30` | Fallo fatal: no continuar. |

---

## Integración con boot-validator

HostID no decide por sí solo si el sistema continúa. Entrega datos al validador.

```text
xGNUpeD / HostID
→ declara identidad

boot-validator
→ evalúa continuidad

Dernel policy
→ autoriza operación inicial
```

El validador debe poder leer:

- `host_identity_t`;
- reporte TOML;
- eventos tempranos;
- estado de integridad.

---

## Integración con Dernel

Dernel recibe identidad de Host como precondición.

```c
int dernel_runtime_init(const host_identity_t *host_id);
```

Dernel no debe iniciar si:

- `magic` no coincide;
- `version` no es compatible;
- `checksum` falla de forma fatal;
- la política exige un contexto distinto;
- el estado del Host se marca como no válido.

---

## Criterios de aceptación v0.1

La especificación xGNUpeD / HostID se considera implementable si el prototipo puede:

1. ejecutarse desde initramfs;
2. generar una estructura `host_identity_t`;
3. detectar al menos `HOST_VM` y `HOST_UNKNOWN`;
4. registrar kernel y distro si están disponibles;
5. registrar eventos tempranos;
6. escribir un reporte legible;
7. calcular una suma de integridad;
8. devolver códigos de estado claros;
9. alimentar al boot-validator;
10. alimentar al Dernel policy.

---

## Criterios de rechazo

El prototipo debe fallar o degradar si:

- no puede escribir ningún estado;
- la política exige identidad completa y faltan campos críticos;
- se detecta manipulación de la estructura;
- el contexto detectado contradice la política;
- la secuencia de arranque no permite continuidad.

---

## Relación con documentos conceptuales

| Documento | Relación |
|---|---|
| `docs/identidad/07-xgnuped.md` | Define el sentido conceptual de xGNUpeD. |
| `docs/arquitectura/04-inicio-sistema.md` | Sitúa xGNUpeD en el arranque temprano. |
| `docs/arquitectura/05-bus-arranque.md` | Explica cómo comunica eventos tempranos. |
| `docs/propuesta-tecnica/02-dernel-spec.md` | Consume la identidad generada. |

---

*← [Resumen ejecutivo](00-resumen-ejecutivo.md) | Siguiente: [Especificación Dernel →](02-dernel-spec.md)*
