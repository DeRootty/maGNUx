# Cotejo directo de significado — lote CD-20261217-001

> [Biblioteca española](../README.md) · [Cribado automatizado y correcciones previas](README.md) · [Método de incorporación](../metodo.md) · [Huellas verificables del lote](cotejo-directo-001.json)

**17-12-2026. Estado: 10 de 501 páginas cotejadas directamente en su totalidad por el asistente; 491 pendientes de este nivel de cotejo.** Se ha iniciado la revisión exhaustiva solicitada por el autor. No equivale a aprobación humana, prueba en ejecución, auditoría de seguridad ni validación de la implementación de Linux 6.18.66.

## Procedimiento reproducible

1. Fijar la versión: [commit de partida ec72244](https://github.com/DeRootty/maGNUx/commit/ec7224499c4a75216d87704db280b8778ab323dc), originales roff de Linux man-pages 6.20 (archivo distribuido SHA-256 `180f0d16a2142dd9671760ac0afeadcc25e861f695eb420293e1206a87ca083f`). Comparar cada página publicada con su original renderizado mediante mandoc, preservando el original en el repositorio. 
2. Recorrer **todos los apartados** en el orden de la fuente, incluidos los que no produjeron alertas automáticas. Comparar frases y unidades de sentido dentro del párrafo: agente, acción, objeto, condición, excepción, negación, obligación frente a recomendación o posibilidad, alcance de cuantificadores y referencias. Una traducción puede reagrupar frases o listas si mantiene el significado y no omite ninguna condición.
3. Revisar separadamente prototipos, tipos, punteros, constantes, operadores, máscaras, límites, cifras, errores, fragmentos de código y ejemplos de salida. No convertir una sinopsis editorial de man-pages en una supuesta declaración literal de glibc. No interpretar un ejemplo como obligación ni una envoltura de biblioteca como entrada directa al kernel.
4. Si existe una ambigüedad del original o una afirmación histórica, conservarla identificada como tal; no corregir upstream por inferencia. Documentar las diferencias relevantes y la versión exacta resultante. Comprobar la navegación y los blobs publicados.
5. Marcar cada página cotejada en el índice. La ausencia de una alerta automatizada no permite marcarla como revisada. Las correcciones anteriores permanecen trazadas; este registro no altera la estadística histórica del cribado.

## Cobertura del lote

La selección prioriza gestión de procesos, señales, dispositivos, montaje, apagado y descriptores de E/S, como preparación para estudiar SysVinit. **No se ha determinado todavía que todas ellas se invoquen desde una versión específica de SysVinit.** Cada fila corresponde a una página canónica y no se suma de nuevo por alias.

| Página | Apartados fuente | Bloques preformateados fuente | Resultado | Aspectos contrastados |
|---|---:|---:|---|---|
| [fork(2)](../fork.md) · [original](../original/fork.2) | 12 | 3 | Sin cambio textual | Creación y valores de retorno; herencia y excepciones; descriptores y descripción de archivo abierto; errores, límites, señales, ejemplo; distinción envoltorio/syscall. |
| [execve(2)](../execve.md) · [original](../original/execve.2) | 12 | 10 | 3 ajustes | Argumentos, intérpretes, permisos, credenciales, capacidades, atributos conservados y borrados, errores, límites, ejemplos; no crea un proceso nuevo. |
| [wait(2)](../wait.md) · [original](../original/wait.2) | 13 | 7 | 1 ajuste | Selección de hijos, modos de espera, macros de estado, siginfo, errores, hilos y ejemplo; distinción wait/waitpid/waitid y envoltorios. |
| [kill(2)](../kill.md) · [original](../original/kill.2) | 11 | 3 | Sin cambio textual | Selección por PID, grupos, señal cero, permisos, UID, CAP_KILL, excepciones PID 1, errores e historia. |
| [ioctl(2)](../ioctl.md) · [original](../original/ioctl.2) | 11 | 5 | Sin cambio textual | Prototipos según libc, dirección, tipo y tamaño del argumento; codificación y fiabilidad de bits de operación; errores, historia. |
| [mount(2)](../mount.md) · [original](../original/mount.2) | 10 | 3 | Ajustes de modalidad y rutas | Precedencia de operación, indicadores, ámbito por montaje y superbloque, propagación, espacios de nombres, errores, historia, ejemplo de máscara. |
| [reboot(2)](../reboot.md) · [original](../original/reboot.2) | 8 | 6 | Sin cambio textual | Prototipo de biblioteca frente a syscall, números mágicos, comandos, capacidad, espacios de nombres PID, sincronización y errores. |
| [read(2)](../read.md) · [original](../original/read.2) | 11 | 2 | Revisión de redacción y significado | Desplazamiento, lectura parcial, count=0, errores, condiciones de no bloqueo, EIO y bloqueo perdido, caché NFS, atomicidad y límites. |
| [write(2)](../write.md) · [original](../original/write.2) | 11 | 2 | Revisión de redacción y significado | Escrituras parciales, O_APPEND, orden POSIX, errores, write-back, fsync, señal SIGPIPE, E/S directa, atomicidad y límites. |
| [close(2)](../close.md) · [original](../original/close.2) | 11 | 2 | Revisión de redacción y significado | Bloqueos consultivos, última referencia, pérdida de datos, reutilización de fd, concurrencia, EINTR en Linux frente a POSIX.1-2024 y HP-UX. |

Se han cotejado 10 páginas con todas sus secciones visibles, incluida la sinopsis, las listas y las referencias. Los bloques preformateados del original pueden agruparse en la versión española sin alterar el contenido técnico. No se contabiliza como error cada frase que únicamente cambió de estilo en las tres revisiones de E/S. En cuatro páginas no se ha detectado una discrepancia que requiera modificar el texto; ello no prueba ausencia de todo error.

## Rectificaciones y motivos

| ID estable | Página · ubicación | Discrepancia de la versión de partida | Rectificación y significado |
|---|---|---|---|
| CD-20261217-001-01 | execve · Descripción, argv | Una convención sobre argv[0] se presentaba como obligación. | «debería contener»: convención, no condición estricta de aceptación de la syscall. |
| CD-20261217-001-02 | execve · Scripts de intérprete | La recomendación de portabilidad para optional-arg se formulaba como obligación. | «debería omitirse o ser una sola palabra»: conserva el alcance de portabilidad. |
| CD-20261217-001-03 | execve · Descripción | «texto» sin identificar el segmento de memoria. | «segmento de código (text)»: precisión terminológica sin modificar la sustitución de la imagen. |
| CD-20261217-001-04 | wait · Datos devueltos por waitid | CLD_TRAPPED: «hijo trazado atrapado», significado opaco. | Se identifica el evento de trampa del hijo bajo trazado, distinto de CLD_STOPPED. |
| CD-20261217-001-05 | mount · Remontaje y MS_MANDLOCK | Recomendaciones de coincidencia de argumentos y consideración de depreciación expresadas como obligaciones. | Preservar «debería» en los tres pasajes; distinguir de la necesidad real de los indicadores para una operación. |
| CD-20261217-001-06 | mount · Errores y notas | PID variable dentro de rutas podía leerse como nombre de directorio literal. | Marcar explícitamente `<pid>` en las rutas de procfs. |
| CD-20261217-001-07 | read · Descripción, errores, notas, fallos | «búsqueda» por seek; error de bloqueo consultivo confundido con pérdida del archivo; párrafo de atomicidad ininteligible; explicación NFS deformada; título de norma confundía hilos con lectura. | Restituir la relación de desplazamiento, la pérdida del bloqueo, la no atomicidad histórica de la actualización, la caché del cliente y el alcance entre hilos/procesos. Se revisó toda la página, retorno y errores incluidos. |
| CD-20261217-001-08 | write · Descripción, errores, notas, fallos | «archivo de búsqueda» por seekable, write-back traducido como «devolución de cuentas», pérdida de claridad sobre escrituras parciales y el título de la norma. | Reponer el significado de desplazamiento, la diferencia entre posible notificación en write y notificación garantizada en fsync, las condiciones de escritura parcial, el alcance de E/S directa y atomicidad. Se revisó toda la página. |
| CD-20261217-001-09 | close · Descripción, advertencias, retorno de errores | Bloqueos de registros mal expresados, condiciones de carrera y pérdida silenciosa confusas, POSIX.1-2008 y ejemplo HP-UX deformados. | Distinguir descriptor y descripción de archivo abierto; restituir adquisición y pérdida de recursos, precaución ante reutilización concurrente y la diferencia entre Linux y HP-UX ante EINTR, incluida la nota de POSIX.1-2024. Se revisó toda la página. |

## Límites, particularidades y continuidad

- Se conservan las sinopsis de read y write, incluida la notación de parámetro adelantado que expresa la longitud del búfer en la fuente; no se certifica que sean declaraciones C portables ni la firma de la ABI cruda.
- Se conserva la observación histórica de mount sobre el número mágico y el alcance de bits tal como está atribuida a la fuente; y la particularidad de ESRCH en wait, que cita wait() en el original. No se han comprobado contra código del kernel. 
- Las conclusiones sobre el comportamiento de POSIX, versiones históricas, libc y otros sistemas son traducciones de lo que declara man-pages, no una prueba independiente.
- Las tres páginas derivadas de traducción automática están ahora corregidas por el asistente. Las siete iniciales quedan cotejadas; no se las vuelve a traducir desde cero. Para las 491 restantes, el índice mantiene su estado previo de borrador o revisión parcial. Las alertas anteriores quedan como historial y no se declaran resueltas solo por una puntuación automática.
- Siguiente lote recomendado: open, dup, pipe, chdir, setsid, getpid, getppid, setuid, setgid, señales, temporización y sincronización. Una auditoría posterior de SysVinit tendrá que relacionar archivo/línea, función, argumento, propósito y vía de invocación con estas fichas. Ninguna regla de maGNUx sobre autoridad ni implementación del dernel se decide en esta revisión.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md)

<!-- magnux:navigation:end -->
