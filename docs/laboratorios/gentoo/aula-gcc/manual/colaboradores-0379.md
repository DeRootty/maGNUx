# Colaboradores de GCC — bloque 0379

> [Colaboradores](colaboradores.md) · [Anterior](colaboradores-0378.md) · [Siguiente](colaboradores-0380-0381.md) · [Original](originales/contrib.texi)

**Fuente:** `gcc/doc/contrib.texi`, líneas 715–1073; blob `6594fe78d2cbfe7619e09c2ef65ad4faf1d77221`. Copyright © 1988–2026 Free Software Foundation, Inc. Traducción asistida de estudio, GFDL 1.3 o posterior; revisión humana y cotejo HTML pendientes. [Edición y licencia](00-edicion-y-licencia.md).

- Jason Molenda, por su gran ayuda en cuidar y mantener todos los servicios de la máquina `gcc.gnu.org` (antes `egcs.cygnus.com`): correo, web, FTP, etc., etc. Hacer todo este trabajo en papeles sueltos y en el dorso de sobres habría sido… difícil.
- Catherine Moore, por corregir diversos problemas difíciles que le hemos enviado, incluido el error de haifa que estaba causando fallos en los kernels Linux de Alpha y PowerPC.
- Mike Moreton, por sus diversos parches Java.
- David Mosberger-Tang, por diversas mejoras de Alpha y la adaptación inicial a IA-64.
- Stephen Moshier aportó el emulador de coma flotante que ayuda a la compilación cruzada y permite admitir números de coma flotante de más de 64 bits, y el soporte ISO C99.
- Bill Moyer, por su trabajo entre bastidores en diversas cuestiones.
- Philippe De Muyter, por su trabajo en la adaptación m68k.
- Joseph S. Myers, por su trabajo en PDP-11, la comprobación de formatos y el soporte ISO C99, y su insistencia continua en la documentación y sus contribuciones a ella.
- Nathan Myers, por su trabajo en libstdc++-v3: arquitectura y autoría durante las tres primeras instantáneas, incluida la implementación de la infraestructura de localización, string, cabeceras C de sombra y la documentación inicial del proyecto (DESIGN, CHECKLIST, etc.). Posteriormente, más trabajo en string seguro para múltiples hilos y las cabeceras de sombra.
- Felix Natter, por documentación sobre la adaptación de libstdc++.
- Nathanael Nerode, por limpiar el proceso de configuración y construcción.
- NeXT, Inc., donó el frontal que admite el lenguaje Objective-C.
- Hans-Peter Nilsson, por las adaptaciones CRIS y MMIX, las mejoras de la configuración del motor de búsqueda, diversas correcciones documentales y otras pequeñas correcciones.
- Geoff Noer, por conseguir que funcionaran las construcciones nativas de cygwin.
- Vegard Nossum, por ejecutar pruebas automatizadas de regresión de GCC e informar de numerosos errores.
- Diego Novillo, por su trabajo en Tree SSA, OpenMP, páginas web de seguimiento del rendimiento SPEC, tuplas GIMPLE y diversas correcciones.
- David O'Brien, por las adaptaciones FreeBSD/alpha, FreeBSD/AMD x86-64, FreeBSD/ARM, FreeBSD/PowerPC y FreeBSD/SPARC64 y las mejoras de infraestructura relacionadas.
- Alexandre Oliva, por diversas mejoras de infraestructura de construcción, scripts y un extraordinario trabajo de pruebas, incluido mantener bajo control los problemas de libtool.
- Stefan Olsson, por su trabajo en mt_alloc.
- Melissa O'Neill, por diversas correcciones de NeXT.
- Rainer Orth, por diversos trabajos MIPS, incluidas mejoras del soporte de la ABI o32 en GCC y del soporte MIPS en dejagnu, limpiezas de configuración y adaptaciones Java, y mantener IRIX, Solaris 2 y Tru64 UNIX.
- Patrick Palka, por sus contribuciones a la biblioteca y al frontal C++.
- Steven Pemberton, por contribuir `enquire`, que permitía a GCC determinar diversas propiedades de la unidad de coma flotante y generar `float.h` en versiones antiguas de GCC.
- Hartmut Penner, por su trabajo en la adaptación s390.
- Paul Petersen escribió la descripción de máquina del Alliant FX/8.
- Alexandre Petit-Bianco, por implementar gran parte del compilador Java y mantener Java de forma continuada.
- Matthias Pfaller, por importantes mejoras de la adaptación NS32k.
- Gerald Pfeifer, por su dirección mediante el comité directivo, señalar numerosos problemas que debemos resolver, mantener las páginas web y ocuparse del mantenimiento de la documentación en general.
- Marek Polacek, por su trabajo en el frontal C, los sanitizadores y las correcciones generales.
- Andrew Pinski, por tramitar decenas de informes de errores, mantener las bibliotecas de ejecución Objective-C y numerosas optimizaciones escalares.
- Ovidiu Predescu, por su trabajo en el frontal y las bibliotecas de ejecución Objective-C.
- Jerry Quinn, por importantes mejoras del rendimiento de la E/S con formato de C++.
- Ken Raeburn, por diversas mejoras de checker, adaptaciones MIPS y limpiezas del compilador.
- Rolf W. Rasmussen, por trabajar en AWT.
- David Reese, de Sun Microsystems, contribuyó a la adaptación de Solaris a PowerPC.
- John Regehr, por ejecutar pruebas automatizadas de regresión de GCC e informar de numerosos errores.
- Volker Reichelt, por ejecutar pruebas automatizadas de regresión de GCC, informar de numerosos errores y seguir los informes de problemas.
- Joern Rennecke, por mantener la adaptación sh, trabajar en loop, regmove y reload y desarrollar y mantener la adaptación Epiphany.
- Loren J. Rittle, por mejoras de libstdc++-v3, incluida la adaptación FreeBSD, correcciones de hilos, cambios de configuración relativos a hilos, documentación fundamental sobre hilos y soluciones de problemas de E/S realmente complicados, además de mantener GCC operativo en FreeBSD y realizar pruebas continuas.
- Craig Rodrigues, por tramitar multitud de informes de errores.
- Ola Rönnerup, por su trabajo en mt_alloc.
- Gavin Romig-Koch, por mucho trabajo MIPS entre bastidores.
- David Ronis inspiró y animó a Craig a reescribir la documentación de G77 en formato Texinfo al aportar una primera versión de la traducción del antiguo archivo `g77-0.5.16/f/DOC`.
- Ken Rose, por correcciones del código de relleno de ranuras de retardo de GCC.
- Ira Rosen, por sus contribuciones al vectorizador automático.
- Paul Rubin escribió la mayor parte del preprocesador.
- Pétur Runólfsson, por importantes mejoras del rendimiento de la E/S con formato C++ y el soporte de archivos grandes en filebuf de C++.
- Chip Salzenberg, por parches y mejoras de libstdc++ en localizaciones, traits, Makefiles, libio, trabajos en libtool y soporte de «long long».
- Juha Sarlin, por mejoras del generador de código H8.
- Greg Satz ayudó a hacer funcionar GCC en HP-UX para la serie 9000 300.
- Roger Sayle, por mejoras del plegado de constantes y los optimizadores RTL de GCC y por corregir numerosos errores.
- Bradley Schatz, por su trabajo en las preguntas frecuentes de GCJ.
- Peter Schauer escribió el código que permite depurar en Alpha.
- William Schelter realizó la mayor parte del trabajo de soporte del Intel 80386.
- Tobias Schlüter, por su trabajo en GNU Fortran.
- Bernd Schmidt, por diversas mejoras de generación de código y mucho trabajo en la pasada reload, ejercer como responsable de la versión GCC 2.95.3 y su trabajo en las adaptaciones Blackfin y C6X.
- Peter Schmid, por las pruebas constantes de libstdc++ —especialmente de aplicaciones, yendo mucho más allá de lo solicitado por los criterios de publicación— y retoques de sus cabeceras.
- Jason Schroeder, por parches de jcf-dump.
- Andreas Schwab, por su trabajo en la adaptación m68k.
- Lars Segerlund, por su trabajo en GNU Fortran.
- Dodji Seketeli, por numerosas correcciones de C++ y mejoras de información de depuración.
- Tim Shen, por un importante trabajo en `<regex>`.
- Joel Sherrill, por su dirección mediante el comité directivo, contribuciones a RTEMS y pruebas de RTEMS.
- Nathan Sidwell, por numerosas correcciones y mejoras de C++.
- Jeffrey Siegal, por ayudar a RMS con el diseño original de GCC, parte del código que maneja el árbol de análisis sintáctico y las estructuras de datos RTL, el plegado de constantes y ayudar con las adaptaciones originales VAX y m68k.
- Kenny Simpson, por impulsar correcciones de libstdc++ a partir de informes de defectos del LWG (manteniendo así GCC al día con las actualizaciones de ISO).
- Franz Sirl, por su trabajo continuado para estabilizar la adaptación PPC para GNU/Linux.
- Andrey Slepuhin, por diversos trabajos AIX.
- Trevor Smigiel, por contribuir la adaptación SPU.
- Christopher Smith hizo la adaptación para máquinas Convex.
- Danny Smith, por sus grandes esfuerzos en las adaptaciones Mingw (y Cygwin). Se retiró del mantenimiento de GCC en agosto de 2010 tras formar a dos nuevos mantenedores para el puesto.
- Randy Smith terminó el soporte Sun FPA.
- Ed Smith-Rowland, por su trabajo continuo en libstdc++-v3, funciones especiales, `<random>` y diversas mejoras de características C++11.
- Scott Snyder, por correcciones de queue, iterator, istream y string y entradas de la batería de pruebas libstdc++. También por aportar el parche de G77 que añadió soporte rudimentario de `INTEGER*1`, `INTEGER*2` y `LOGICAL*1`.
- Zdenek Sojka, por ejecutar pruebas automatizadas de regresión de GCC e informar de numerosos errores.
- Arseny Solokha, por ejecutar pruebas automatizadas de regresión de GCC e informar de numerosos errores.
- Jayant Sonar, por contribuir la adaptación CR16.
- Brad Spencer, por contribuciones a la técnica GLIBCPP_FORCE_NEW.
- Richard Stallman, por escribir el GCC original e iniciar el proyecto GNU.
- Jan Stein, de Chalmers Computer Society, proporcionó soporte para Genix y parte de la descripción de máquina 32000.
- Gerhard Steinmetz, por ejecutar pruebas automatizadas de regresión de GCC e informar de numerosos errores.
- Nigel Stephens, por diversas correcciones y mejoras relativas a mips16.
- Jonathan Stone escribió la descripción de máquina del ordenador Pyramid.
- Graham Stott, por diversas mejoras de infraestructura.
- John Stracke, por sus correcciones del protocolo HTTP de Java.
- Mike Stump, por su adaptación Elxsi, contribuciones G++ a lo largo de los años y, más recientemente, contribuciones vxworks.
- Jeff Sturm, por ayudar a portar Java, correcciones y ánimos.
- Zhendong Su, por ejecutar pruebas automatizadas de regresión de GCC e informar de numerosos errores.
- Chengnian Sun, por ejecutar pruebas automatizadas de regresión de GCC e informar de numerosos errores.
- Shigeya Suzuki, por sus correcciones para las plataformas bsdi.
- Ian Lance Taylor, por el frontal Go, el soporte inicial de mips16 y mips64, trabajos generales de configuración, fixincludes, etc.
- Holger Teutsch proporcionó soporte para la CPU Clipper.
- Gary Thomas, por su trabajo continuado para hacer funcionar PPC en GNU/Linux.
- Paul Thomas, por contribuciones a GNU Fortran.
- Philipp Thomas, por diversas correcciones de errores por todo el compilador.
- Jason Thorpe, por el soporte de hilos en libstdc++ sobre NetBSD.
- Kresten Krab Thorup escribió el soporte de ejecución del lenguaje Objective-C y el fantástico intérprete de bytecode Java.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
