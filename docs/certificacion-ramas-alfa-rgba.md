# Certificación documental de refundición — Alfa y RGBA

> [Inicio](../README.md) · [Documentación](README.md) · [Gestión de ramas](gestion-ramas.md)

**Fecha:** 30-11-2026. **Alcance:** dos ramas conceptuales, 41 commits exclusivos en el corte anterior a la refundición. Certificación documental interna, no certificación externa, firma criptográfica ni prueba de software. El propietario ordenó priorizar este cierre y paralizar traducción GCC y nuevas ideas o inferencias. Se conservan las hipótesis previamente formuladas, sin introducir nuevos postulados.

## 1. Referencias reproducibles

| Referencia | SHA |
|---|---|
| master anterior | [1eb6ef8c09873b38f0b72d3a331a7f9dee8bdf9f](https://github.com/DeRootty/maGNUx/commit/1eb6ef8c09873b38f0b72d3a331a7f9dee8bdf9f) |
| Alfa | [04770e66b1eab6603262bac9650935b9335cd994](https://github.com/DeRootty/maGNUx/commit/04770e66b1eab6603262bac9650935b9335cd994) |
| RGBA | [f132aa1cd6acb27a5abee8efaafa7e298fabc101](https://github.com/DeRootty/maGNUx/commit/f132aa1cd6acb27a5abee8efaafa7e298fabc101) |
| Ancestro común | [973674aebcddc2d5539334663a5c5ef47a4541ac](https://github.com/DeRootty/maGNUx/commit/973674aebcddc2d5539334663a5c5ef47a4541ac) |

Comparaciones completas: [Alfa](https://github.com/DeRootty/maGNUx/compare/1eb6ef8c09873b38f0b72d3a331a7f9dee8bdf9f...04770e66b1eab6603262bac9650935b9335cd994) · [RGBA](https://github.com/DeRootty/maGNUx/compare/1eb6ef8c09873b38f0b72d3a331a7f9dee8bdf9f...f132aa1cd6acb27a5abee8efaafa7e298fabc101). En el corte Alfa tenía 16 commits exclusivos y RGBA 25, ambas 272 por detrás de master. El PR #48 se encontraba abierto en borrador. El cierre documental no ratifica sus propuestas de ingeniería.

## 2. Procedimiento y criterio

Se recuperaron las comparaciones de tres vías y los 41 registros individuales de commits con sus rutas y parches. Se contrastaron los 16 archivos de Alfa y 18 de RGBA contra el ancestro y master (las coincidencias de línea de Alfa se obtuvieron normalizando espacios, excluyendo líneas vacías, y usando pertenencia textual; no constituyen una prueba de orden ni equivalencia formal). Se revisaron las excepciones con las formulaciones de master y se conservaron las rectificaciones posteriores. Las adiciones de RGBA se contrastaron por documento; los cuatro documentos ausentes se recuperaron íntegros, agregando únicamente una nota editorial. Los pasajes compatibles se refundieron en sus destinos y los ejemplos, esquemas, ADR, pruebas y cuestiones abiertas permanecen disponibles como material de origen, no como decisiones nuevas.

El resultado mantiene una única lectura principal. La integración Git registra los padres originales sin adoptar automáticamente su árbol: el árbol de master es la base y se incorporan sólo los cambios documentales revisados. No se eliminan ramas, archivos preexistentes ni commits. No se ejecutan ensayos Zalty, compilaciones de kernel ni traducciones; no se alteran fuentes, registros, notas GCC, herramientas o workflows.

## 3. Matriz de archivos — Alfa

| Fuente de rama | Adiciones / eliminaciones (respecto del ancestro) | Destino | Disposición |
|---|---:|---|---|
| [README.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/README.md) | 6 / 0 | [Destino](../README.md) | Aportaciones textuales de la rama constatadas en master; se conservan las ampliaciones y navegación posterior. |
| [docs/README.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/README.md) | 10 / 0 | [Destino](README.md) | Aportaciones textuales de la rama constatadas en master; se conservan las ampliaciones y navegación posterior. |
| [docs/arquitectura/04-inicio-sistema.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/arquitectura/04-inicio-sistema.md) | 8 / 0 | [Destino](arquitectura/04-inicio-sistema.md) | Aportaciones textuales de la rama constatadas en master; se conservan las ampliaciones y navegación posterior. |
| [docs/arquitectura/07-dominio-alfa.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/arquitectura/07-dominio-alfa.md) | 124 / 0 | [Destino](arquitectura/07-dominio-alfa.md) | 83/90 líneas no vacías coinciden (normalización de espacios); 7 sustituidas por estados IPU y revisión de GPU/NPU. No restaurar regla antigua. |
| [docs/arquitectura/README.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/arquitectura/README.md) | 2 / 0 | [Destino](arquitectura/README.md) | Aportaciones textuales de la rama constatadas en master; se conservan las ampliaciones y navegación posterior. |
| [docs/identidad/08-trilobytes.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/identidad/08-trilobytes.md) | 13 / 9 | [Destino](identidad/08-trilobytes.md) | 10/11 líneas aportadas coinciden; la otra está ampliada por la secuencia Adminland/Userland y RAW. Se conserva la delimitación de autoridad. |
| [docs/identidad/12-usuario-alfa.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/identidad/12-usuario-alfa.md) | 116 / 0 | [Destino](identidad/12-usuario-alfa.md) | 72/80 coinciden; 8 sustituidas por la revisión de modos IPU y activación excepcional ADMIN. |
| [docs/identidad/README.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/identidad/README.md) | 2 / 0 | [Destino](identidad/README.md) | Aportaciones textuales de la rama constatadas en master; se conservan las ampliaciones y navegación posterior. |
| [docs/manifesto/01-manifiesto.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/manifesto/01-manifiesto.md) | 4 / 0 | [Destino](manifesto/01-manifiesto.md) | Aportaciones textuales de la rama constatadas en master; se conservan las ampliaciones y navegación posterior. |
| [docs/manifesto/04-helice-alfa-continuidad.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/manifesto/04-helice-alfa-continuidad.md) | 182 / 0 | [Destino](manifesto/04-helice-alfa-continuidad.md) | 118/121 coinciden; 3 ampliadas o sustituidas (activación, hardware y fuente viva con atribución semiótica). |
| [docs/manifesto/README.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/manifesto/README.md) | 5 / 0 | [Destino](manifesto/README.md) | Aportaciones textuales de la rama constatadas en master; se conservan las ampliaciones y navegación posterior. |
| [docs/manifesto/horizonte-arquetipado.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/manifesto/horizonte-arquetipado.md) | 8 / 0 | [Destino](manifesto/horizonte-arquetipado.md) | Aportaciones textuales de la rama constatadas en master; se conservan las ampliaciones y navegación posterior. |
| [docs/manifesto/volumen-ii-commonwealth-del-silicio.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/manifesto/volumen-ii-commonwealth-del-silicio.md) | 6 / 0 | [Destino](manifesto/volumen-ii-commonwealth-del-silicio.md) | Aportaciones textuales de la rama constatadas en master; se conservan las ampliaciones y navegación posterior. |
| [docs/propuesta-tecnica/03-trilobytes-mediacion-spec.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/propuesta-tecnica/03-trilobytes-mediacion-spec.md) | 14 / 4 | [Destino](propuesta-tecnica/03-trilobytes-mediacion-spec.md) | 9/9 líneas aportadas coincidían en el corte; se aclara la formulación antigua de identidad distinta de la interfaz, conforme a la revisión posterior. |
| [docs/propuesta-tecnica/04-alfa-observabilidad-spec.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/propuesta-tecnica/04-alfa-observabilidad-spec.md) | 174 / 0 | [Destino](propuesta-tecnica/04-alfa-observabilidad-spec.md) | 133/133 coinciden; se conservan también las ampliaciones de master. |
| [docs/propuesta-tecnica/README.md](https://github.com/DeRootty/maGNUx/blob/04770e66b1eab6603262bac9650935b9335cd994/docs/propuesta-tecnica/README.md) | 2 / 0 | [Destino](propuesta-tecnica/README.md) | Aportaciones textuales de la rama constatadas en master; se conservan las ampliaciones y navegación posterior. |

Las diferencias sustantivas de activación se resuelven por la [revisión posterior de identidad temporal](manifesto/05-horizonte-identidad-temporal.md), que establece las dos expresiones funcionales de la misma identidad transversal, la distinción respecto al humano y los modos de Alfa nativa, excepcional y Trilobytes sin mediación. No se recupera como vigente la antigua activación suficiente por NPU. La fuente viva conserva las métricas de origen y añade procedencia semiótica. El guard revela verificaciones; la triple delegación sigue siendo necesaria para intermediación activa. Se corrige la expresión anterior de identidad distinta de la interfaz para no introducir una contradicción con la revisión de horizonte.

## 4. Matriz de archivos — RGBA

| Fuente de rama | Adiciones / eliminaciones (respecto del ancestro) | Destino | Disposición |
|---|---:|---|---|
| [README.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/README.md) | 84 / 1 | [Destino](../README.md) | Navegación refundida. Descartada duplicación de secciones y prompt corrupto de la rama; preservado README vigente con enlace a este informe. |
| [docs/README.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/README.md) | 7 / 0 | [Destino](README.md) | Navegación refundida mediante un único acceso a los antecedentes y al informe. |
| [docs/arquitectura/03-estratos.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/arquitectura/03-estratos.md) | 14 / 0 | [Destino](arquitectura/03-estratos.md) | Recuperada ecología material/funcional, ejemplo R→G→B, grafo de procedencia propuesto y capacidad de carga. |
| [docs/arquitectura/04-inicio-sistema.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/arquitectura/04-inicio-sistema.md) | 21 / 0 | [Destino](arquitectura/04-inicio-sistema.md) | Recuperadas rutas A/B y significado de raíz definitiva; preservada secuencia actual y revisión IPU. |
| [docs/arquitectura/05-bus-arranque.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/arquitectura/05-bus-arranque.md) | 18 / 0 | [Destino](arquitectura/05-bus-arranque.md) | Recuperada separación persistencia, estado vivo, IPC, integridad, atribución y seguridad de TTY. |
| [docs/arquitectura/README.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/arquitectura/README.md) | 6 / 0 | [Destino](arquitectura/README.md) | Navegación de estratos, arranque y bus consolidada. |
| [docs/identidad/07-xgnuped.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/identidad/07-xgnuped.md) | 16 / 0 | [Destino](identidad/07-xgnuped.md) | Recuperados ejemplo de objeto G, procedencia y descriptor ilustrativo; no se redefine Token/Feed ni se aprueba API. |
| [docs/identidad/08-trilobytes.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/identidad/08-trilobytes.md) | 45 / 0 | [Destino](identidad/08-trilobytes.md) | Verificación/revelado/intermediación ya diferenciados; recuperada íntegramente la distinción retina semiótica, valoración y deliberación, con la referencia posterior al modo Alfa. Los formatos y eventos se preservan en la especificación de origen. |
| [docs/identidad/09-dernel.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/identidad/09-dernel.md) | 16 / 0 | [Destino](identidad/09-dernel.md) | Recuperados objeto B, dependencia R/G y distinción entre fallo material y funcional; aclarado revelado frente a autoridad. |
| [docs/identidad/README.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/identidad/README.md) | 6 / 0 | [Destino](identidad/README.md) | Navegación consolidada hacia G, B y Trilobytes. |
| [docs/manifesto/01-manifiesto.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/manifesto/01-manifiesto.md) | 16 / 0 | [Destino](manifesto/01-manifiesto.md) | Recuperados canales R/G/B, iluminación contractual, ecología y continuidad; conserva Adminland/Userland y horizonte vigente. |
| [docs/manifesto/02-hipotesis-central.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/manifesto/02-hipotesis-central.md) | 14 / 0 | [Destino](manifesto/02-hipotesis-central.md) | Recuperada sesión contractual, 3/$ ↔ α/$, trazabilidad y degradación; no se restaura la duplicación del commit reparado. |
| [docs/manifesto/04-modelo-ecologico-rgba.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/manifesto/04-modelo-ecologico-rgba.md) | 134 / 0 | [Destino](manifesto/04-modelo-ecologico-rgba.md) | Original íntegro recuperado como antecedente, con nota editorial de prevalencia de las revisiones posteriores. |
| [docs/manifesto/README.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/manifesto/README.md) | 1 / 0 | [Destino](manifesto/README.md) | Navegación de origen separada de lectura canónica. |
| [docs/propuesta-tecnica/04-sesion-rgba-spec.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/propuesta-tecnica/04-sesion-rgba-spec.md) | 328 / 0 | [Destino](propuesta-tecnica/04-sesion-rgba-spec.md) | Original íntegro recuperado como propuesta: RAW/descriptor, autómatas, escenarios S1–S4, NEG-01–NEG-10, eventos, deliberación. No aprobado ni ejecutado. |
| [docs/propuesta-tecnica/README.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/propuesta-tecnica/README.md) | 12 / 0 | [Destino](propuesta-tecnica/README.md) | Navegación de los antecedentes técnicos consolidada. |
| [docs/propuesta-tecnica/adr-0001-composicion-rgba.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/propuesta-tecnica/adr-0001-composicion-rgba.md) | 144 / 0 | [Destino](propuesta-tecnica/adr-0001-composicion-rgba.md) | Original íntegro recuperado como ADR propuesto; T1–T7 no se aprueban automáticamente. |
| [docs/propuesta-tecnica/matriz-refundicion-rgba.md](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/propuesta-tecnica/matriz-refundicion-rgba.md) | 200 / 0 | [Destino](propuesta-tecnica/matriz-refundicion-rgba.md) | Original íntegro recuperado como registro histórico de fases y tensiones; este informe es la nueva matriz de cierre documental. |

### Integridad de los cuatro antecedentes recuperados

| Documento | Blob original (rama RGBA) |
|---|---|
| [Modelo ecológico](manifesto/04-modelo-ecologico-rgba.md) | `82eeae17aa3b397279961fbec635c7cf9ab2ff4d` |
| [Especificación de sesión](propuesta-tecnica/04-sesion-rgba-spec.md) | `e2a0a947db68d597021547ce7c6f5504c4a4f8ca` |
| [ADR-0001](propuesta-tecnica/adr-0001-composicion-rgba.md) | `ac2da5052b0a8c699d3779fa9bb4d4615ddc7a0e` |
| [Matriz histórica](propuesta-tecnica/matriz-refundicion-rgba.md) | `80bf63cee58c0b10bca5d91368509b0f12ffefba` |

Se verificó que el título y el cuerpo original completo de cada archivo permanecen idénticos tras separar la única nota editorial insertada. El SHA del blob cambia por esa nota. Se conserva la fuente original por enlace inmutable y en el historial.

### Tensiones de la matriz histórica (estado documental, no ingeniería)

| Tensión | Disposición en la refundición |
|---|---|
| T1: servicio IA frente a identidad α | La identidad humana permanece distinta; Alfa y Trilobytes son dos expresiones funcionales de la identidad transversal. Se preserva la cuestión de cardinalidad de sesiones como abierta. |
| T2: existencia material y emergente | R es sustrato material; G/B constituyen objetos funcionales con procedencia. No se confiere soberanía por derivación. Se preservan los descriptores como propuestas. |
| T3: verificación, revelado, intermediación | Se conserva el papel de validadores/ejecutores y el alcance específico de la triple delegación. La interfaz concreta no se aprueba. |
| T4: inicio Linux frente a seL4 | Rutas A/B y montaje de raíz definitiva distinguidos; prevalece la revisión IPU. No hay prueba de coexistencia física. |
| T5: metáfora visual y autorización | Contratos y control nativo; prompt/descriptor no confieren permisos. Los ejemplos y pruebas siguen propuestos. |
| T6: persistencia y runtime | Se recupera la separación de /boot/metal/, /run/maGNUx/ y transporte IPC futuro; los mecanismos concretos quedan pendientes. |
| T7: símbolos y roles | Se conservan 3/$, α/$, />, /&, /# y las delegaciones contextuales conforme a la revisión vigente. Los ejemplos históricos no fijan automáticamente transiciones ni requisitos de NPU. |

## 5. Trazabilidad de commits — Alfa (16)

| Commit | Mensaje | Disposición |
|---|---|---|
| [4af166a](https://github.com/DeRootty/maGNUx/commit/4af166aba42d9d1b07703430901285e608b7f673) | docs(manifiesto): articular hélice Alfa y evidencia evolutiva | Absorbido; revisión de activación y fuente viva |
| [e2ac4a3](https://github.com/DeRootty/maGNUx/commit/e2ac4a32c65a7f4832d408fd10fbb4c74819709a) | docs(identidad): definir Alfa, propietario y terminales de autoridad | Absorbido; modos revisados |
| [d9012a2](https://github.com/DeRootty/maGNUx/commit/d9012a22ca9eb2b131f8e74b95d1da23bf0e3766) | docs(arquitectura): dominio seL4 NPU GPU y descubrimiento Linux | Absorbido; modos y GPU revisados |
| [504e242](https://github.com/DeRootty/maGNUx/commit/504e2425a21c684a86795653b6890eb9e00da4bd) | docs(devops): especificar fuente viva y evidencia Alfa reproducible | Absorbido íntegro y ampliado |
| [0395e2a](https://github.com/DeRootty/maGNUx/commit/0395e2aacad231d5003e2abd8026c6f8c1b633d2) | docs: enlazar Alfa desde `README.md` | Navegación conservada |
| [56c0099](https://github.com/DeRootty/maGNUx/commit/56c00999162d3ab3d93f8285dba9f18d06479453) | docs: enlazar Alfa desde docs/README.md | Navegación conservada |
| [f6735c0](https://github.com/DeRootty/maGNUx/commit/f6735c07e854d400c7383fc16b1ef68b087b70d9) | docs: integrar Alfa en navegación docs/manifesto/README.md | Navegación conservada |
| [37027dc](https://github.com/DeRootty/maGNUx/commit/37027dc61a7426eb2cc5361639db73ee73f70a0e) | docs: integrar Alfa en navegación docs/arquitectura/README.md | Navegación conservada |
| [a9e64b5](https://github.com/DeRootty/maGNUx/commit/a9e64b59917ab0c57557d9ebf33e94afc93b6d69) | docs: integrar Alfa en navegación docs/identidad/README.md | Navegación conservada |
| [aef04c4](https://github.com/DeRootty/maGNUx/commit/aef04c491ef28a849285d631c96e934aa554b101) | docs: integrar Alfa en navegación docs/propuesta-tecnica/README.md | Navegación conservada |
| [45f97a5](https://github.com/DeRootty/maGNUx/commit/45f97a5fe9a8ffca4f78a89ca4123ef39cb0995d) | docs: continuidad contextual con Alfa en docs/manifesto/horizonte-arquetipado.md | Puente contextual conservado |
| [a957561](https://github.com/DeRootty/maGNUx/commit/a9575612ced9cde2d64de1fe0516992254b2032f) | docs: continuidad contextual con Alfa en docs/manifesto/01-manifiesto.md | Puente contextual conservado |
| [c9b1bb2](https://github.com/DeRootty/maGNUx/commit/c9b1bb2db575667d6561e6708d1b312561c74dc5) | docs: continuidad contextual con Alfa en docs/arquitectura/04-inicio-sistema.md | Puente contextual conservado |
| [04c13ae](https://github.com/DeRootty/maGNUx/commit/04c13aef2037ae419008b280e136a1d3624a7b97) | docs(trilobytes): separar renderizado de autoridad y enlazar Alfa | Delimitación de autoridad conservada; redacción de RAW ampliada |
| [23d6132](https://github.com/DeRootty/maGNUx/commit/23d61320b0521a984c72ba8dd46fae3f5374cd84) | docs(trilobytes): actualizar semántica de guard y diferenciar Alfa | Guard/mediación conservados; identidad aclarada |
| [04770e6](https://github.com/DeRootty/maGNUx/commit/04770e66b1eab6603262bac9650935b9335cd994) | docs(commonwealth): distinguir IA accesoria de Alfa con rol delegado | Distinción IA genérica y Alfa conservada |

## 6. Trazabilidad de commits — RGBA (25)

| Commit | Mensaje | Disposición |
|---|---|---|
| [a16a237](https://github.com/DeRootty/maGNUx/commit/a16a237b015caa4ed8750a0063a2394d992e6fe6) | docs: establish ecological RGBA model and alpha session concept | Modelo original recuperado |
| [dad880d](https://github.com/DeRootty/maGNUx/commit/dad880d2f41cfff57a6976af145e4fde837c036d) | docs: map RGBA proposal to existing maGNUx corpus | Matriz original recuperada |
| [331f6e4](https://github.com/DeRootty/maGNUx/commit/331f6e492c2b399699c7a0373fc806c8ac2c3dcb) | docs: propose ADR for RGBA authority boundaries and alpha boot paths | ADR original recuperado como propuesta |
| [95cc0d5](https://github.com/DeRootty/maGNUx/commit/95cc0d59a07338782144ad1e674dec8ba931a176) | docs: specify RGBA session lifecycle, alpha co-user and validation cases | Especificación original recuperada como propuesta |
| [e2412a3](https://github.com/DeRootty/maGNUx/commit/e2412a308df211e242b1c875fd32408f6ebd77e5) | docs: record phase-2 audit and links to session specification | Registro fase 2 preservado |
| [235c7fc](https://github.com/DeRootty/maGNUx/commit/235c7fcd2ccf7e6fc0b971573d97c41d5a2cdaab) | docs: include RGBA model in manifesto reading order on feature branch | Navegación refundida |
| [e08b81c](https://github.com/DeRootty/maGNUx/commit/e08b81cc44123e07a6572247008d27b5a4a62228) | docs: expose RGBA ADR, audit matrix and session spec | Navegación refundida |
| [186d853](https://github.com/DeRootty/maGNUx/commit/186d8535c909575b8bc4148f065daab602d82a81) | docs: expose RGBA review in main documentation index | Navegación refundida |
| [9269ea4](https://github.com/DeRootty/maGNUx/commit/9269ea4533c40a6d36fdcd6f746fd680e76488e3) | docs: link RGBA integration documents from branch homepage | Navegación refundida; no copiar duplicación ni prompt corrupto |
| [36891e6](https://github.com/DeRootty/maGNUx/commit/36891e6e2b8d0710ab1f0303855a9a5e989e1829) | docs: clarify feature branch versus canonical master in README | Conservada identificación de master; referencia histórica |
| [dbd56f7](https://github.com/DeRootty/maGNUx/commit/dbd56f7b93f410e97e52410149c04384d9cf0cb0) | docs: integrate ecological RGBA principle into maGNUx manifesto | Ecología e iluminación recuperadas |
| [f3aa9b7](https://github.com/DeRootty/maGNUx/commit/f3aa9b768b0f44fe99fba36268b6d552b941357f) | docs: connect central hypothesis to revealed RGBA session | Contenido válido recuperado; duplicación transitoria descartada por reparación posterior |
| [7e8b384](https://github.com/DeRootty/maGNUx/commit/7e8b384715487d7165e516d28be30f2e2b9f2e7e) | docs: incorporate emergent entities and ecological load in ROOT COMM ADMIN estrata | Objetos y ecología recuperados |
| [b950092](https://github.com/DeRootty/maGNUx/commit/b950092b1f260c8bf092e2fe84dbb6dbcdb2a5ee) | docs: repair RGBA hypothesis insertion preserving original text | Corrección de duplicación preservada; no reintroducir las copias |
| [aa93202](https://github.com/DeRootty/maGNUx/commit/aa932021661c0687f922e43686512e5328041498) | docs: extend xGNUpeD with G channel and derived-object semantics | Objetos G y ejemplo recuperados |
| [9b6d879](https://github.com/DeRootty/maGNUx/commit/9b6d879d681fe835a40d18b08b40440bdf7684f6) | docs: integrate Dernel administrative objects into RGBA composition | Objetos B recuperados |
| [2fdbfa6](https://github.com/DeRootty/maGNUx/commit/2fdbfa6c99b94c5f71bff32ed063b319b9542527) | docs: extend Trilobytes role with RAW revelado and alpha collaboration | Revelado ya absorbido; detalles en fuentes recuperadas |
| [0590ddc](https://github.com/DeRootty/maGNUx/commit/0590ddc4c840e7fd271d8fdaa96721496e78caa2) | docs: distinguish Zalty initramfs route from seL4 alpha target | Rutas A/B recuperadas, revisión IPU prevalece |
| [f5de9cd](https://github.com/DeRootty/maGNUx/commit/f5de9cd0a4228bc09f97d64a4998212ff0fa4e63) | docs: distinguish boot metal persistence from alpha runtime IPC | Distinción persistencia/runtime/IPC recuperada |
| [073c2e7](https://github.com/DeRootty/maGNUx/commit/073c2e77f79df20441173634688971a62348992f) | docs: link ecological RGBA review in architecture navigation | Navegación refundida |
| [e6eaf5b](https://github.com/DeRootty/maGNUx/commit/e6eaf5b95bc94212b420066a3678d37ce2aaabc6) | docs: link RGBA session semantics in identity navigation | Navegación refundida |
| [297c68c](https://github.com/DeRootty/maGNUx/commit/297c68c6350e91bc2dd687c9f48b05dac039a945) | docs: record phase-3 integration audit and pre-merge requirements | Registro fase 3 preservado |
| [9bcfffa](https://github.com/DeRootty/maGNUx/commit/9bcfffa5490a63851b665342a94b60e0c63fc4b5) | docs: distinguish semiotic sensing from human and alpha valuation | Retina semiótica y deliberación recuperadas en Trilobytes |
| [dd85796](https://github.com/DeRootty/maGNUx/commit/dd857966a9738d6211ee0017f92175577626c47f) | docs: distinguish semiotic sensing from human and alpha valuation | Modelo original con deliberación preservado |
| [f132aa1](https://github.com/DeRootty/maGNUx/commit/f132aa1cd6acb27a5abee8efaafa7e298fabc101) | docs: distinguish semiotic sensing from human and alpha valuation | Especificación con deliberación preservada |

### Incidencias editoriales descartadas

El parche de [9269ea4](https://github.com/DeRootty/maGNUx/commit/9269ea4533c40a6d36fdcd6f746fd680e76488e3) duplicaba grandes bloques del README dentro de la referencia a los prompts. Se preserva el README de master y se reemplaza sólo su acceso al material RGBA. No se traslada la sintaxis corrupta. [f3aa9b7](https://github.com/DeRootty/maGNUx/commit/f3aa9b768b0f44fe99fba36268b6d552b941357f) añadió 682 líneas a la hipótesis central y [b950092](https://github.com/DeRootty/maGNUx/commit/b950092b1f260c8bf092e2fe84dbb6dbcdb2a5ee) retiró 669 líneas duplicadas y restauró una línea correcta. Se contrastaron las líneas no vacías ausentes de la punta: los únicos textos distintos eran fragmentos de esa línea corrupta, no postulados nuevos. Se utiliza el contenido corregido, no su duplicación.

## 7. Verificación y alcance de cierre

Antes de generar este informe y actualizar el árbol se inspeccionaron los 20 Markdown modificados o recuperados en el árbol preparado: un título principal por archivo, bloques de código cerrados, 353 enlaces Markdown relativos a ficheros/directorios comprobados contra el inventario de rutas (incluido el nuevo informe previsto), sin destinos inexistentes detectados. No se certifican anclas completas, enlaces externos, el conjunto íntegro de los demás Markdown ni seguridad o rendimiento. Las cuatro recuperaciones se verificaron textualmente. No se detectaron eliminaciones de rutas preexistentes. El inventario se actualiza para incluir los documentos recuperados y este informe.

**Cierre documental:** cada archivo y cada commit exclusivo de las dos ramas cuenta con una disposición explícita: absorbido, sustituido por una rectificación posterior, recuperado, preservado como antecedente o descartado como corrupción editorial. Las decisiones de implementación que siguen abiertas están documentadas y no impiden conservar el corpus; no se convierten en hechos ni en postulados aprobados. No se certifica que las hipótesis hayan sido implementadas ni se inventa una validación de hardware.

La pausa de nuevas aportaciones y de traducción GCC se mantiene hasta que el propietario indique reanudación. No se ha modificado la traducción en esta auditoría.
