# Cruce documental del lote 048

> [Índice](README.md) · [Manifiesto 048](lote-048.json) · [Manifiesto general](../man-pages.json)

Relaciones de open, close, read, write, poll e ioctl con los proveedores char retirados; socket, bind y accept como vía indirecta AF_ALG (026), getrandom como servicio distinto del dispositivo /dev/hwrng. No atribuir a los syscalls generales el cambio de registro, configuración o prestación de cada proveedor. Se reutilizan hashes y cribado registrados, sin descargar ni revalidar tarballs o firmas. La página bind necesita cotejo textual: no equiparar la clasificación del cribado con equivalencia semántica. L048-T conserva contraste textual, licencias y revisión humana pendientes.

| Original | Estado previo | SHA-256 base | SHA-256 destino |
|---|---|---|---|
| man/man2/accept.2 | changed / normalized-identical | `3d139d1c47692d99278f7d206001bb6da4d0b9b5814a32be3dc143f10eaf8f42` | `e0a35af85e3a441a7e639972094ac9961868054ecf8c7781b4e77a490f09c425` |
| man/man2/bind.2 | changed / requires-content-review | `abeb928055d935a0913d14cd196f644cced1804482ccf5f703144754de4e7f01` | `35d197fc49544275cd496ff8e422acafea9bd943c9b188b6c5b3db6aa99e4e10` |
| man/man2/close.2 | identical | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` |
| man/man2/getrandom.2 | changed / normalized-identical | `ee1629873f274b274a5ca5d0f90cb09aa9f9a8a5b24ee2aff1fe4d0de11badae` | `bab1fb4bd3b8eae0795b8eb507c372edad9ea27d9f429cce945e645b400997b7` |
| man/man2/ioctl.2 | identical | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` |
| man/man2/open.2 | changed / normalized-identical | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` |
| man/man2/poll.2 | changed / normalized-identical | `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57` | `d6e65ced5ca8dbdb41b1ee0cb546b3821993913dcbc7213fc32bfe2c0040863f` |
| man/man2/read.2 | changed / normalized-identical | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` |
| man/man2/socket.2 | identical | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` |
| man/man2/write.2 | changed / normalized-identical | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
