# Cruce documental del lote 051

> [Índice](README.md) · [Manifiesto 051](lote-051.json) · [Manifiesto general](../man-pages.json)

Se reutilizan trece originales con sus huellas y cribado registrados en el manifiesto general de 6.20 → 6.21, sin volver a leer tarballs ni verificar sus firmas. open/close/dup y ioctl contextualizan el nuevo acceso binario a allocinfo y los descriptores de LUO; read/write/fcntl y mmap, fallocate, truncate y memfd_create contextualizan bytes, posición, sellos, mapeos y cambios de tamaño del recurso, sin atribuirles por sí mismos un nuevo número de syscall. kexec_load (incluida la ruta de carga por fichero) y reboot contextualizan admisión y transición, no demuestran compatibilidad de handover entre kernels. El manual general no sustituye los contratos específicos de proveedor; cotejo textual, avisos/licencias, revisión humana y ensayos siguen en L051-T. Cuatro páginas requieren revisión de contenido según cribado previo (fcntl, kexec_load, memfd_create, mmap); equivalencia normalizada no implica equivalencia frase a frase.

| Original | Estado previo | SHA-256 base | SHA-256 destino |
|---|---|---|---|
| man/man2/close.2 | identical | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` |
| man/man2/dup.2 | identical | `15c3141bc6d7bca96d0823d289e85df3b3cd9059ba8c46ddada890e87a77ade3` | `15c3141bc6d7bca96d0823d289e85df3b3cd9059ba8c46ddada890e87a77ade3` |
| man/man2/fallocate.2 | identical | `340a69f0dbaccb634ff9981c8af57ea1306f35774de414edc3558d361f55e29e` | `340a69f0dbaccb634ff9981c8af57ea1306f35774de414edc3558d361f55e29e` |
| man/man2/fcntl.2 | changed / requires-content-review | `b3e3b0d231a19c02c83a274287826e6c4f591df33ecf96ee0c2c64403e9c0be7` | `71cdcea55575846c987ad5af326a06842d622a63af4cb7722049c5e0a5839045` |
| man/man2/ioctl.2 | identical | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` |
| man/man2/kexec_load.2 | changed / requires-content-review | `a6fc0dd1737ded2ddc980c8d5ad9804360220fbeba50d01997366d1795f43f12` | `5949ada37cc21cf63c8bd196f95a420cad19ba672d71d213a057233e704b5e7b` |
| man/man2/memfd_create.2 | changed / requires-content-review | `0460566981b17925a43b01b943a5ff40d93851476dc02c0550a0daed31cc7962` | `de92c54ee042e5e64bdea129a09331a1bd0803db55eedc57f88c41df784c9a01` |
| man/man2/mmap.2 | changed / requires-content-review | `8446f9f8951047c799c484662a38bcac83b57a2b25524ae308046502856969c5` | `7bce2d74f79812712a5aa3b727215eb7339ff9681f92661ef294a1ed98855ce6` |
| man/man2/open.2 | changed / normalized-identical | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` |
| man/man2/read.2 | changed / normalized-identical | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` |
| man/man2/reboot.2 | identical | `b2434081a87ce6a6c8e2a1db00947ea8904d81cdc8763adc023a05142b1bd378` | `b2434081a87ce6a6c8e2a1db00947ea8904d81cdc8763adc023a05142b1bd378` |
| man/man2/truncate.2 | identical | `55a407806d3fb375958fc00583adcf480f2b3c1743f364b47003eb51f275b3a8` | `55a407806d3fb375958fc00583adcf480f2b3c1743f364b47003eb51f275b3a8` |
| man/man2/write.2 | changed / normalized-identical | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
