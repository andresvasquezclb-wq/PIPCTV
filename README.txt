TV-CAL NOTICIAS — DEMO DE ESCRITORIO PARA WINDOWS Y macOS

Qué incluye
- Panel de escritorio en Python/PySide6.
- Servidor local para la salida gráfica transparente de OBS.
- Lectura y actualización automática de fuentes RSS configurables.
- Clasificación por categoría y ticker informativo.
- La salida gráfica no muestra controles del panel.

Requisitos
- Windows 10/11 o macOS 13+.
- Python 3.10 a 3.12 recomendado.
- Conexión a Internet para consultar RSS.
- OBS Studio.

Windows
1. Instala Python 3.12 desde python.org y marca Add Python to PATH.
2. Ejecuta run_windows.bat.
3. En el panel, agrega fuentes RSS con el formato:
   Nombre | Categoría | URL
4. Pulsa Guardar configuración y Actualizar noticias ahora.

macOS (incluye Mac Intel)
1. Instala Python 3.11 o 3.12 para macOS.
2. Abre Terminal en esta carpeta.
3. En Finder, haz doble clic en **Abrir_TV-CAL.command**. El archivo se incluye con permiso de ejecución.
4. Si macOS vuelve a bloquearlo, abre Terminal dentro de esta carpeta y ejecuta: `bash run_macos.command`
   Esta alternativa no necesita permiso de ejecución en el archivo.

OBS
1. Añade una fuente "Navegador".
2. URL: http://127.0.0.1:8765/overlay
3. Ancho: 1920, Alto: 1080.
4. Activa "Actualizar el navegador cuando la escena se active" si lo deseas.
5. Coloca esta fuente encima del video. La página tiene fondo transparente.

IMPORTANTE
- Este es un demo funcional inicial, no un servicio de noticias preconfigurado.
- No incluye fuentes RSS por defecto: debes añadir fuentes autorizadas en el panel. La aplicación ahora intenta descubrir el RSS cuando pegas la página de un medio o directorio.
- Agrega únicamente feeds RSS públicos y autorizados por sus editores.
- La disponibilidad, frecuencia y contenido dependen de cada fuente.
- El panel y OBS deben ejecutarse en el mismo equipo para usar 127.0.0.1.
- Para emisión 24/7 se recomienda convertirlo después en instalador y añadir inicio automático, registro de errores y supervisión del servidor local.
\nMEJORA FIX 3: ticker de noticias más lento (90 segundos por ciclo), con área de desplazamiento independiente. El texto ya no pasa por debajo del rótulo ACTUALIDAD. En vista de escritorio se pausa al poner el cursor sobre la barra.\n
FIX 5 - DISTRIBUCION SEGURA: la barra lateral reserva la zona inferior del ticker y reloj; se limita a tres titulares por categoría; los titulares largos ocupan hasta tres líneas con recorte controlado, sin invadir otras tarjetas. Ticker y reloj quedan en capas superiores independientes.

FIX 6: no se muestran mensajes de 'faltan noticias'. Si no hay noticias regionales, se muestran otras noticias disponibles bajo el rótulo MÁS NOTICIAS, sin presentarlas falsamente como regionales. Se retiraron el logotipo y la etiqueta EN EMISIÓN del área blanca principal para dejarla limpia.

FIX 7 - MOVIMIENTO UNIFORME PARA OBS:
- El ticker ahora usa requestAnimationFrame y tiempo transcurrido (delta time), con transform translate3d, en vez de una animación CSS de duración fija.
- Velocidad objetivo 42 píxeles/segundo; se mantiene constante aunque el navegador tenga variaciones de refresco.
- Para capturarlo a 60 fps, configura la fuente Navegador de OBS a 60 FPS (si aparece esa opción) y configura Ajustes > Video > FPS comunes a 60.
- La salida web local no puede obligar a OBS a capturar a 60 fps: OBS, la carga del equipo y el FPS de salida deben estar configurados a 60.

CORRECCIÓN macOS - PERMISOS DEL LANZADOR
- Los archivos .command se empaquetan con permisos Unix 755 (ejecutable) en el ZIP.
- Preferir Abrir_TV-CAL.command con doble clic.
- Alternativa que no requiere permiso ejecutable: abrir Terminal en esta carpeta y ejecutar `bash run_macos.command`.
- Si macOS muestra un bloqueo de seguridad de Gatekeeper, revisa Privacidad y seguridad y permite abrir únicamente si confías en el paquete descargado.

FIX 10 - CONTINUIDAD Y ALINEACIÓN:
- El panel lateral queda anclado exactamente desde x=1440 hasta x=1920.
- El tercio inferior queda limitado a x=0..1440 y no puede invadir el panel.
- Las franjas de categoría y titular tienen ancho explícito de 1440 px.
- El ticker y el pie tienen ancho exacto de 1920 px y ocupan bandas verticales independientes.
- Se aplica contención de pintura para evitar que líneas, fondos o texto se dibujen fuera de cada región.
- Texto del rótulo de categoría fijado en blanco para asegurar contraste.

FIX 11 - TEXTO Y ESCALA RESPONSIVA:
- La salida mantiene un escenario 16:9 centrado y se adapta proporcionalmente al tamaño real de la fuente Navegador.
- La barra lateral y el área de video conservan la relación 75/25; el tercio inferior y ticker respetan límites propios.
- Los titulares ajustan tipografía y saltos de línea al tamaño del escenario, sin desbordarse horizontalmente.
- Se elimina la fecha/hora que aparecía debajo de cada titular. Se conserva el reloj general del canal.
- Se evita recortar titulares con anchos fijos cuando OBS muestra la fuente a escala distinta.

FIX 12 - NOTICIAS CON TEXTO COHERENTE:
- El lector RSS ya no corta las descripciones a 300 caracteres.
- Extrae frases completas (hasta un máximo orientativo de 520 caracteres), sin agregar puntos suspensivos.
- Titulares y resúmenes no usan line-clamp que genere puntos suspensivos.
- El tamaño tipográfico se reduce automáticamente dentro de límites para intentar mostrar el texto completo en su caja.
- Se adapta al cambiar el tamaño de la fuente del navegador de OBS.
- Si la fuente RSS entrega una descripción incompleta o ya truncada, el programa no puede recuperar el texto que el editor no publica; muestra el contenido original disponible, sin inventar el resto.

IDENTIDAD VISUAL PIPCTV
- Nombre del programa: PIPCTV.
- Significado: Plantilla Informática para Canal de Televisión.
- Marca de desarrollo: Comvasquez Ltda.
- Crédito: Desarrollado en Calbuco, Chile.
- assets/PIPCTV_icon.png: icono PNG para la ventana y recursos multiplataforma.
- assets/PIPCTV.ico: icono para compilación Windows (PyInstaller --icon assets/PIPCTV.ico).
- assets/PIPCTV.icns: icono para empaquetado macOS (PyInstaller --icon assets/PIPCTV.icns).
- assets/PIPCTV_splash.png: pantalla de inicio. La aplicación la muestra durante 4 segundos antes de abrir el panel.
Ejemplo de compilación:
  Windows: pyinstaller --noconsole --name PIPCTV --icon assets/PIPCTV.ico main.py
  macOS:   pyinstaller --windowed --name PIPCTV --icon assets/PIPCTV.icns main.py
Para incluir los recursos al compilar, agrega assets y web como datos:
  Windows: --add-data "assets;assets" --add-data "web;web"
  macOS:   --add-data "assets:assets" --add-data "web:web"
Nota: el splash generado incluye un logotipo tipográfico de Comvasquez para esta identidad visual; si existe un logotipo corporativo oficial en vector o PNG, conviene sustituirlo por el original.

FIX 13 - ERROR QICON EN WINDOWS:
- Se agregaron las importaciones explícitas QIcon y QPixmap desde PySide6.QtGui.
- Se agregó QSplashScreen desde PySide6.QtWidgets.
- Se verificó la sintaxis de main.py con py_compile.
- Corrige el NameError: QIcon is not defined al iniciar PIPCTV.

FIX 14 - WINDOWS SIN NOTICIAS / RSS INICIAL:
- Se corrigió un error de sintaxis JavaScript: había un '\\n' literal en el script del overlay, que impedía ejecutar la carga de noticias.
- Se verificó el JavaScript con Node.js --check y main.py con py_compile.
- Si config.json está vacío o no existe, load_config() crea automáticamente la configuración inicial.
- El descubridor RSS prueba enlaces declarados y rutas comunes /feed/, /rss/ y /rss.xml.
- El panel de control muestra el estado de las fuentes; el overlay muestra el estado RSS en su pie.
IMPORTANTE:
- El equipo debe tener conexión a Internet.
- La disponibilidad depende de cada medio. Si una fuente cambia o bloquea solicitudes, el estado RSS indicará el error y las otras fuentes seguirán funcionando.
- No sobrescribas tu config.json personal si ya agregaste fuentes propias; conserva una copia antes de actualizar.

FIX 15 - FUENTES RSS AJUSTADAS:
- Se eliminó una fuente regional de la configuración inicial.
- Se quitó su clasificación automática por URL.
- Las fuentes regionales y nacionales restantes continúan configuradas.
- Para instalaciones existentes, reemplaza config.json con el incluido solo si deseas aplicar la lista inicial; respalda antes tu configuración personalizada.

FIX 16 - ROTACIÓN Y MEZCLA DE FUENTES:
- Las noticias se intercalan por nombre de fuente en el backend: una noticia por fuente en cada vuelta.
- El panel nacional recibe titulares mezclados entre las fuentes nacionales configuradas, evitando que una sola fuente ocupe todos los espacios.
- La noticia principal cambia automáticamente cada 12 segundos, sin esperar a la siguiente consulta RSS.
- La lista RSS se vuelve a consultar cada 30 segundos y el ticker se actualiza con los titulares disponibles.
- El pie indica cuántas fuentes distintas están aportando noticias.
- La sección regional usa exclusivamente noticias marcadas como Los Lagos/Regional; si no hay suficientes fuentes regionales, no se inventan noticias locales.

FIX 17 - ELIMINAR FRANJA NEGRA:
- El lienzo gráfico ahora ocupa exactamente el 100% del viewport de la fuente Navegador.
- Se elimina el centrado con bandas sobrantes (letterboxing) que podía dejar una franja inferior.
- html/body y el escenario quedan fijados al viewport y con fondo transparente.
- En OBS mantener la fuente Navegador en 1920x1080 para conservar el diseño Full HD y su proporción.

FIX 18 - REFERENCIA GEOGRÁFICA EN VEZ DE FUENTE:
- Se quitó el nombre del medio de la línea superior de cada titular.
- Ahora se muestra una referencia geográfica detectada desde el título y el resumen (por ejemplo, Calbuco, Puerto Montt, Osorno, Chiloé, Santiago, Valparaíso o el país/ciudad mencionado).
- Si no se identifica un lugar concreto, se utiliza Región de Los Lagos para noticias regionales o Chile para nacionales.
- El nombre del medio permanece únicamente como dato interno para equilibrar la rotación y administrar fuentes; no se muestra en la gráfica.
- La referencia geográfica es una detección automática por palabras clave, no una verificación editorial de la ubicación.

FIX 19 - ELIMINAR BANDA OSCURA BAJO EL TERCIO INFERIOR:
- La captura mostraba un hueco entre el final del bloque de titular/resumen y el inicio del ticker.
- Se amplió el bloque inferior de 15.185% a 16.665% de alto, conservando su inicio en 75%.
- El bloque ahora termina exactamente donde comienza el ticker (91.665% del alto del lienzo); no queda franja del fondo entre ambos.
- No se modificó la proporción 16:9 ni el panel lateral.

FIX 20 - TITULARES SIN MEDIO NI PAÍS/CIUDAD:
- Se eliminó por completo la etiqueta geográfica inferida desde el titular/resumen.
- La gráfica ya no antepone países, ciudades ni nombres de medios.
- La etiqueta superior muestra únicamente la sección editorial: REGIÓN DE LOS LAGOS o NACIONAL.
- El titular se presenta como viene en el RSS, sin atribución visual al medio.
- El nombre de la fuente se conserva solo internamente para alternar noticias y diagnosticar RSS; nunca se imprime en la salida gráfica.
- Se conserva el arreglo de la franja inferior del Fix 19.

FIX 21 - CLASIFICACIÓN EDITORIAL POR CONTENIDO:
- La etiqueta de cada noticia ya no depende únicamente de la categoría general asignada al RSS.
- Se analiza primero el titular y luego el resumen para distinguir noticias internacionales de noticias chilenas y regionales.
- Ejemplos: Pentágono/Pete Hegseth/EEUU -> ESTADOS UNIDOS · INTERNACIONAL; Argentina/Malvinas -> ARGENTINA · INTERNACIONAL; referencias locales verificables -> REGIÓN DE LOS LAGOS · REGIONAL; el resto -> CHILE · NACIONAL.
- La clasificación no modifica ni reescribe el titular: solo cambia la etiqueta contextual.
- La segunda columna ahora se identifica como CHILE E INTERNACIONAL para no llamar nacionales a todas las noticias.
- Se mantiene la banda inferior corregida del Fix 19 y los titulares sin atribución al medio.
- La clasificación es heurística por términos explícitos; si el título/resumen no identifica el país o lugar, usa CHILE · NACIONAL como valor por defecto.

FIX 22 - ELIMINAR LA FRANJA ROJA SOBRE EL TITULAR:
- La captura confirma que la franja señalada corresponde a la barra roja de categoría del tercio inferior, situada inmediatamente encima de la banda azul del titular.
- Se oculta esa barra roja completa.
- Se conserva la banda azul del titular y el resumen; el espacio liberado se reasigna al titular y al resumen para mantener proporciones.
- No se modifican el ticker rojo inferior, el video, las fuentes RSS ni la clasificación contextual.

FIX 23 - OCULTAR INDICADOR ROJO EN EL BORDE DEL VIDEO:
- En la captura, la línea roja/azul aparece exactamente en el límite inferior del área de video, antes del titular.
- Se añadió una máscara azul marino de 9 px sobre el borde superior del tercio inferior para tapar esa línea sin modificar el titular, resumen, ticker ni panel lateral.
- Esta máscara es visual: si el indicador está incrustado dentro del archivo de video y se desplaza lejos del borde, deberá eliminarse en el archivo de video original.

============================================================
COMPILAR PIPCTV PARA WINDOWS
============================================================

Requisitos recomendados:
- Windows 10/11 de 64 bits.
- Python 3.12 de 64 bits instalado desde python.org.
- Conexión a Internet durante la instalación de dependencias.

Compilación automática:
1. Descomprime todo el ZIP en una carpeta local, por ejemplo C:\PIPCTV.
2. Abre la carpeta.
3. Haz doble clic en build_windows.bat.
4. Espera a que termine PyInstaller.
5. La aplicación compilada quedará en dist\PIPCTV\PIPCTV.exe.
6. Copia o distribuye la carpeta completa dist\PIPCTV, no solamente el EXE.

La compilación utiliza modo onedir para incluir correctamente Qt, WebEngine si aplica,
los recursos gráficos, la plantilla web y las dependencias. El archivo config.json
se copia junto al ejecutable en el primer inicio para permitir guardar las fuentes RSS.

Prueba sin compilar:
- Ejecuta run_windows.bat para crear el entorno virtual, instalar requirements.txt
  e iniciar main.py desde el código fuente.

OBS:
- Agrega una fuente Navegador con http://127.0.0.1:8765/overlay.
- Resolución recomendada: 1920 x 1080.
- Primero inicia PIPCTV y luego abre OBS o actualiza la fuente Navegador.

Nota:
- Este paquete contiene el código fuente y el script de compilación. El EXE final se
  genera en el PC Windows mediante PyInstaller; no se ha compilado aquí en Windows.

CONTENIDO DEL PAQUETE WINDOWS:
- main.py: aplicación PIPCTV.
- web/overlay.html: salida gráfica para OBS.
- assets/: iconos y pantalla de inicio.
- config.json: fuentes RSS iniciales sin la fuente retirada.
- requirements.txt: dependencias y PyInstaller.
- build_windows.bat: compilación automática a dist\PIPCTV\PIPCTV.exe.
- run_windows.bat: ejecución desde código fuente.


FIX 24 - OCULTAR LA BARRA DE PROGRESO DEL VIDEO:
- Revisado el video de muestra 1920x1080 a 60 fps.
- La línea roja horizontal se mueve entre fotogramas y está situada en el borde inferior del área de video (aprox. al 63.8% de la altura total).
- Se coloca una máscara continua azul marino exactamente en esa coordenada dentro del área de video, cubriendo el indicador de avance durante toda la reproducción.
- No se modifica ni se oculta el titular, el resumen, el ticker ACTUALIDAD ni el panel de noticias.
- La máscara está dentro de la fuente gráfica PIPCTV, por lo que la línea queda oculta en la salida de OBS aunque el reproductor que está detrás siga calculando su progreso.
- Se mantiene la configuración RSS sin la fuente que el usuario pidió retirar.


FIX 25 - SIN BARRA INFERIOR DE ESTADO:
- Se eliminó por completo la barra inferior que mostraba cantidad de noticias, estado RSS, fecha y hora.
- La fecha y hora se reubicaron discretamente en la esquina superior derecha del área de video, en una pequeña etiqueta semitransparente.
- Se ajustaron las alturas del panel de noticias, tercio inferior y ticker para ocupar el lienzo sin dejar una banda vacía.
- El ticker ACTUALIDAD permanece en el borde inferior.
- Se mantienen las correcciones anteriores, incluida la máscara de la barra de progreso del video.

FIX 26 - INTEGRIDAD DE TITULARES Y RESÚMENES:
- Se detectó que las tarjetas laterales tenían altura fija y overflow:hidden; los titulares largos quedaban cortados.
- Ahora se muestran hasta dos noticias por bloque (regional e internacional/nacional), en vez de tres, para reservar espacio suficiente a cada titular.
- Las etiquetas y titulares pueden ocupar varias líneas; se elimina el recorte interno de texto.
- El ajuste automático reduce el tamaño tipográfico de cada titular cuando sea necesario para que quepa completo.
- El titular principal y el resumen también tienen ajuste tipográfico más flexible para evitar cortes.
- Prioridad editorial: mostrar menos noticias simultáneas antes que mutilar o truncar información.

FIX 27 - ELIMINAR LA LÍNEA AZUL ARTIFICIAL:
- Se retiró la pseudo-capa #video-safe::after que pintaba una franja azul marino sobre el video.
- Esa máscara era la responsable directa de la línea azul horizontal visible en la captura del 12-11-2026.
- No se agregan nuevas líneas, bordes ni bandas al área de video.
- Se conserva el Fix 26: ajuste de titulares y resúmenes para evitar cortes, menos tarjetas simultáneas, RSS y compilación Windows.
- Importante: el overlay PIPCTV no dibuja una barra de progreso. Si la línea roja de avance sigue apareciendo tras quitar la máscara, se origina en el reproductor/fuente de video que está detrás del overlay y debe desactivarse en ese reproductor, no taparse con una banda gráfica.

FIX 28 - EVITAR NOTICIAS REPETIDAS EN PANTALLA:
- Se eliminan duplicados de titulares entre fuentes RSS, normalizando mayúsculas, tildes y signos.
- La noticia principal actualmente en pantalla se excluye del panel lateral "Más noticias".
- El panel lateral se actualiza cada vez que cambia el titular principal, de modo que no vuelve a mostrar la noticia que está en pantalla.
- Se conserva la alternancia round-robin entre fuentes antes de deduplicar, para mantener variedad de medios.
- El ticker utiliza la lista depurada y evita repetir titulares idénticos.
- Se mantienen los arreglos visuales y el compilador para Windows del Fix 27.

FIX 29 - LLENADO INTELIGENTE DE ESPACIOS SIN CORTAR NOTICIAS:
- La barra lateral ahora calcula el espacio real disponible en cada sección.
- Añade noticias sucesivamente mientras cada tarjeta completa quepa.
- Las tarjetas tienen altura natural según el largo del titular; ya no se reparten en alturas fijas que dejan espacios vacíos o cortan texto.
- Si un titular largo no cabe, intenta una composición compacta; si aun así no cabe, lo omite en vez de mostrarlo cortado.
- Al cambiar el tamaño de la salida o la resolución, vuelve a calcular cuántas noticias completas entran.
- Se conserva la exclusión de la noticia principal y la deduplicación entre fuentes.
- Se mantiene el resto de correcciones visuales y el compilador Windows del Fix 28.

FIX 30 - 10 SEGUNDOS ADICIONALES DE LECTURA:
- El tiempo de permanencia de cada noticia principal pasa de 12 a 22 segundos (+10 segundos).
- La recarga automática de RSS cada 30 segundos ya no fuerza el avance del titular ni acorta su tiempo de lectura.
- Se separó la representación de la noticia actual del avance al siguiente titular.
- La noticia actual se conserva al actualizar las fuentes; el ciclo solo avanza con el temporizador de 22 segundos.
- Se mantienen el llenado inteligente sin cortes, la deduplicación y las demás correcciones del Fix 29.

FIX 31 - PANEL LATERAL LEGIBLE Y SIN RECORTES:
- Se corrigió la duplicación que mostraba el mismo grupo de titulares en "MÁS NOTICIAS" y "CHILE E INTERNACIONAL" cuando no había noticias regionales.
- Si hay noticias regionales, se muestran en su bloque y las noticias nacionales/internacionales se muestran en el segundo bloque.
- Si no hay noticias regionales, las noticias generales se reparten en dos listas consecutivas, sin repetirlas.
- Se limita a un máximo de tres tarjetas por bloque y se muestran solo las tarjetas que caben completas.
- Se eliminó el intento de reducir titulares a 7 px: los titulares laterales mantienen un mínimo de 10 px CSS y pueden ocupar todas las líneas necesarias.
- Si un titular completo no cabe, se omite esa tarjeta en lugar de cortarla; las demás permanecen completas.
- Se mantienen los 22 segundos por noticia principal, deduplicación, fuentes RSS, correcciones gráficas y compilador Windows.

FIX 32 - PANEL LATERAL SIN ESPACIOS VACÍOS:
- Se eliminó el límite fijo de tres noticias por sección.
- Cada sección incorpora sucesivamente todas las noticias completas que caben, hasta 40 candidatas.
- Las tarjetas usan flex-grow para distribuir el espacio vertical disponible y evitar grandes huecos vacíos.
- Cada tarjeta conserva su altura mínima natural (min-height:max-content); titulares largos ocupan más líneas y no se recortan.
- Si una noticia concreta no cabe completa, se omite y se prueba la siguiente, sin cortar texto ni reducirlo a tamaños ilegibles.
- Si no hay noticias regionales, el conjunto se divide en dos mitades consecutivas para poblar ambos paneles sin duplicados.
- Se conservan los 22 segundos por titular principal, la deduplicación, alternancia de fuentes, máscara sin línea azul y compilador Windows.

FIX 33 - ESPACIO PROPORCIONAL POR NOTICIA:
- Se corrigió la distribución del Fix 32, que permitía que las tarjetas crecieran según su contenido y rompía los espacios reservados.
- Cada noticia vuelve a ocupar un espacio vertical igual dentro de su sección.
- El sistema prueba primero la mayor cantidad posible de noticias; mide el titular y la categoría dentro del espacio asignado.
- Si los textos no caben completos con tipografía legible, reduce la cantidad de noticias y vuelve a repartir el espacio equitativamente.
- No recorta texto, no deja tarjetas desbordadas y no reduce titulares por debajo de 10 px CSS ni etiquetas por debajo de 8 px CSS.
- Se mantiene la separación de categorías, deduplicación, exclusión del titular principal, ticker y 22 segundos de lectura.

FIX 34 - MENOS NOTICIAS, MÁS LEGIBILIDAD Y TIEMPO:
- El panel lateral limita la selección a un máximo de dos noticias por sección (hasta cuatro en total).
- Se aumenta el tamaño base de los titulares laterales a 12 px CSS y de las etiquetas a 9 px CSS, con tamaños fluidos mayores en lienzos 1080p.
- Se amplían padding y separación entre etiqueta y titular para mejorar lectura y jerarquía.
- La distribución proporcional sigue midiendo el texto completo; si dos noticias no caben con el tamaño mínimo legible, reduce el número mostrado, nunca recorta.
- La noticia principal permanece 28 segundos antes de avanzar (6 segundos adicionales respecto de Fix 33).
- El ticker y la actualización RSS continúan funcionando; las actualizaciones no adelantan el titular principal.
- Se conservan deduplicación, separación de secciones, sin progreso visible ni barras inferiores de estado.

FIX 35 - MÁS INFORMACIÓN EN EL PANEL LATERAL:
- Se aumenta de dos a un máximo de tres noticias por sección.
- El panel puede mostrar hasta seis titulares laterales, distribuidos en espacios proporcionales.
- Se conserva el tamaño mínimo legible de titulares (12 px CSS) y etiquetas (9 px CSS).
- Se ajusta ligeramente el padding para que tres noticias tengan aire suficiente sin dejar grandes espacios vacíos.
- El algoritmo sigue comprobando que todos los titulares entren completos; si el contenido es demasiado largo, reduce automáticamente la cantidad visible.
- No se repiten titulares, no se corta el texto y no se altera la rotación principal de 28 segundos.

FIX 36 - RESERVA REAL DEL ÁREA DEL TICKER:
- Causa corregida: el sidebar ocupaba desde top:0 hasta bottom:0 (100% de alto), mientras el ticker estaba superpuesto en la parte inferior con z-index superior.
- El sidebar ahora termina en bottom:5.185%, exactamente donde comienza la barra ACTUALIDAD.
- El cálculo de altura disponible de las secciones regional/nacional y sus tarjetas ahora excluye el espacio del ticker.
- Ninguna tarjeta puede quedar debajo de la barra inferior ni perder sus últimas líneas por superposición.
- Se mantienen la tipografía legible, la cantidad adaptable de titulares, la deduplicación y el resto de las funciones del Fix 35.
