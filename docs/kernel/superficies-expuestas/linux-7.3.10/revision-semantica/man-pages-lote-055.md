# Cruce documental del lote 055

> [Índice](README.md) · [Manifiesto 055](lote-055.json) · [Manifiesto general](../man-pages.json)

Se reutilizan diecisiete originales con huellas y cribado registrados en el manifiesto general 6.20 → 6.21, sin recuperar tarballs ni verificar firmas. open/close, ioctl, read/write, poll y lseek contextualizan CacheFiles; fsopen/fsconfig/fsmount/move_mount/mount, statfs, getdents, readlink, stat y open_by_handle_at contextualizan EFS. El manual general no acredita el contrato específico de proveedor ni el formato en disco. mount requiere revisión de contenido; igualdad normalizada no equivale a equivalencia frase a frase. fstatfs y name_to_handle_at no aparecen como rutas separadas en el manifiesto de 501 páginas; no se atribuye contenido sin cotejo. Avisos/licencias, revisión humana/textual y pruebas quedan en L055-T.

| Original | Estado previo | SHA-256 base | SHA-256 destino |
|---|---|---|---|
| man/man2/close.2 | identical | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` |
| man/man2/fsconfig.2 | identical | `60d15d3ac2cc3a2266d146830853a619465fa40b15ec6a499bf0f7f5420f8b58` | `60d15d3ac2cc3a2266d146830853a619465fa40b15ec6a499bf0f7f5420f8b58` |
| man/man2/fsmount.2 | identical | `9e66231e7afb20da9a388e716e9baf2ec7bc2c74e9ad6f5f65e00e84ef38730e` | `9e66231e7afb20da9a388e716e9baf2ec7bc2c74e9ad6f5f65e00e84ef38730e` |
| man/man2/fsopen.2 | identical | `d6a498ff7597cdc4e8b1dac3162364014a20bc474feceac45824c6ddd3c8bf26` | `d6a498ff7597cdc4e8b1dac3162364014a20bc474feceac45824c6ddd3c8bf26` |
| man/man2/getdents.2 | changed / normalized-identical | `7b2faf5c08e72a63e3b3cf7328aab409d8bfad85a78fb692dd104528feacb0a8` | `fdd06daf1eeead8c9fe6f16e59464e658eeb8a96078e020eb4ff35f7d77ce3e9` |
| man/man2/ioctl.2 | identical | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` |
| man/man2/lseek.2 | identical | `da6664b1d755cdd89a61f9868b4340ec35e3169459f83e98055ca0303d7b3231` | `da6664b1d755cdd89a61f9868b4340ec35e3169459f83e98055ca0303d7b3231` |
| man/man2/mount.2 | changed / requires-content-review | `82dc601c7dbad7a6a7c242c9347ea955a72d49095eb6e89794ed0956aa61535f` | `2a4be22e424e63704097a68574ac076e94314c3f179199f8e1b9680613cbc63a` |
| man/man2/move_mount.2 | identical | `86be836d95697e9c4a130c1a8b3ddb8dafdf4e0d3342e24280181dde7a042647` | `86be836d95697e9c4a130c1a8b3ddb8dafdf4e0d3342e24280181dde7a042647` |
| man/man2/open.2 | changed / normalized-identical | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` |
| man/man2/open_by_handle_at.2 | changed / normalized-identical | `ae863c15f0a1e9f20c31fd73e161f7879b0d999e03b23f751b7cfb86b22b341e` | `6c398540e521c657e5e9231b6902378d1f63984370f986e8fd9cf24c1ef75162` |
| man/man2/poll.2 | changed / normalized-identical | `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57` | `d6e65ced5ca8dbdb41b1ee0cb546b3821993913dcbc7213fc32bfe2c0040863f` |
| man/man2/read.2 | changed / normalized-identical | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` |
| man/man2/readlink.2 | changed / normalized-identical | `40bb8eab2c01b841f08dd7fbeabd21676f964f8ec11bfa3d9f08e8c404373098` | `ae0aec6f8dab76c23ff5e2f09f5bcbc672d6fdd7386a6baff0a6dbb768d7ac4c` |
| man/man2/stat.2 | changed / normalized-identical | `59683cf949320f4f1c72d878ed5a0fc7b2dbb94cf208701afa02abe8ee068ecb` | `66129a5d4ab0bd66e92060bb6fbf05f6f70265e5794635c4938f1f3e23efbf07` |
| man/man2/statfs.2 | identical | `174521dd80181470d752bde78d77dcc98f1bd5a478ef3f90ef1003e92ebbcaec` | `174521dd80181470d752bde78d77dcc98f1bd5a478ef3f90ef1003e92ebbcaec` |
| man/man2/write.2 | changed / normalized-identical | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
