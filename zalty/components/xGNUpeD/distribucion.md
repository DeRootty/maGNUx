# xGNUpeD — motor distributivo y equivalencias de APT

> [xGNUpeD](README.md) · [Superficies](superficies/README.md) · [Manifiesto Zalty](../../MANIFESTO.md) · [Zalackware](../../zalackware/README.md)

**Rectificación constitutiva, 05-12-2026:** la propuesta inicial adscribía el núcleo equivalente a APT a COMM. El autor ha identificado después [Zortage — xuped 02](../xMETUpeD/zortage/README.md) como servicio común de origen ROOT, primer consumidor de los contratos de xMETUpeD. Esta página conserva el estudio de la competencia distributiva propia de COMM en R2, que consume Zortage bajo su contrato. No es una reimplementación de APT ni una decisión de usar DEB.

**D:** [apt(8), Debian Bookworm](https://manpages.debian.org/bookworm/apt/apt.8.en.html) distingue actualización de información de paquetes, actualización de instalados, búsqueda, instalación y eliminación. La sincronización de índices no instala por sí misma paquetes. La política y la verificación criptográfica tienen funciones diferentes.

| Función | Responsable candidato | Límite |
|---|---|---|
| Descubrir y sincronizar metadatos | Zortage, contexto COMM | fuentes previamente admitidas |
| Validar autenticidad, frescura e integridad | Zortage y capacidades criptográficas según contexto | anclajes de confianza gobernados; verificar antes de publicar catálogo |
| Consultar, resolver y elaborar plan | Zortage, contexto COMM | no autoriza cambios |
| Fijar repositorios, políticas y autorizaciones | Autoridad competente por contrato; ADMIN en su ámbito | no sustituye la resolución técnica ni gobierna unilateralmente otros estratos |
| Descargar y ejecutar plan autorizado | Zortage, contexto COMM | operaciones materiales legítimas, ámbito de escritura definido |
| Recursos, credenciales, archivos y procesos | ROOT | no decide versiones o procedencias por el solo hecho de ejecutar |
| Presentación, solicitudes y estado | Trilobytes | no implica delegación por mostrar |

Se distinguen catálogo disponible, estado instalado y plan de transformación. No se sobrescribe el catálogo activo si falla su validación. Los scripts de paquetes pueden ejecutar acciones privilegiadas; no se consideran datos inocuos ni se ejecutan sin autorización y ensayo. El mecanismo de recuperación debe acreditarse (no prometer atomicidad/rollback universal).

## R2 debe arrancar sin R3

Se propone una política inicial declarada, limitada y versionada, establecida durante la constitución del sistema y comprobada por las competencias existentes. No es Dernel implícito, ni una delegación ADMIN ficticia. Antes de R3: consulta/sincronización en solo lectura primero; cambios únicamente bajo el procedimiento de laboratorio autorizado, con raíz aislada. R3 podrá administrar la política sin convertirse en requisito circular de arranque de guped 01.

## Adaptadores, no mezcla indiscriminada

Prioridad: estudiar pkgtools/slackpkg de Slackware y Portage/emerge de Gentoo; APT/dpkg y pacman/libalpm son referencias comparativas. No instalar dos gestores sobre archivos críticos comunes sin propiedad y recuperación demostradas. Conmutación entre identidades permanece inactiva en identidad única. No se promete soporte ni adhesión de terceros.

## Fases de prueba propuestas

| ID | Ensayo | Evidencia esperada |
|---|---|---|
| COMM-P01 | catálogo local y remoto de prueba; firma/hash incorrectos, versión anterior, interrupción | catálogo anterior conservado, rechazo registrado |
| COMM-P02 | inventario de paquetes Slackware y recetas Portage en solo lectura | procedencia, versión, ABI, dependencias, archivos |
| COMM-P03 | plan sin ejecutar, conflicto de archivo o dependencia | explicación y rechazo reproducibles |
| COMM-P04 | instalación en imagen/raíz desechable, fallo controlado | cambios, propiedad y recuperación comprobada |
| COMM-P05 | guped 01 sin Dernel, después incorporación de políticas ADMIN | ausencia de circularidad y límites verificados |

Go es candidato preferente de estudio para servicios locales/remotos; no se decide lenguaje ni protocolo. [Cadenas de herramientas](../../../docs/lenguajes/README.md), [fichas](../../../docs/relaciones/ficha.md). **E:** pendiente.

[Repositorios por estratos](../xMETUpeD/zortage/repositorios.md) · [Capa criptográfica COMM](zryptage/README.md). Los ensayos COMM-P01 a P05 se conservan como pruebas del perfil COMM del motor común, no como prueba de propiedad exclusiva del mecanismo.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->
