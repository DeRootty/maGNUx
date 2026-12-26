# Informe de enlaces Markdown

> [🏠 Inicio](README.md)

## T-005 — Acta de cierre documental, 26-12-2026

**Dictamen:** cerrada T-005 en su alcance documental, por instrucción del autor. El acta se refiere al corte HTTP inmutable [a7da362](https://github.com/DeRootty/maGNUx/commit/a7da362e5cf44ed40847a7f407c7d1ef820f3a8b), cuyo seguimiento y cola han sido contrastados, y al corte de publicación de evidencias [e17f662](https://github.com/DeRootty/maGNUx/commit/e17f6620fa59c2cecdacea2fa298766ded7ed1c9), con regresión interna publicada satisfactoriamente. El commit que integra esta acta es su referencia de cierre; no se presume la disponibilidad externa de documentos añadidos tras el corte HTTP.

### Comprobación de las condiciones de cierre

| Condición establecida en la política de navegación | Evidencia y resultado |
|---|---|
| 1. Grafo completo e integridad interna | En a7da362: [grafo](https://github.com/DeRootty/maGNUx/actions/runs/51997126274) y [auditoría interna](https://github.com/DeRootty/maGNUx/actions/runs/51997126360) correctos. En e17f662: [grafo](https://github.com/DeRootty/maGNUx/actions/runs/52017138206) y [auditoría interna](https://github.com/DeRootty/maGNUx/actions/runs/52017138180) correctos: 1080/1080 documentos alcanzables, 10019 relaciones, cero huérfanos, errores o regeneración pendiente; 47056 ocurrencias de enlaces: 14174 rutas internas, 4721 anclas, 14460 referencias Git y 603 mailto sintácticamente válidos; 13098 HTTP omitidos en ese control interno. **Cumplida.** |
| 2. Contraste completo del inventario HTTP del corte | [Primera ejecución independiente](https://github.com/DeRootty/maGNUx/actions/runs/51997126323): 4822 destinos y 13096 ocurrencias externas; 1925 destinos/9553 ocurrencias correctas según auditor, 2897 destinos/3543 ocurrencias inciertas. Los nueve registros fechados cubren todas las incertidumbres: 1970 destinos/2556 ocurrencias con evidencia anterior y 927/987 contrastados en NA-0087. **Cumplida: 100 % del contraste documental del corte.** |
| 3. Tratamiento de roturas confirmadas | Cero roturas observadas en ese control; los 530 rangos del último lote fueron comprobados mediante sus fuentes Git, sin hallar un rango inválido. No consta otra rotura posterior sin tratamiento al consultar las ejecuciones; no se afirma ausencia de roturas no observadas. **Cumplida.** |
| 4. Seguimiento externo operativo y trazable | Workflow independiente activo, ejecución inicial validada (código 2 HTTP conservado; diferencial y ambos artefactos generados con éxito). Descarga y cotejo de los dos ZIP en este cierre: integridad y correspondencia verificadas; cola sin evidencia del corte igual a cero tras cruzar los registros. **Cumplida.** |

### Revalidación de los artefactos y trazabilidad

El cierre refuerza el cotejo anterior, que se había basado en los logs y metadatos: se descargaron los artefactos de la ejecución 51997126323, se verificaron los SHA-256 de los ZIP frente a los digests publicados por Actions y se leyó cada JSON íntegro.

| Artefacto | ID | SHA-256 del ZIP verificado | SHA-256 del JSON extraído |
|---|---|---|---|
| navigation-audit | 17931347050 | `11933764db093583a15232003c56660bc8a60ffd861f5a269662af6b749e449c` | `658f3a28e0025549e7b2e42300403628ce4f6ee2d4dd44c7e0273bca6f825519` |
| http-monitor | 17930509948 | `3a1bf3555c3be8358ecae4350d2236ea7bee8a5ff9fac477067ca31a95239104` | `f23a3dd679d94d440f63cdbf3dc3dbb9feb5e04f83e4a43d843783ca5b465917` |

El comparador versionado leyó el JSON bruto y validó sus totales; su SHA-256 coincide con el consignado en el diferencial. Las 927 URLs exactas de la cola del diferencial coinciden con los cuatro registros de NA-0087 y sus 987 ocurrencias. El cruce del conjunto de incertidumbres del JSON bruto con los nueve registros versionados (3484 URLs históricas) da 2897/2897 destinos y 3543/3543 ocurrencias con evidencia, cero destinos sin evidencia y cero roturas registradas. La retención de artefactos es temporal; los informes y pruebas documentales de fuente permanecen versionados. No se incorporan los ZIP al repositorio.

### Alcance, límites y mantenimiento posterior

- Se cierra la auditoría documental de navegación y el contraste de las incertidumbres del corte identificado; no se transforma el resultado original HTTP incierto en correcto.
- No se certifican disponibilidad permanente de Internet, licencias, equivalencia lingüística, semántica de contenidos, conformidad POSIX ni ejecución o acreditación de Zalty.
- El [seguimiento HTTP independiente](.github/workflows/http-monitor.yml) permanece activo con periodicidad semanal, ejecución manual y diferencial. Una incidencia nueva sin evidencia pasa a la cola de revisión y una rotura observada exige tratamiento prioritario. Si una evidencia del corte cerrado resulta refutada, se registra la rectificación o reapertura motivada de T-005, sin alterar el acta histórica.
- La última observación HTTP disponible al emitir el acta es a7da362. El cierre y los datos de e17f662 no constituyen una nueva auditoría externa de master. No se fuerza otro barrido masivo para obtener un resultado verde.
- T-014/AX-01–AX-06 mantienen su cierre documental. T-001/GCC-R01, T-002 y las demás cuestiones conservan sus estados; no se inicia ninguna prioridad posterior ni prueba de ejecución en este cambio. La semilla Linux vanilla + SysVinit hasta login conserva la prioridad práctica.

**Trazabilidad:** [política de cierre y seguimiento](docs/NAVIGATION.md#t-005--criterio-de-cierre-documental-y-seguimiento-http-independiente-26-12-2026), [NA-0087 y contraste inicial](docs/notas/notas-del-asistente.md#na-0087--t-005-validación-del-seguimiento-y-contraste-de-su-cola-inicial), [NA-0088](docs/notas/notas-del-asistente.md#na-0088--t-005-acta-de-cierre-documental) y [registro de prioridades](docs/notas/PENDIENTES.md). El acta se integra con los controles locales de grafo, integridad interna, comparador y estructura GCC antes de publicar; las verificaciones de publicación quedan asociadas al commit de cierre.

## T-005 — Validación del seguimiento y contraste de su cola inicial, 26-12-2026

**Corte:** [a7da362](https://github.com/DeRootty/maGNUx/commit/a7da362e5cf44ed40847a7f407c7d1ef820f3a8b), [primera ejecución independiente 51997126323](https://github.com/DeRootty/maGNUx/actions/runs/51997126323), job 160768495751. Grafo e integridad interna pasaron por separado; el auditor HTTP concluyó con código 2 (incertidumbre), no por roturas. La comparación con el corte e3cca3d (run 51995891527, artefacto 17930182709) y el guardado de ambos informes finalizaron correctamente. Actions confirmó los artefactos `navigation-audit` 17931347050 y `http-monitor` 17930509948, retención hasta 26-03-2027; sus digests comunicados se preservan en los registros. Se corroboran los totales y el procedimiento en los logs, sin afirmar descarga local del ZIP.

| Magnitud | e3cca3d | a7da362 |
|---|---:|---:|
| Ocurrencias externas | 13094 | 13096 |
| HTTP correctas por el auditor | 9215 | 9553 |
| Ocurrencias inciertas | 3879 | 3543 |
| URLs distintas inciertas | 2962 | 2897 |
| URLs inciertas sin evidencia anterior | 443 | 927 |
| Roturas confirmadas | 0 | 0 |

El diferencial automático registra 2353 URLs recurrentes inciertas (2942 ocurrencias), 544 que pasan de correctas a inciertas (601 ocurrencias), 609 que pasan de inciertas a correctas (937 ocurrencias) y una nueva URL correcta (dos ocurrencias). De las 2897 inciertas, 1970 tenían evidencia documental previa (2556 ocurrencias); se recuperan 3543 registros inciertos del log y se obtienen las 927 URLs pendientes (987 ocurrencias) por diferencia exacta con los cinco registros versionados. El crecimiento de la cola no equivale a aparición de roturas.

| Clasificación de la cola contrastada | Destinos | Ocurrencias |
|---|---:|---:|
| Objetos Git Linux y GCC (incluidos rangos de líneas) | 879 | 930 |
| Archivos man-pages 6.20 | 5 | 5 |
| Ejecuciones históricas corroboradas mediante API | 11 | 15 |
| Reintento HTTP 200 | 32 | 37 |
| **Total** | **927** | **987** |

**Evidencia:** [Linux rutas](docs/notas/t005-diferencial-20261226-seguimiento-linux-rutas.json), [Linux rangos 1](docs/notas/t005-diferencial-20261226-seguimiento-linux-lineas-1.json), [Linux rangos 2](docs/notas/t005-diferencial-20261226-seguimiento-linux-lineas-2.json) y [GCC, man-pages y referencias restantes](docs/notas/t005-diferencial-20261226-seguimiento-resto.json). Se verificaron 348 rutas Linux sin ancla, 504 rangos de líneas Linux, 26 rangos GCC y una ruta GCC sin ancla, en las revisiones citadas. Se recuperaron los árboles exactos de los commits Git y, para los rangos, 36 archivos fuente distintos por revisión/ruta; se comprobaron SHA-1 de objeto, SHA-256 de bytes y límites inclusivos de cada rango. Las etiquetas remiten a los commits verificados. Los cinco miembros de man-pages se recuperaron del tarball cuyo SHA-256 coincide con el registro; no se verificó firma OpenPGP ni la vista cgit. Las 11 ejecuciones históricas se identificaron mediante API (ID, commit, resultado) sin atribuirles un nuevo HTTP 200 de la vista web. Las 32 referencias restantes respondieron 200 en reintento directo, incluidas las dos anclas de la wiki sanitizers que se localizaron en el HTML recibido.

**Resultado:** las 2897/2897 URLs distintas y 3543/3543 ocurrencias inciertas del corte de referencia a7da362 tienen evidencia documental fechada (1970 anteriores + 927 nuevas); el comparador vuelve a cargar los nueve registros con 3484 URLs históricas verificadas, y la cola sin evidencia de este corte queda en cero. Los resultados HTTP originales no se recalifican. No se identificaron rangos inválidos, roturas confirmadas ni motivos para sustituir enlaces; no se cambian fuentes, código, auditor ni workflows. El mecanismo independiente está validado de extremo a extremo en su primera ejecución. Queda emitir, por separado, el acta de cierre documental de T-005, sin extender el dictamen a cortes futuros. [NA-0087](docs/notas/notas-del-asistente.md#na-0087--t-005-validación-del-seguimiento-y-contraste-de-su-cola-inicial).

## T-005 — Criterio y seguimiento HTTP independiente, 26-12-2026

**Criterio:** [política de navegación y cierre documental](docs/NAVIGATION.md#t-005--criterio-de-cierre-documental-y-seguimiento-http-independiente-26-12-2026). La evidencia de fuente fechada se separa de la disponibilidad HTTP. El control interno permanece al publicar; el [workflow externo](.github/workflows/http-monitor.yml) se programa semanalmente y admite ejecución manual sobre master. El [comparador](scripts/monitor-http.py) verifica informes completos, registra transiciones por URL literal y separa roturas observadas e incertidumbres sin evidencia documental previa. El auditor original y sus códigos de salida permanecen intactos. Se conservan los dos artefactos y los registros documentales históricos. No se emite acta automática.

**Último corte observado antes de implantar el mecanismo:** [e3cca3d](https://github.com/DeRootty/maGNUx/commit/e3cca3d5972704a13ed31b97c498e7b03c2f3dbe), [ejecución 51995891527](https://github.com/DeRootty/maGNUx/actions/runs/51995891527), job externo 160764534035 (artefacto 17930182709). Grafo e integridad interna correctos; 13.094 ocurrencias externas, 9.215 correctas, 3.879 inciertas y cero roturas confirmadas. De las inciertas, 2.484 son 429; 1.382 son 403; siete tiempos de espera TLS, cuatro errores de red, un 502 y un 520. Las 3.879 ocurrencias corresponden a 2.962 URLs distintas: 2.052 recurrentes (2.906 ocurrencias), 910 nuevas frente al corte 67718a8 (973 ocurrencias) y 11 antes inciertas que siguen en el inventario pero dejan de estarlo. De las 2.962 actuales, 2.519 tienen evidencia previa en los cinco registros fechados (3.425 ocurrencias), y 443 (454 ocurrencias) aún requieren contraste. Estas cifras se obtienen del log completo y el inventario del árbol publicado; no se finge disponer del ZIP bruto. Se preserva el alcance documental del contraste de 67718a8 y se registra la cola posterior, sin declarar contrastados los 443.

**Estado:** criterio y mecanismo implementados; requieren verificación de la primera ejecución del nuevo workflow y conservación del diferencial. El acta de cierre queda pendiente como actuación separada. Véase [NA-0086](docs/notas/notas-del-asistente.md#na-0086--t-005-criterio-y-seguimiento-http-independiente).

## T-005 — Contraste diferencial de incertidumbres, 26-12-2026

**Cortes comparados:** [382c125](https://github.com/DeRootty/maGNUx/commit/382c125dbeef4e9866454e4ada47d56a42724aa9), [ejecución anterior](https://github.com/DeRootty/maGNUx/actions/runs/51990912193), y [67718a8](https://github.com/DeRootty/maGNUx/commit/67718a8588086e88e520e34ac2263b29f79d426b), [ejecución actual](https://github.com/DeRootty/maGNUx/actions/runs/51993974409). En ambas, la integridad interna concluyó con éxito. El último trabajo HTTP registró 13.091 ocurrencias, 10.166 correctas, 2.925 inciertas y cero roturas confirmadas (2.771 respuestas 429, 100 respuestas 403 y 54 tiempos de espera/520). Su artefacto tiene ID 17930232143; el digest del ZIP comunicado por Actions se conserva en la evidencia, sin afirmar descarga verificada. Se contrastan las entradas completas de los logs con sus totales y el inventario HTTP del árbol actual.

| Diferencial por URL exacta | Destinos distintos | Ocurrencias anteriores | Ocurrencias actuales inciertas |
|---|---:|---:|---:|
| Recurrentes | 1530 | 2190 | 2188 |
| Ya no inciertos | 508 | 565 | 0 |
| Nuevos inciertos | 533 | 0 | 737 |
| **Total incierto de cada corte** | **2038 anteriores / 2063 actuales** | **2755** | **2925** |

De los 508 destinos que salen del conjunto incierto, 492 siguen presentes (544 ocurrencias HTTP correctas en el último control) y 16 ya no aparecen en el inventario (21 ocurrencias previas: 19 literales y dos URLs históricas sustituidas). Los 1530 recurrentes conservan evidencia previa por URL exacta: 978 objetos Git, 534 rutas de man-pages, 15 fuentes alternativas o metadatos y tres reintentos HTTP 200 fechados. La evidencia anterior no equivale a una nueva respuesta HTTP correcta.

| Contraste exclusivo de las nuevas incertidumbres | Destinos distintos | Ocurrencias |
|---|---:|---:|
| Objeto Git en revisión identificada (ruta y tipo exactos) | 472 | 626 |
| Ruta presente en tarball man-pages 6.20 (SHA-256 de archivo) | 57 | 107 |
| Reintento individual HTTP 200 | 2 | 2 |
| Fuente oficial o metadatos corroborados, vista original sin resolver | 2 | 2 |
| **Total nuevo contrastado** | **533** | **737** |

**Evidencia:** [registro diferencial por destino](docs/notas/t005-diferencial-20261226.json); [NA-0085](docs/notas/notas-del-asistente.md#na-0085--t-005-contraste-diferencial-de-nuevas-incertidumbres). Se comprueban los objetos Git por árboles no truncados, SHA y tipo, incluidas las dos referencias de árbol y la etiqueta v6.18.66 resuelta a su commit. Se verifica el SHA-256 del tarball contra el registro, la presencia de las 57 rutas nuevas y el hash de cada miembro; no se valida la firma OpenPGP ni la vista cgit. De las 737 ocurrencias nuevas, 735 corresponden a 429, una a tiempo de espera y una a 403. Linux-PAM (URL HTTP citada, redirigida al proyecto oficial) y GCC PR21683 responden HTTP 200; para Hurd la vista Savannah no se recupera, pero el índice oficial de GNU identifica su repositorio. Se incorpora ese índice como alternativa en [Hurd](docs/Hurd.MD) conservando el destino original. La ficha editorial ISO/IEC 9899:2024, referencia 82075, queda identificada; la petición directa sigue devolviendo 403 y no se presume acceso íntegro a la norma.

**Resultado y siguiente paso:** 2063/2063 destinos distintos y 2925/2925 ocurrencias inciertas del corte 67718a8 cuentan con contraste documental (2188 por evidencia anterior, 737 por contraste nuevo). No se ha detectado rotura confirmada en ese corte. No se convierte la corroboración documental en HTTP correcto ni se declara disponibilidad persistente. El siguiente paso de T-005 consiste en definir el criterio de cierre documental y el procedimiento de seguimiento independiente de disponibilidad externa: preservar los estados HTTP reales, contrastar los nuevos destinos y gestionar las roturas que lleguen a confirmarse. Después, emitir el acta de cierre documental con sus límites. No se modifica aquí el auditor, su criterio de salida, sus workflows ni los objetivos de las restantes prioridades; no se inicia ninguna prueba de ingeniería.

## T-005 — Contraste de incertidumbres externas, 26-12-2026

**Corte:** [382c125](https://github.com/DeRootty/maGNUx/commit/382c125dbeef4e9866454e4ada47d56a42724aa9), cierre T-014. El [grafo](https://github.com/DeRootty/maGNUx/actions/runs/51990912207) y el trabajo de integridad interna de la [auditoría publicada](https://github.com/DeRootty/maGNUx/actions/runs/51990912193) concluyeron con éxito. El trabajo HTTP registró 13.111 ocurrencias externas, 10.356 correctas y 2.755 inciertas, cero roturas confirmadas; 2.714 de las inciertas eran respuestas 429. Se recuperaron los 2.755 registros del log, equivalentes a 2.038 URLs distintas, en concordancia con el total publicado del trabajo. El artefacto original del corte tiene ID 17929315193 (SHA-256 del ZIP comunicado por Actions: `cd9866e67f34bcd528ec4ebf5ac77c1c55434d5eeafa6401d2d63ac05510b942`); no se confunde ese hash comunicado con una descarga local verificada.

| Disposición excluyente de cada incertidumbre del corte | Destinos distintos | Ocurrencias | Evidencia |
|---|---:|---:|---|
| Objeto fuente Git presente a revisión fija (no vista HTML) | 1418 | 1690 | [6.18.66](docs/notas/t005-linux-6.18.66-20261226.json) y [7.3.10](docs/notas/t005-linux-7.3.10-20261226.json) |
| Ruta presente en tarball original man-pages 6.20 (no vista cgit) | 557 | 976 | [Rutas y SHA-256](docs/notas/t005-man-pages-6.20-20261226.json) |
| Reintento individual HTTP 200 | 32 | 49 | [Registro del resto](docs/notas/t005-resto-20261226.json); ancla GCC atpack comprobada en HTML |
| Fuente alternativa o metadatos de editor corroborados, HTTP original sin resolver | 17 | 21 | [Registro del resto](docs/notas/t005-resto-20261226.json); se conserva la limitación de cada caso |
| Literal técnico que el renderizador interpretaba como URL | 14 | 19 | [Registro del resto](docs/notas/t005-resto-20261226.json); corrección de formato |
| **Total del corte contrastado** | **2038** | **2755** | **Ninguna ruta del conjunto técnico verificado falta en la fuente fijada; ninguna de las incertidumbres se omite del contraste.** |

**Método:** se deduplicaron las URLs exactas, conservando el número de ocurrencias. Para Linux se recuperó cada commit del repositorio gregkh/linux por SHA, se descendió por sus árboles Git (cada respuesta con `truncated=false`) y se verificó la existencia, nombre exacto, tipo blob, SHA y árbol padre para 1220 rutas de 6.18.66 y 198 de 7.3.10. No fue necesario descargar cada blob ni repetir miles de consultas a la interfaz HTML. Para man-pages se recuperó el [tarball original 6.20](https://www.kernel.org/pub/linux/docs/man-pages/man-pages-6.20.tar.xz), SHA-256 `180f0d16a2142dd9671760ac0afeadcc25e861f695eb420293e1206a87ca083f`, coincidente con el registrado en [fuentes](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/fuentes-man-pages.md). Se verificó cada ruta de las 557 y sus bytes en el tarball, conservando el SHA-256 individual. No se validó firma OpenPGP, igualdad byte a byte con la vista cgit ni disponibilidad de esta. Los 49 destinos no pertenecientes a los dos grupos técnicos ni a los literales se reintentaron individualmente: 32 HTTP 200 (49 ocurrencias); los otros 17 fueron contrastados mediante el editor, fuente equivalente o metadatos. Cuando solo se recuperó la ficha bibliográfica se declara y no se presume acceso íntegro al texto.

**Rectificaciones de navegación (sin cambio semántico):**

- Se corrigieron 27 autoconversiones de nombres de archivos, opciones y símbolos de código (19 de las ocurrencias inciertas más 8 previamente aceptadas por el auditor como HTTP correctas) mediante delimitación literal Markdown. No se desactiva el reconocimiento de URLs ni se ignoran enlaces verdaderos.
- [adjtimex(2)](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/adjtimex.md): se conserva en roff y nota la URL histórica BIPM; se enlaza a [metrología del tiempo](https://www.bipm.org/en/time-metrology), HTTP 200 y contenido oficial pertinente a TAI y UTC. La antigua URL no se pudo recuperar.
- [ISO C](docs/ISOC23.md): se enlaza a la ficha oficial ISO/IEC 9899:2024, identificador 82075, sin parámetro de seguimiento. La ficha se identificó por índice web del editor; la petición directa devolvió 403 incluso para la URL canónica. No se declara accesible la norma íntegra.
- [Práctica Linux vanilla con SysVinit](zalty/reingenieria/constitucion-userland/practicas/01-lenovo-vanilla-sysvinit.md) y [lectura SysVinit](zalty/reingenieria/constitucion-userland/practicas/02-sysvinit-a-xmetuped.md): el servidor slackware.nl no respondió de forma utilizable (503 en reintento). Se recuperó `inittab` de la misma ruta de Slackware64 15.0 a través de [mirrors.slackware.com](https://mirrors.slackware.com/slackware/slackware64-15.0/source/a/sysvinit-scripts/scripts/inittab), slackware.uk y mirrors.aliyun.com: tres respuestas de 2367 bytes idénticas, SHA-256 `14f5be3c5e2ea80fb0845ea461e1301227bc2284fcfc2f57d8ab0ca655c037c8`. Se utilizará el primer espejo en las dos prácticas vigentes; las dos referencias históricas en el cuaderno permanecen. No se pudo cotejar directamente el servidor original para afirmar igualdad con él, ni se afirma que el fichero esté instalado o se haya ejecutado.

**Disponibilidad versus fuente:** el contraste de las 2755 ocurrencias del corte está completo (100 % de clasificación, no 100 % de HTTP). Las vistas originales no revalidadas directamente, bloqueadas o de acceso restringido continúan indeterminadas como HTTP, aun cuando sus objetos y fuentes se hayan identificado. Los resultados son fechados y pueden variar por ubicación, cliente, autorización o tasa de peticiones. El auditor, su criterio de salida y sus workflows permanecen intactos; no se recalifica un 403/429 ni se ocultan incertidumbres para obtener un resultado verde. No se cambia el contenido original de Linux/GCC ni se inicia prueba de arranque. T-005 permanece abierta en la disponibilidad externa y seguimiento de esas vistas. Véase [NA-0084](docs/notas/notas-del-asistente.md#na-0084--t-005-contraste-de-incertidumbres-externas).

## AX-06 — Rectificación del grafo y referencias, 26-12-2026

**Base:** [ad1743dc](https://github.com/DeRootty/maGNUx/commit/ad1743dc3c80693dbf9a2004def67038aca17e38), cierre de AX-05. Se ejecutaron sin cambios los generadores y auditores versionados, con Python y las dependencias fijadas en los workflows. El clone completo permite resolver también las referencias Git históricas. Se mantienen los tres controles separados: grafo de navegación, integridad interna y disponibilidad externa HTTP.

| Comprobación | Base AX-05 | Tras regenerar (antes de incorporar esta memoria de seguimiento) |
|---|---:|---:|
| Markdown versionados y alcanzables desde raíz | 1080/1080 | 1080/1080 |
| Huérfanos | 0 | 0 |
| Retorno a raíz (incluida la raíz) | 1079 | 1079 |
| Sin retorno directo obligatorio a raíz | 739 | 0 |
| Sin retorno obligatorio al índice padre | 136 | 0 |
| Sin entrada desde índice padre | 125 | 0 |
| Relaciones dirigidas | 8259 | 10002 |
| Destinos internos correctos | 12383 | 14126 |
| Anclas internas correctas | 4685 | 4685 |
| Referencias Git correctas | 14440 | 14440 |
| Roturas / incertidumbres internas | 0 / 0 | 0 / 0 |

El único original exento de retorno en texto es [Funding Free Software](docs/laboratorios/gentoo/aula-gcc/manual/originales/Funding-Free-Software.md); se inspeccionó su blob intacto `bec1a5948580039500e97ad88715c1d47ac3d09b`. Conserva entrada desde su padre y catálogo. El generador exigía actualizar 746 documentos; `--apply` produjo esas 746 modificaciones de navegación, incluido `TREE.md`. Se verificó que, aparte de TREE y las dos correcciones de enlaces descritas abajo, el contenido anterior y posterior es idéntico al eliminar los bloques generados y normalizar únicamente el espacio terminal. No hubo bajas, altas ni renombres. Esta memoria de seguimiento añade sus propias referencias; los recuentos se contrastarán en la comprobación del corte publicado.

**HTTP:** la [ejecución sobre la base](https://github.com/DeRootty/maGNUx/actions/runs/51988241567) conservó 9886 ocurrencias HTTP correctas, dos roturas (404) y 3215 inciertas. No se declaran resueltas las incertidumbres de servidor, DNS, certificados o acceso sin una comprobación suficiente. Las dos referencias rotas de la base se sustituyeron por destinos localizados y contrastados, no por una supresión de información:

- [KernelPanicShut](docs/arquitectura/kernel-panic-shut.md): el acceso HTML `https://www.gnu.org/software/grub/manual/grub/html_node/Authentication-and-authorisation.html` devolvió 404. La [referencia oficial GNU GRUB, manual PDF](https://www.gnu.org/software/grub/manual/grub/grub.pdf) contiene el apartado de autenticación y autorización (19.1 en la edición 2.12 consultada). Se conserva la exigencia de fijar la versión para el ensayo; no se acredita un mecanismo de arranque.
- [capget(2)](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/capget.md): se conserva literalmente la URL histórica de man-pages (404) en el original y en una nota editorial; se utiliza el [espejo de libcap en Gitiles](https://kernel.googlesource.com/pub/scm/libs/libcap/libcap.git/), identificado como réplica del repositorio upstream que documenta el README de libcap 2.53. No se modifica la traducción semántica ni el original roff. El control de hashes del cotejo histórico sigue refiriéndose a su revisión identificada, no a una nueva certificación lingüística.

La rectificación previa de NA-0076 ya resolvió el ancla listns y las referencias a dos archivos ausentes en la revisión kernel base, como confirma la auditoría interna de esta base y la reducción de 404 de cuatro a dos. La auditoría estructural GCC local recorre 383/383 bloques, 0 incidencias y 0 candidatos en ambos sentidos de marcadores; no repite el cotejo bilingüe. El control externo futuro sigue abierto en T-005: no se acredita la disponibilidad universal de todos los destinos ni se ocultan fallos. [Nota AX-06](docs/notas/notas-del-asistente.md#na-0082--ax-06-navegación-integral-y-regresión-documental) y [política de navegación](docs/NAVIGATION.md).


## Pulido técnico — 6 de diciembre de 2026

Base examinada: [35395a42](https://github.com/DeRootty/maGNUx/commit/35395a42d7e9fb7fd8ab7d1f4b61876a46ad6ac7). La [auditoría del grafo](https://github.com/DeRootty/maGNUx/actions/runs/47669448875) detectó el árbol desactualizado y falta de retorno directo a la raíz en el artículo de testigos, aunque los 332 Markdown eran alcanzables y no había huérfanos. La [auditoría de enlaces](https://github.com/DeRootty/maGNUx/actions/runs/47669448876) no detectó roturas confirmadas; registró 279 ocurrencias HTTP inciertas, de las cuales 261 eran nombres de archivos interpretados como URLs por escapes literales de las comillas de código en `TREE.md`. Se rectifica el generador, no se excluye el árbol del auditor; se exige un bloque literal de código, catálogo completo y ausencia de HTTP espurio en la generación. Las otras 18 ocurrencias correspondían a respuestas HTTP 403 o 429 de servidores externos; deben conservarse y contrastarse, no declararse resueltas.

La comprobación técnica se separa de la disponibilidad externa y de la revisión intelectual. Los resultados del [grafo](https://github.com/DeRootty/maGNUx/actions/workflows/document-graph.yml), [enlaces](https://github.com/DeRootty/maGNUx/actions/workflows/navigation-audit.yml) y [corpus GCC](https://github.com/DeRootty/maGNUx/actions/workflows/gcc-corpus-audit.yml) se consultan por revisión. Los trabajos de navegación interna no dependen de la disponibilidad HTTP; los errores confirmados y las incertidumbres externas permanecen visibles en su control independiente. No se acredita la implementación de Zalty OS, el funcionamiento de los prototipos ni la fidelidad conceptual/lingüística por superar las pruebas documentales. No se alteran los postulados o los testimonios de autor.


**Resultado de la revisión:** [ejecución 47679055848](https://github.com/DeRootty/maGNUx/actions/runs/47679055848), éxito. 332/332 Markdown alcanzables, cero huérfanos, 3045 relaciones dirigidas, 331 retornos contando la raíz (excepción invariante protegida); segunda generación sin cambios. Inventario de 461 rutas (379 archivos y 82 directorios), bloque literal comprobado y catálogo completo. Auditor interno: 26677 ocurrencias analizadas, 3967 destinos internos, 589 anclas, 14170 referencias Git, 5 esquemas mailto sintácticamente válidos; cero roturas o incertidumbres internas. 7946 ocurrencias HTTP omitidas en esa prueba, pendientes del control externo separado. Las cifras corresponden a la rama de revisión y pueden variar con las referencias adicionales de este informe.

## Auditoría reproducible — 2 de diciembre de 2026

Se incorpora el [verificador de navegación](scripts/audit-navigation.py) y su [workflow de GitHub Actions](.github/workflows/navigation-audit.yml). El inventario previo al cambio contiene 229 documentos Markdown. Esta prueba amplía la revisión de rutas con análisis de Markdown y HTML, enlaces por referencia, anclas y solicitudes HTTP a destinos externos. La evidencia de ejecución y su alcance se consultan en [Actions](https://github.com/DeRootty/maGNUx/actions/workflows/navigation-audit.yml), en los logs y el artefacto JSON de cada ejecución. La incorporación de la herramienta por sí sola no acredita resultados ni cobertura funcional del navegador. Se conservan las incertidumbres (bloqueos HTTP, anclas dinámicas, formatos no comprobables) y no se modifican automáticamente los destinos. La ejecución de la auditoría anterior y las correcciones se conservan debajo.

## Actualización — 2 de diciembre de 2026

Auditoría de navegación contra el árbol completo de master en el corte `45e29316ea4f8684b287b67a8ebdcd892c2a9410`. Se revisaron los índices principales, documentos recientes de Zalty, índices de arquitectura, identidad, manifiesto, laboratorios, GCC y una muestra de documentación técnica. Se localizaron 14 enlaces relativos a `docs/research00.md`, ausente tras la refundición documental, repartidos en siete archivos de `docs/init_pid1/` y `docs/kernel/`. Se redirigieron a `docs/arquitectura/06-capas-posix.md`, destino de absorción identificado en `docs/legacy/README.md`. Se añadieron enlaces recíprocos de referencia entre la arquitectura POSIX, los índices técnicos y la reingeniería de Zalty. Se comprobó una muestra de anclas internas. El alcance es parcial: no se auditaron todos los 229 Markdown ni todas las URLs externas, referencias históricas, anclas o el sitio web externo. No se modifican postulados ni código.

## Actualización — 29 de noviembre de 2026

Se inspeccionaron 48 archivos Markdown (portadas principales, manual GCC y notas, manifiesto, arquitectura e identidad), con 656 enlaces relativos a archivos o directorios comprobados contra el árbol completo de master en el corte f3db467. No se detectaron destinos inexistentes en la muestra; no se verificaron todas las anclas, URLs externas ni el conjunto de 206 archivos Markdown. Se actualizaron puntos de continuación históricos de las secciones 3.4–3.8 y 3.14, así como las portadas y el árbol. Véase [auditoría de publicación y ramas](docs/gestion-ramas.md). La comprobación no valida fidelidad de traducción ni implementación.

## Revisión histórica PR #47

Se revisó el PR de refundición documental `docs/nav-final-candidate` contra `master`.

## Incidencias encontradas y corregidas

| Incidencia | Estado |
|---|---|
| `docs/README.md` enlazaba `init_ID` como si estuviera dentro de `docs/`; el archivo real está en la raíz como `initID.MD`. | Corregido a `../initID.MD`. |
| `docs/arquitectura/README.md` enlazaba `initID.MD` con ruta incorrecta. | Corregido a `../../initID.MD`. |
| `docs/manifesto/README.md` enlazaba `notasAut.md`, archivo no presente en la rama. | Retirado de la navegación. |
| `docs/legacy/README.md` mencionaba `notasAut.md`, archivo no presente en la rama. | Retirado del mapa. |
| `docs/README.md` enlazaba `tinetsys.md`, archivo no presente en la rama. | Retirado de la navegación principal. |

## Cambio de criterio posterior

Tras la revisión inicial, se cambió el criterio de integración:

```text
antes: documentos nuevos + corpus antiguo como desarrollo profundo enlazado
ahora: documentos nuevos como lectura única + corpus antiguo absorbido conceptualmente
```

Por tanto, los índices principales ya no deben empujar al lector hacia documentos duplicados como ruta alternativa. Los documentos históricos pueden permanecer durante la transición, pero la lectura recomendada debe pasar por los documentos nuevos.

## Absorción profunda ya realizada

### Bloque manifiesto

| Documento nuevo | Conceptos absorbidos |
|---|---|
| `docs/manifesto/01-manifiesto.md` | GNU/GPL, Linux como giro tangencial a Unix, control/operación, identidad estructural, droide/dron, IA sistémica y KSIA Plasma como horizonte subordinado. |
| `docs/manifesto/02-hipotesis-central.md` | Soberanía sistémica, entidades sistematizadas, contrato OS, metadistribución de paso, continuidad Unix y legitimidad del arranque. |

### Bloque propuesta técnica

| Documento nuevo | Conceptos absorbidos |
|---|---|
| `docs/propuesta-tecnica/00-resumen-ejecutivo.md` | Alcance evaluable del prototipo, componentes mínimos, entregables, fuera de alcance, criterios de aceptación y hoja de ruta. |
| `docs/propuesta-tecnica/01-xgnuped-spec.md` | HostID/xGNUpeD como contrato técnico: estructuras C, fuentes de datos, salida TOML, interfaz mínima, códigos de retorno e integración con Dernel. |
| `docs/propuesta-tecnica/02-dernel-spec.md` | Dernel como contrato técnico de licencia operativa: política, modos, estructuras, decisiones, reportes TOML y criterios de aceptación/rechazo. |

### Bloque identidad

| Documento nuevo | Conceptos absorbidos |
|---|---|
| `docs/identidad/07-xgnuped.md` | xGNUpeD, identidad distributiva, asociativa, conmutativa y comunicativa. |
| `docs/identidad/08-trilobytes.md` | Trilobytes, Logon, Login, legitimación orgánica y coherencia de sesión. |
| `docs/identidad/09-dernel.md` | Dernel, ZaltID, licencia operativa, contrato operativo y relación con systemd. |
| `docs/identidad/10-host-guest.md` | Host, Guest, VMKZ, VMDZ, bypass y plano delegado. |
| `docs/identidad/11-root-dominios.md` | hroot, croot, droot, admin, init_ID, contrato administrativo y dominios de autoridad. |

### Bloque arquitectura

| Documento nuevo | Conceptos absorbidos |
|---|---|
| `docs/arquitectura/03-estratos.md` | ROOT, COMM, ADMIN, control/operación y dominios estructurales. |
| `docs/arquitectura/04-inicio-sistema.md` | Arranque temprano, protosistema raíz, initramfs, seL4, Hurd e init_ID. |
| `docs/arquitectura/05-bus-arranque.md` | Kommu, identidad comunicativa, `/boot/metal`, `/run/maGNUx`, nodos técnicos/semióticos y hardware futuro. |
| `docs/arquitectura/06-capas-posix.md` | Linux como kernel modelo, carga del kernel, POSIX, init tradicionales, systemd, OpenRC, runit, dinit, sysVinit y hacks al kernel. |

## Pendientes históricos del PR #47 (no constituyen el estado vigente)

1. absorber en profundidad el bloque `filosofia/`;
2. decidir si los documentos históricos absorbidos se conservan sin enlazar, se mueven a archivo o se eliminan;
3. validar automáticamente todos los enlaces Markdown;
4. revisar que la descripción del PR refleje el nuevo criterio de absorción, no solo integración.