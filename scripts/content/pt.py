"""Brazilian Portuguese content for getstilltide.com. Same keys as en.py; see scripts/build.py for how this is used.

"title", "description", "alt", "aria" and everything in "strings" are plain text; other values may be HTML.
"""

LANG = {
    "name": "Português",
    "lang": "pt-BR",
    "hreflang": "pt-BR",
    "og_locale": "pt_BR",
    "dir": "ltr",
}

# Shared by all pages
UI = {
    "skip": "Ir para o conteúdo",
    "nav_main": "Principal",
    "nav_footer": "Rodapé",
    "language": "Idioma",
    "home": "Início",
    "how": "Como funciona",
    "guides": "Guias",
    "questions": "Dúvidas",
    "test": "Teste de atenção",
    "about": "Sobre",
    "support": "Ajuda",
    "privacy": "Privacidade (em inglês)",
    "terms": "Termos de Serviço (em inglês)",
    "get_app": "Baixar o app",
    "get_store": "Baixar na App Store",
    "get_store_long": "Baixe o Stilltide na App Store",
    "app_language_note": "O app está disponível só em inglês.",
    "keep_reading": "Continue lendo",
    "updated": "Atualizado em {date}.",
    "og_image_alt": "Stilltide, com seu logotipo de onda e um celular mostrando o app",
}

PAGES = {}

PAGES["home"] = {
    "title": "Stilltide: pare de rolar o feed e recupere o foco",
    "description": "App grátis para iPhone que mede sua atenção em 4 minutos, define um limite de vídeos curtos que diminui a cada semana e treina seu foco. Sem conta e sem anúncios.",
    "og_title": "Stilltide: menos feed, mais foco",
    "app_description": "Um app grátis para iPhone que mede sua atenção, define um limite de vídeos curtos que diminui a cada semana e treina seu foco com sessões rápidas. O app está em inglês.",
    "date": "2026-12-25",
    "h1": "Seu feed faz barulho demais. Deixe a maré baixar.",
    "lede": "O Stilltide é um app grátis para iPhone que ajuda você a parar de rolar o feed sem fim. Ele mede sua atenção em quatro minutos, define um limite diário de vídeos curtos que diminui um pouco a cada semana e ajuda você a recuperar o foco com sessões curtas e tranquilas.",
    "hero_test_link": "Faça o teste de atenção de um minuto",
    "hero_meta": "Grátis para iPhone. Sem conta e sem anúncios.",
    "hero_alt": "Tela Proof do Stilltide com dados de exemplo: o nível de atenção sobe de 54 para 71 em cinco semanas enquanto os vídeos curtos caem de 85 para 44 minutos por dia",
    "hero_caption": "Dados de exemplo. A linha de vídeos vai chegar com o Tempo de Uso, em uma atualização.",
    "how_h": "Quatro passos, uma semana de cada vez",
    "how_intro": "Nada de parar de uma hora para a outra, e nada de culpa. Você começa de onde está e desce um degrau de cada vez.",
    "steps": [
        {
            "title": "Descubra seu ponto de partida",
            "text": "Um teste de quatro minutos em três partes curtas: atenção sustentada, controle de impulsos e leitura. Você recebe uma pontuação para ir superando. É uma estimativa para acompanhar seu progresso, não um exame médico. <a href=\"{{url:test}}\">Experimente a versão de um minuto no navegador</a>.",
            "alt": "O teste de atenção: toque no círculo em todos os números, menos no 3",
        },
        {
            "title": "Um limite que diminui aos poucos",
            "text": "Diga ao Stilltide mais ou menos quanto tempo de vídeos curtos você vê por dia. Ele monta um plano de oito semanas que corta um pouquinho a cada semana. Enquanto o bloqueio de apps não chega, o limite é uma meta que depende só de você.",
            "alt": "O plano de redução: de 75 para 10 minutos por dia em 8 semanas",
        },
        {
            "title": "Treine em sessões curtas",
            "text": "Leia, estude ou trabalhe por dois minutos, depois três, até chegar a quinze. Sair do app conta como interrupção, então seu progresso é de verdade. Se você termina uma sessão sem interrupções, a próxima fica um pouco mais longa.",
            "alt": "O timer de uma sessão de foco de 6 minutos",
        },
        {
            "title": "Refaça o teste toda semana",
            "text": "Faça o teste de novo a cada semana e veja a linha se mover. Descubra onde você evoluiu: atenção, controle de impulsos ou leitura.",
            "alt": "O gráfico de progresso: a pontuação de atenção sobe de 54 para 71 em cinco semanas",
        },
    ],
    "stair_h": "De 75 para 10 minutos, sem parar de uma vez",
    "stair_text": "Largar tudo de um dia para o outro pode ser difícil de manter. O Stilltide baixa um degrau por semana no seu limite diário de vídeos curtos. Cada mudança parece pequena, e em dois meses elas se somam.",
    "stair_aria": "Plano de exemplo: 75, 60, 50, 35, 25, 20, 15 e 10 minutos por dia ao longo de oito semanas",
    "stair_first": "Semana 1",
    "stair_unit": "Minutos por dia (exemplo)",
    "stair_last": "Semana 8",
    "private_h": "Privado desde o início",
    "private": [
        {"title": "Sem conta", "text": "Abra o app e comece. Não precisa se cadastrar em nada."},
        {"title": "Sem anúncios nem rastreamento", "text": "O app não tem código de análise de uso nem de publicidade."},
        {"title": "Tudo fica no seu iPhone", "text": "Suas pontuações e seu plano nunca saem do seu celular. <a href=\"{{url:privacy}}\">Leia a política de privacidade (em inglês)</a>."},
    ],
    "faq": [
        {"q": "O Stilltide é grátis?", "a": "Sim. Baixar e usar o Stilltide é grátis, e não há anúncios."},
        {"q": "Ele bloqueia o Instagram, o TikTok ou o YouTube?", "a": "Ainda não. O bloqueio de apps usa o Tempo de Uso da Apple e vai chegar em uma atualização. No iPhone, o Tempo de Uso funciona com apps inteiros, então o Stilltide vai poder pausar um app quando seu tempo do dia acabar, mas não só os Reels ou os Shorts dentro dele."},
        {"q": "A pontuação de atenção é um exame médico?", "a": "Não. É uma estimativa para acompanhar seu próprio progresso ao longo do tempo. Ela não diagnostica nada."},
        {"q": "Em quais celulares funciona?", "a": "Em iPhones com iOS 16 ou posterior."},
        {"q": "Onde encontro ajuda?", "a": "Na <a href=\"{{url:support}}\">página de ajuda</a>."},
    ],
    "still_h": "Deixe a água se acalmar.",
    "still_text": "Percebeu como ela foi ficando calma enquanto você lia? A ideia é essa.",
}

PAGES["test"] = {
    "slug": "teste-de-atencao",
    "title": "Teste de atenção grátis: 1 minuto, sem cadastro | Stilltide",
    "description": "Faça um teste de atenção grátis no navegador: duas tarefas curtas, um minuto, sem cadastro. O resultado fica no seu aparelho. Não é um exame médico.",
    "date": "2026-12-25",
    "h1": "Teste de atenção grátis de um minuto",
    "lede": "Duas tarefas curtas: uma para manter a atenção e outra para ignorar distrações. Sem cadastro, e o resultado não sai desta aba do navegador.",
    # The test itself, in the order people see it
    "stage": {
        "aria": "Teste de atenção",
        "noscript": "O teste precisa de JavaScript. Ative-o no navegador e recarregue a página.",
        "part1": "Parte 1 de 2",
        "numbers_h": "Toque em todos os números, menos no <em>3</em>",
        "numbers_text": "Os números aparecem um de cada vez, mais ou menos um por segundo. Toque no círculo sempre que aparecer um. Se for um 3, não faça nada.",
        "numbers_keys": "No teclado, aperte a barra de espaço.",
        "practise": "Praticar primeiro",
        "skip_practice": "Começar sem praticar",
        "ready_h": "Fim do treino",
        "go": "Começar o teste",
        "practise_again": "Praticar de novo",
        "numbers_ask": "Toque em todos os números, menos no <em>3</em>",
        "circle_aria": "Toque em todos os números, menos no 3",
        "pause": "Pausar",
        "part2": "Parte 2 de 2",
        "arrows_h": "Olhe só para a seta do meio",
        "arrows_text": "Você vai ver cinco setas em fila. Escolha para que lado a do meio aponta e ignore as outras quatro.",
        "example_aria": "Exemplo: a seta do meio aponta para a esquerda e as outras quatro apontam para a direita",
        "example_text": "Neste exemplo, a resposta é esquerda.",
        "arrows_keys": "No teclado, aperte a seta para a esquerda ou para a direita.",
        "arrows_ask": "Para que lado aponta a seta do meio?",
        "left": "Esquerda",
        "right": "Direita",
        "paused_h": "Em pausa",
        "paused_text": "Sem pressa. Quando continuar, você volta ao mesmo ponto.",
        "resume": "Continuar",
        "stop": "Sair do teste",
        "invalid_h": "Desta vez não deu para pontuar",
        "invalid_text": "Foram poucas respostas para calcular uma pontuação justa. Tente de novo quando tiver um minuto tranquilo.",
        "result_label": "Sua estimativa",
        "result_outof": "de 100",
        "focus": "Manter a atenção",
        "impulse": "Ignorar distrações",
        "result_text": "Esta é uma versão curta, então encare o número como uma estimativa aproximada para seu próprio acompanhamento. Não é um exame médico e não dá para comparar com a pontuação do teste de quatro minutos do app Stilltide.",
        "retry": "Refazer o teste",
        "share": "Compartilhar este teste",
        "share_score": "Incluir minha pontuação",
        "copy_aria": "Texto para copiar",
    },
    # Text the test fills in while it runs
    "strings": {
        "count": "{n} de {total}",
        "practice": "Treino",
        "hint_no_go": "Era um 3. Deixe passar.",
        "hint_missed": "Nesse era para tocar.",
        "hint_right": "Certo.",
        "hint_wrong": "Olhe só para a seta do meio.",
        "hint_slow": "Demorou. Responda assim que aparecer.",
        "ready_good": "Você pegou o jeito. O teste para valer dura uns 35 segundos.",
        "ready_no_go": "Você tocou no 3, e é ele que você deve deixar passar. O teste para valer dura uns 35 segundos.",
        "ready_missed": "Algum número escapou. Toque em cada um, mesmo na dúvida. O teste para valer dura uns 35 segundos.",
        "ready_arrows": "O teste para valer tem 12 fileiras e dura uns 15 segundos. Só a seta do meio conta.",
        "focus_note": "Toques no 3: {slips} de {no_go}. Toques nos outros números: {hits} de {go}.",
        "impulse_note": "Acertos: {correct} de {total}.",
        "said_paused": "Teste em pausa.",
        "share_title": "Teste de atenção grátis de um minuto",
        "share_text": "Um teste de atenção grátis, de um minuto, para fazer no navegador.",
        "share_text_score": "Fiz {score} de 100 neste teste de atenção de um minuto. É uma estimativa aproximada, não um exame médico.",
        "copied": "Copiado. Cole onde quiser.",
        "copy_failed": "Copie este texto para compartilhar o teste.",
    },
    "body": """
<h2>O que este teste mede?</h2>
<p>As duas tarefas são versões curtas de testes usados em pesquisas sobre atenção, e são também as duas primeiras partes do teste do app Stilltide.</p>
<ul>
<li><strong>Manter a atenção.</strong> Tocar em quase todos os números logo vira automático. Segurar o dedo bem na hora do 3 exige atenção, e por isso é fácil errar.</li>
<li><strong>Ignorar distrações.</strong> Às vezes as setas das pontas apontam para o lado errado. Você precisa responder pela do meio sem ir atrás das outras.</li>
</ul>

<h2>Como a pontuação é calculada?</h2>
<p>Cada parte recebe uma pontuação de 0 a 100, com as mesmas fórmulas do app:</p>
<ul>
<li><strong>Manter a atenção:</strong> metade da pontuação vem de não tocar no 3, 35% de tocar nos outros números e 15% da velocidade.</li>
<li><strong>Ignorar distrações:</strong> 45% vêm do total de acertos, 35% das fileiras em que as setas não combinam e 20% da velocidade.</li>
</ul>
<p>Sua estimativa junta as duas, com um peso um pouco maior para a primeira (quatro partes contra três). O teste do app também tem uma parte de leitura, leva quatro minutos e usa mais tentativas, então a pontuação dele é outro número.</p>

<h2>Qual pontuação é boa?</h2>
<p>Não sabemos qual é a mais comum e não vamos inventar uma média. Como não coletamos resultados, não há com o que comparar o seu. A comparação que ajuda é com seus próprios resultados: mesmo aparelho, mais ou menos no mesmo horário, uma vez por semana. Um resultado isolado pode variar por causa do sono, do barulho ou de uma notificação fora de hora.</p>

<h2>Ele pode dizer se eu tenho TDAH?</h2>
<p>Não. Este não é um teste médico nem psicológico, e nenhum resultado aqui significa que há ou não há algo errado. Se a dificuldade de concentração atrapalha seu trabalho, seus estudos ou seus relacionamentos, procure um médico.</p>

<h2>O que acontece com o meu resultado?</h2>
<p>Nada sai do seu aparelho. O teste roda no seu navegador, e seus toques e sua pontuação não são enviados para nós nem ficam salvos. Eles somem quando você fecha ou recarrega a página. Se usar o botão de compartilhar, é você quem escolhe para quem vai o link, e sua pontuação só entra se você marcar a caixinha. Saiba mais na <a href="{{url:privacy}}">política de privacidade (em inglês)</a>.</p>

<h2>O teste é acessível?</h2>
<p>Dá para fazer com toque, mouse ou teclado e pausar quando quiser. É um teste visual e com tempo limitado, então não funciona bem com leitor de tela.</p>

<h2>Acompanhe por mais tempo</h2>
<p>O Stilltide é um app grátis para iPhone com o teste completo de quatro minutos. Ele guarda seus resultados semanais no celular, monta um plano para reduzir aos poucos seu tempo de vídeos curtos e treina seu foco com sessões rápidas.</p>
{{store_button}}
""",
}

PAGES["about"] = {
    "slug": "sobre",
    "title": "Sobre o Stilltide e a empresa por trás do app",
    "description": "O Stilltide é um app grátis para iPhone publicado pela Shakamize LTD, Israel. O que ele faz, o que não faz, como funciona a pontuação e como falar conosco.",
    "date": "2026-12-25",
    "h1": "Sobre o Stilltide",
    "sub": "Publicado pela Shakamize LTD, Israel.",
    "body": """
<p>O Stilltide é um app para iPhone feito para quem quer passar menos tempo vendo vídeos curtos e recuperar o foco. Ele mede sua atenção, baixa um degrau por semana no seu limite de vídeos curtos, durante oito semanas, e treina seu foco com sessões curtas cronometradas. O app está disponível só em inglês.</p>

<h2>O que ele não é</h2>
<ul>
<li><strong>Não é um produto médico.</strong> O Stilltide não diagnostica nem trata nada, e nada no app ou neste site é orientação médica. Se sua atenção ou seu humor preocupam você, converse com um médico.</li>
<li><strong>Ainda não bloqueia apps.</strong> Pausar apps com o Tempo de Uso da Apple está previsto para uma atualização. Até lá, o limite semanal é uma meta que depende só de você.</li>
<li><strong>Não é uma promessa.</strong> A atenção de cada pessoa é diferente. Podemos mostrar os seus números, mas não dizer quanto eles vão mudar.</li>
</ul>

<h2>Como funciona a pontuação de atenção</h2>
<p>O teste do app leva uns quatro minutos e tem três partes:</p>
<ul>
<li><strong>Atenção sustentada, 40% da pontuação.</strong> Tocar em todos os números, menos no 3.</li>
<li><strong>Controle de impulsos, 30%.</strong> Escolher para que lado aponta a seta do meio e ignorar as outras.</li>
<li><strong>Leitura, 30%.</strong> Ler uma história curta no seu ritmo e depois responder a três perguntas sobre ela.</li>
</ul>
<p>O resultado é um número de 0 a 100. É uma estimativa para comparar seus próprios resultados, semana a semana, e não um ranking com outras pessoas. Você pode <a href="{{url:test}}">experimentar a versão de um minuto</a> no navegador.</p>

<h2>Como o app se mantém</h2>
<p>Por enquanto, o Stilltide é grátis. Não há nada para comprar no app, ele não mostra anúncios e nós não coletamos seus dados, então não há dados para vender. Se um dia criarmos recursos pagos, você vai ver o preço e as condições no app antes de pagar.</p>

<h2>Como escrevemos nossos guias</h2>
<p>Colocamos o link da fonte quando citamos uma pesquisa e avisamos quando as evidências não são claras. Se encontrar um erro, conte para a gente e vamos verificar.</p>

<h2>Contato</h2>
<p>Escreva para {{email}} ou veja as perguntas mais comuns na <a href="{{url:support}}">página de ajuda</a>.</p>
<p>Sua privacidade e nossas condições: <a href="{{url:privacy}}">Política de Privacidade</a> e <a href="{{url:terms}}">Termos de Serviço</a>, ambos em inglês.</p>
""",
}

PAGES["doomscrolling"] = {
    "slug": "como-parar-de-rolar-o-feed",
    "title": "Como parar de rolar o feed: 7 mudanças úteis | Stilltide",
    "description": "Como parar com o doomscrolling sem largar o celular: descubra seus horários críticos, crie obstáculos, reduza o limite aos poucos e ache um substituto.",
    "h1": "Como parar de rolar o feed",
    "sub": "Sete mudanças para largar o feed com mais facilidade, a partir de hoje à noite.",
    "published": "2026-12-25",
    "date": "2026-12-25",
    "date_text": "25 de dezembro de 2026",
    "body": """
<p>Doomscrolling é continuar rolando o feed muito depois de a graça ter acabado. O feed não tem última página, então nada avisa que é hora de parar. Por isso, o problema é de design tanto quanto de força de vontade, e a saída é colocar de volta os pontos de parada.</p>
<p class="note">Em resumo: descubra quando você rola o feed, faça o app demorar mais para abrir nesses horários, baixe um pouco seu limite diário a cada semana e decida com antecedência o que vai fazer no lugar.</p>

<h2>1. Olhe para o seu número real</h2>
<p>No iPhone, abra Ajustes, toque em Tempo de Uso e veja sua atividade da semana. Repare em duas coisas: qual app toma mais tempo e em que horários isso acontece. A maioria das pessoas encontra um ou dois momentos críticos, como na cama ou logo depois do trabalho. Você só precisa resolver esses.</p>

<h2>2. Desligue os convites</h2>
<p>Muitas sessões começam com uma notificação, não com uma decisão. Em Ajustes, toque em Notificações e desative os avisos de todos os apps com feed. Mantenha os das mensagens de pessoas de verdade.</p>

<h2>3. Crie alguns segundos de obstáculo</h2>
<p>Hábitos automáticos dependem de rapidez. Tire os apps com feed da tela de início, saia da conta depois de cada uso ou apague o app e use o site. Você ainda consegue entrar. Só precisa querer de verdade.</p>

<h2>4. Deixe o celular longe da cama</h2>
<p>Carregue o aparelho do outro lado do quarto e use um despertador separado. Se a sua pior hora é a última do dia, só essa mudança talvez faça mais do que todas as outras.</p>

<h2>5. Diminua aos poucos em vez de cortar tudo</h2>
<p>Se você rola o feed por 75 minutos por dia, um limite zero é fácil de furar e fácil de abandonar. Tente 60 nesta semana e 50 na próxima. Cortes pequenos são mais fáceis de levar, e em dois meses eles se somam. Nosso guia para <a href="{{url:reels}}">parar de ver Reels e Shorts</a> traz um exemplo completo de oito semanas.</p>

<h2>6. Escolha antes o que vai entrar no lugar</h2>
<p>A vontade de rolar o feed costuma vir quando bate o tédio, o cansaço ou a vontade de fugir de alguma coisa. Escolha algo fácil para cada caso: um livro ao lado da cama, uma caminhada curta, dois minutos naquela tarefa que você está adiando. Decida agora, porque na hora você não vai decidir bem.</p>

<h2>7. Conte com um dia ruim</h2>
<p>Em alguma noite o limite vai para o espaço. Um dia ruim não apaga uma semana boa. Volte ao mesmo limite amanhã e não corte ainda mais como castigo.</p>

<h2>Quanto tempo leva?</h2>
<p>Varia muito de pessoa para pessoa, então desconfie de quem promete um número de dias. Em vez disso, acompanhe sua média semanal. Se ela está menor do que no mês passado, está funcionando.</p>

<h2>Como o Stilltide ajuda</h2>
<p>O Stilltide é um app grátis para iPhone criado em torno dos passos 5 e 6. Ele monta um plano de oito semanas que baixa um pouco seu limite de vídeos curtos a cada semana e oferece sessões rápidas de foco para fazer no lugar. O bloqueio de apps pelo Tempo de Uso da Apple vai chegar em uma atualização; até lá, o limite é uma meta que depende só de você.</p>
{{store_button}}

<h2>Quando é mais do que um hábito</h2>
<p>Se rolar o feed está ligado a ansiedade, desânimo ou noites mal dormidas que não melhoram, converse com um médico ou outro profissional qualificado. Um app não substitui isso.</p>
""",
}

PAGES["reels"] = {
    "slug": "como-parar-de-ver-reels-e-shorts",
    "title": "Como parar de ver Reels e Shorts no iPhone | Stilltide",
    "description": "Dá para bloquear Reels, Shorts ou TikTok no iPhone? O que o Tempo de Uso faz e não faz, como definir um limite diário e um plano de oito semanas.",
    "h1": "Como parar de ver Reels e Shorts no iPhone",
    "sub": "Os ajustes que ajudam, o que eles não fazem e um jeito de reduzir semana a semana.",
    "published": "2026-12-25",
    "date": "2026-12-26",
    "date_text": "26 de dezembro de 2026",
    "body": """
<p>É difícil parar de ver vídeos curtos porque cada um acaba antes de você decidir se quer assistir, e o próximo já começou. Veja o que o iPhone pode fazer a respeito, o que não pode e como reduzir sem parar de uma vez.</p>

<h2>Dá para bloquear só os Reels ou os Shorts?</h2>
<p>Com as ferramentas da Apple, não. O Tempo de Uso funciona com apps inteiros: ele pode limitar o Instagram ou o YouTube, mas não os Reels ou os Shorts dentro deles.</p>
<p>O YouTube agora tem um ajuste próprio. No app, toque em <strong>Você</strong>, <strong>Configurações</strong>, <strong>Gerenciamento de tempo</strong> e <strong>Limite do Feed dos Shorts</strong>, e <a href="https://support.google.com/youtube/answer/16671528?hl=pt-BR">escolha zero</a>. Ainda dá para ignorar o aviso, e um ou outro Short pode continuar aparecendo. Veja o passo a passo de <a href="{{url:turn-off-shorts}}">como desativar os Shorts do YouTube</a>. O Instagram não tem um ajuste assim, mas dá para <a href="{{url:block-reels}}">esconder a maioria dos Reels</a>.</p>
<p>Para todo o resto, há três opções práticas:</p>
<ul>
<li><strong>Limitar o app inteiro.</strong> É o mais simples, e funciona bem se vídeos curtos são quase tudo o que você faz ali.</li>
<li><strong>Apagar o app e usar o site.</strong> Você mantém as mensagens e a busca, e a experiência mais lenta tira boa parte da tentação.</li>
<li><strong>Separar os usos.</strong> Veja os vídeos longos no computador ou na TV e deixe o YouTube fora do celular.</li>
</ul>

<h2>Como definir um limite diário no iPhone</h2>
<h3>No iOS 27</h3>
<ol>
<li>Abra <strong>Ajustes</strong>, toque em <strong>Tempo de Uso</strong> e depois em <strong>Limites de Tempo</strong>.</li>
<li>Toque em uma categoria, como a de redes sociais, e <a href="https://support.apple.com/pt-br/guide/iphone/iphb0c7313c9/27/ios/27">defina o tempo de cada dia</a>. O limite vale para todos os apps da categoria.</li>
<li>Volte ao Tempo de Uso, abra <strong>Código e Gerenciamento</strong> e proteja os ajustes com um código. Tem gente que pede ao parceiro ou a um amigo para escolher o código.</li>
</ol>
<h3>No iOS 26 e anteriores</h3>
<ol>
<li>Abra <strong>Ajustes</strong> e toque em <strong>Tempo de Uso</strong>. Se a opção Atividade em Apps e Sites estiver desativada, ative-a.</li>
<li>Toque em <strong>Limites de Apps</strong> e depois em <strong>Adicionar Limite</strong>.</li>
<li>Escolha os apps, como TikTok, Instagram e YouTube, e toque em <strong>Seguinte</strong>.</li>
<li>Defina o tempo e confirme.</li>
<li>Volte e crie um <strong>código do Tempo de Uso</strong>. Sem ele, dá para ignorar o limite com um toque. Tem gente que pede ao parceiro ou a um amigo para escolher o código.</li>
</ol>

<h2>Baixe o limite um degrau por semana</h2>
<p>Comece pelo que você realmente vê hoje, não pelo que gostaria de ver. Este exemplo começa em 75 minutos por dia. Os planos do Stilltide diminuem do mesmo jeito, a partir de um limite inicial de 30, 45, 60 ou 90 minutos:</p>
<table><thead><tr><th scope="col">Semana</th><th scope="col">Minutos por dia</th></tr></thead><tbody><tr><td>1</td><td>75</td></tr><tr><td>2</td><td>60</td></tr><tr><td>3</td><td>50</td></tr><tr><td>4</td><td>35</td></tr><tr><td>5</td><td>25</td></tr><tr><td>6</td><td>20</td></tr><tr><td>7</td><td>15</td></tr><tr><td>8</td><td>10</td></tr></tbody></table>
<p>Se uma semana for difícil demais, repita. A direção importa mais do que a velocidade.</p>

<h2>Dificulte o primeiro vídeo</h2>
<ul>
<li>Desative as notificações de todos os apps de vídeos curtos.</li>
<li>Tire esses apps da tela de início, para que seja preciso buscar toda vez que quiser abrir um.</li>
<li>Não abra esses apps na cama nem no banheiro. Nesses lugares é fácil perder a noção do tempo.</li>
<li>Limpe seu histórico de exibição de vez em quando, para o feed saber menos sobre o que prende você.</li>
</ul>

<h2>Como o Stilltide ajuda</h2>
<p>O Stilltide é um app grátis para iPhone que monta o plano de redução para você, testa sua atenção toda semana e oferece sessões rápidas de foco no lugar do feed. Ele ainda não bloqueia apps: isso depende do Tempo de Uso da Apple e vai chegar em uma atualização. Quando chegar, ele vai pausar apps inteiros, pelo mesmo motivo explicado acima.</p>
{{store_button}}
""",
}

PAGES["attention"] = {
    "slug": "como-melhorar-a-concentracao-e-o-foco",
    "title": "Como melhorar a concentração e o foco | Stilltide",
    "description": "Como melhorar a concentração: o que as pesquisas dizem sobre vídeos curtos e atenção, e um plano prático de sessões curtas que crescem aos poucos.",
    "h1": "Como melhorar a concentração e o foco",
    "sub": "O que as pesquisas mostram, o que não mostram e um plano de treino simples.",
    "published": "2026-12-25",
    "date": "2026-12-26",
    "date_text": "26 de dezembro de 2026",
    "body": """
<p>Se uma página de livro parece mais longa do que antes, você não é a única pessoa a sentir isso. A boa notícia é que o tempo que você consegue ficar em uma coisa só é, em parte, um hábito, e hábito se pratica.</p>

<h2>Vídeos curtos prejudicam a atenção?</h2>
<p>Existe uma relação, mas a causa não está definida. Uma <a href="https://pubmed.ncbi.nlm.nih.gov/41231585/">revisão de 2025 com 71 estudos (em inglês)</a> e mais de 98 mil pessoas analisou vídeos curtos, habilidades cognitivas e saúde mental. Nos estudos que mediram isso, um consumo maior andava junto com pior atenção e menos controle dos impulsos. Estudos assim não conseguem mostrar o que veio primeiro. Pode ser que os vídeos curtos desgastem a atenção, ou que quem já tem dificuldade para se concentrar assista mais.</p>
<p>De qualquer forma, testar custa pouco. Em um <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11834938/">estudo de 2025 (em inglês)</a>, quem aceitou bloquear a internet móvel do celular por duas semanas melhorou um pouco a atenção sustentada, embora a maioria não tenha mantido o bloqueio o tempo todo. Veja menos vídeos por algumas semanas, pratique o foco e observe o que muda para você.</p>

<h2>1. Meça onde você está</h2>
<p>Escolha algo que dê para repetir. Leia um livro e anote quantos minutos passam até você pegar o celular. Faça isso três vezes e tire a média. Esse é o seu ponto de partida.</p>
<p>Para ter uma segunda medida rápida, faça nosso <a href="{{url:test}}">teste de atenção grátis de um minuto</a> no mesmo dia de cada semana.</p>

<h2>2. Treine um pouco além desse ponto</h2>
<p>Programe um timer para um pouco mais do que a sua média, mesmo que sejam só três minutos. Faça uma coisa só até ele tocar. Se terminar sem interrupções, acrescente um ou dois minutos na próxima vez. Se não, repita a mesma duração.</p>
<table><thead><tr><th scope="col">Etapa</th><th scope="col">Duração</th><th scope="col">Avance quando</th></tr></thead><tbody><tr><td>Começar</td><td>2 a 3 minutos</td><td>Você termina sem interrupções</td></tr><tr><td>Crescer</td><td>5 a 8 minutos</td><td>Já parece normal</td></tr><tr><td>Manter</td><td>10 a 15 minutos</td><td>Você consegue quase todos os dias</td></tr></tbody></table>

<h2>3. Conte interrupções, não minutos</h2>
<p>Uma hora com dez olhadinhas no celular não é uma hora de foco. Deixe o celular em outro cômodo, feche as abas que estão sobrando e conte cada vez que você muda de tarefa. Fazer esse número cair é o verdadeiro treino.</p>

<h2>4. Corte os feeds mais rápidos</h2>
<p>É difícil praticar o foco por dez minutos por dia e praticar o contrário por duas horas. Você não precisa parar de vez: <a href="{{url:reels}}">reduza seu tempo de vídeos curtos um degrau por semana</a>.</p>

<h2>5. Cuide do básico</h2>
<p>É mais difícil se concentrar quando falta sono. Antes de culpar sua atenção, pense em como foram as últimas noites e em quanto tempo faz desde a última pausa.</p>

<h2>6. Meça de novo toda semana</h2>
<p>Repita o teste no mesmo dia de cada semana, mais ou menos no mesmo horário. Resultados isolados sobem e descem, então olhe a tendência ao longo de um mês.</p>

<h2>Como o Stilltide ajuda</h2>
<p>O Stilltide é um app grátis para iPhone que cuida da medição e do planejamento. Um teste de quatro minutos avalia atenção, controle de impulsos e leitura. As sessões começam em dois minutos e crescem até quinze, e sair do app conta como interrupção. A pontuação é uma estimativa para o seu próprio acompanhamento, não um exame médico.</p>
{{store_button}}

<h2>Quando falar com alguém</h2>
<p>Se a dificuldade de concentração vem de longa data ou está atrapalhando seu trabalho, seus estudos ou seus relacionamentos, procure um médico. Condições como TDAH, ansiedade e depressão podem afetar a atenção e precisam de uma avaliação adequada.</p>
""",
}

PAGES["support"] = {
    "slug": "ajuda",
    "title": "Ajuda e perguntas frequentes | Stilltide",
    "description": "Ajuda com o app Stilltide para iPhone: como funciona a pontuação, quando chega o bloqueio de apps, como apagar seus dados e como falar conosco.",
    "h1": "Ajuda",
    "sub": "Ajuda com o Stilltide para iPhone.",
    "date": "2026-12-25",
    "body": """
<p class="note">Teve um problema ou ficou com alguma dúvida? Escreva para {{email}}. Costumamos responder em alguns dias.</p>
<p>Se algo não estiver funcionando, conte qual é o modelo do seu iPhone, qual é a versão do iOS e o que apareceu na tela. Por favor, não envie informações médicas.</p>

<h2>Como minha pontuação de atenção é calculada?</h2>
<p>O teste de quatro minutos tem três partes: atenção (tocar em todos os números, menos no 3), controle de impulsos (a direção da seta do meio) e leitura (compreensão e ritmo). Sua pontuação junta as três. É uma estimativa para o seu próprio acompanhamento, não um exame médico.</p>

<h2>Por que minha pontuação neste site é diferente?</h2>
<p>O <a href="{{url:test}}">teste de atenção de um minuto</a> deste site é uma versão mais curta, sem a parte de leitura. A pontuação dele não pode ser comparada com a do app.</p>

<h2>Por que ainda não consigo bloquear apps?</h2>
<p>O bloqueio de apps usa o Tempo de Uso da Apple e será ativado em uma próxima atualização. Até lá, seu limite semanal é uma meta que depende só de você, e seus testes e sessões continuam valendo.</p>

<h2>O Stilltide consegue bloquear só os Reels ou os Shorts dentro de um app?</h2>
<p>Não. No iPhone, o Tempo de Uso funciona com apps inteiros, então o Stilltide vai poder pausar um app, mas não uma seção dentro dele.</p>

<h2>Como começo do zero?</h2>
<p>No app, abra <strong>Settings</strong> (ajustes, a engrenagem na tela inicial) e escolha <strong>Reset all data</strong> (apagar todos os dados).</p>

<h2>Meus dados são privados?</h2>
<p>Sim. Tudo fica no seu iPhone. Leia a <a href="{{url:privacy}}">Política de Privacidade</a> e os <a href="{{url:terms}}">Termos de Serviço</a>, ambos em inglês.</p>
""",
}
