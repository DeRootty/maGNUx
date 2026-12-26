# 04 — El inicio estratificado del sistema

> [⬆ Subir a sección](README.md) · [📚 Índice docs](../README.md) · [🏠 Inicio](../../README.md)

> maGNUx arranca por estratos, no por una secuencia que simplemente se descarta.  
> **Cada estrato permanece vivo y sostiene al siguiente.**

---

## En pocas palabras

Este documento absorbe la línea antigua de arranque temprano, protosistema raíz, initramfs, seL4, Hurd e init_ID dentro de una sola lectura.

La permanencia de los estratos es un postulado de la arquitectura objetivo. Las descripciones de arranque y las variantes de esta página no constituyen una traza de ejecución. La [referencia instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md) se obtiene primero sobre la [semilla Linux vanilla + SysVinit hasta login](../../zalty/zalackware/README.md); los artefactos históricos initramfs/HostID se conservan como banco auxiliar, no como prueba de constitución de los dominios.

La pregunta central es:

```text
¿quién gobierna el sistema antes de que exista un sistema operativo plenamente gobernable?
```

maGNUx responde que el arranque no debe entenderse como una simple cadena técnica:

```text
firmware → bootloader → kernel → init → servicios
```

sino como una formación progresiva de autoridad:

```text
metal → ruta de arranque → autoridad temprana → identidad → licencia → operación
```

---

## La pregunta fundamental

Antes del userspace, antes de systemd, antes de OpenRC, antes de una shell, el sistema ya está tomando decisiones.

Se decide:

- qué firmware arranca;
- qué dispositivo se considera válido;
- qué bootloader se ejecuta;
- qué kernel se carga;
- qué initramfs acompaña al kernel;
- qué raíz se montará;
- qué proceso recibirá continuidad.

La pregunta soberana es:

```text
¿bajo qué legitimidad se acepta esa continuidad?
```

systemd no es el enemigo de maGNUx. Es su antecedente incómodo: demostró que la coordinación del sistema necesitaba una gramática más explícita, pero todavía opera dentro de un sistema que ya presupone su propia existencia.

maGNUx intenta formular lo anterior:

```text
la legitimidad antes de la administración.
```

---

## Secuencia estratificada de arranque

### 1. Metal y firmware

El hardware despierta desde una programación de metal:

- CPU;
- firmware;
- BIOS/UEFI;
- configuración de placa;
- orden de arranque;
- dispositivos disponibles.

Aquí todavía no hay sistema operativo. Pero tampoco hay pura inercia. La máquina ya está siguiendo reglas.

Este nivel pregunta:

```text
¿dónde debo buscar continuidad?
```

---

### 2. Bootloader

El bootloader toma el control del estado bootstrap.

Su función técnica es cargar el kernel y sus artefactos asociados. Su función conceptual, en maGNUx, es definir el **chasis de continuidad**.

El bootloader no debería ser solo un lanzador. Debería formar parte del contrato inicial:

- qué kernel se carga;
- qué parámetros se pasan;
- qué initramfs se adjunta;
- qué raíz se espera;
- qué modo de arranque se declara;
- qué identidad inicial puede verificarse.

```text
bootloader
→ define la ruta de continuidad
```

---

### 3. Kernel

El kernel reconoce la máquina como superficie técnica:

- CPU;
- memoria;
- dispositivos;
- interrupciones;
- almacenamiento;
- buses;
- controladores;
- modos de ejecución;
- primitivas de proceso y memoria.

Pero reconocer hardware no equivale a declarar soberanía.

En maGNUx, el kernel es la gran base material, pero todavía necesita una capa que formule identidad y contrato.

```text
kernel
→ reconoce recursos
→ expone capacidades
→ todavía no declara por sí solo identidad maGNUx
```

---

### 4. Autoridad temprana

Aquí aparecen las hipótesis absorbidas:

| Hipótesis | Aporte | Límite |
|---|---|---|
| initramfs | Espacio viable hoy para ensayar autoridad temprana en Linux real. | Es volátil y transitorio por diseño tradicional. |
| seL4 | Microkernel formalmente verificado, fuerte en aislamiento y garantías. | No es la vía inmediata sobre Linux existente. |
| Hurd/GNU Mach | Modelo de servidores sobre microkernel, útil para pensar autoridad distribuida. | Madurez y adopción limitadas frente a Linux actual. |
| init_ID | Identidad inicial soberana antes del userspace pleno. | Requiere formalización técnica. |

La conclusión de maGNUx es pragmática:

```text
initramfs es un laboratorio auxiliar de arranque temprano.
seL4 y Hurd son hipótesis arquitectónicas.
init_ID es la pregunta de identidad temprana.
```

---

## Protosistema raíz

El antiguo “protosistema raíz” queda refundido aquí como el primer estado en el que el sistema puede empezar a decir algo sobre sí mismo.

No es todavía el sistema operativo completo.

Es una raíz mínima capaz de:

- montar lo imprescindible;
- leer política inicial;
- validar estado;
- reconocer hardware crítico;
- preparar comunicación temprana;
- iniciar identidad;
- decidir si continúa o se detiene.

```text
protosistema raíz
→ no es userspace normal
→ no es todavía ADMIN
→ es ROOT en formación
```

---

## initramfs como laboratorio viable

initramfs no es la meta final de maGNUx. Es la prótesis inicial que permite experimentar hoy.

Su valor es que aparece antes del sistema raíz ordinario y puede:

- ejecutar lógica temprana;
- inspeccionar `/proc`, `/sys`, `/dev`;
- montar raíz real;
- decidir continuidad;
- preparar entorno;
- fallar antes de entregar control;
- dejar rastros en `/run`;
- dialogar con `/boot/metal/` en la propuesta Zalty.

En maGNUx, initramfs se interpreta así:

```text
initramfs
→ laboratorio de soberanía temprana
→ espacio transitorio que ensaya permanencia conceptual
→ antecedente de prueba HostID y posible soporte de ensayos ROOT/COMM
```

---

## seL4 como hipótesis de garantía

seL4 aporta otra pregunta:

```text
¿qué ocurriría si la autoridad temprana se apoyara en un microkernel verificado?
```

Su valor conceptual para maGNUx está en:

- aislamiento fuerte;
- razonamiento formal;
- mínima base confiable;
- separación de servidores;
- autoridad explícita.

Pero la fase práctica de maGNUx no empieza sustituyendo Linux por seL4. Empieza usando Linux como laboratorio, sin perder de vista que seL4 representa una dirección de madurez posible.

---

### Extensión futura: preconstitución del dominio Alfa

La ruta A de esta propuesta histórica es el laboratorio Linux/initramfs de Zalty; el programa vigente empieza por la semilla Linux vanilla + SysVinit. Sobre ella se estudia una variante **posterior**, no implementada, donde un dominio de control basado en seL4 se prepara en RAM reservada antes de Linux y se ofrece al kernel como **dispositivo lógico identificable**, con NPU para inferencia y otros aceleradores cuando proceda. No debe confundirse «cargado en RAM» con «ejecutado por la NPU»: seL4 exige un procesador compatible, y el descubrimiento por Linux necesita mecanismos de plataforma y controlador.

La extensión queda especificada en [07 — Dominio Alfa: arranque y procesamiento heterogéneo](07-dominio-alfa.md); el sistema principal debe poder continuar si el agente IA Alfabeth está ausente o caído, conforme a la política de arranque. La preparación de su soporte no sustituye la constitución de Alfa por Trilobytes.

---

### Dos rutas de maduración: Zalty y dominio Alfa

La propuesta RGBA del 23-11-2026 distingue dos rutas; no modifica la secuencia constitutiva vigente ni acredita un nuevo arranque implementado.

| Ruta | Estado | Alcance |
|---|---|---|
| A — Zalty/Linux + initramfs | Antecedente de laboratorio auxiliar, con ensayos de sesión aún propuestos | Verificar contratos, identidad, trazabilidad de objetos y transiciones 3/$ ↔ α/$ con colaboración IA simulada. |
| B — seL4 + aceleradores + GNU/Linux | Arquitectura objetivo, no demostrada | Estudiar el soporte de ejecución temprano denominado dominio Alfa en la propuesta original, antes del montaje de la raíz Linux definitiva; validar la coexistencia, la propiedad de dispositivos y el aislamiento. No equivale a constituir Alfa/Userland. |

«Antes de montar /» se refiere a la raíz definitiva; no significa necesariamente que no se haya ejecutado ningún kernel Linux. La preparación anterior a Linux descrita en la extensión precedente es una variante propuesta. seL4 requiere un procesador compatible; la NPU realiza operaciones neuronales. El acceso temprano a los ficheros persistentes de /boot/metal/ exige localizadores válidos antes de su montaje ordinario.

La independencia de la IA es requisito de continuidad: su fallo no debe derribar las operaciones humanas esenciales. Los requisitos del modo Alfa ordinario futuro se rigen por la [revisión de horizonte IPU](../manifesto/05-horizonte-identidad-temporal.md). Se conserva la [propuesta original de las rutas A/B](../propuesta-tecnica/adr-0001-composicion-rgba.md) como antecedente de investigación.

---

## Hurd como hipótesis de servidores

Hurd/GNU Mach aporta una intuición distinta:

```text
el sistema puede organizar funciones como servidores comunicantes,
no como un bloque monolítico único.
```

Para maGNUx, Hurd es útil no tanto como destino inmediato, sino como recordatorio arquitectónico:

- la autoridad puede distribuirse;
- los servicios pueden tener identidad;
- el sistema puede componerse como conversación de servidores;
- la raíz no tiene por qué ser plana.

---

## init_ID como identidad inicial

init_ID resume la pregunta:

```text
¿qué identidad tiene el sistema en el instante previo a convertirse en sistema operativo visible?
```

No basta con PID 1.

PID 1 puede ser una pieza técnica. init_ID es una identidad de arranque:

- qué arranca;
- por qué arranca;
- qué contrato acepta;
- qué hardware reconoce;
- qué distribución interpreta;
- qué continuidad conserva;
- qué política permite seguir.

init_ID conecta con la constitución progresiva de identidad:

```text
init_ID
→ pregunta inicial

xMETUpeD / ROOT
→ semiosis mínima del fundamento material

xGNUpeD / COMM
→ formulación de identidad sistémica
```

---

## Del arranque heredado al arranque soberano

### Antes de systemd

- scripts;
- prioridades implícitas;
- convenciones dispersas;
- dependencias difíciles de auditar;
- arranque funcional, pero poco declarativo.

### Con systemd

- unidades;
- dependencias;
- cgroups;
- logs;
- sesión;
- estado;
- administración más coherente.

systemd fue un paso decisivo, pero sigue ordenando desde dentro de un host que ya se presupone válido.

### Con maGNUx

Objetivos de la constitución soberana, no resultados del arranque acreditados. La comparación anterior es conceptual; no establece una superioridad de rendimiento o seguridad medida.

- identidad previa;
- contrato de arranque;
- autoridad temprana;
- separación ROOT/COMM/ADMIN;
- licencia Dernel;
- verificación Trilobytes;
- compatibilidad con Linux sin perder horizonte soberano.

---

## Secuencia maGNUx de arranque

```text
metal / firmware
  ↓
bootloader
  ↓
kernel Linux: instrumento material
  ↓
xMETUpeD / xuped 01: root (ROOT) · Rootland · derootty
  ↓
xGNUpeD / guped 01: rcomm (COMM) · Commland · dercommtty
  ↓
Dernel / duped 01: radmin (ADMIN) · Adminland · deradmintty
  ↓
Trilobytes / pid 01: Alfa · Userland · derusertty; revelado de la sesión
  ↓
operación ordinaria de usuario
```

---

La secuencia expresa dependencias constitutivas, no una asignación de PID ni un orden obligatorio de todos los hilos. En Linux convencional PID 0 corresponde a tareas del kernel y PID 1 a init. En maGNUx, xGNUpeD no se identifica con un PID 0 de usuario inexistente; su cometido es constituir Commland y levantar la distribución, preparando las condiciones para que Dernel constituya Adminland. Dernel prepara a su vez las condiciones contractuales para Trilobytes, sin constituir Userland en su lugar. Trilobytes se aproxima funcionalmente al umbral inaugural de PID 1, sin que ello obligue a sustituir init ni a asumir todas sus responsabilidades.

El initramfs, que ya es espacio de usuario temprano en sentido técnico Linux, permite ensayar etapas de esta constitución antes del Userland definitivo de maGNUx. La forma de separar y proteger los dominios, el supervisor de procesos y la eventual asignación de PID quedan pendientes de diseño y validación.

**Ruta de ingeniería vigente:** [semilla Linux vanilla y SysVinit](../../zalty/reingenieria/constitucion-userland/practicas/01-lenovo-vanilla-sysvinit.md) hasta login TTY; después, [primer hito xMETUpeD](../../zalty/reingenieria/constitucion-userland/01-hito-root.md). El esquema lógico no obliga a colocar xMETUpeD dentro de initramfs ni a reemplazar el PID 1 convencional. El contrato de arranque y el paso a COMM se deben acreditar antes de levantar sus dependientes.

## Permanencia del fundamento

La clave de maGNUx es que el fundamento inicial no desaparece.

En el arranque tradicional, muchas piezas tempranas parecen desvanecerse tras entregar control.

maGNUx propone otra lectura:

```text
lo temprano no debe desaparecer;
debe quedar representado como autoridad persistente.
```

Por eso `/run/maGNUx` en Zalty funciona como ensayo de raíz semiótica viva, y `/boot/metal/` como declaración persistente.

---

## Precisión del autor (01-12-2026): modos e interfaces

El arranque normal mediante Trilobytes activa la ruta ordinaria de init sin depender de las tres partes del contrato de transparencia ni de Alfabeth; la apertura de sesión queda sujeta a sus propias verificaciones. La intermediación transversal sí requiere las tres partes positivas vigentes y mandato. Por otro lado, los modos ROOT/xMETUpeD, COMM/xGNUpeD y ADMIN/xSYSUpeD ofrecen intervención especializada. Cada ruta Linux sigue necesitando PID 1 real; no se asigna de forma automática a cada identificador lógico. La secuencia de este documento expresa dependencias, no obliga a constituir todo el sistema en recuperación. Véase [anillos y anclajes](08-anillos-anclajes-arranque.md).

## Criterio de aceptación conceptual

El inicio estratificado queda correctamente formulado si permite responder:

1. qué autoridad existe antes del userspace;
2. qué papel cumple el bootloader;
3. qué reconoce el kernel;
4. qué puede ensayar initramfs;
5. qué aportan seL4 y Hurd como hipótesis;
6. qué pregunta formula init_ID;
7. cómo aparece xGNUpeD;
8. cómo se entrega continuidad a Dernel;
9. cómo se evita que ADMIN sustituya a ROOT;
10. cómo permanece vivo el fundamento inicial.

---

*← [Los tres estratos](03-estratos.md) | [Índice](../README.md) | Siguiente: [Bus de arranque →](05-bus-arranque.md)*
