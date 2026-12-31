# Cruce man-pages — lote 057

[Índice](README.md) · [Manifiesto 057](lote-057.json) · [Registro general](../man-pages.json).

Cruce de 21 entradas seleccionadas del manifiesto de 501 originales. Hashes, estado y cribado reutilizados de man-pages 6.20 → 6.21; no nueva descarga, firma ni cotejo textual. mmap y stat corresponden a páginas del corpus que agrupan alias; send/recv se conservan como contexto de transferencia de descriptores, no se afirma haber cotejado SCM_RIGHTS ni todas las operaciones de sockets. DMA-BUF, heaps y sync_file dependen además de la documentación y UAPI específicas, no se sustituyen por ioctl(2) genérico.

| Original | SHA-256 6.20 | SHA-256 6.21 | Estado/cribado registrado |
|---|---|---|---|
| man/man2/close.2 | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | identical |
| man/man2/dup.2 | `15c3141bc6d7bca96d0823d289e85df3b3cd9059ba8c46ddada890e87a77ade3` | `15c3141bc6d7bca96d0823d289e85df3b3cd9059ba8c46ddada890e87a77ade3` | identical |
| man/man2/epoll_create.2 | `255c560eafa071106b8b1bf7e867beb9a29225b4a6fa1f20b4f69b87c5413b66` | `255c560eafa071106b8b1bf7e867beb9a29225b4a6fa1f20b4f69b87c5413b66` | identical |
| man/man2/epoll_ctl.2 | `70ded9e2303bc1df155f881c5cea1178816d320b32f0de3189bb4a3f7fc1bd06` | `ea2c98a1617950549a4bfcee70f4443226f570772a10c33b94e787a698de6396` | changed / normalized-identical |
| man/man2/epoll_wait.2 | `60f3ef8c85a711c54667f0ed21acfc5e00c1595588db966ce7b279aef4ccb95e` | `7a7ddefe33ae5076f4d333b7928c04f17e04169275aebddbf962547a7eb5ad08` | changed / normalized-identical |
| man/man2/fcntl.2 | `b3e3b0d231a19c02c83a274287826e6c4f591df33ecf96ee0c2c64403e9c0be7` | `71cdcea55575846c987ad5af326a06842d622a63af4cb7722049c5e0a5839045` | changed / requires-content-review |
| man/man2/getrlimit.2 | `750761e8315e53e5489f37ad0f11703359b063c9b08ea35f26218223a46aa586` | `78ad4071021db3ed1c6cff49dcc2d572d98512fc414bf878e0a80467559552f4` | changed / normalized-identical |
| man/man2/ioctl.2 | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | identical |
| man/man2/lseek.2 | `da6664b1d755cdd89a61f9868b4340ec35e3169459f83e98055ca0303d7b3231` | `da6664b1d755cdd89a61f9868b4340ec35e3169459f83e98055ca0303d7b3231` | identical |
| man/man2/memfd_create.2 | `0460566981b17925a43b01b943a5ff40d93851476dc02c0550a0daed31cc7962` | `de92c54ee042e5e64bdea129a09331a1bd0803db55eedc57f88c41df784c9a01` | changed / requires-content-review |
| man/man2/mmap.2 | `8446f9f8951047c799c484662a38bcac83b57a2b25524ae308046502856969c5` | `7bce2d74f79812712a5aa3b727215eb7339ff9681f92661ef294a1ed98855ce6` | changed / requires-content-review |
| man/man2/mprotect.2 | `1f3d731407e64134cec717734201484952b190405a975a6c660a7820218efb00` | `3f8db0627b6cdd7d0e5c488eeee70ef56a37139374f89ccc4fcf7da3855e4a93` | changed / normalized-identical |
| man/man2/open.2 | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` | changed / normalized-identical |
| man/man2/poll.2 | `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57` | `d6e65ced5ca8dbdb41b1ee0cb546b3821993913dcbc7213fc32bfe2c0040863f` | changed / normalized-identical |
| man/man2/read.2 | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` | changed / normalized-identical |
| man/man2/recv.2 | `84ce49863514a05a9ef076b50bb1f2fefb878c7757e4688c21b458a41ab9593f` | `808c11ae2737f4603ee488d9c3cee24da043d3b5727d293a27af2358563d3d65` | changed / normalized-identical |
| man/man2/select.2 | `df79b108d6d8d02b36a2eea013f73f1488f5c7efb20ed2d682c687ea91041673` | `be77b13ed9901e5cb30318bb44df2ca913105fd0610ddee6028047bf315131d4` | changed / normalized-identical |
| man/man2/send.2 | `e94809fae5e60c5cf288b232ab3f76c64b1beb920b5fd55d444ea74e270ec508` | `93c10d96586648f6984a883bb9adb15289eb52d394ca6cd5bbac2a11770a92ee` | changed / normalized-identical |
| man/man2/stat.2 | `59683cf949320f4f1c72d878ed5a0fc7b2dbb94cf208701afa02abe8ee068ecb` | `66129a5d4ab0bd66e92060bb6fbf05f6f70265e5794635c4938f1f3e23efbf07` | changed / normalized-identical |
| man/man2/statfs.2 | `174521dd80181470d752bde78d77dcc98f1bd5a478ef3f90ef1003e92ebbcaec` | `174521dd80181470d752bde78d77dcc98f1bd5a478ef3f90ef1003e92ebbcaec` | identical |
| man/man2/write.2 | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` | changed / normalized-identical |

**L057-T:** cotejo frase a frase de traducciones, avisos/licencias y firma de tarballs; fcntl, memfd_create y mmap requieren revisión de contenido conforme al registro previo. No se declaran verificadas las equivalencias de proveedor, compat, ejecución o autoridad; conservar incertidumbres anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
