# Colaboradores de GCC — bloques 0380 y 0381

> [Colaboradores](colaboradores.md) · [Anterior](colaboradores-0379.md) · [Original](originales/contrib.texi)

**Fuente:** `gcc/doc/contrib.texi`, líneas 1074–1800; blob `6594fe78d2cbfe7619e09c2ef65ad4faf1d77221`. Copyright © 1988–2026 Free Software Foundation, Inc. Traducción asistida de estudio, GFDL 1.3 o posterior; revisión humana y cotejo HTML pendientes. [Edición y licencia](00-edicion-y-licencia.md).

## Bloque 0380

- Michael Tiemann, por diversas correcciones, el primer planificador de instrucciones, el soporte inicial C++, integración de funciones, descripciones de máquina NS32k, SPARC y M88k y planificación de ranuras de retardo.
- Andreas Tobler, por su trabajo al portar libgcj a Darwin.
- Teemu Torma, por el soporte del tratamiento de excepciones seguro para hilos.
- Leonard Tower escribió partes del analizador sintáctico, el generador RTL y las definiciones RTL, y de la descripción de máquina VAX.
- Daniel Towner y Hariharan Sandanagobalane contribuyeron y mantienen la adaptación picoChip.
- Tom Tromey, por el soporte de internacionalización, sus muchas contribuciones Java y el mantenimiento de libgcj.
- Lassi Tuura, por las mejoras de config.guess para determinar los tipos de procesadores HP.
- Petter Urkedal, por correcciones de CXXFLAGS, matemáticas y algoritmos de libstdc++.
- Andy Vaught, por el diseño e implementación inicial del frontal GNU Fortran.
- Brent Verner, por trabajar con los archivos cshadow de libstdc++ y sus pasos de configuración asociados.
- Todd Vierling, por contribuciones a las adaptaciones NetBSD.
- Andrew Waterman, por contribuir la adaptación RISC-V y mantenerla.
- Jonathan Wakely, por contribuir a libstdc++ y mantenerla.
- Dean Wakerley, por convertir la documentación de instalación de HTML a Texinfo a tiempo para GCC 3.0.
- Krister Walfridsson, por diversas correcciones.
- Feng Wang, por contribuciones a GNU Fortran.
- Stephen M. Webb, por el tiempo y esfuerzo dedicados a hacer funcionar los archivos de sombra de libstdc++ con las difíciles cabeceras Solaris 8+ y a impulsar el árbol de cabeceras en tiempo de construcción. También por iniciar y dirigir el esfuerzo `<regex>`.
- John Wehle, por diversas mejoras del generador de código x86, las mejoras de infraestructura relacionadas que facilitan esa generación, propagación de rangos de valores y otros trabajos, y la adaptación WE32k.
- Ulrich Weigand, por su trabajo en la adaptación s390.
- Janus Weil, por contribuciones a GNU Fortran.
- Zack Weinberg, por un importante trabajo en cpplib y diversas otras correcciones.
- Matt Welsh, por ayudar con el soporte de Linux Threads en GCJ.
- Urban Widmark, por ayudar a corregir `java.io`.
- Mark Wielaard, por nuevo código de la biblioteca Java y su trabajo de integración con Classpath.
- Dale Wiles ayudó a portar GCC a Tahoe.
- Bob Wilson, de Tensilica, Inc., por la adaptación Xtensa.
- Jim Wilson, por su dirección mediante el comité directivo, abordar problemas difíciles en distintos lugares en los que nadie más quería trabajar, reducción de fuerza y otras optimizaciones de bucles.
- Paul Woegerer y Tal Agmon, por la adaptación CRX.
- Carlo Wood, por diversas correcciones.
- Tom Wood, por su trabajo en la adaptación m88k.
- Chung-Ju Wu, por su trabajo en la adaptación Andes NDS32.
- Canqun Yang, por su trabajo en GNU Fortran.
- Masanobu Yuhara, de Fujitsu Laboratories, implementó la descripción de máquina de la arquitectura Tron (específicamente Gmicro).
- Kevin Zachmann ayudó a portar GCC a Tahoe.
- Ayal Zaks, por la planificación modular Swing (SMS).
- Qirun Zhang, por ejecutar pruebas automatizadas de regresión de GCC e informar de numerosos errores.
- Xiaoqiang Zhang, por su trabajo en GNU Fortran.
- Gilles Zunino, por ayudar a portar Java a Irix.

Se reconoce a las siguientes personas por sus contribuciones a GNAT, el frontal Ada de GCC:

- Bernard Banner
- Romain Berrendonner
- Geert Bosch
- Emmanuel Briot
- Joel Brobecker
- Ben Brosgol
- Vincent Celier
- Arnaud Charlet
- Chien Chieng
- Cyrille Comar
- Cyrille Crozes
- Robert Dewar
- Gary Dismukes
- Robert Duff
- Ed Falis
- Ramon Fernandez
- Sam Figueroa
- Vasiliy Fofanov
- Michael Friess
- Franco Gasperoni
- Ted Giering
- Matthew Gingell
- Laurent Guerby
- Jerome Guitton
- Olivier Hainque
- Jerome Hugues
- Hristian Kirtchev
- Jerome Lambourg
- Bruno Leclerc
- Albert Lee
- Sean McNeil
- Javier Miranda
- Laurent Nana
- Pascal Obry
- Dong-Ik Oh
- Laurent Pautet
- Brett Porter
- Thomas Quinot
- Nicolas Roche
- Pat Rogers
- Jose Ruiz
- Douglas Rupp
- Sergey Rybin
- Gail Schenker
- Ed Schonberg
- Nicolas Setton
- Samuel Tardieu

Se reconoce a las siguientes personas por sus contribuciones de nuevas características, informes de errores, pruebas e integración de classpath/libgcj para la versión 4.1 de GCC:

- Lillian Angel, por implementar `JTree` y numerosas adiciones y correcciones de Free Swing.
- Wolfgang Baer, por correcciones de `GapContent`.
- Anthony Balkissoon, por `JList`, actualizaciones de Free Swing 1.5 y correcciones de eventos del ratón, mucho trabajo de Free Swing incluida la edición de `JTable`.
- Stuart Ballard, por correcciones de constantes RMI.
- Goffredo Baroncelli, por correcciones de `HTTPURLConnection`.
- Gary Benson, por correcciones de `MessageFormat`.
- Daniel Bonniot, por correcciones de `Serialization`.
- Chris Burdess, por muchas correcciones de gnu.xml y del protocolo http, y soporte de `StAX` y `DOM xml:id`.
- Ka-Hing Cheung, por correcciones de `TreePath` y `TreeSelection`.
- Archie Cobbs, por correcciones de construcción, actualizaciones de la interfaz VM y de `URLClassLoader`.
- Kelley Cook, por correcciones de construcción.
- Martin Cordova, por sugerencias para mejorar `SocketTimeoutException`.
- David Daney, por correcciones de `BitSet`, reescritura y mejoras de `HttpURLConnection`.
- Thomas Fitzsimmons, por numerosas mejoras del soporte gtk+ AWT y Cairo 2D. Muchas adiciones a la infraestructura imageio y numerosas correcciones de AWT y Free Swing.
- Jeroen Frijters, por limpiezas de `ClassLoader` y nio, correcciones de serialización, mejor soporte de `Proxy`, correcciones e integración de IKVM.
- Santiago Gala, por correcciones de `AccessControlContext`.
- Nicolas Geoffray, por mejoras de `VMClassLoader` y `AccessController`.
- David Gilbert, por el soporte de iconos y plaf `basic` y `metal` y mucha documentación, muchas adiciones de Free Swing y del tema metal. Implementación de `MetalIconFactory`.
- Anthony Green, por la infraestructura `MIDI` y los proveedores `ALSA` y `DSSI`.
- Andrew Haley, por correcciones de `Serialization` y `URLClassLoader` y acelerar la construcción de gcj.
- Kim Ho, por implementar `JFileChooser`.
- Andrew John Hughes, por correcciones de `Locale` y red, actualizaciones de URI RFC2986, correcciones de `Serialization`, soporte XML de `Properties`, trabajo en la rama de genéricos y actualización de la guía VMIntegration.
- Bastiaan Huisman, por correcciones de `TimeZone`.
- Andreas Jaeger, por actualizaciones de mprec.
- Paul Jenner, por mejorar el soporte de `-Werror`.
- Ito Kazumitsu, por implementar y actualizar `NetworkInterface`.
- Roman Kennke, por `BoxLayout`, `GrayFilter` y `SplitPane`, además de correcciones por todas partes. Mucho trabajo en Free Swing, incluido texto con estilos.
- Simon Kitching, por limpiezas de `String` y sugerencias de optimización.
- Michael Koch, por correcciones de configuración, actualizaciones de `Locale`, correcciones de errores y de construcción.
- Guilhem Lavaux, por correcciones de configuración, hilos y canales e integración de Kaffe. Actualizaciones de `Pointer` nativo de JCL. Correcciones de Logger.
- David Lichteblau, por limpiezas de referencias globales y locales de la biblioteca de soporte JCL.
- Aaron Luchko, por actualizaciones de JDWP y correcciones documentales.
- Ziga Mahkovec, por actualizar `Graphics2D` a Cairo 0.5 y nuevas características de expresiones regulares.
- Sven de Marothy, por soporte BMP de imageio, correcciones de CSS y `TextLayout`. Reescritura de `GtkImage`, correcciones de 2D, awt, Free Swing y fecha/hora e implementación de los peers Qt4.
- Casey Marshall, por correcciones de algoritmos criptográficos, bloqueo de `FileChannel`, implementaciones de `SystemLogger` y rotación de `FileHandler`, soporte NIO `FileChannel.map`, actualizaciones de seguridad y políticas.
- Bryce McKinlay, por su trabajo en RMI.
- Audrius Meskauskas, por mucho trabajo en Free Corba, RMI y HTML, además de pruebas y documentación.
- Kalle Olavi Niemitalo, por correcciones de construcción.
- Rainer Orth, por correcciones de construcción.
- Andrew Overholt, por correcciones del bloqueo de `File`.
- Ingo Proetel, por actualizaciones de `Image`, `Logger` y `URLClassLoader`.
- Olga Rodimina, por implementar `MenuSelectionManager`.
- Jan Roehrich, por correcciones de `BasicTreeUI` y `JTree`.
- Julian Scheid, por actualizaciones documentales y soporte gjdoc.
- Christian Schlichtherle, por correcciones y limpiezas de zip.
- Robert Schuster, por actualizaciones documentales y correcciones de beans, enumeraciones de `TreeNode` y `ActionCommand` y diversas correcciones, XML y URL, correcciones de AWT y Free Swing.
- Keith Seitz, por mucho trabajo JDWP.
- Christian Thalinger, por limpiezas de 64 bits, correcciones de configuración e interfaz VM e integración de `CACAO`, actualizaciones de `fdlibm`.
- Gael Thomas, por sugerencias para el soporte de paquetes de arranque de `VMClassLoader`.
- Andreas Tobler, por pruebas y correcciones de Darwin y Solaris, soporte `Qt4` para Darwin/macOS, soporte de `Graphics2D`, actualizaciones de `gtk+`.
- Dalibor Topic, por mejorar el soporte `DEBUG`, limpiezas de construcción e integración de Kaffe. Infraestructura de construcción `Qt4`, actualizaciones de `SHA1PRNG` y `GdkPixbugDecoder`.
- Tom Tromey, por la integración de Eclipse, trabajo en genéricos, muchas correcciones e integración de gcj, incluida la coordinación de The Big Merge.
- Mark Wielaard, por correcciones, empaquetado y gestión de versiones, implementación de `Clipboard`, interrupciones de llamadas al sistema y tiempos de espera de red y correcciones de `GdkPixpufDecoder`.

Además de los anteriores, todos los cuales también aportaron tiempo y energía a probar GCC, deseamos agradecer a los siguientes sus contribuciones a las pruebas:

- Michael Abd-El-Malek
- Thomas Arend
- Bonzo Armstrong
- Steven Ashe
- Chris Baldwin
- David Billinghurst
- Jim Blandy
- Stephane Bortzmeyer
- Horst von Brand
- Frank Braun
- Rodney Brown

## Bloque 0381 — continuación de los reconocimientos por pruebas

- Sidney Cadot
- Bradford Castalia
- Robert Clark
- Jonathan Corbet
- Ralph Doncaster
- Richard Emberson
- Levente Farkas
- Graham Fawcett
- Mark Fernyhough
- Robert A. French
- Jörgen Freyh
- Mark K. Gardner
- Charles-Antoine Gauthier
- Yung Shing Gene
- David Gilbert
- Simon Gornall
- Fred Gray
- John Griffin
- Patrik Hagglund
- Phil Hargett
- Amancio Hasty
- Takafumi Hayashi
- Bryan W. Headley
- Kevin B. Hendricks
- Joep Jansen
- Christian Joensson
- Michel Kern
- David Kidd
- Tobias Kuipers
- Anand Krishnaswamy
- A. O. V. Le Blanc
- llewelly
- Damon Love
- Brad Lucier
- Matthias Klose
- Martin Knoblauch
- Rick Lutowski
- Jesse Macnish
- Stefan Morrell
- Anon A. Mous
- Matthias Mueller
- Pekka Nikander
- Rick Niles
- Jon Olson
- Magnus Persson
- Chris Pollard
- Richard Polton
- Derk Reefman
- David Rees
- Paul Reilly
- Tom Reilly
- Torsten Rueger
- Danny Sadinoff
- Marc Schifer
- Erik Schnetter
- Wayne K. Schroll
- David Schuler
- Vin Shelton
- Tim Souder
- Adam Sulmicki
- Bill Thorson
- George Talbot
- Pedro A. M. Vazquez
- Gregory Warnes
- Ian Watson
- David E. Young
- Y muchos otros

Y, finalmente, deseamos agradecer a todas las personas que utilizan el compilador, proporcionan comentarios y, en general, nos recuerdan por qué estamos haciendo este trabajo.

**Nota editorial:** se conservan las grafías de los identificadores `GdkPixbugDecoder` y `GdkPixpufDecoder` tal como aparecen en el original; no se corrigen silenciosamente.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
