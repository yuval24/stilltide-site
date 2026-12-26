"""Spanish content for getstilltide.com. Same keys as en.py; see scripts/build.py for how this is used.

Neutral Spanish with "tú", meant to read well in Spain and Latin America. Apple names iPhone settings
differently in the two regions, so the guides give both (Ajustes / Configuración, Tiempo de uso / Tiempo en pantalla).
"title", "description", "alt", "aria" and everything in "strings" are plain text; other values may be HTML.
"""

LANG = {
    "name": "Español",
    "lang": "es",
    "hreflang": "es",
    "og_locale": "es_ES",
    "dir": "ltr",
}

# Shared by all pages
UI = {
    "skip": "Ir al contenido",
    "nav_main": "Principal",
    "nav_footer": "Pie de página",
    "language": "Idioma",
    "home": "Inicio",
    "how": "Cómo funciona",
    "guides": "Guías",
    "questions": "Preguntas",
    "test": "Test de atención",
    "about": "Acerca de",
    "support": "Ayuda",
    "privacy": "Privacidad (en inglés)",
    "terms": "Términos del servicio (en inglés)",
    "get_app": "Descargar",
    "get_store": "Descargar en el App Store",
    "get_store_long": "Descarga Stilltide en el App Store",
    "app_language_note": "La app está solo en inglés.",
    "keep_reading": "Sigue leyendo",
    "updated": "Actualizado el {date}.",
    "og_image_alt": "Stilltide, con su logotipo en forma de ola y un teléfono que muestra la app",
}

PAGES = {}

PAGES["home"] = {
    "title": "Stilltide: deja el doomscrolling y recupera la atención",
    "description": "App gratis para iPhone que mide tu atención en 4 minutos, fija un límite de vídeos cortos que baja cada semana y entrena tu concentración. Sin anuncios.",
    "og_title": "Stilltide: menos scroll, más concentración",
    "app_description": "Una app gratis para iPhone que mide tu atención, fija un límite de vídeos cortos que baja cada semana y entrena tu concentración con sesiones breves. La app está en inglés.",
    "date": "2026-12-25",
    "h1": "Hay mucho ruido en tu feed. Deja que baje la marea.",
    "lede": "Stilltide es una app gratis para iPhone que te ayuda a dejar el doomscrolling. Mide tu atención en cuatro minutos, te pone un límite diario de vídeos cortos que baja un poco cada semana y te ayuda a recuperar la concentración con sesiones breves y tranquilas.",
    "hero_test_link": "Haz el test de atención de un minuto",
    "hero_meta": "Gratis para iPhone. Sin cuenta ni anuncios.",
    "hero_alt": "Pantalla Proof de Stilltide con datos de ejemplo: el nivel de atención sube de 54 a 71 en cinco semanas mientras los vídeos cortos bajan de 85 a 44 minutos al día",
    "hero_caption": "Datos de ejemplo. La línea de vídeo llegará con Tiempo de uso, en una actualización.",
    "how_h": "Cuatro pasos, semana a semana",
    "how_intro": "Sin dejarlo de golpe y sin culpa. Empiezas desde donde estás y bajas escalón a escalón.",
    "steps": [
        {
            "title": "Descubre tu punto de partida",
            "text": "Un test de cuatro minutos en tres partes cortas: atención sostenida, control de impulsos y lectura. Te da una puntuación que podrás ir superando. Es una estimación para seguir tu progreso, no una prueba médica. <a href=\"{{url:test}}\">Prueba la versión de un minuto en tu navegador</a>.",
            "alt": "El test de atención: toca el círculo con todos los números, excepto con el 3",
        },
        {
            "title": "Un límite que baja poco a poco",
            "text": "Dile a Stilltide cuánto tiempo de vídeos cortos ves al día, más o menos. Con eso prepara un plan de ocho semanas que recorta un poco cada semana. Hasta que llegue el bloqueo de apps, el límite es un objetivo que cumples por tu cuenta.",
            "alt": "El plan de reducción: de 75 a 10 minutos al día en 8 semanas",
        },
        {
            "title": "Entrena en sesiones cortas",
            "text": "Lee, estudia o trabaja durante dos minutos, luego tres, y así hasta quince. Salir de la app cuenta como interrupción, así que el progreso que ves es real. Si terminas una sesión sin interrupciones, la siguiente dura un poco más.",
            "alt": "El temporizador de una sesión de concentración de 6 minutos",
        },
        {
            "title": "Repite el test cada semana",
            "text": "Vuelve a hacer el test cada semana y mira cómo se mueve la línea. Verás en qué has avanzado: atención, control de impulsos o lectura.",
            "alt": "El gráfico de progreso: la puntuación de atención sube de 54 a 71 en cinco semanas",
        },
    ],
    "stair_h": "De 75 minutos a 10, sin dejarlo de golpe",
    "stair_text": "Dejarlo todo de un día para otro puede ser difícil de mantener. Stilltide baja un escalón cada semana tu límite diario de vídeos cortos: cada cambio parece pequeño, y en dos meses se van sumando.",
    "stair_aria": "Plan de ejemplo: 75, 60, 50, 35, 25, 20, 15 y 10 minutos al día a lo largo de ocho semanas",
    "stair_first": "Semana 1",
    "stair_unit": "Minutos al día (ejemplo)",
    "stair_last": "Semana 8",
    "private_h": "Privada desde el diseño",
    "private": [
        {"title": "Sin cuenta", "text": "Abre la app y empieza. No hay que registrarse en nada."},
        {"title": "Sin anuncios ni rastreo", "text": "La app no lleva código de analítica ni de publicidad."},
        {"title": "Todo se queda en tu iPhone", "text": "Tus puntuaciones y tu plan nunca salen de tu teléfono. <a href=\"{{url:privacy}}\">Lee la política de privacidad (en inglés)</a>."},
    ],
    "faq": [
        {"q": "¿Stilltide es gratis?", "a": "Sí. Descargarla y usarla es gratis, y no tiene anuncios."},
        {"q": "¿Puede bloquear Instagram, TikTok o YouTube?", "a": "Todavía no. El bloqueo de apps usa la función Tiempo de uso de Apple (Tiempo en pantalla en Latinoamérica) y llegará en una actualización. En el iPhone, esa función actúa sobre apps enteras, así que Stilltide podrá pausar una app cuando se acabe tu tiempo del día, pero no solo los Reels o los Shorts que hay dentro."},
        {"q": "¿La puntuación de atención es una prueba médica?", "a": "No. Es una estimación para seguir tu propio progreso a lo largo del tiempo. No diagnostica nada."},
        {"q": "¿En qué teléfonos funciona?", "a": "En iPhone con iOS 16 o posterior."},
        {"q": "¿Dónde puedo pedir ayuda?", "a": "En la <a href=\"{{url:support}}\">página de ayuda</a>."},
    ],
    "still_h": "Deja que el agua se calme.",
    "still_text": "Mira lo tranquila que se quedó mientras leías. De eso se trata.",
}

PAGES["test"] = {
    "slug": "test-de-atencion",
    "title": "Test de atención gratis: 1 minuto y sin registro | Stilltide",
    "description": "Haz un test de atención gratis en tu navegador: dos tareas cortas, un minuto, sin registro. El resultado no sale de tu dispositivo. No es una prueba médica.",
    "date": "2026-12-25",
    "h1": "Test de atención gratis de un minuto",
    "lede": "Dos tareas cortas: una para mantener la atención y otra para ignorar las distracciones. Sin registro, y el resultado no sale de esta pestaña.",
    # The test itself, in the order people see it
    "stage": {
        "aria": "Test de atención",
        "noscript": "El test necesita JavaScript. Actívalo en tu navegador y vuelve a cargar la página.",
        "part1": "Parte 1 de 2",
        "numbers_h": "Toca con todos los números, excepto con el&nbsp;<em>3</em>",
        "numbers_text": "Los números salen de uno en uno, más o menos uno por segundo. Toca el círculo cada vez que salga uno. Si sale un 3, no hagas nada.",
        "numbers_keys": "Con teclado, pulsa la barra espaciadora.",
        "practise": "Practicar primero",
        "skip_practice": "Empezar sin practicar",
        "ready_h": "Fin de la práctica",
        "go": "Empezar el test",
        "practise_again": "Practicar otra vez",
        "numbers_ask": "Toca con todos los números, excepto con el&nbsp;<em>3</em>",
        "circle_aria": "Toca con todos los números, excepto con el 3",
        "pause": "Pausa",
        "part2": "Parte 2 de 2",
        "arrows_h": "Fíjate en la flecha del centro",
        "arrows_text": "Verás cinco flechas en fila. Elige hacia qué lado apunta la del centro e ignora las otras cuatro.",
        "example_aria": "Ejemplo: la flecha del centro apunta a la izquierda y las otras cuatro, a la derecha",
        "example_text": "En este ejemplo, la respuesta es izquierda.",
        "arrows_keys": "Con teclado, pulsa la flecha izquierda o la derecha.",
        "arrows_ask": "¿Hacia dónde apunta la flecha del centro?",
        "left": "Izquierda",
        "right": "Derecha",
        "paused_h": "En pausa",
        "paused_text": "Tómate tu tiempo. Cuando continúes, seguirás en el mismo punto.",
        "resume": "Continuar",
        "stop": "Salir del test",
        "invalid_h": "Esta vez no hay puntuación",
        "invalid_text": "No hubo suficientes respuestas para calcular una puntuación justa. Inténtalo de nuevo cuando tengas un minuto tranquilo.",
        "result_label": "Tu estimación",
        "result_outof": "de 100",
        "focus": "Mantener la atención",
        "impulse": "Ignorar las distracciones",
        "result_text": "Esta es una versión corta, así que toma el número como una estimación aproximada para tu propio seguimiento. No es una prueba médica y no se puede comparar con la puntuación del test de cuatro minutos de la app Stilltide.",
        "retry": "Repetir el test",
        "share": "Compartir este test",
        "share_score": "Incluir mi puntuación",
        "copy_aria": "Texto para copiar",
    },
    # Text the test fills in while it runs
    "strings": {
        "count": "{n} de {total}",
        "practice": "Práctica",
        "hint_no_go": "Era un 3. Déjalo pasar.",
        "hint_missed": "Con ese sí había que tocar.",
        "hint_right": "Correcto.",
        "hint_wrong": "Mira solo la flecha del centro.",
        "hint_slow": "Más rápido: responde en cuanto las veas.",
        "ready_good": "Ya lo tienes. El test de verdad dura unos 35 segundos.",
        "ready_no_go": "Tocaste con el 3, y ese hay que dejarlo pasar. El test de verdad dura unos 35 segundos.",
        "ready_missed": "Se te escapó algún número. Toca con cada uno, aunque tengas dudas. El test de verdad dura unos 35 segundos.",
        "ready_arrows": "El test de verdad tiene 12 filas y dura unos 15 segundos. Solo cuenta la flecha del centro.",
        "focus_note": "Toques con un 3: {slips} de {no_go}. Toques con los demás números: {hits} de {go}.",
        "impulse_note": "Aciertos: {correct} de {total}.",
        "said_paused": "Test en pausa.",
        "share_title": "Test de atención gratis de un minuto",
        "share_text": "Un test de atención gratis de un minuto que puedes hacer en el navegador.",
        "share_text_score": "Mi resultado en este test de atención de un minuto: {score} de 100. Es una estimación aproximada, no una prueba médica.",
        "copied": "Copiado. Pégalo donde quieras.",
        "copy_failed": "Copia este texto para compartir el test.",
    },
    "body": """
<h2>¿Qué mide este test?</h2>
<p>Las dos tareas son versiones cortas de pruebas que se usan en la investigación sobre la atención, y son también las dos primeras partes del test de la app Stilltide.</p>
<ul>
<li><strong>Mantener la atención.</strong> Tocar con casi todos los números se vuelve automático enseguida. Frenar justo en el 3 exige atención, y por eso es fácil equivocarse.</li>
<li><strong>Ignorar las distracciones.</strong> A veces las flechas de los lados apuntan hacia donde no es. Tienes que responder por la del centro sin dejarte llevar por las demás.</li>
</ul>

<h2>¿Cómo se calcula la puntuación?</h2>
<p>Cada parte recibe una puntuación de 0 a 100, con las mismas fórmulas que la app:</p>
<ul>
<li><strong>Mantener la atención:</strong> la mitad de la puntuación depende de no tocar con el 3; el 35&nbsp;%, de tocar con los demás números, y el 15&nbsp;%, de la velocidad.</li>
<li><strong>Ignorar las distracciones:</strong> el 45&nbsp;% depende del total de aciertos; el 35&nbsp;%, de las filas en las que las flechas no coinciden, y el 20&nbsp;%, de la velocidad.</li>
</ul>
<p>Tu estimación combina las dos partes, con algo más de peso para la primera (cuatro partes frente a tres). El test de la app incluye además una parte de lectura, dura cuatro minutos y tiene más intentos, así que su puntuación es otro número.</p>

<h2>¿Qué puntuación es buena?</h2>
<p>No sabemos cuál es la habitual y no vamos a inventarnos una media. Como no recogemos resultados, no hay nada con lo que comparar el tuyo. La comparación útil es contigo: el mismo dispositivo, más o menos a la misma hora, una vez por semana. Un resultado suelto puede variar por el sueño, el ruido o una notificación inoportuna.</p>

<h2>¿Puede decirme si tengo TDAH?</h2>
<p>No. Esto no es una prueba médica ni psicológica, y ningún resultado significa que te pase algo ni que no te pase nada. Si la falta de concentración afecta a tu trabajo, tus estudios o tus relaciones, habla con un médico.</p>

<h2>¿Qué pasa con mi resultado?</h2>
<p>Nada sale de tu dispositivo. El test funciona en tu navegador, y ni tus toques ni tu puntuación se guardan ni se nos envían. Desaparecen al cerrar o volver a cargar la página. Si usas el botón de compartir, tú eliges quién recibe el enlace, y tu puntuación solo se añade si marcas la casilla. Más información en la <a href="{{url:privacy}}">política de privacidad (en inglés)</a>.</p>

<h2>¿Es accesible?</h2>
<p>Puedes hacerlo con el dedo, con ratón o con teclado, y ponerlo en pausa en cualquier momento. Es un test visual y con tiempo limitado, así que no funciona bien con un lector de pantalla.</p>

<h2>Sigue tu progreso</h2>
<p>Stilltide es una app gratis para iPhone con el test completo de cuatro minutos. Guarda tus resultados semanales en tu teléfono, prepara un plan para reducir poco a poco tu tiempo de vídeos cortos y entrena tu concentración con sesiones breves.</p>
{{store_button}}
""",
}

PAGES["about"] = {
    "slug": "acerca-de",
    "title": "Acerca de Stilltide y la empresa que la publica",
    "description": "Stilltide es una app gratis para iPhone publicada por Shakamize LTD, Israel. Qué hace, qué no hace, cómo funciona la puntuación y cómo escribirnos.",
    "date": "2026-12-25",
    "h1": "Acerca de Stilltide",
    "sub": "Publicada por Shakamize LTD, Israel.",
    "body": """
<p>Stilltide es una app para iPhone pensada para quienes quieren pasar menos tiempo viendo vídeos cortos y recuperar la concentración. Mide tu atención, baja un escalón cada semana tu límite de vídeos cortos durante ocho semanas y entrena tu concentración con sesiones breves cronometradas. La app está solo en inglés.</p>

<h2>Lo que no es</h2>
<ul>
<li><strong>No es un producto médico.</strong> Stilltide no diagnostica ni trata nada, y nada de lo que hay en la app o en esta web es asesoramiento médico. Si te preocupa tu atención o tu estado de ánimo, habla con un médico.</li>
<li><strong>Todavía no bloquea apps.</strong> Está previsto que una actualización permita pausar apps con la función Tiempo de uso de Apple (Tiempo en pantalla en Latinoamérica). Hasta entonces, el límite semanal es un objetivo que cumples por tu cuenta.</li>
<li><strong>No es una promesa.</strong> La atención de cada persona es distinta. Podemos mostrarte tus propios números, pero no decirte cuánto van a cambiar.</li>
</ul>

<h2>Cómo funciona la puntuación de atención</h2>
<p>El test de la app dura unos cuatro minutos y tiene tres partes:</p>
<ul>
<li><strong>Atención sostenida, 40&nbsp;% de la puntuación.</strong> Tocar con todos los números, excepto con el 3.</li>
<li><strong>Control de impulsos, 30&nbsp;%.</strong> Elegir hacia dónde apunta la flecha del centro e ignorar las demás.</li>
<li><strong>Lectura, 30&nbsp;%.</strong> Leer una historia corta a tu ritmo y responder después a tres preguntas sobre ella.</li>
</ul>
<p>El resultado es un número de 0 a 100. Es una estimación para compararte contigo, semana a semana, no una clasificación frente a otras personas. Puedes <a href="{{url:test}}">probar la versión de un minuto</a> en tu navegador.</p>

<h2>Cómo se financia</h2>
<p>Por ahora, Stilltide es gratis. No hay nada que comprar en la app, no muestra anuncios y no recogemos tus datos, así que tampoco hay datos que vender. Si algún día añadimos funciones de pago, verás el precio y las condiciones en la app antes de pagar.</p>

<h2>Cómo escribimos nuestras guías</h2>
<p>Enlazamos la fuente cuando citamos una investigación, y lo decimos cuando la evidencia no es clara. Si encuentras un error, cuéntanoslo y lo revisaremos.</p>

<h2>Contacto</h2>
<p>Escríbenos a {{email}} o visita la <a href="{{url:support}}">página de ayuda</a> para ver las preguntas más comunes.</p>
<p>Tu privacidad y nuestras condiciones: <a href="{{url:privacy}}">política de privacidad</a> y <a href="{{url:terms}}">términos del servicio</a>, ambos en inglés.</p>
""",
}

PAGES["doomscrolling"] = {
    "slug": "como-dejar-el-doomscrolling",
    "title": "Cómo dejar el doomscrolling: 7 cambios útiles | Stilltide",
    "description": "Cómo dejar de hacer scroll sin renunciar al teléfono: descubre tus horas críticas, ponte obstáculos, baja el límite poco a poco y busca un sustituto.",
    "h1": "Cómo dejar el doomscrolling",
    "sub": "Siete cambios para que te cueste menos soltar el feed, desde esta misma noche.",
    "published": "2026-12-25",
    "date": "2026-12-25",
    "date_text": "25 de diciembre de 2026",
    "body": """
<p>El doomscrolling es seguir haciendo scroll mucho después de haber dejado de disfrutarlo. Un feed no tiene última página, así que nada te dice que pares. Por eso es un problema de diseño tanto como de fuerza de voluntad, y la solución pasa por volver a poner puntos donde parar.</p>
<p class="note">En pocas palabras: averigua cuándo haces scroll, haz que la app tarde más en abrirse a esas horas, baja un poco tu límite diario cada semana y decide de antemano qué vas a hacer en su lugar.</p>

<h2>1. Mira tu número real</h2>
<p>En el iPhone, abre Ajustes, entra en Tiempo de uso y mira tu actividad de la semana. (En Latinoamérica, los menús se llaman Configuración y Tiempo en pantalla). Fíjate en dos cosas: qué app se lleva más tiempo y a qué horas ocurre. La mayoría de la gente encuentra uno o dos momentos críticos, como en la cama o justo después del trabajo. Solo tienes que arreglar esos.</p>

<h2>2. Apaga las invitaciones</h2>
<p>Muchas sesiones empiezan con una notificación, no con una decisión. En Ajustes, entra en Notificaciones y desactiva los avisos de todas las apps con feed. Deja activos los de los mensajes de personas de verdad.</p>

<h2>3. Añade unos segundos de esfuerzo</h2>
<p>Los hábitos automáticos dependen de la rapidez. Quita de la pantalla de inicio las apps con feed, cierra la sesión cada vez que termines o borra la app y usa la versión web. Podrás seguir entrando, solo que tendrás que querer hacerlo.</p>

<h2>4. Saca el teléfono de la cama</h2>
<p>Ponlo a cargar en la otra punta de la habitación y usa un despertador aparte. Si tu peor hora es la última del día, puede que este cambio haga más que todos los demás.</p>

<h2>5. Baja poco a poco en vez de dejarlo del todo</h2>
<p>Si pasas 75 minutos al día haciendo scroll, un límite de cero es fácil de romper y fácil de abandonar. Prueba con 60 esta semana y 50 la siguiente. Los recortes pequeños se llevan bien, y en dos meses suman. En nuestra guía para <a href="{{url:reels}}">dejar de ver Reels y Shorts</a> tienes un ejemplo completo de ocho semanas.</p>

<h2>6. Elige antes con qué lo vas a sustituir</h2>
<p>Las ganas de hacer scroll suelen llegar por aburrimiento, por cansancio o por no enfrentarte a algo. Elige una cosa fácil para cada caso: un libro junto a la cama, un paseo corto, dos minutos con esa tarea que vas dejando para luego. Decídelo ahora, porque en el momento no vas a decidir bien.</p>

<h2>7. Cuenta con que habrá un mal día</h2>
<p>Alguna noche el límite saltará por los aires. Un mal día no borra una buena semana. Mañana vuelve al mismo límite, y no lo bajes más como castigo.</p>

<h2>¿Cuánto se tarda?</h2>
<p>Cambia mucho de una persona a otra, así que desconfía de quien te prometa un número de días. Mejor sigue tu media semanal. Si es más baja que la del mes pasado, está funcionando.</p>

<h2>Cómo ayuda Stilltide</h2>
<p>Stilltide es una app gratis para iPhone construida en torno a los pasos 5 y 6. Prepara un plan de ocho semanas que baja un poco tu límite de vídeos cortos cada semana y te propone sesiones breves de concentración para hacer en su lugar. El bloqueo de apps con la función Tiempo de uso de Apple llegará en una actualización; hasta entonces, el límite es un objetivo que cumples por tu cuenta.</p>
{{store_button}}

<h2>Cuando es algo más que un hábito</h2>
<p>Si el scroll va unido a ansiedad, desánimo o problemas de sueño que no se pasan, habla con un médico u otro profesional cualificado. Una app no sustituye eso.</p>
""",
}

PAGES["reels"] = {
    "slug": "como-dejar-de-ver-reels-y-shorts",
    "title": "Cómo dejar de ver Reels y Shorts en el iPhone | Stilltide",
    "description": "¿Se pueden bloquear los Reels, los Shorts o TikTok en el iPhone? Qué permite Tiempo de uso, cómo poner un límite diario y un plan de ocho semanas.",
    "h1": "Cómo dejar de ver Reels y Shorts en el iPhone",
    "sub": "Los ajustes que ayudan, lo que no pueden hacer y una forma de reducir semana a semana.",
    "published": "2026-12-25",
    "date": "2026-12-26",
    "date_text": "26 de diciembre de 2026",
    "body": """
<p>Cuesta dejar los vídeos cortos porque cada uno termina antes de que decidas si quieres verlo, y el siguiente ya empezó. Aquí tienes lo que tu iPhone puede hacer al respecto, lo que no y cómo reducir sin dejarlo de golpe.</p>

<h2>¿Se pueden bloquear solo los Reels o los Shorts?</h2>
<p>Con las herramientas de Apple, no. La función Tiempo de uso (Tiempo en pantalla en Latinoamérica) actúa sobre apps enteras: puede limitar Instagram o YouTube, pero no los Reels o los Shorts que hay dentro.</p>
<p>YouTube ya tiene su propio ajuste. En la app, toca <strong>Tú</strong>, <strong>Configuración</strong>, <strong>Gestión del tiempo</strong> y <strong>Límite del feed de Shorts</strong>, y <a href="https://support.google.com/youtube/answer/16671528?hl=es">elige cero</a>. En Latinoamérica, los dos últimos se llaman <strong>Administración del tiempo</strong> y <strong>Limitar feed de Shorts</strong>. Aun así, puedes ignorar el aviso, y puede que sigas viendo algún Short suelto. Aquí explicamos <a href="{{url:turn-off-shorts}}">cómo quitar los Shorts de YouTube</a> paso a paso. Instagram no tiene un ajuste así, pero puedes <a href="{{url:block-reels}}">ocultar la mayoría de los Reels</a>.</p>
<p>Para todo lo demás, hay tres opciones prácticas:</p>
<ul>
<li><strong>Limitar la app entera.</strong> Es lo más sencillo, y funciona bien si los vídeos cortos son casi todo lo que haces en ella.</li>
<li><strong>Borrar la app y usar la versión web.</strong> Conservas los mensajes y la búsqueda, y al ir todo más lento pierde buena parte de su atractivo.</li>
<li><strong>Separar los usos.</strong> Mira los vídeos largos en una pantalla más grande, como un portátil o la tele, y deja YouTube fuera del teléfono.</li>
</ul>

<h2>Cómo poner un límite diario en el iPhone</h2>
<h3>En iOS 27</h3>
<ol>
<li>Abre <strong>Ajustes</strong>, toca <strong>Tiempo de uso</strong> y luego <strong>Límites de tiempo</strong>.</li>
<li>Toca una categoría, por ejemplo la de redes sociales, y <a href="https://support.apple.com/es-es/guide/iphone/iphb0c7313c9/27/ios/27">elige el tiempo para cada día</a>. El límite vale para todas las apps de esa categoría.</li>
<li>Vuelve a Tiempo de uso, abre <strong>Código y gestión</strong> y protege los ajustes con un código. Hay quien le pide a su pareja o a un amigo que lo elija.</li>
</ol>
<h3>En iOS 26 y anteriores</h3>
<ol>
<li>Abre <strong>Ajustes</strong> y toca <strong>Tiempo de uso</strong>. Si la actividad de apps y sitios web está desactivada, actívala.</li>
<li>Toca <strong>Límites de uso de apps</strong> y luego <strong>Añadir límite</strong>.</li>
<li>Elige las apps, por ejemplo TikTok, Instagram y YouTube, y toca <strong>Siguiente</strong>.</li>
<li>Elige el tiempo y confirma.</li>
<li>Vuelve atrás y crea un <strong>código de Tiempo de uso</strong>. Sin él, puedes saltarte el límite con un toque. Hay quien le pide a su pareja o a un amigo que lo elija.</li>
</ol>
<p>Si tu iPhone está en español de Latinoamérica, los nombres son <strong>Configuración</strong>, <strong>Tiempo en pantalla</strong>, <strong>Límites para apps</strong> y <strong>Agregar límite</strong>.</p>

<h2>Baja el límite un escalón cada semana</h2>
<p>Parte de lo que ves ahora de verdad, no de lo que te gustaría ver. Este ejemplo empieza en 75 minutos al día. Los planes de Stilltide bajan de la misma forma, desde un límite inicial de 30, 45, 60 o 90 minutos:</p>
<table><thead><tr><th scope="col">Semana</th><th scope="col">Minutos al día</th></tr></thead><tbody><tr><td>1</td><td>75</td></tr><tr><td>2</td><td>60</td></tr><tr><td>3</td><td>50</td></tr><tr><td>4</td><td>35</td></tr><tr><td>5</td><td>25</td></tr><tr><td>6</td><td>20</td></tr><tr><td>7</td><td>15</td></tr><tr><td>8</td><td>10</td></tr></tbody></table>
<p>Si una semana se te hace demasiado difícil, repítela. Importa más la dirección que la velocidad.</p>

<h2>Pónselo más difícil al primer vídeo</h2>
<ul>
<li>Desactiva las notificaciones de todas las apps de vídeos cortos.</li>
<li>Quita esas apps de la pantalla de inicio, para que abrirlas te obligue a buscarlas.</li>
<li>No las abras en la cama ni en el baño. Ahí es fácil perder la noción del tiempo.</li>
<li>Borra de vez en cuando tu historial de reproducciones, para que el feed sepa menos sobre lo que te engancha.</li>
</ul>

<h2>Cómo ayuda Stilltide</h2>
<p>Stilltide es una app gratis para iPhone que te prepara el plan de reducción, mide tu atención cada semana y te propone sesiones breves de concentración en lugar del scroll. Todavía no puede bloquear apps: eso depende de la función Tiempo de uso de Apple y llegará en una actualización. Cuando llegue, pausará apps enteras, por el motivo que explicamos arriba.</p>
{{store_button}}
""",
}

PAGES["attention"] = {
    "slug": "como-mejorar-la-atencion-y-la-concentracion",
    "title": "Cómo mejorar la atención y la concentración | Stilltide",
    "description": "Cómo mejorar la concentración: qué dice la investigación sobre los vídeos cortos y un plan práctico de sesiones breves que van creciendo. Empieza hoy.",
    "h1": "Cómo mejorar la atención y la concentración",
    "sub": "Lo que la investigación muestra, lo que no, y un plan de entrenamiento sencillo.",
    "published": "2026-12-25",
    "date": "2026-12-26",
    "date_text": "26 de diciembre de 2026",
    "body": """
<p>Si una página de un libro se te hace más larga que antes, no eres la única persona a la que le pasa. Lo bueno es que el tiempo que aguantas con una sola cosa es, en parte, un hábito, y los hábitos se practican.</p>

<h2>¿Los vídeos cortos perjudican la atención?</h2>
<p>Hay una relación, pero la causa no está clara. Una <a href="https://pubmed.ncbi.nlm.nih.gov/41231585/">revisión de 2025 de 71 estudios (en inglés)</a> y más de 98 mil personas analizó los vídeos cortos, las capacidades cognitivas y la salud mental. En los estudios que lo midieron, un mayor consumo iba acompañado de peor atención y menos control de los impulsos. Este tipo de estudios no permite saber qué fue primero. Puede que los vídeos cortos desgasten la atención, o que quienes ya tienen dificultades para concentrarse vean más.</p>
<p>En cualquier caso, probar cuesta poco. En un <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11834938/">ensayo de 2025 (en inglés)</a>, quienes aceptaron bloquear el internet móvil del teléfono durante dos semanas mejoraron un poco su atención sostenida, aunque la mayoría no mantuvo el bloqueo todo el tiempo. Ve menos vídeos durante unas semanas, practica la concentración y observa qué cambia en tu caso.</p>

<h2>1. Mide desde dónde partes</h2>
<p>Elige algo que puedas repetir. Ponte a leer un libro y anota cuántos minutos pasan hasta que buscas el teléfono. Hazlo tres veces y saca la media. Ese es tu punto de partida.</p>
<p>Si quieres una segunda medida rápida, haz nuestro <a href="{{url:test}}">test de atención gratis de un minuto</a> el mismo día de cada semana.</p>

<h2>2. Entrena un poco más allá de ese punto</h2>
<p>Pon un temporizador algo por encima de tu media, aunque sean solo tres minutos. Haz una única cosa hasta que suene. Si terminas sin interrupciones, suma uno o dos minutos la próxima vez. Si no, repite la misma duración.</p>
<table><thead><tr><th scope="col">Etapa</th><th scope="col">Duración</th><th scope="col">Avanza cuando</th></tr></thead><tbody><tr><td>Empezar</td><td>De 2 a 3 minutos</td><td>Terminas sin interrupciones</td></tr><tr><td>Crecer</td><td>De 5 a 8 minutos</td><td>Ya te resulta normal</td></tr><tr><td>Mantener</td><td>De 10 a 15 minutos</td><td>Lo consigues casi todos los días</td></tr></tbody></table>

<h2>3. Cuenta interrupciones, no minutos</h2>
<p>Una hora en la que miras el teléfono diez veces no es una hora de concentración. Deja el teléfono en otra habitación, cierra las pestañas que te sobran y cuenta cada vez que cambias de tarea. Bajar ese número es el verdadero entrenamiento.</p>

<h2>4. Recorta los feeds más rápidos</h2>
<p>Es difícil practicar la concentración diez minutos al día si practicas lo contrario durante dos horas. No hace falta dejarlo del todo: <a href="{{url:reels}}">baja un escalón cada semana tu tiempo de vídeos cortos</a>.</p>

<h2>5. Cuida lo básico</h2>
<p>Concentrarse cuesta más cuando falta sueño. Antes de echarle la culpa a tu atención, piensa en cómo dormiste las últimas noches y en cuánto llevas sin hacer una pausa.</p>

<h2>6. Vuelve a medir cada semana</h2>
<p>Repite tu test el mismo día de cada semana, más o menos a la misma hora. Los resultados sueltos suben y bajan, así que fíjate en la tendencia de un mes.</p>

<h2>Cómo ayuda Stilltide</h2>
<p>Stilltide es una app gratis para iPhone que se encarga de medir y de planificar. Un test de cuatro minutos evalúa la atención, el control de impulsos y la lectura. Las sesiones empiezan en dos minutos y crecen hasta quince, y salir de la app cuenta como interrupción. La puntuación es una estimación para tu propio seguimiento, no una prueba médica.</p>
{{store_button}}

<h2>Cuándo hablar con alguien</h2>
<p>Si te cuesta concentrarte desde hace mucho tiempo, o si eso afecta a tu trabajo, tus estudios o tus relaciones, habla con un médico. El TDAH, la ansiedad o la depresión, entre otros, pueden afectar a la atención y necesitan una evaluación adecuada.</p>
""",
}

PAGES["support"] = {
    "slug": "ayuda",
    "title": "Ayuda y preguntas frecuentes | Stilltide",
    "description": "Ayuda con la app Stilltide para iPhone: cómo funciona la puntuación, cuándo llegará el bloqueo de apps, cómo borrar tus datos y cómo escribirnos.",
    "h1": "Ayuda",
    "sub": "Ayuda con Stilltide para iPhone.",
    "date": "2026-12-25",
    "body": """
<p class="note">¿Tienes un problema o una pregunta? Escríbenos a {{email}}. Solemos responder en unos días.</p>
<p>Si algo no funciona, dinos qué modelo de iPhone tienes, qué versión de iOS y qué viste en la pantalla. Por favor, no nos envíes información médica.</p>

<h2>¿Cómo se calcula mi puntuación de atención?</h2>
<p>El test de cuatro minutos tiene tres partes: atención (tocar con todos los números, excepto con el 3), control de impulsos (la dirección de la flecha del centro) y lectura (comprensión y ritmo). Tu puntuación combina las tres. Es una estimación para tu propio seguimiento, no una prueba médica.</p>

<h2>¿Por qué mi puntuación en esta web es distinta?</h2>
<p>El <a href="{{url:test}}">test de atención de un minuto</a> de esta web es una versión más corta, sin la parte de lectura. Su puntuación no se puede comparar con la de la app.</p>

<h2>¿Por qué todavía no puedo bloquear apps?</h2>
<p>El bloqueo de apps usa la función Tiempo de uso de Apple (Tiempo en pantalla en Latinoamérica) y se activará en una próxima actualización. Hasta entonces, tu límite semanal es un objetivo que cumples por tu cuenta, y tus tests y sesiones cuentan igual.</p>

<h2>¿Puede Stilltide bloquear solo los Reels o los Shorts dentro de una app?</h2>
<p>No. En el iPhone, Tiempo de uso actúa sobre apps enteras, así que Stilltide podrá pausar una app, pero no una sección dentro de ella.</p>

<h2>¿Cómo empiezo de cero?</h2>
<p>En la app, abre <strong>Settings</strong> (ajustes, el engranaje de la pantalla principal) y elige <strong>Reset all data</strong> (borrar todos los datos).</p>

<h2>¿Mis datos son privados?</h2>
<p>Sí. Todo se queda en tu iPhone. Puedes leer la <a href="{{url:privacy}}">política de privacidad</a> y los <a href="{{url:terms}}">términos del servicio</a>, ambos en inglés.</p>
""",
}
