# Intel HDaudio, AVS, SOF y SST: selección y continuidad de proveedores

**Lote 058 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-058.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-058.md).

La presencia de símbolos y archivos de un proveedor no demuestra selección automática ni disponibilidad de firmware, codec, placa o dispositivo; el selector y los consumidores se contrastan por separado. No se repite el lote 047 de Virtio sound.

## L058-F — Selector Intel frente a AVS y HDA

**Clasificación:** continuidad focal de selección; nombres históricos no son identidad.

El parámetro `dsp_driver` permite seleccionar 0 auto, 1 legacy, 2 SST, 3 SOF, 4 AVS. Para SKL/KBL, la tabla condiciona `FLAG_SST` a configuración AVS, DMI/DMIC y decisión de detección; sin AVS el comentario expresa preferencia automática legacy. El probe AVS acepta ANY, SST o AVS; el HDA convencional exige ANY o LEGACY en su comprobación. Por tanto `SST` en el resultado del selector no demuestra que subsista el antiguo controlador Skylake. La clase PCI y la tabla son condiciones adicionales. No se deduce una política universal para todo Intel.

**Evidencia fijada:** [6.18.66 sound/hda/core/intel-dsp-config.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/hda/core/intel-dsp-config.c) · [7.3.10 sound/hda/core/intel-dsp-config.c:18–21](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/hda/core/intel-dsp-config.c#L18-L21) · [7.3.10 sound/hda/core/intel-dsp-config.c:63–126](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/hda/core/intel-dsp-config.c#L63-L126) · [7.3.10 sound/hda/core/intel-dsp-config.c:681–755](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/hda/core/intel-dsp-config.c#L681-L755) · [6.18.66 sound/soc/intel/avs/core.c:432–440](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/core.c#L432-L440) · [7.3.10 sound/soc/intel/avs/core.c:445–453](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/core.c#L445-L453) · [6.18.66 sound/hda/controllers/intel.c:2131–2136](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/hda/controllers/intel.c#L2131-L2136) · [7.3.10 sound/hda/controllers/intel.c:2195–2200](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/hda/controllers/intel.c#L2195-L2200).

**Pendiente L058-F:** Matriz PCI/ACPI/DMI/DMIC, configuración módulos y selección forzada; confirmar resultado real y firmware instalado.

## L058-G — Proveedor SOF Skylake/Kaby Lake separado

**Clasificación:** continuidad de descriptor; metadato interno añadido.

`pci-skl.c` es idéntico: SKL/KBL, IPC4 por defecto, rutas de firmware `intel/avs/skl` o `intel/avs/kbl`, topología `intel/avs-tplg`, soporte dspless limitado a HDaudio. El driver se registra con `hda_pci_intel_probe`; esto no implica auto-selección para SKL/KBL. El descriptor interno de chip en `skl.c` añade `.platform = "skl"` en destino. La mera coincidencia de rutas de firmware no convierte SOF y AVS en el mismo proveedor ni prueba que las antiguas cabeceras SST sean necesarias.

**Evidencia fijada:** [6.18.66 sound/soc/sof/intel/pci-skl.c:20–89](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/sof/intel/pci-skl.c#L20-L89) · [7.3.10 sound/soc/sof/intel/pci-skl.c:20–89](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/intel/pci-skl.c#L20-L89) · [6.18.66 sound/soc/sof/intel/skl.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/sof/intel/skl.c) · [7.3.10 sound/soc/sof/intel/skl.c:101–118](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/intel/skl.c#L101-L118) · [6.18.66 sound/soc/sof/intel/Kconfig](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/sof/intel/Kconfig) · [7.3.10 sound/soc/sof/intel/Kconfig:98–119](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/intel/Kconfig#L98-L119).

**Pendiente L058-G:** Verificar selección SOF efectiva, modo DSP/dspless, IPC y firmware con plataforma real; contrastar significado del nuevo campo en sus consumidores.

## L058-H — Persistencia de HDA convencional y de SST Atom

**Clasificación:** continuidad de otros proveedores; no retirada global.

HDA se mantiene en `sound/hda/controllers/intel.c` en ambos extremos, con registro PCI; los árboles actuales ya no corresponden a la ubicación histórica `sound/pci/hda`. El árbol Atom SST y sus controles siguen presentes, con `sst-mfld-platform-pcm.c` adaptando `.pcm_construct` a `.pcm_new`; no se concluye desaparición global de SST. Se distingue estos proveedores del antiguo Skylake y de una ausencia concreta de dos cabeceras UAPI.

**Evidencia fijada:** [6.18.66 sound/hda/controllers/Makefile](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/hda/controllers/Makefile) · [7.3.10 sound/hda/controllers/Makefile](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/hda/controllers/Makefile) · [6.18.66 sound/hda/controllers/intel.c:2836–2836](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/hda/controllers/intel.c#L2836-L2836) · [7.3.10 sound/hda/controllers/intel.c:2892–2892](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/hda/controllers/intel.c#L2892-L2892) · [6.18.66 sound/soc/intel/atom/Makefile](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/atom/Makefile) · [7.3.10 sound/soc/intel/atom/Makefile](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/atom/Makefile) · [6.18.66 sound/soc/intel/atom/sst-atom-controls.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/atom/sst-atom-controls.h) · [7.3.10 sound/soc/intel/atom/sst-atom-controls.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/atom/sst-atom-controls.h) · [6.18.66 sound/soc/intel/atom/sst-mfld-platform-pcm.c:673–712](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/atom/sst-mfld-platform-pcm.c#L673-L712) · [7.3.10 sound/soc/intel/atom/sst-mfld-platform-pcm.c:659–698](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/atom/sst-mfld-platform-pcm.c#L659-L698) · [6.18.66 sound/soc/intel/atom/sst/sst.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/atom/sst/sst.c) · [7.3.10 sound/soc/intel/atom/sst/sst.c](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/atom/sst/sst.c).

**Pendiente L058-H:** Identificar plataformas Atom correspondientes, validar conservación de controles y el efecto de callbacks PCM con dispositivos y firmware adecuados.

## L058-I — Inicialización AVS de streams HDA

**Clasificación:** cambio de implementación y rutas de fallo.

En base, la inicialización de streams de captura y reproducción se invoca sin verificar resultado y se devuelve la asignación de páginas; destino comprueba retornos de ambos inicializadores, retorna fallo de captura y libera los streams ante fallo posterior de reproducción o páginas. Es una diferencia focal en la propagación de error y limpieza, no un nuevo ABI de PCM ni prueba de ausencia de fugas de memoria para toda la pila. El identificador simbólico `HDA_SKL_LP` permanece en la tabla PCI de AVS.

**Evidencia fijada:** [6.18.66 sound/soc/intel/avs/core.c:90–104](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/core.c#L90-L104) · [7.3.10 sound/soc/intel/avs/core.c:91–117](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/core.c#L91-L117) · [6.18.66 sound/soc/intel/avs/core.c:900–900](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/core.c#L900-L900) · [7.3.10 sound/soc/intel/avs/core.c:916–916](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/core.c#L916-L916).

**Pendiente L058-I:** Inyección de fallos por fase, retorno del probe y verificación de cleanup, incluida responsabilidad de inicializador al fallar la captura.

## L058-J — Construcción PCM y registro de componentes y placa

**Clasificación:** refactor interno focal; no equivalencia de recursos demostrada.

En AVS se sustituye `.pcm_construct` por `.pcm_new` y la inicialización del componente embebido por asignación de `snd_soc_component_alloc`, setters de nombre/privado y `snd_soc_register_component`. La placa HDaudio de destino comprueba que el codec siga registrado y registra una tarjeta diferible. Configuración de placa y dependencias permanecen como requisitos; la presencia de AVS no garantiza que la tarjeta se materialice.

**Evidencia fijada:** [6.18.66 sound/soc/intel/avs/pcm.c:1388–1417](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/pcm.c#L1388-L1417) · [7.3.10 sound/soc/intel/avs/pcm.c:1388–1420](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/pcm.c#L1388-L1420) · [6.18.66 sound/soc/intel/avs/boards/Makefile](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/boards/Makefile) · [7.3.10 sound/soc/intel/avs/boards/Makefile](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/boards/Makefile) · [6.18.66 sound/soc/intel/avs/boards/hdaudio.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/boards/hdaudio.c) · [7.3.10 sound/soc/intel/avs/boards/hdaudio.c:187–247](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/boards/hdaudio.c#L187-L247).

**Pendiente L058-J:** Prueba de probe diferido, descarga de codec, fallo de asignación, identidad de PCM y ciclos de registro/desregistro; no asumir equivalencia de ABI de aplicación.

**Límite:** no ejecución, compilación, arquitectura, configuración, permisos, concurrencia ni hardware comprobados. No cotejo exhaustivo de dependencias ni sustitución del corpus bilingüe. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
