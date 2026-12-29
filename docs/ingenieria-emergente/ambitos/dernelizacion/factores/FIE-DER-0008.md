# FIE-DER-0008 — Continuidad condicionada por memoria y caducidad

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental aún pendiente; no aceptado como factor de ingeniería ni acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción estática del cotejo acreditado T-002, no nueva revisión de fuente.

**Procedencia:** [L042-L, ficha técnica](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-hsr-prp-duplicados.md) · [manifiesto 042](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-042.json) · [corte fijo de la ficha](https://github.com/DeRootty/maGNUx/blob/ace805e0c2b4d9415ebd572b3c92f9c9b710c314/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-hsr-prp-duplicados.md). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por el contrato: `net/hsr/hsr_framereg.c`, `net/hsr/hsr_framereg.h`, `net/hsr/hsr_main.h`. El manifiesto conserva hashes y alcances. El análisis original no se repite ni se contabiliza otra vez.

## Observación documentada (D)

HSR/PRP cambia a bitmap disperso con bloques temporales y capacidad acotada por nodo; caducidad, evicción y reserva fallida pueden llevar a aceptar en vez de deduplicar. No se acredita garantía universal ni conformidad IEC.

## Sensibilidad y necesidad de investigación (I/H)

Una evidencia de acción anterior puede caducar por tiempo o capacidad. Separar repetición, deduplicación, completitud de memoria y continuidad del recurso; estudiar criterios de insuficiencia observables.

## Unidad candidata y fronteras

Entradas: secuencia, puerto, historial y presión de recursos; salidas: decisión y efectos de entrega observables. Dependencias: memoria por nodo, jiffies, reinicios, topología y configuración. No trasladar algoritmo, límites ni identidad de paquete a contratos maGNUx.

## Propuesta de laboratorio (P)

Contrastar orden, repetición, reordenamiento, caducidad, evicción y reinicio; correlacionar decisión y entrega bajo límites conocidos; medir falsos negativos/positivos dentro del mecanismo estudiado, no prometer ausencia de pérdida.

Véase [PLE-DER-0008](../laboratorio/README.md#ple-der-0008). Pregunta preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución. El estudio debe respetar el perfil autorizado, sus dependencias y controles, con preservación de incertidumbres del contrato de origen.

**Límite:** No identificar deduplicación de paquetes con soberanía o continuidad semiótica.

**Relaciones:** consultar [composiciones](../composiciones/README.md) y el [registro transversal](../../../registro.json). La posible reutilización fuera de DER requerirá justificar semejanza y diferencias, sin replicar ID. No se ha adoptado ninguna implementación ni se modifican las competencias del manifiesto.

**Historial:** 29-12-2026, apertura del registro, propuesta de Alfazeth. Sin decisión de incorporación; pendiente de revisión humana.
