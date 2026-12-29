# FIE-DER-0006 — Separación de validación, actuación y restitución

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental aún pendiente; no aceptado como factor de ingeniería ni acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción estática del cotejo acreditado T-002, no nueva revisión de fuente.

**Procedencia:** [L042-G, ficha técnica](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-macsec.md) · [manifiesto 042](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-042.json) · [corte fijo de la ficha](https://github.com/DeRootty/maGNUx/blob/ace805e0c2b4d9415ebd572b3c92f9c9b710c314/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-macsec.md). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por el contrato: `drivers/net/macsec.c`, `include/net/macsec.h`, `include/uapi/linux/if_macsec.h`, `include/uapi/linux/if_link.h`. El manifiesto conserva hashes y alcances. El análisis original no se repite ni se contabiliza otra vez.

## Observación documentada (D)

El helper MACsec valida ventana XPN local antes de publicar; la ruta changelink de enlace existente guarda/restaura tx_sc y secy al fallar, en ambos cortes. newlink retorna error antes de registrar. No se demuestra ausencia de visibilidad transitoria ni rollback de efectos externos.

## Sensibilidad y necesidad de investigación (I/H)

Una operación rechazada puede tener distintos puntos de validación, restauración y observación. Identificar alcance de la restitución y sus límites antes de confiar en un resultado de error como prueba de ausencia de efecto.

## Unidad candidata y fronteras

Entradas: valores admitidos/rechazados, estado inicial, configuración y proveedor; salida: errno, estado software, observación y efecto externo. Dependencias: MACsec XPN, permisos, offload, ruta newlink/changelink. No inferir transacción global.

## Propuesta de laboratorio (P)

Comparar cambios individuales y combinados válidos/inválidos, retorno y estado final software, observación intermedia y, si perfil autorizado lo permite, efectos externos. Registrar si se puede atribuir cada observación.

Véase [PLE-DER-0006](../laboratorio/README.md#ple-der-0006). Pregunta preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución. El estudio debe respetar el perfil autorizado, sus dependencias y controles, con preservación de incertidumbres del contrato de origen.

**Límite:** Una restauración de memoria no prueba rollback del mundo externo.

**Relaciones:** consultar [composiciones](../composiciones/README.md) y el [registro transversal](../../../registro.json). La posible reutilización fuera de DER requerirá justificar semejanza y diferencias, sin replicar ID. No se ha adoptado ninguna implementación ni se modifican las competencias del manifiesto.

**Historial:** 29-12-2026, apertura del registro, propuesta de Alfazeth. Sin decisión de incorporación; pendiente de revisión humana.
