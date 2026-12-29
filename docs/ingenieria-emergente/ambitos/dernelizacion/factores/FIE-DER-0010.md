# FIE-DER-0010 — Progreso condicionado por señal explícita de reanudación

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental pendiente; no aceptado como factor acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción colateral de T-002 lote 043 publicado, sin repetir cotejo ni anticipar T-015.

**Procedencia:** [L043-J, ficha técnica](https://github.com/DeRootty/maGNUx/blob/f0cbc8376c750bc7357d2a8bb83772113e803102/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-virtio-net-control.md) · [manifiesto 043](https://github.com/DeRootty/maGNUx/blob/f0cbc8376c750bc7357d2a8bb83772113e803102/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-043.json). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por contrato: `drivers/net/virtio_net.c`, `include/uapi/linux/virtio_net.h`. Manifiesto SHA-256 `19759daa035e29181c412da0071bae69fb0bc324a8572c9b97c2b469cf5a2c99`. No nueva lectura ni acreditación del corpus.

## Observación documentada (D)

virtio-net retira refill delayed work, devuelve budget ante fallo de relleno para provocar repoll NAPI; AF_XDP con need_wakeup marca RX y desprograma NAPI, con wakeup RX/TX diferenciados.

## Sensibilidad y necesidad de investigación (I/H)

Distinguir disponibilidad material de recursos, trabajo pendiente, decisión de esperar, señal de reanudación y progreso observable. El retorno de la operación no basta para atribuir continuidad; considerar quién tiene capacidad de reactivar y cuándo.

## Unidad candidata y fronteras

Entradas: presión de buffers, modo de espera, señales RX/TX y cola; salidas: estado, nueva atención, progreso, consumo y error. Dependencias: planificador, recursos, mecanismo de notificación, perfil y autoridad. No confundir NAPI con un contrato constitutivo.

## Propuesta de laboratorio (P)

En perfiles controlados, comparar cola con buffers, agotada, recuperación espontánea y wakeup autorizado; observar evento, actividad, latencia, continuidad y CPU. Éxito: distinguir mecanismos de reintento y despertar; fallo: no progreso en condición esperada; inconclusión: no hay control de eventos o perfil reproducible.

Véase [PLE-DER-0010](../laboratorio/README.md#ple-der-0010). Aproximación preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución.

**Límite:** No prometer progreso ilimitado o garantía temporal; no fijar estrategia de Dernel ni ejecutar el ensayo.

**Relaciones:** [FIE-DER-0003](FIE-DER-0003.md), [FIE-DER-0008](FIE-DER-0008.md). [Registro transversal](../../../registro.json). La reutilización fuera de DER deberá justificar semejanzas y diferencias sin duplicar ID. No se asignan competencias ni se altera la prioridad de la semilla.

**Historial:** 29-12-2026, extracción colateral propuesta por Alfazeth. Pendiente de revisión humana y experimentación.
