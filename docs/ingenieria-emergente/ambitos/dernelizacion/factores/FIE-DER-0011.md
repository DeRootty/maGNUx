# FIE-DER-0011 — Efecto constitutivo de la negociación y consulta de capacidades

> [Índice](README.md) · [Ingeniería emergente](../../../README.md) · [Inicio de maGNUx](../../../../../README.md)

**Estado:** candidato I sobre fundamento documental D; suficiencia para un protocolo experimental pendiente; no aceptado como factor acreditado. **Primo y exponente:** indeterminados. **Origen:** extracción colateral de T-002 lote 044 publicado, sin repetir cotejo ni anticipar T-015.

**Procedencia:** [L044-A, ficha técnica](https://github.com/DeRootty/maGNUx/blob/4e3d047acf6463dbb4052ea6dd06e8e5df3f1abb/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-vduse-version-control.md) · [manifiesto 044](https://github.com/DeRootty/maGNUx/blob/4e3d047acf6463dbb4052ea6dd06e8e5df3f1abb/docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-044.json). Linux 6.18.66 `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → 7.3.10 `ea5adf2e9e933a41805de530979d773340ee0cc0`. Fuentes delimitadas por contrato: `drivers/vdpa/vdpa_user/vduse_dev.c`, `include/uapi/linux/vduse.h`, `Documentation/userspace-api/vduse.rst`, `include/linux/vdpa.h`. Manifiesto SHA-256 `6a3a89ef2b2d712f758d4b0da7009582ea9c464192f386e7336b01190c0e2136`. No nueva lectura ni acreditación del corpus.

## Observación documentada (D)

El primer GET_API_VERSION de un control VDUSE sin negociación previa escribe la versión 1 antes de copiar a usuario; CREATE sin consulta ni selección previa adopta 0. En L044-B, GET_FEATURES declara soporte y SET_FEATURES conserva una selección separada; la tabla de operaciones depende de la selección.

## Sensibilidad y necesidad de investigación (I/H)

Una consulta aparentemente descriptiva puede constituir el estado que rige las operaciones posteriores. Separar observación, negociación explícita o implícita, selección, habilitación efectiva y prueba del efecto; documentar cuándo un fallo de devolución no revierte estado. No equiparar versión nominal o descubrimiento con capacidad efectiva.

## Unidad candidata y fronteras

Entradas: sesión/control, secuencia de consulta/selección/creación, versiones y capacidades disponibles, éxito/fallo de transferencia; salidas: estado de negociación, contrato interpretado, operaciones efectivas y testigo. Dependencias: vida de sesión, derechos, valor por omisión y transición explícita. Distinguir de FIE-DER-0007, que trata identidad nominal frente a admisión, y FIE-DER-0006, que trata validación, actuación y restitución.

## Propuesta de laboratorio (P)

Proponer una matriz de secuencias en entorno de laboratorio autorizado: creación sin consulta, consulta previa, selección explícita de versión, capacidades soportadas/no seleccionadas y consulta cuya copia al usuario falla; observar versión efectiva, estado tras fallo, respuesta y disponibilidad comprobable. Éxito del contraste: distinguir de modo reproducible consulta pasiva de acto constitutivo y soporte de habilitación. Inconclusión si no se controla el estado por cada sesión o perfil; fallo si la evidencia confunde estado con retorno. Para docencia, partir de leer/seleccionar, pasar a transición y terminar en testigo independiente.

Véase [PLE-DER-0011](../laboratorio/README.md#ple-der-0011). Aproximación preliminar, sin diseño completo, mediciones, umbrales acordados ni ejecución.

**Límite:** No derivar política de Dernel, no prometer compatibilidad, aislamiento o atomicidad; no atribuir a todas las consultas efecto constitutivo ni ejecutar ensayos.

**Relaciones:** [FIE-DER-0003](FIE-DER-0003.md), [FIE-DER-0006](FIE-DER-0006.md), [FIE-DER-0007](FIE-DER-0007.md). [Registro transversal](../../../registro.json). La reutilización fuera de DER deberá justificar semejanzas y diferencias sin duplicar ID. No se asignan competencias ni se altera la prioridad de la semilla.

**Historial:** 29-12-2026, extracción colateral propuesta por Alfazeth. Pendiente de revisión humana y experimentación.
