# FIE-DER-0009 — Materialidad del proveedor y equivalencia de observables

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental pendiente; no aceptado como factor acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción colateral de T-002 lote 043 publicado, sin repetir cotejo ni anticipar T-015.

**Procedencia:** [L043-E, ficha técnica](https://github.com/DeRootty/maGNUx/blob/f0cbc8376c750bc7357d2a8bb83772113e803102/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-netdevsim-datos.md) · [manifiesto 043](https://github.com/DeRootty/maGNUx/blob/f0cbc8376c750bc7357d2a8bb83772113e803102/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-043.json). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por contrato: `drivers/net/netdevsim/tc.c`, `drivers/net/netdevsim/Makefile`, `drivers/net/netdevsim/bpf.c`, `drivers/net/netdevsim/netdev.c`, `drivers/net/netdevsim/netdevsim.h`. Manifiesto SHA-256 `19759daa035e29181c412da0071bae69fb0bc324a8572c9b97c2b469cf5a2c99`. No nueva lectura ni acreditación del corpus.

## Observación documentada (D)

El proveedor simulado acepta operaciones TC/ETS/Flower con éxito y estadísticas cero aunque no ejecute un offload material. VLAN mantiene bitmaps y visibilidad debugfs, no evidencia de filtro físico.

## Sensibilidad y necesidad de investigación (I/H)

Se debe distinguir contrato aceptado, efecto simulado, efecto del proveedor real y evidencia suficiente a cada nivel. Un éxito nominal puede ser correcto en entorno simulado sin demostrar que el servicio material se levantó.

## Unidad candidata y fronteras

Entradas: acción y perfil de proveedor; salidas: retorno, efecto declarado y observables independientes. Dependencias: capacidades anunciadas, instrumentación, soporte material y autoridad. Separar semántica de la interfaz y capacidad de ejecución.

## Propuesta de laboratorio (P)

Comparar misma intención de control en simulador y proveedor real si autorizado, correlacionar retorno, configuración observable y efecto externo. Éxito del contraste: distinguir de forma reproducible el estado simulado del efecto observado. Fallo: confusión de observables; inconclusión si no hay perfil físico o control independiente.

Véase [PLE-DER-0009](../laboratorio/README.md#ple-der-0009). Aproximación preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución.

**Límite:** No atribuir idoneidad universal ni que un resultado simulado carezca de valor; no trasplantar proveedor o política.

**Relaciones:** [FIE-DER-0003](FIE-DER-0003.md), [FIE-DER-0007](FIE-DER-0007.md). [Registro transversal](../../../registro.json). La reutilización fuera de DER deberá justificar semejanzas y diferencias sin duplicar ID. No se asignan competencias ni se altera la prioridad de la semilla.

**Historial:** 29-12-2026, extracción colateral propuesta por Alfazeth. Pendiente de revisión humana y experimentación.
