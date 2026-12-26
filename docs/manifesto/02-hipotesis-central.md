# 02 — Hipótesis central

> [⬆ Subir a sección](README.md) · [📚 Índice docs](../README.md) · [🏠 Inicio](../../README.md)

---

## La tesis

> Un sistema operativo capaz de integrar automatización avanzada o IA a bajo nivel no debe entenderse solo como **kernel + espacio de usuario**, sino como una **arquitectura estratificada de identidad, gobierno, comunicación y operación**.

La hipótesis central de maGNUx es que un sistema operativo moderno necesita una soberanía explícita antes de poder reclamar una operación legítima.

```text
sin identidad temprana,
no hay contrato estable;

sin contrato estable,
no hay autoridad verificable;

sin autoridad verificable,
la operación solo es ejecución,
no gobierno del sistema.
```

---

## Soberanía sistémica

La soberanía sistémica no es simplemente seguridad.

Tampoco es solo control de acceso, cifrado, autenticación o permisos.

Soberanía sistémica significa que el sistema puede declarar:

- quién es;
- desde dónde arranca;
- qué autoridad reconoce;
- qué estado considera legítimo;
- qué continuidad mantiene;
- qué operación permite;
- qué comunicación acepta;
- qué delegación concede;
- qué actividad debe negar.

La pregunta inicial es:

```text
¿quién tiene autoridad para decirle al hardware
qué debe llegar a ser?
```

---

## El momento soberano del arranque

El punto crítico aparece antes del sistema operativo visible.

Cuando el firmware busca una ruta de continuidad, la máquina todavía no es un sistema operativo, pero ya ha dejado de ser metal inerte.

Existe una cadena:

```text
metal
→ firmware
→ orden de arranque
→ dispositivo
→ bootloader
→ kernel
→ initramfs
→ sistema
```

La soberanía sistémica pregunta:

```text
¿qué convierte una instrucción posible
en una instrucción legítima?
```

No basta con que algo pueda arrancar. Debe poder justificar por qué ese arranque es válido.

---

## Entidades sistematizadas

maGNUx entiende el sistema como una red de entidades, no como una masa indiferenciada.

| Entidad | Pregunta que responde |
|---|---|
| Metal | ¿Qué posibilidades físicas existen? |
| Firmware | ¿Qué reglas iniciales trae la máquina? |
| Bootloader | ¿Qué ruta de continuidad se elige? |
| Kernel | ¿Qué superficie técnica se expone? |
| initramfs | ¿Qué autoridad temprana puede ensayarse? |
| xGNUpeD | ¿Qué identidad inicial declara el sistema? |
| Dernel | ¿Qué licencia operativa se concede? |
| Trilobytes | ¿Qué coherencia se verifica? |
| Host | ¿Qué estructura material sostiene el sistema? |
| Guest | ¿Qué entidad opera bajo delegación? |
| ADMIN | ¿Qué operación cotidiana se permite? |

Estas entidades no son nombres decorativos. Son puntos donde el sistema debe poder declarar responsabilidad.

---

## Contrato de sistema operativo

El contrato OS es la condición que permite pasar de ejecución a legitimidad.

Un sistema puede ejecutar código sin contrato, pero no puede gobernarse explícitamente sin declarar:

- qué espera del hardware;
- qué kernel acepta;
- qué initramfs acompaña al arranque;
- qué identidad se declara;
- qué política se aplica;
- qué capas se activan;
- qué comunicación se permite;
- qué operación se delega;
- qué divergencias se consideran fallo.

Contrato OS significa:

```text
el sistema no solo arranca;
el sistema acepta condiciones de continuidad.
```

---

## La fortaleza de Linux

Linux ha demostrado una fertilidad histórica extraordinaria.

Su fortaleza reside en:

- potencia técnica;
- modularidad;
- enorme comunidad;
- drivers;
- arquitectura portable;
- capacidad de adaptación;
- compatibilidad POSIX;
- distribuciones;
- ecosistema de herramientas;
- libertad de experimentación.

Linux no es el problema.

El problema es que la acumulación histórica de soluciones no equivale automáticamente a una teoría explícita de soberanía.

---

## La insuficiencia estructural

Linux puede funcionar, escalar y adaptarse, y aun así carecer de una teoría clara sobre:

- quién lo gobierna;
- desde dónde se legitima;
- cómo mantiene identidad;
- qué separa autoridad estructural de operación cotidiana;
- qué convierte una sesión en actividad legítima;
- qué hace que una comunicación sea válida;
- qué relación hay entre distribución, kernel, usuario y comunidad.

Esa insuficiencia no es fracaso. Es el resultado de su éxito.

Linux creció resolviendo problemas reales. maGNUx intenta ordenar el significado de ese crecimiento.

---

## Tres problemas reales

| # | Problema | Lectura maGNUx |
|---|---|---|
| 1 | Complejidad histórica de Linux | Crecimiento por capas, compatibilidades heredadas y soluciones parciales. |
| 2 | Falta de teoría de sistema completa | El kernel define el núcleo operativo, pero no agota la pregunta por el gobierno total. |
| 3 | Dispersión estructural del espacio operativo | Servicios, sesiones, permisos, comunicación y administración sin gramática superior única. |

maGNUx responde a esos tres problemas proponiendo una estratificación:

```text
ROOT
→ fundamento y autoridad

COMM
→ comunicación y coherencia

ADMIN
→ operación cotidiana
```

---

## Metadistribución de paso

maGNUx puede entenderse como una **metadistribución de paso**.

No en el sentido de otra distribución más con repositorios propios, sino como una capa conceptual que permite pensar la transición entre:

```text
GNU/Linux actual
```

y:

```text
GNU/Linux con identidad, contrato y soberanía explícita
```

Su función es actuar como filtro fino:

- conserva Linux;
- conserva GNU;
- conserva POSIX;
- conserva comunidad;
- pero exige una lectura más explícita del arranque, la identidad y la operación.

---

## Continuidad con Unix

maGNUx no rompe con Unix. Lo prolonga.

Hereda:

- sobriedad funcional;
- composición;
- protocolos;
- herramientas especializadas;
- claridad de interfaces;
- separación de responsabilidades.

Pero propone añadir una estratificación nueva:

- identidad temprana;
- soberanía del arranque;
- comunicación bajo contrato;
- licencia operativa;
- verificación de coherencia;
- continuidad del fundamento inicial.

La pregunta ya no es solo:

```text
¿hace una cosa y la hace bien?
```

sino también:

```text
¿bajo qué identidad y autoridad hace esa cosa?
```

---

## La hipótesis maGNUx

La hipótesis puede formularse así:

```text
Un GNU/Linux futuro capaz de integrar automatización avanzada,
IA sistémica o administración compleja sin perder soberanía
necesita declarar una arquitectura de identidad, gobierno,
comunicación y operación desde el arranque temprano.
```

Esta arquitectura no reemplaza necesariamente al kernel.

Tampoco sustituye de inmediato systemd, DBus, POSIX o el userspace.

Los reubica.

---

## Contrato mínimo de continuidad

Un sistema maGNUx debería poder responder, como mínimo:

| Pregunta | Capa que empieza a responder |
|---|---|
| ¿Qué arranca? | bootloader, kernel, initramfs. |
| ¿Desde dónde se legitima? | xMETUpeD / ROOT / Rootland sobre el instrumento Linux, mediante contratos comprobados. |
| ¿Qué identidad material y distributiva tiene? | xMETUpeD establece el fundamento material semiótico; xGNUpeD constituye COMM/Commland e identidad distributiva. |
| ¿Qué autoridad concede licencia operativa? | Dernel / ADMIN / Adminland. |
| ¿Qué coherencia se revela en la sesión? | Trilobytes. |
| ¿Qué comunica estados y eventos? | COMM / Kommu. |
| ¿Qué usa el usuario? | Userland / Guest constituido por Trilobytes, bajo las licencias y demás condiciones aplicables. |
| ¿A qué actividad contribuye un recurso y quién puede gobernarlo? | Referencias semióticas, contratos y evidencia de ROOT, COMM y ADMIN. |
| ¿Qué amenaza la continuidad y cómo se contrasta? | Alfa, cuando esté disponible y autorizado, con verificaciones independientes. |

---

## Soberanía no es aislamiento absoluto

Un sistema soberano no es un sistema cerrado a todo.

Soberanía significa poder asociarse, conmutar, comunicar y operar sin perder identidad.

Por eso maGNUx no quiere cortar la relación con:

- distribuciones;
- repositorios;
- app stores;
- contenedores;
- entornos gráficos;
- servicios;
- automatización;
- comunidad.

Quiere que esas relaciones ocurran bajo contrato.

---

## Consecuencia arquitectónica

Si la hipótesis es correcta, entonces el diseño del sistema debe evolucionar desde:

```text
kernel + init + servicios + sesión
```

hacia:

```text
kernel como instrumento
→ xMETUpeD / ROOT / Rootland
→ xGNUpeD / COMM / Commland
→ Dernel / ADMIN / Adminland
→ Trilobytes / Alfa / Userland
```

Ese es el punto de partida del resto de la documentación. La constitución diferenciada de Adminland por Dernel y Userland por Trilobytes permite distinguir entre las capacidades que un servicio ofrece y las actividades que las consumen. El contrato de continuidad deberá conservar esa distinción incluso cuando ambas utilicen un mismo proceso, espacio de memoria o canal de comunicación.

Se postula un direccionamiento semiótico que relacione identidad funcional, finalidad, procedencia material, competencia, contrato y estado de los recursos. La atribución no se confunde con la asignación física ni sustituye los mecanismos de control de acceso. Una consecuencia verificable de la hipótesis sería que el sistema pudiera explicar con mayor precisión qué actividad origina un consumo o una anomalía y a qué autoridad corresponde resolverla, sin degradar el aislamiento ni exceder su presupuesto de recursos. Véanse [los estratos](../arquitectura/03-estratos.md) y [la continuidad de Alfa](04-helice-alfa-continuidad.md).

---

## De la soberanía a la sesión revelada

Una sesión maGNUx se propone como composición contractual de los recursos materiales de ROOT, los objetos y servicios funcionales constituidos por COMM y las entidades administrativas de Dernel. Los contratos iluminan el alcance de cada relación según identidad, propósito y política, sin inventar permisos. Trilobytes revela la composición y las comprobaciones autorizadas; los mecanismos de ejecución siguen aplicando la autoridad real.

La representación RGBA conserva R/ROOT, G/COMM y B/ADMIN. Los modos ordinarios previstos son 3/$ (Alfa/Userland sin mediación IA) y α/$ (Alfa/Userland con Alfabeth habilitada), sin elevación de rango por el cambio de modo. La ausencia de Alfabeth o de transparencia transversal no invalida por sí sola una sesión ordinaria que conserve sus propias condiciones. Rige la [revisión de identidad y horizonte IPU](05-horizonte-identidad-temporal.md), no la antigua condición de NPU como requisito suficiente.

La [formulación ecológica de origen](04-modelo-ecologico-rgba.md) propone contrastar la trazabilidad de objetos emergentes hacia sus dependencias materiales y la degradación segura cuando desaparece la IA o falla un servicio superior. La [especificación provisional de sesión](../propuesta-tecnica/04-sesion-rgba-spec.md) conserva los ejemplos y pruebas propuestas, no ejecutadas.

---

## Del principio a la maqueta

Una teoría de soberanía no se materializa por el solo hecho de formular sus principios. Antes de elegir mecanismos o distribuciones, maGNUx propone **arquetipar**: construir una maqueta de sistema operativo a partir de referencias constitutivas que puedan relacionarse y examinarse.

Las siete dimensiones —identidad, autoridad, contrato, capacidades, estado, evidencia y continuidad— establecen una secuencia de preguntas. La identidad remite a la materialidad; la autoridad requiere competencias; las competencias piden contratos; los contratos gobiernan capacidades; la operación adquiere estados; los estados necesitan evidencia; y la continuidad sitúa su materialización en el tiempo.

Este paso está desarrollado en [Horizonte tecnológico — Arquetipar sistemas operativos](horizonte-arquetipado.md). La maqueta no sustituye a los estratos ROOT, COMM y ADMIN: prepara su lectura como una respuesta arquitectónica a esas preguntas.

Para materializar la maqueta sobre herramientas existentes habrá que identificar qué comportamiento cabe esperar de ellas y cómo se comprobará. El arquetipado conduce así al método de investigación y, dentro de este, a la idoneidad instrumental, sin confundir todavía las capacidades nativas de Linux con las competencias que maGNUx propone.

---

## Criterio de aceptación conceptual

La hipótesis central queda correctamente formulada si permite responder:

1. qué es soberanía sistémica;
2. por qué el arranque es el primer problema político-técnico;
3. qué entidades forman el sistema;
4. qué significa contrato OS;
5. por qué Linux es fuerte pero insuficiente como teoría completa;
6. cómo se conserva la continuidad con Unix;
7. qué implica una metadistribución de paso;
8. cómo se articula ROOT/COMM/ADMIN;
9. por qué la IA sistémica exige identidad previa;
10. cómo se abre el paso hacia arquitectura e identidad;
11. cómo se relacionan las siete dimensiones con la construcción del arquetipo.

---

*← [Manifiesto](01-manifiesto.md) | [Índice](../README.md) | Siguiente: [Horizonte tecnológico y arquetipos →](horizonte-arquetipado.md)*
