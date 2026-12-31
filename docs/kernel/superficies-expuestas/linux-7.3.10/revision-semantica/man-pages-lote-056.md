# Cruce man-pages — lote 056

[Índice](README.md) · [Manifiesto 056](lote-056.json) · [Registro general](../man-pages.json).

Cruce de 20 entradas seleccionadas del manifiesto de 501 originales, no nueva descarga ni cotejo textual. Los hashes, estado y cribado son los previamente registrados de man-pages 6.20 → 6.21; no equivalen a revisión humana, firma autenticada ni prueba de ejecución. fchdir queda relacionado por la página chdir; fchroot no se incorpora artificialmente al corpus. getcwd está registrado en sección 3, no sección 2.

| Original | SHA-256 6.20 | SHA-256 6.21 | Estado/cribado registrado |
|---|---|---|---|
| man/man2/chdir.2 | `9a62cc2efe99d0c26b1ea3a1cbd4817f63b83a2d604c20fc7e18473c4f0b296a` | `9a62cc2efe99d0c26b1ea3a1cbd4817f63b83a2d604c20fc7e18473c4f0b296a` | identical |
| man/man2/chroot.2 | `7b38d62faef0f58dd75b2dda14164c646f794c57106bf34b0d3d4b082d1bb4c2` | `7b38d62faef0f58dd75b2dda14164c646f794c57106bf34b0d3d4b082d1bb4c2` | identical |
| man/man2/close.2 | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | identical |
| man/man2/fallocate.2 | `340a69f0dbaccb634ff9981c8af57ea1306f35774de414edc3558d361f55e29e` | `340a69f0dbaccb634ff9981c8af57ea1306f35774de414edc3558d361f55e29e` | identical |
| man/man2/fcntl.2 | `b3e3b0d231a19c02c83a274287826e6c4f591df33ecf96ee0c2c64403e9c0be7` | `71cdcea55575846c987ad5af326a06842d622a63af4cb7722049c5e0a5839045` | changed / requires-content-review |
| man/man2/get_mempolicy.2 | `dff370e0272acccb606101a13eb696a52d3f57a1f61f4cba13834316750157b8` | `a658039ec31b4d627b6bcd2a34f65e05186181d42aff08af5b40326557b5b722` | changed / normalized-identical |
| man/man2/ioctl.2 | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | identical |
| man/man2/mbind.2 | `9f4fd73e455c655d9f342a451961b5bca6f863fe1469e7b4262dbbfb3d64ed50` | `b5da02d949ddfd5056c01ca81a4cb70df31f846b7b20c3f25086163dc12432cc` | changed / normalized-identical |
| man/man2/mkdir.2 | `5e9cbb14f4d43da7612f21920a295e6fb270cec4047cdcf2dd8b94c8360844e9` | `5e9cbb14f4d43da7612f21920a295e6fb270cec4047cdcf2dd8b94c8360844e9` | identical |
| man/man2/mmap.2 | `8446f9f8951047c799c484662a38bcac83b57a2b25524ae308046502856969c5` | `7bce2d74f79812712a5aa3b727215eb7339ff9681f92661ef294a1ed98855ce6` | changed / requires-content-review |
| man/man2/mount.2 | `82dc601c7dbad7a6a7c242c9347ea955a72d49095eb6e89794ed0956aa61535f` | `2a4be22e424e63704097a68574ac076e94314c3f179199f8e1b9680613cbc63a` | changed / requires-content-review |
| man/man2/open.2 | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` | changed / normalized-identical |
| man/man2/read.2 | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` | changed / normalized-identical |
| man/man2/rmdir.2 | `dd39b24ddbca098b09b58c2f56dad0823989e2f3c8b2bd7221c95e210353a190` | `dd39b24ddbca098b09b58c2f56dad0823989e2f3c8b2bd7221c95e210353a190` | identical |
| man/man2/setns.2 | `34777281034954bfe461ed3a8a7197ac8252426a3bd497100765049bf4083ab5` | `f28895862e313d43f4089300143decd74c1d58599d246c81d8d3dc9f52cb0a0f` | changed / normalized-identical |
| man/man2/splice.2 | `f3c832e9ce611078d7f44c386dd7798bd2ec47f96e79be01bededa4a49e72ad8` | `f3c832e9ce611078d7f44c386dd7798bd2ec47f96e79be01bededa4a49e72ad8` | identical |
| man/man2/statfs.2 | `174521dd80181470d752bde78d77dcc98f1bd5a478ef3f90ef1003e92ebbcaec` | `174521dd80181470d752bde78d77dcc98f1bd5a478ef3f90ef1003e92ebbcaec` | identical |
| man/man2/symlink.2 | `2be7b5c8e2cef82f1238286de81c5b60069a69bb1dffeb95c5be896ad2024d94` | `2be7b5c8e2cef82f1238286de81c5b60069a69bb1dffeb95c5be896ad2024d94` | identical |
| man/man2/write.2 | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` | changed / normalized-identical |
| man/man3/getcwd.3 | `e6c44ca98bc37cd5218c9605faef4be5afea8d379c028dd07dd1f130601e4620` | `a927a22e34736b8486164aa87213f558fe171e0d976a9ac2091aaf908b3c3be6` | changed / normalized-identical |

**L056-T:** verificar frase por frase las traducciones afectadas, avisos/licencias y firma de los tarballs; prestar atención a fcntl, mmap y mount (requires-content-review), así como a la diferencia entre semántica general de syscall y callback específico de proveedor. Conservar todas las incertidumbres previas, incluido L003. No se revalida el contenido ni se declara cerrada la revisión bilingüe.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
