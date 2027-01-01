# Cruce man-pages — lote 071

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 071](lote-071.json) · [Registro general](../man-pages.json).

Diez originales centrales de man-pages 6.20 → 6.21, identidad y cribado históricos reutilizados por su relación con descriptores, sockets, recepción y envío. No constituyen manual específico de las familias Netlink, SUNRPC, NFSD o LOCKD. No se descargan ni recalculan aquí los originales o firmas; contratos sustentados por el código y documentación kernel fijados.

| Original | SHA-256 6.20 | SHA-256 6.21 | Estado/cribado registrado |
|---|---|---|---|
| man/man2/bind.2 | `abeb928055d935a0913d14cd196f644cced1804482ccf5f703144754de4e7f01` | `35d197fc49544275cd496ff8e422acafea9bd943c9b188b6c5b3db6aa99e4e10` | changed / requires-content-review |
| man/man2/close.2 | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | identical |
| man/man2/epoll_wait.2 | `60f3ef8c85a711c54667f0ed21acfc5e00c1595588db966ce7b279aef4ccb95e` | `7a7ddefe33ae5076f4d333b7928c04f17e04169275aebddbf962547a7eb5ad08` | changed / normalized-identical |
| man/man2/getsockopt.2 | `14a25b55a4b98e08908042ac026e2885d30c5ccc7a072dbf19fd1d154b217b77` | `f526940bdc76883822984cbe5cc14a0c2e3485419c6de0dfbf4b6e35284384ce` | changed / normalized-identical |
| man/man2/poll.2 | `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57` | `d6e65ced5ca8dbdb41b1ee0cb546b3821993913dcbc7213fc32bfe2c0040863f` | changed / normalized-identical |
| man/man2/recv.2 | `84ce49863514a05a9ef076b50bb1f2fefb878c7757e4688c21b458a41ab9593f` | `808c11ae2737f4603ee488d9c3cee24da043d3b5727d293a27af2358563d3d65` | changed / normalized-identical |
| man/man2/recvmmsg.2 | `afcd1479eb7c3d6d8a466627ba94dbe8b0931306a9af0ab3f8f1f19fd057894f` | `455042a4dbfe83f131db924750580a79574d1e51a1226c261d041b681b4865a3` | changed / normalized-identical |
| man/man2/send.2 | `e94809fae5e60c5cf288b232ab3f76c64b1beb920b5fd55d444ea74e270ec508` | `93c10d96586648f6984a883bb9adb15289eb52d394ca6cd5bbac2a11770a92ee` | changed / normalized-identical |
| man/man2/socket.2 | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` | identical |
| man/man2/socketcall.2 | `54fe50bd90962c1e66eff7c97e853f950dca9274ab2961efe170e78a18073303` | `54fe50bd90962c1e66eff7c97e853f950dca9274ab2961efe170e78a18073303` | identical |

**L071-T:** Cotejo textual frase a frase, avisos/licencias, revisión humana y firma; originales no revalidados, pruebas de ABI/compat, autoridad, namespaces, concurrencia, recursos y kernel no ejecutadas; normalización no acredita equivalencia.
