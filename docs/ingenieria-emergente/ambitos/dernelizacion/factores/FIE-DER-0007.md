# FIE-DER-0007 — Identidad nominal frente a semántica admitida

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental aún pendiente; no aceptado como factor de ingeniería ni acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción estática del cotejo acreditado T-002, no nueva revisión de fuente.

**Procedencia:** [L042-I, ficha técnica](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-hsr-prp-control.md) · [manifiesto 042](../../../../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-042.json) · [corte fijo de la ficha](https://github.com/DeRootty/maGNUx/blob/ace805e0c2b4d9415ebd572b3c92f9c9b710c314/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-hsr-prp-control.md). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por el contrato: `net/hsr/hsr_netlink.c`, `net/hsr/hsr_device.c`, `net/hsr/hsr_framereg.c`, `include/uapi/linux/if_link.h`, `include/uapi/linux/hsr_netlink.h`. El manifiesto conserva hashes y alcances. El análisis original no se repite ni se contabiliza otra vez.

## Observación documentada (D)

PRP pasa de rechazar interlink a admitir esa combinación bajo condiciones; el atributo IFLA_HSR_INTERLINK ya existía. Un índice que no resuelve ahora se rechaza expresamente con -EINVAL. No hay nueva syscall ni éxito incondicional.

## Sensibilidad y necesidad de investigación (I/H)

Un contrato nominal puede conservar identificadores mientras cambia el conjunto de entradas admitidas. La derivación de una interfaz no debe equivaler a copiar su inventario léxico.

## Unidad candidata y fronteras

Entradas: protocolo, atributos, ifindex, namespace, topología; salida: admisión/rechazo y extack. Dependencias: RTNL, HSR/PRP, iproute2 y perfil. No atribuir una apertura universal de autoridad.

## Propuesta de laboratorio (P)

Contrastar combinación protocolo/interlink válido, ausente, inexistente e igual a esclavo con permisos y configuración fijados, registrar rechazo y estado, clientes compatibles.

Véase [PLE-DER-0007](../laboratorio/README.md#ple-der-0007). Pregunta preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución. El estudio debe respetar el perfil autorizado, sus dependencias y controles, con preservación de incertidumbres del contrato de origen.

**Límite:** No convertir una ampliación de Linux en permiso de maGNUx.

**Relaciones:** consultar [composiciones](../composiciones/README.md) y el [registro transversal](../../../registro.json). La posible reutilización fuera de DER requerirá justificar semejanza y diferencias, sin replicar ID. No se ha adoptado ninguna implementación ni se modifican las competencias del manifiesto.

**Historial:** 29-12-2026, apertura del registro, propuesta de Alfazeth. Sin decisión de incorporación; pendiente de revisión humana.
