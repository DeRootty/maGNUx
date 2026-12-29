# FIE-DER-0005 — Vida lógica y vida material de un recurso

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental aún pendiente; no aceptado como factor de ingeniería ni acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción estática del cotejo acreditado T-002, no nueva revisión de fuente.

**Procedencia:** [L042-F, ficha técnica](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-macsec.md) · [manifiesto 042](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-042.json) · [corte fijo de la ficha](https://github.com/DeRootty/maGNUx/blob/ace805e0c2b4d9415ebd572b3c92f9c9b710c314/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-macsec.md). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por el contrato: `drivers/net/macsec.c`, `include/net/macsec.h`. El manifiesto conserva hashes y alcances. El análisis original no se repite ni se contabiliza otra vez.

## Observación documentada (D)

La última referencia de SA RX/TX MACsec encola liberación tras periodo RCU y en contexto de trabajo; el módulo gestiona cola dedicada y drenado en salida. No hay prueba de borrado criptográfico, descarga segura o latencia.

## Sensibilidad y necesidad de investigación (I/H)

Separar pérdida de legitimidad o disponibilidad, última referencia, liberación efectiva y testigo de la culminación. Considerar recursos compartidos y dependencias.

## Unidad candidata y fronteras

Entradas: referencias, retirada y actividad concurrente; salidas: disponibilidad de SA, liberación y contabilidad. Dependencias: RCU/workqueue, crypto, perfiles, limpieza y hardware. No deducir que la revocación y el borrado material coincidan.

## Propuesta de laboratorio (P)

Comparar última referencia, baja y descarga con actividad controlada y observación autorizada no invasiva; registrar cuándo deja de estar disponible y cuándo se confirma liberación, errores y recursos.

Véase [PLE-DER-0005](../laboratorio/README.md#ple-der-0005). Pregunta preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución. El estudio debe respetar el perfil autorizado, sus dependencias y controles, con preservación de incertidumbres del contrato de origen.

**Límite:** No acreditar destrucción segura de secretos ni establecer competencia criptográfica.

**Relaciones:** consultar [composiciones](../composiciones/README.md) y el [registro transversal](../../../registro.json). La posible reutilización fuera de DER requerirá justificar semejanza y diferencias, sin replicar ID. No se ha adoptado ninguna implementación ni se modifican las competencias del manifiesto.

**Historial:** 29-12-2026, apertura del registro, propuesta de Alfazeth. Sin decisión de incorporación; pendiente de revisión humana.
