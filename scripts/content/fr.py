"""French content for getstilltide.com. See scripts/build.py for how this is used.

Address the reader as "tu". The space before ? ! : ; % and inside « » is a non-breaking space (U+00A0),
typed as is: keep it when editing. Do not use the narrow one (U+202F), which the fonts lack.
"""

LANG = {
    "name": "Français",
    "lang": "fr",
    "hreflang": "fr",
    "og_locale": "fr_FR",
    "dir": "ltr",
}

# Shared by all pages
UI = {
    "skip": "Aller au contenu",
    "nav_main": "Navigation principale",
    "nav_footer": "Pied de page",
    "language": "Langue",
    "home": "Accueil",
    "how": "Comment ça marche",
    "guides": "Guides",
    "questions": "Questions",
    "test": "Test d’attention",
    "about": "À propos",
    "support": "Assistance",
    "privacy": "Confidentialité (en anglais)",
    "terms": "Conditions d’utilisation (en anglais)",
    "get_app": "Télécharger",
    "get_store": "Télécharger dans l’App Store",
    "get_store_long": "Télécharger Stilltide",
    "app_language_note": "L’app elle-même est uniquement en anglais.",
    "keep_reading": "À lire aussi",
    "updated": "Mis à jour le {date}.",
    "og_image_alt": "Stilltide, avec son logo en forme de vague et un téléphone qui affiche l’app",
}

PAGES = {}

PAGES["home"] = {
    "title": "Stilltide : arrête de scroller, retrouve ta concentration",
    "description": "App iPhone gratuite, en anglais : mesure ton attention en 4 minutes, suis un budget de vidéos courtes en baisse chaque semaine, entraîne ta concentration.",
    "og_title": "Stilltide : moins de scroll, plus de concentration",
    "app_description": "Une app iPhone gratuite, en anglais, qui mesure ton attention, fixe un budget de vidéos courtes qui baisse chaque semaine et entraîne ta concentration par petites séances.",
    "date": "2026-12-25",
    "h1": "Ton fil s’agite. Laisse-le se poser.",
    "lede": "Stilltide est une app iPhone gratuite qui t’aide à arrêter le doomscrolling. Elle mesure ton attention en quatre minutes, te fixe un budget quotidien de vidéos courtes qui baisse un peu chaque semaine et t’aide à retrouver ta concentration avec des séances courtes et calmes.",
    "hero_test_link": "Faire le test d’attention d’une minute",
    "hero_meta": "Gratuit sur iPhone. Sans compte, sans pub.",
    "hero_alt": "L’écran Proof de Stilltide avec des données d’exemple : le niveau d’attention passe de 54 à 71 en cinq semaines, tandis que les vidéos courtes passent de 85 à 44 minutes par jour",
    "hero_caption": "Données d’exemple. La courbe vidéo arrivera avec Temps d’écran, dans une mise à jour.",
    "how_h": "Quatre étapes, une semaine à la fois",
    "how_intro": "Pas de sevrage brutal, pas de culpabilité. Tu pars de là où tu en es et tu descends une marche à la fois.",
    "steps": [
        {
            "title": "Trouve ton point de départ",
            "text": "Un test de quatre minutes en trois petites parties : attention soutenue, contrôle des impulsions et lecture. Tu obtiens un score d’attention à battre. C’est une estimation pour ton suivi personnel, pas un test médical. <a href=\"{{url:test}}\">Essaie la version d’une minute dans ton navigateur</a>.",
            "alt": "Le test d’attention : toucher le cercle pour chaque chiffre, sauf le 3",
        },
        {
            "title": "Suis un budget qui baisse par paliers",
            "text": "Indique à Stilltide combien de temps tu passes par jour sur les vidéos courtes, à peu près. L’app prépare un plan de huit semaines qui en retire un peu chaque semaine. En attendant le blocage des apps, le budget est un objectif que tu tiens toi-même.",
            "alt": "Le plan par paliers, de 75 à 10 minutes par jour en 8 semaines",
        },
        {
            "title": "Entraîne-toi par petites séances",
            "text": "Lis, révise ou travaille pendant deux minutes, puis trois, puis jusqu’à quinze. Quitter l’app compte comme un décrochage : ta progression reflète donc la réalité. Quand tu termines une séance sans décrocher, la suivante s’allonge un peu.",
            "alt": "Le minuteur d’une séance de concentration de 6 minutes",
        },
        {
            "title": "Refais le test chaque semaine",
            "text": "Repasse le test toutes les semaines et regarde la courbe bouger. Tu vois où tu as progressé : attention soutenue, contrôle des impulsions ou lecture.",
            "alt": "Le graphique de progression : le score d’attention passe de 54 à 71 en cinq semaines",
        },
    ],
    "stair_h": "De 75 à 10 minutes, sans craquer",
    "stair_text": "Tout arrêter d’un coup peut être difficile à tenir. Stilltide baisse ton budget quotidien de vidéos courtes d’un cran par semaine : chaque changement paraît petit, et en deux mois, ça compte.",
    "stair_aria": "Exemple de plan : 75, 60, 50, 35, 25, 20, 15 puis 10 minutes par jour sur huit semaines",
    "stair_first": "Semaine 1",
    "stair_unit": "Minutes par jour (exemple)",
    "stair_last": "Semaine 8",
    "private_h": "Privé dès le départ",
    "private": [
        {"title": "Pas de compte", "text": "Ouvre l’app et commence. Aucune inscription."},
        {"title": "Ni pub, ni pistage", "text": "Aucun outil d’analyse ou de publicité dans l’app."},
        {"title": "Tout reste sur ton iPhone", "text": "Tes scores et ton plan ne quittent jamais ton téléphone. <a href=\"{{url:privacy}}\">Lire la politique de confidentialité (en anglais)</a>."},
    ],
    "faq": [
        {"q": "Stilltide est-elle gratuite ?", "a": "Oui. L’app est gratuite, au téléchargement comme à l’usage, et sans pub."},
        {"q": "Est-ce qu’elle peut bloquer Instagram, TikTok ou YouTube ?", "a": "Pas encore : le blocage passe par la fonction Temps d’écran d’Apple et arrivera dans une mise à jour. Sur iPhone, Temps d’écran agit sur des apps entières. Stilltide pourra donc mettre une app en pause quand ton budget du jour est épuisé, mais pas seulement les Reels ou les Shorts qu’elle contient."},
        {"q": "Le score d’attention est-il un test médical ?", "a": "Non. C’est une estimation pour suivre tes propres progrès dans le temps. Elle ne diagnostique rien."},
        {"q": "Sur quels téléphones fonctionne-t-elle ?", "a": "Sur iPhone, avec iOS 16 ou une version ultérieure. L’app est en anglais."},
        {"q": "Où trouver de l’aide ?", "a": "Sur la <a href=\"{{url:support}}\">page d’assistance</a>."},
    ],
    "still_h": "Laisse l’eau se poser.",
    "still_text": "Tu as vu comme tout s’est calmé pendant ta lecture ? C’est l’idée.",
}

PAGES["test"] = {
    "slug": "test-attention",
    "title": "Test d’attention gratuit en 1 minute | Stilltide",
    "description": "Fais un test d’attention gratuit dans ton navigateur : deux exercices, environ une minute, sans inscription. Pour ton suivi personnel, pas un test médical.",
    "date": "2026-12-25",
    "h1": "Test d’attention gratuit en une minute",
    "lede": "Deux exercices courts : l’un pour garder ta concentration, l’autre pour ignorer les distractions. Sans inscription, et ton résultat reste dans cet onglet.",
    # The test itself, in the order people see it
    "stage": {
        "aria": "Test d’attention",
        "noscript": "Le test a besoin de JavaScript. Active-le dans ton navigateur, puis recharge la page.",
        "part1": "Partie 1 sur 2",
        "numbers_h": "Touche le cercle à chaque chiffre, sauf le <em>3</em>",
        "numbers_text": "Les chiffres apparaissent un par un, environ un par seconde. Touche le cercle à chaque fois. Quand tu vois un 3, ne fais rien.",
        "numbers_keys": "Au clavier, appuie sur Espace.",
        "practise": "Faire un essai",
        "skip_practice": "Commencer sans essai",
        "ready_h": "L’essai est terminé",
        "go": "Commencer le test",
        "practise_again": "Refaire un essai",
        "numbers_ask": "Touche le cercle à chaque chiffre, sauf le <em>3</em>",
        "circle_aria": "Touche le cercle à chaque chiffre, sauf le 3",
        "pause": "Pause",
        "part2": "Partie 2 sur 2",
        "arrows_h": "Suis la flèche du milieu",
        "arrows_text": "Tu vas voir cinq flèches alignées. Choisis le côté que montre celle du milieu et ignore les quatre autres.",
        "example_aria": "Exemple : la flèche du milieu pointe vers la gauche, les quatre autres vers la droite",
        "example_text": "Dans cet exemple, la réponse est gauche.",
        "arrows_keys": "Au clavier, appuie sur la flèche gauche ou droite.",
        "arrows_ask": "Où pointe la flèche du milieu ?",
        "left": "Gauche",
        "right": "Droite",
        "paused_h": "En pause",
        "paused_text": "Prends ton temps. Tu reprendras exactement au même endroit.",
        "resume": "Reprendre",
        "stop": "Arrêter le test",
        "invalid_h": "Pas de score cette fois",
        "invalid_text": "Il n’y a pas eu assez de réponses pour calculer un score juste. Réessaie quand tu auras une minute au calme.",
        "result_label": "Ton estimation",
        "result_outof": "sur 100",
        "focus": "Garder ta concentration",
        "impulse": "Ignorer les distractions",
        "result_text": "Cette version est courte : prends ce chiffre comme une estimation approximative, pour ton suivi personnel. Ce n’est pas un test médical, et il ne se compare pas au score du test de quatre minutes de l’app Stilltide.",
        "retry": "Recommencer",
        "share": "Partager ce test",
        "share_score": "Inclure mon score",
        "copy_aria": "Texte à copier",
    },
    # Text the test fills in while it runs
    "strings": {
        "count": "{n} sur {total}",
        "practice": "Essai",
        "hint_no_go": "C’était un 3. Laisse-le passer.",
        "hint_missed": "Il fallait toucher.",
        "hint_right": "Correct.",
        "hint_wrong": "Ne regarde que la flèche du milieu.",
        "hint_slow": "Trop lent. Réponds dès que tu la vois.",
        "ready_good": "C’est compris. Le vrai test dure environ 35 secondes.",
        "ready_no_go": "Tu as touché le cercle sur le 3. C’est le seul à laisser passer. Le vrai test dure environ 35 secondes.",
        "ready_missed": "Tu as manqué un ou deux chiffres. Touche le cercle à chaque fois, même dans le doute. Le vrai test dure environ 35 secondes.",
        "ready_arrows": "Le vrai test compte 12 séries de flèches et dure environ 15 secondes. Seule la flèche du milieu compte.",
        "focus_note": "Appuis sur un 3 : {slips} sur {no_go}. Autres chiffres touchés : {hits} sur {go}.",
        "impulse_note": "Bonnes réponses : {correct} sur {total}.",
        "said_paused": "Test en pause.",
        "share_title": "Test d’attention gratuit en une minute",
        "share_text": "Un test d’attention gratuit d’une minute, à faire dans ton navigateur.",
        "share_text_score": "J’ai obtenu {score} sur 100 à ce test d’attention d’une minute. C’est une estimation approximative, pas un test médical.",
        "copied": "Copié. Colle-le où tu veux.",
        "copy_failed": "Copie ce texte pour partager le test.",
    },
    "body": """
<h2>Que mesure ce test ?</h2>
<p>Les deux exercices sont des versions courtes de tâches utilisées dans la recherche sur l’attention. Ce sont aussi les deux premières parties du test de l’app Stilltide.</p>
<ul>
<li><strong>Garder ta concentration.</strong> Toucher le cercle à presque chaque chiffre devient vite automatique. Se retenir sur le 3 demande de l’attention, et c’est pour ça qu’on se trompe facilement.</li>
<li><strong>Ignorer les distractions.</strong> Les flèches extérieures pointent parfois du mauvais côté. Il faut répondre à celle du milieu sans suivre les autres.</li>
</ul>

<h2>Comment le score est-il calculé ?</h2>
<p>Chaque partie reçoit un score de 0 à 100, avec les mêmes formules que dans l’app :</p>
<ul>
<li><strong>Garder ta concentration :</strong> la moitié du score récompense le fait de ne pas toucher le cercle sur un 3, 35 % viennent des autres chiffres touchés et 15 % de la vitesse.</li>
<li><strong>Ignorer les distractions :</strong> 45 % viennent de l’ensemble des bonnes réponses, 35 % des séries où les flèches ne pointent pas toutes du même côté et 20 % de la vitesse.</li>
</ul>
<p>Ton estimation combine les deux, avec un peu plus de poids pour la première (quatre parts contre trois). Dans l’app, le test comprend aussi une partie lecture, dure quatre minutes et compte plus d’essais : son score est donc différent.</p>

<h2>Qu’est-ce qu’un bon score ?</h2>
<p>Nous ne savons pas ce qui est habituel, et nous n’allons pas inventer une moyenne. Nous ne recueillons pas les résultats : il n’y a donc rien à quoi comparer le tien. La comparaison utile, c’est avec toi-même : même appareil, à peu près même heure, une fois par semaine. Un résultat isolé peut varier à cause du sommeil, du bruit ou d’une notification qui tombe mal.</p>

<h2>Peut-il me dire si j’ai un TDAH ?</h2>
<p>Non. Ce n’est ni un test médical ni un test psychologique, et aucun résultat obtenu ici ne veut dire que quelque chose va ou ne va pas. Si tes difficultés de concentration pèsent sur ton travail, tes études ou tes relations, parles-en à un médecin.</p>

<h2>Que devient mon résultat ?</h2>
<p>Rien ne quitte ton appareil. Le test s’exécute dans ton navigateur ; tes réponses et ton score ne nous sont pas envoyés et ne sont pas enregistrés. Ils disparaissent quand tu fermes ou recharges la page. Si tu utilises le bouton de partage, c’est toi qui choisis à qui envoyer le lien, et ton score n’est ajouté que si tu coches la case. Plus de détails dans la <a href="{{url:privacy}}">politique de confidentialité (en anglais)</a>.</p>

<h2>Le test est-il accessible ?</h2>
<p>Tu peux le faire au doigt, à la souris ou au clavier, et le mettre en pause à tout moment. C’est un test visuel en temps limité : il fonctionne donc mal avec un lecteur d’écran.</p>

<h2>Suivre ton attention plus longtemps</h2>
<p>Stilltide est une app iPhone gratuite qui contient le test complet de quatre minutes. Elle garde tes résultats de chaque semaine sur ton téléphone, prépare un plan pour réduire par paliers ton temps de vidéos courtes et entraîne ta concentration par petites séances.</p>
{{store_button}}
""",
}

PAGES["about"] = {
    "slug": "a-propos",
    "title": "À propos de Stilltide et de la société qui l’édite",
    "description": "Stilltide est une app iPhone gratuite éditée par Shakamize LTD, en Israël. Ce qu’elle fait, ce qu’elle ne fait pas, le calcul du score et nos coordonnées.",
    "date": "2026-12-25",
    "h1": "À propos de Stilltide",
    "sub": "Éditée par Shakamize LTD, Israël.",
    "body": """
<p>Stilltide est une app iPhone, en anglais, pour celles et ceux qui veulent passer moins de temps sur les vidéos courtes et retrouver leur concentration. Elle mesure ton attention, baisse ton budget de vidéos courtes d’un cran par semaine pendant huit semaines et entraîne ta concentration avec de petites séances chronométrées.</p>

<h2>Ce que Stilltide n’est pas</h2>
<ul>
<li><strong>Pas un produit médical.</strong> Stilltide ne diagnostique et ne traite rien, et rien dans l’app ni sur ce site ne constitue un avis médical. Si ton attention ou ton moral t’inquiètent, parles-en à un médecin.</li>
<li><strong>Pas encore un bloqueur d’apps.</strong> La mise en pause des apps avec la fonction Temps d’écran d’Apple est prévue dans une mise à jour. D’ici là, le budget de la semaine est un objectif que tu tiens toi-même.</li>
<li><strong>Pas une promesse.</strong> Chaque personne a sa propre attention. Nous pouvons te montrer tes chiffres, pas te dire de combien ils vont changer.</li>
</ul>

<h2>Comment fonctionne le score d’attention</h2>
<p>Le test de l’app dure environ quatre minutes et comporte trois parties :</p>
<ul>
<li><strong>Attention soutenue, 40 % du score.</strong> Toucher le cercle à chaque chiffre, sauf le 3.</li>
<li><strong>Contrôle des impulsions, 30 %.</strong> Choisir la direction de la flèche du milieu et ignorer les autres.</li>
<li><strong>Lecture, 30 %.</strong> Lire une courte histoire à ton rythme, puis répondre à trois questions.</li>
</ul>
<p>Le résultat est un nombre de 0 à 100. C’est une estimation pour te comparer à toi-même, semaine après semaine, et non un classement par rapport aux autres. Tu peux <a href="{{url:test}}">essayer la version d’une minute</a> dans ton navigateur.</p>

<h2>Comment l’app est financée</h2>
<p>Stilltide est gratuite pour le moment. Il n’y a rien à acheter dans l’app, elle n’affiche pas de pub, et nous ne recueillons pas tes données : il n’y en a donc aucune à vendre. Si nous ajoutons un jour des fonctions payantes, tu verras le prix et les conditions dans l’app avant de payer.</p>

<h2>Comment nous écrivons nos guides</h2>
<p>Quand nous citons une étude, nous donnons le lien vers la source, et quand les preuves ne sont pas claires, nous le disons. Si tu repères une erreur, signale-la-nous et nous vérifierons.</p>

<h2>Contact</h2>
<p>Écris à {{email}}, ou consulte la <a href="{{url:support}}">page d’assistance</a> pour les questions courantes.</p>
<p>Ta vie privée et nos conditions (en anglais) : <a href="{{url:privacy}}">politique de confidentialité</a> et <a href="{{url:terms}}">conditions d’utilisation</a>.</p>
""",
}

PAGES["doomscrolling"] = {
    "slug": "arreter-doomscrolling",
    "title": "Arrêter le doomscrolling : 7 changements utiles | Stilltide",
    "description": "Comment arrêter de scroller sans renoncer à ton téléphone : repère tes heures à risque, ajoute un frein, baisse ta limite peu à peu, prévois autre chose.",
    "h1": "Comment arrêter le doomscrolling",
    "sub": "Sept changements pour arrêter de scroller plus facilement, dès ce soir.",
    "published": "2026-12-25",
    "date": "2026-12-25",
    "date_text": "25 décembre 2026",
    "body": """
<p>Le doomscrolling, c’est continuer à faire défiler un fil d’actu bien après que le plaisir est passé. Un fil n’a pas de dernière page : rien ne te dit d’arrêter. C’est donc autant une question de conception que de volonté, et la solution consiste à remettre des points d’arrêt.</p>
<p class="note">En bref : repère les moments où tu scrolles, rends l’app plus lente à ouvrir à ces moments-là, baisse un peu ta limite chaque semaine et décide à l’avance de ce que tu feras à la place.</p>

<h2>1. Regarde ton vrai chiffre</h2>
<p>Sur iPhone, ouvre Réglages, puis Temps d’écran, et regarde ton activité de la semaine. Note deux choses : l’app qui te prend le plus de temps et les heures où ça se passe. La plupart des gens découvrent une ou deux zones à risque, comme le lit ou le retour du travail. Ce sont les seules à régler.</p>

<h2>2. Coupe les invitations</h2>
<p>Beaucoup de sessions commencent par une notification, pas par une décision. Dans Réglages, puis Notifications, désactive les alertes de toutes les apps avec un fil d’actu. Garde les messages des vraies personnes.</p>

<h2>3. Ajoute quelques secondes d’effort</h2>
<p>Les automatismes ont besoin de vitesse. Retire ces apps de ton écran d’accueil, déconnecte-toi après chaque session, ou supprime l’app et passe par le site web. Tu peux toujours y aller. Il faut juste le vouloir.</p>

<h2>4. Garde le téléphone loin du lit</h2>
<p>Mets-le à charger à l’autre bout de la pièce et prends un vrai réveil. Si ta pire heure est la dernière de la journée, ce seul changement peut faire plus que tous les autres.</p>

<h2>5. Réduis par paliers au lieu de tout arrêter</h2>
<p>Si tu scrolles 75 minutes par jour, une limite à zéro est facile à dépasser, et facile à abandonner. Essaie 60 cette semaine et 50 la suivante. Les petites baisses se vivent bien, et en deux mois elles s’additionnent. Notre guide pour <a href="{{url:reels}}">réduire les Reels et les Shorts</a> donne un exemple complet sur huit semaines.</p>

<h2>6. Trouve d’abord un remplacement</h2>
<p>L’envie de scroller arrive souvent avec l’ennui, la fatigue ou une chose qu’on évite. Prévois une réponse facile pour chaque cas : un livre près du lit, une petite marche, deux minutes sur la tâche que tu repousses. Décide maintenant, car sur le moment, tu choisiras mal.</p>

<h2>7. Prévois la mauvaise journée</h2>
<p>Il y aura un soir où la limite volera en éclats. Une mauvaise journée n’efface pas une bonne semaine. Reprends la même limite le lendemain, sans la baisser davantage pour te punir.</p>

<h2>Combien de temps faut-il ?</h2>
<p>Cela varie beaucoup d’une personne à l’autre : méfie-toi de quiconque te promet un nombre de jours. Suis plutôt ta moyenne de la semaine. Si elle est plus basse que le mois dernier, ça marche.</p>

<h2>Comment Stilltide t’aide</h2>
<p>Stilltide est une app iPhone gratuite construite autour des étapes 5 et 6. Elle prépare un plan de huit semaines qui baisse un peu ton budget de vidéos courtes chaque semaine et te propose de petites séances de concentration à faire à la place. Le blocage des apps avec la fonction Temps d’écran d’Apple arrivera dans une mise à jour ; d’ici là, le budget est un objectif que tu tiens toi-même.</p>
{{store_button}}

<h2>Quand c’est plus qu’une habitude</h2>
<p>Si le scroll va de pair avec de l’anxiété, un moral bas ou un mauvais sommeil, et que ça ne passe pas, parles-en à un médecin ou à un autre professionnel qualifié. Une app ne remplace pas cette aide.</p>
""",
}

PAGES["reels"] = {
    "slug": "arreter-reels-shorts",
    "title": "Arrêter de regarder des Reels et des Shorts sur iPhone",
    "description": "Peut-on bloquer les Reels, les Shorts ou TikTok sur iPhone ? Ce que Temps d’écran permet ou non, comment fixer une limite, et un plan de huit semaines.",
    "h1": "Comment arrêter de regarder des Reels et des Shorts sur iPhone",
    "sub": "Les réglages utiles, ce qu’ils ne peuvent pas faire et une méthode pour réduire semaine après semaine.",
    "published": "2026-12-25",
    "date": "2026-12-26",
    "date_text": "26 décembre 2026",
    "body": """
<p>S’il est si difficile d’arrêter les vidéos courtes, c’est que chacune se termine avant que tu aies décidé de la regarder, et que la suivante a déjà commencé. Voici ce que ton iPhone peut y faire, ce qu’il ne peut pas faire, et comment réduire sans tout arrêter d’un coup.</p>

<h2>Peut-on bloquer seulement les Reels ou les Shorts ?</h2>
<p>Pas avec les outils d’Apple. Temps d’écran agit sur des apps entières : il peut limiter Instagram ou YouTube, mais pas les Reels ou les Shorts à l’intérieur.</p>
<p>YouTube a maintenant son propre réglage. Dans l’app, touche <strong>Vous</strong>, <strong>Paramètres</strong>, <strong>Gestion du temps</strong>, puis <strong>Limite du flux Shorts</strong>, et <a href="https://support.google.com/youtube/answer/16671528?hl=fr">choisis zéro</a>. Tu peux encore ignorer le message, et un Short isolé peut toujours apparaître. Voici <a href="{{url:turn-off-shorts}}">comment désactiver les Shorts de YouTube</a> en détail. Instagram n’a pas de réglage équivalent, mais tu peux <a href="{{url:block-reels}}">masquer la plupart des Reels</a>.</p>
<p>Pour tout le reste, il y a trois options pratiques :</p>
<ul>
<li><strong>Limiter toute l’app.</strong> C’est le plus simple, et ça marche bien si tu y regardes surtout des vidéos courtes.</li>
<li><strong>Supprimer l’app et utiliser le site web.</strong> Tu gardes les messages et la recherche, et la lenteur du site enlève une bonne partie de l’attrait.</li>
<li><strong>Séparer les usages.</strong> Regarde les vidéos longues sur un ordinateur ou une télé, et n’installe pas YouTube sur ton téléphone.</li>
</ul>

<h2>Comment fixer une limite quotidienne sur iPhone</h2>
<h3>Sur iOS 27</h3>
<ol>
<li>Ouvre <strong>Réglages</strong>, touche <strong>Temps d’écran</strong>, puis <strong>Temps accordés</strong>.</li>
<li>Touche une catégorie, par exemple celle des réseaux sociaux, et <a href="https://support.apple.com/fr-fr/guide/iphone/iphb0c7313c9/27/ios/27">règle la durée pour chaque jour</a>. La limite vaut pour toutes les apps de la catégorie.</li>
<li>Reviens dans Temps d’écran, ouvre <strong>Code et gestion</strong> et protège tes réglages avec un code. Certaines personnes demandent à un proche de le choisir.</li>
</ol>
<h3>Sur iOS 26 et versions antérieures</h3>
<ol>
<li>Ouvre <strong>Réglages</strong> et touche <strong>Temps d’écran</strong>. Active <strong>Activité dans les apps et sur les sites web</strong> si ce n’est pas déjà fait.</li>
<li>Touche <strong>Limites d’app</strong>, puis <strong>Ajouter une limite</strong>.</li>
<li>Choisis les apps, par exemple TikTok, Instagram et YouTube, puis touche <strong>Suivant</strong>.</li>
<li>Règle la durée et touche <strong>Ajouter</strong>.</li>
<li>Reviens en arrière et définis un <strong>code de Temps d’écran</strong>. Sans code, il suffit d’un geste pour ignorer la limite. Certaines personnes demandent à un proche de le choisir.</li>
</ol>

<h2>Baisse la limite d’un cran par semaine</h2>
<p>Pars de ce que tu regardes vraiment aujourd’hui, pas de ce que tu aimerais regarder. Cet exemple commence à 75 minutes par jour. Les plans de Stilltide baissent de la même façon, à partir d’un budget de départ de 30, 45, 60 ou 90 minutes :</p>
<table><thead><tr><th scope="col">Semaine</th><th scope="col">Minutes par jour</th></tr></thead><tbody><tr><td>1</td><td>75</td></tr><tr><td>2</td><td>60</td></tr><tr><td>3</td><td>50</td></tr><tr><td>4</td><td>35</td></tr><tr><td>5</td><td>25</td></tr><tr><td>6</td><td>20</td></tr><tr><td>7</td><td>15</td></tr><tr><td>8</td><td>10</td></tr></tbody></table>
<p>Si une semaine est trop dure, recommence-la. La direction compte plus que la vitesse.</p>

<h2>Rends la première vidéo moins probable</h2>
<ul>
<li>Désactive les notifications de toutes les apps de vidéos courtes.</li>
<li>Retire ces apps de ton écran d’accueil : pour en ouvrir une, il faudra la chercher.</li>
<li>Ne les ouvre ni au lit ni aux toilettes. On y perd facilement la notion du temps.</li>
<li>Efface de temps en temps ton historique de visionnage : le fil saura moins bien ce qui t’accroche.</li>
</ul>

<h2>Comment Stilltide t’aide</h2>
<p>Stilltide est une app iPhone gratuite qui prépare le plan par paliers pour toi, teste ton attention chaque semaine et te propose de petites séances de concentration pour remplacer le scroll. Elle ne peut pas encore bloquer d’apps : cela passe par la fonction Temps d’écran d’Apple et arrivera dans une mise à jour. À ce moment-là, elle mettra en pause des apps entières, pour la raison expliquée plus haut.</p>
{{store_button}}
""",
}

PAGES["attention"] = {
    "slug": "ameliorer-concentration",
    "title": "Améliorer sa concentration : un plan simple | Stilltide",
    "description": "Comment améliorer sa concentration et sa capacité d’attention : ce que dit la recherche sur les vidéos courtes, et un plan de séances courtes à suivre.",
    "h1": "Comment améliorer sa concentration",
    "sub": "Ce que la recherche montre, ce qu’elle ne montre pas, et un plan d’entraînement simple.",
    "published": "2026-12-25",
    "date": "2026-12-26",
    "date_text": "26 décembre 2026",
    "body": """
<p>Si une page de livre te paraît plus longue qu’avant, ça n’arrive pas qu’à toi. La bonne nouvelle, c’est que la durée pendant laquelle tu restes sur une seule chose est en partie une habitude, et qu’une habitude se travaille.</p>

<h2>Les vidéos courtes nuisent-elles à l’attention ?</h2>
<p>Il existe un lien, mais la cause n’est pas établie. Une <a href="https://pubmed.ncbi.nlm.nih.gov/41231585/">synthèse de 2025 portant sur 71 études (en anglais)</a> et plus de 98 000 personnes a examiné les vidéos courtes, les capacités cognitives et la santé mentale. Dans les études qui l’ont mesuré, un usage plus intensif allait de pair avec une attention et un contrôle des impulsions plus faibles. Ce type d’études ne permet pas de savoir ce qui vient en premier. Les vidéos courtes usent peut-être l’attention, ou bien les personnes qui ont déjà du mal à se concentrer en regardent davantage.</p>
<p>Dans les deux cas, l’expérience ne coûte pas grand-chose. Dans un <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11834938/">essai de 2025 (en anglais)</a>, des personnes ayant accepté de bloquer l’internet mobile de leur téléphone pendant deux semaines ont légèrement amélioré leur attention soutenue, même si la plupart n’ont pas gardé le blocage tout du long. Regardes-en moins pendant quelques semaines, entraîne ta concentration et vois ce qui change pour toi.</p>

<h2>1. Mesure ton point de départ</h2>
<p>Choisis quelque chose que tu peux répéter. Lis un livre et note combien de minutes passent avant que tu prennes ton téléphone. Fais-le trois fois et calcule la moyenne. C’est ton point de départ.</p>
<p>Pour une deuxième mesure rapide, fais notre <a href="{{url:test}}">test d’attention gratuit d’une minute</a> le même jour chaque semaine.</p>

<h2>2. Entraîne-toi juste au-delà</h2>
<p>Règle un minuteur un peu au-dessus de ta moyenne, même si ça ne fait que trois minutes. Fais une seule chose jusqu’à la sonnerie. Si tu tiens sans décrocher, ajoute une minute ou deux la fois suivante. Sinon, garde la même durée.</p>
<table><thead><tr><th scope="col">Étape</th><th scope="col">Durée</th><th scope="col">Passe à la suite quand</th></tr></thead><tbody><tr><td>Démarrer</td><td>2 à 3 minutes</td><td>Tu termines sans décrocher</td></tr><tr><td>Progresser</td><td>5 à 8 minutes</td><td>Ça te paraît normal</td></tr><tr><td>Tenir</td><td>10 à 15 minutes</td><td>Tu y arrives presque tous les jours</td></tr></tbody></table>

<h2>3. Compte les décrochages, pas les minutes</h2>
<p>Une heure avec dix coups d’œil au téléphone n’est pas une heure de concentration. Laisse le téléphone dans une autre pièce, ferme les onglets inutiles et compte chaque fois que tu décroches. Faire baisser ce nombre, voilà le vrai entraînement.</p>

<h2>4. Réduis les fils d’actu les plus rapides</h2>
<p>Difficile de t’entraîner dix minutes par jour à rester sur une seule chose si tu t’entraînes à l’inverse pendant deux heures. Pas besoin de tout arrêter. <a href="{{url:reels}}">Baisse ton temps de vidéos courtes d’un cran par semaine</a>.</p>

<h2>5. Protège les bases</h2>
<p>Se concentrer est plus dur quand on manque de sommeil. Avant d’accuser ton attention, repense à tes dernières nuits, puis au temps passé sans faire de pause.</p>

<h2>6. Vérifie chaque semaine</h2>
<p>Refais ton test le même jour chaque semaine, à peu près à la même heure. Un résultat isolé varie beaucoup : regarde la tendance sur un mois.</p>

<h2>Comment Stilltide t’aide</h2>
<p>Stilltide est une app iPhone gratuite qui s’occupe de la mesure et du plan. Un test de quatre minutes porte sur l’attention soutenue, le contrôle des impulsions et la lecture. Les séances commencent à deux minutes et vont jusqu’à quinze, et quitter l’app compte comme un décrochage. Le score est une estimation pour ton suivi personnel, pas un test médical.</p>
{{store_button}}

<h2>Quand en parler à quelqu’un</h2>
<p>Si tes difficultés de concentration durent depuis longtemps, ou si elles pèsent sur ton travail, tes études ou tes relations, parles-en à un médecin. Le TDAH, l’anxiété ou la dépression, par exemple, peuvent affecter l’attention et demandent une véritable évaluation.</p>
""",
}

PAGES["support"] = {
    "slug": "assistance",
    "title": "Assistance et questions fréquentes | Stilltide",
    "description": "De l’aide pour l’app iPhone Stilltide : le calcul du score d’attention, l’arrivée du blocage des apps, la remise à zéro des données et comment nous écrire.",
    "h1": "Assistance",
    "sub": "De l’aide pour Stilltide sur iPhone.",
    "date": "2026-12-25",
    "body": """
<p class="note">Signale un problème ou pose une question à {{email}}. Nous répondons en général en quelques jours.</p>
<p>Si quelque chose ne fonctionne pas, indique-nous le modèle de ton iPhone, ta version d’iOS et ce que tu as vu. Merci de ne pas envoyer d’informations médicales.</p>

<h2>Comment mon score d’attention est-il calculé ?</h2>
<p>Le test de quatre minutes comporte trois parties : concentration (toucher le cercle à chaque chiffre, sauf le 3), contrôle des impulsions (la direction de la flèche du milieu) et lecture (compréhension et rythme). Ton score combine les trois. C’est une estimation pour ton suivi personnel, pas un test médical.</p>

<h2>Pourquoi mon score est-il différent sur ce site ?</h2>
<p>Le <a href="{{url:test}}">test d’attention d’une minute</a> de ce site est une version plus courte, sans la partie lecture. Son score ne se compare pas à celui de l’app.</p>

<h2>Pourquoi ne puis-je pas encore bloquer des apps ?</h2>
<p>Le blocage des apps passe par la fonction Temps d’écran d’Apple et sera activé dans une prochaine mise à jour. D’ici là, ton budget de la semaine est un objectif que tu tiens toi-même, et tes tests et tes séances comptent quand même.</p>

<h2>Stilltide peut-elle bloquer seulement les Reels ou les Shorts dans une app ?</h2>
<p>Non. Sur iPhone, Temps d’écran agit sur des apps entières : avec cette fonction, Stilltide pourra mettre une app en pause, mais pas une section à l’intérieur.</p>

<h2>Comment repartir de zéro ?</h2>
<p>Dans l’app, ouvre Settings (l’engrenage de l’écran d’accueil), puis choisis Reset all data (« effacer toutes les données »).</p>

<h2>Mes données restent-elles privées ?</h2>
<p>Oui. Tout reste sur ton iPhone. Lis la <a href="{{url:privacy}}">politique de confidentialité</a> et les <a href="{{url:terms}}">conditions d’utilisation</a> (en anglais).</p>
""",
}
