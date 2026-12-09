import re, json
# Gera as páginas do site do Folheia (cabeçalho e rodapé iguais em todas).
# Uso: python3 tools/gerar.py
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
import hashlib
# versão do CSS no endereço: o navegador baixa o novo sempre que ele muda (nada de página nova com estilo velho)
CSS_V = hashlib.md5((ROOT / 'assets' / 'site.css').read_bytes()).hexdigest()[:8]
CONTATO = 'dusttyeeapps@gmail.com'
ATUALIZADO = '7 de dezembro de 2026'

def page(title, body, bodyclass='', desc='Folheia: app grátis para ler seus PDFs e EPUBs numa estante bonita, com sinopse, página que vira como papel, progresso, destaques, sincronização entre PC e celular e uma comunidade de leitores.', scripts=''):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="96x96" href="/assets/icone-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/assets/icone-192.png">
<link rel="apple-touch-icon" href="/assets/icone-180.png">
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
</head>
<body class="{bodyclass}">
<header class="top">
  <a class="brand" href="/"><img src="/assets/icone-180.png" alt="">Folheia</a>
  <nav><a href="/#recursos">Recursos</a><a href="/#apoie">Apoie</a><a class="nav-cta" href="/#baixar">Baixar</a></nav>
</header>
<main>
{body}
</main>
<footer>
  <span>© 2026 Folheia</span>
  <nav><a href="/privacidade.html">Política de Privacidade</a><a href="/termos.html">Termos de Uso</a><a href="/excluir-conta.html">Excluir conta</a><a href="mailto:{CONTATO}">Contato</a></nav>
</footer>
{scripts}
</body>
</html>
'''

# Links de download: troque None pelo link quando cada versão estiver na loja.
LINKS = {
  'windows': 'https://apps.microsoft.com/detail/9NP921K9VWKJ',
  'android': None,   # ex.: 'https://play.google.com/store/apps/details?id=...'
  'ios': None,       # ex.: 'https://apps.apple.com/br/app/...'
}

def baixar(chave, icone, nome, onde):
    url = LINKS[chave]
    botao = (f'<a class="btn" href="{url}" target="_blank" rel="noopener">Baixar</a>' if url
             else '<span class="btn" aria-disabled="true">Em breve</span>')
    return f'''<div class="dl" data-os="{chave}">
    <span class="dl-icon" aria-hidden="true">{icone}</span>
    <strong>{nome}</strong>
    <span class="muted">{onde}</span>
    {botao}
    <em class="dl-tag">Para o seu aparelho</em>
  </div>'''

ICON_WIN = '<svg viewBox="0 0 24 24"><path fill="currentColor" d="M3 5.5 10.5 4.4v7.1H3zm0 13 7.5 1.1v-7H3zm8.5 1.3L21 21v-8.4h-9.5zm0-15.6v7.3H21V3z"/></svg>'
ICON_AND = '<svg viewBox="0 0 24 24"><path fill="currentColor" d="M17.6 9.5 19.4 6.4a.4.4 0 0 0-.7-.4l-1.8 3.1a11 11 0 0 0-9.8 0L5.3 6a.4.4 0 1 0-.7.4l1.8 3.1A10 10 0 0 0 1 17.5h22a10 10 0 0 0-5.4-8M7 15a1 1 0 1 1 0-2 1 1 0 0 1 0 2m10 0a1 1 0 1 1 0-2 1 1 0 0 1 0 2"/></svg>'
ICON_IOS = '<svg viewBox="0 0 24 24"><path fill="currentColor" d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9a4.8 4.8 0 0 0-3.8-2c-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9a5 5 0 0 0-4.2 2.6c-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9 0 0-2.6-1-2.6-4.1M13.9 5c.7-.9 1.2-2 1-3.2-1 0-2.3.7-3 1.6-.7.8-1.3 2-1.1 3.1 1.2.1 2.3-.6 3.1-1.5"/></svg>'

INDEX = f'''<div class="bg" aria-hidden="true"><img src="/assets/estante-fundo.svg" alt=""><i class="lamp"></i></div>

<section class="story" id="topo">
  <div class="stage" data-scene="0">
    <div class="scroll-hint" aria-hidden="true"><span class="sh-txt sh-touch">Deslize para cima para continuar</span><span class="sh-txt sh-mouse">Role para continuar vendo</span><span class="sh-arrow"></span></div>
    <div class="copy">
      <div class="scene-text" data-i="0">
        <span class="eyebrow">Folheia · sua biblioteca pessoal</span>
        <h1>Sua estante inteira. <em>Num só lugar.</em></h1>
        <p>PDFs, EPUBs e livros escaneados organizados numa estante de verdade, com capas e categorias automáticas.</p>
        <div class="hero-actions"><a class="btn light" href="#baixar">Baixar grátis</a><a class="btn ghost light" href="#recursos">Conhecer o app</a></div>
      </div>
      <div class="scene-text" data-i="1">
        <span class="eyebrow">02 · Sinopse</span>
        <h2>Saiba do que trata <em>antes de abrir.</em></h2>
        <p>Toque num livro e veja a capa, o autor e uma sinopse sem spoilers. O Folheia busca sozinho, até quando o nome do arquivo vem bagunçado.</p>
      </div>
      <div class="scene-text" data-i="2">
        <span class="eyebrow">03 · Leitor</span>
        <h2>A página vira <em>como papel.</em></h2>
        <p>Arraste a folha e ela dobra acompanhando o seu dedo ou o mouse. Zoom, modo texto com letra maior e destaques em quatro cores.</p>
      </div>
      <div class="scene-text" data-i="3">
        <span class="eyebrow">04 · Modo escuro</span>
        <h2>Feito para ler <em>à noite.</em></h2>
        <p>Escureça a página sem estragar as figuras do livro. Seus olhos agradecem.</p>
      </div>
      <div class="scene-text" data-i="4">
        <span class="eyebrow">05 · Seu ritmo</span>
        <h2>Dias seguidos, <em>horas lidas.</em></h2>
        <p>O Folheia te recebe pelo nome, conta sua sequência de leitura e mostra os livros que mais te prenderam. E tudo sincroniza entre PC e celular.</p>
      </div>
      <div class="scene-text" data-i="5">
        <span class="eyebrow">06 · Comunidade</span>
        <h2>Compartilhe trechos, <em>resumos e análises.</em></h2>
        <p>Publique a citação que te marcou, resuma um capítulo ou escreva sua análise. Curta, comente e responda, com a capa e o progresso de cada um.</p>
      </div>
      <div class="scene-text" data-i="6">
        <span class="eyebrow">07 · Conversas</span>
        <h2>Leia junto. <em>Converse sobre o livro.</em></h2>
        <p>Mande fotos, vídeos e arquivos, responda uma mensagem específica e reaja com emoji. Veja quem está online agora.</p>
      </div>
    </div>
    <div class="devices">
      <div class="laptop">
        <div class="lid"><div class="screen">
<div class="mini-app" data-s="0" aria-label="Estante do Folheia: passe o mouse nos livros">
  <div class="mini-inner">
    <div class="mini-top"><span class="mini-brand">Folheia <small>sua biblioteca</small></span><nav><span>Acervo</span><span>Categorias</span><span>Progresso</span><span>Comunidade</span></nav><span class="mini-add">+ Adicionar</span></div>
    <p class="mini-eyebrow">Boa leitura</p>
    <p class="mini-title mini-hello">Olá, leitor! Que bom te ver de volta.</p>
    <p class="mini-hint">🔥 12 dias seguidos lendo · passe o mouse nos livros</p>
    <div class="rack-wrap"><div class="rack"><div class="rack-row"><button class="rack-book is-active" type="button" data-idx="0" data-title="Dom Casmurro" data-meta="Machado de Assis · 34% lido" style="--spine-bg:#10241f;--spine-ink:#f1e4c6;--i:0"><span class="book-3d"><span class="book-face book-front"><img src="/assets/telas/capas/1.webp" alt=""><span class="rack-progress"><i style="width:34%"></i></span><span class="front-pct">34%</span></span><span class="book-face book-spine" aria-hidden="true"><span>Dom Casmurro</span><em class="spine-pct">34%</em></span></span></button><button class="rack-book" type="button" data-idx="1" data-title="O Alienista" data-meta="Machado de Assis · Concluído" style="--spine-bg:#1e3a2c;--spine-ink:#f6eedc;--i:1"><span class="book-3d"><span class="book-face book-front"><img src="/assets/telas/capas/5.webp" alt=""><span class="rack-progress"><i style="width:100%"></i></span><span class="front-pct">100%</span></span><span class="book-face book-spine" aria-hidden="true"><span>O Alienista</span><em class="spine-pct">100%</em></span></span></button><button class="rack-book" type="button" data-idx="2" data-title="Memórias Póstumas de Brás Cubas" data-meta="Machado de Assis · 62% lido" style="--spine-bg:#2b2620;--spine-ink:#e9dfc9;--i:2"><span class="book-3d"><span class="book-face book-front"><img src="/assets/telas/capas/4.webp" alt=""><span class="rack-progress"><i style="width:62%"></i></span><span class="front-pct">62%</span></span><span class="book-face book-spine" aria-hidden="true"><span>Memórias Póstumas de Brás Cubas</span><em class="spine-pct">62%</em></span></span></button><button class="rack-book" type="button" data-idx="3" data-title="Iracema" data-meta="José de Alencar · Não iniciado" style="--spine-bg:#0f5a52;--spine-ink:#fff8e6;--i:3"><span class="book-3d"><span class="book-face book-front"><img src="/assets/telas/capas/2.webp" alt=""><span class="rack-progress"><i style="width:0%"></i></span><span class="front-pct">0%</span></span><span class="book-face book-spine" aria-hidden="true"><span>Iracema</span><em class="spine-pct">0%</em></span></span></button><button class="rack-book" type="button" data-idx="4" data-title="O Cortiço" data-meta="Aluísio Azevedo · 12% lido" style="--spine-bg:#8f3418;--spine-ink:#fff3e4;--i:4"><span class="book-3d"><span class="book-face book-front"><img src="/assets/telas/capas/6.webp" alt=""><span class="rack-progress"><i style="width:12%"></i></span><span class="front-pct">12%</span></span><span class="book-face book-spine" aria-hidden="true"><span>O Cortiço</span><em class="spine-pct">12%</em></span></span></button><button class="rack-book" type="button" data-idx="5" data-title="Quincas Borba" data-meta="Machado de Assis · Não iniciado" style="--spine-bg:#e0a92e;--spine-ink:#1d1609;--i:5"><span class="book-3d"><span class="book-face book-front"><img src="/assets/telas/capas/9.webp" alt=""><span class="rack-progress"><i style="width:0%"></i></span><span class="front-pct">0%</span></span><span class="book-face book-spine" aria-hidden="true"><span>Quincas Borba</span><em class="spine-pct">0%</em></span></span></button><button class="rack-book" type="button" data-idx="6" data-title="Senhora" data-meta="José de Alencar · Não iniciado" style="--spine-bg:#5a1626;--spine-ink:#f4dcc0;--i:6"><span class="book-3d"><span class="book-face book-front"><img src="/assets/telas/capas/10.webp" alt=""><span class="rack-progress"><i style="width:0%"></i></span><span class="front-pct">0%</span></span><span class="book-face book-spine" aria-hidden="true"><span>Senhora</span><em class="spine-pct">0%</em></span></span></button><button class="rack-book" type="button" data-idx="7" data-title="A Moreninha" data-meta="Joaquim Manuel de Macedo · 48% lido" style="--spine-bg:#d9707a;--spine-ink:#2a1020;--i:7"><span class="book-3d"><span class="book-face book-front"><img src="/assets/telas/capas/0.webp" alt=""><span class="rack-progress"><i style="width:48%"></i></span><span class="front-pct">48%</span></span><span class="book-face book-spine" aria-hidden="true"><span>A Moreninha</span><em class="spine-pct">48%</em></span></span></button><button class="rack-book" type="button" data-idx="8" data-title="O Guarani" data-meta="José de Alencar · Não iniciado" style="--spine-bg:#173b2a;--spine-ink:#f2e7cf;--i:8"><span class="book-3d"><span class="book-face book-front"><img src="/assets/telas/capas/7.webp" alt=""><span class="rack-progress"><i style="width:0%"></i></span><span class="front-pct">0%</span></span><span class="book-face book-spine" aria-hidden="true"><span>O Guarani</span><em class="spine-pct">0%</em></span></span></button></div></div></div>
    <div class="mini-detail"><strong data-mini-title>Dom Casmurro</strong><small data-mini-meta>Machado de Assis · 34% lido</small></div>
  </div>
</div>
          <img src="/assets/telas/pc-sinopse.webp" alt="Sinopse do livro antes de abrir" data-s="1" loading="lazy">
          <img src="/assets/telas/pc-leitor.webp" alt="Página virando no leitor do Folheia" data-s="2" loading="lazy">
          <img src="/assets/telas/pc-escuro.webp" alt="Leitor no modo escuro" data-s="3" loading="lazy">
          <img src="/assets/telas/pc-progresso.webp" alt="Horas lidas e sequência de leitura" data-s="4" loading="lazy">
          <img src="/assets/telas/pc-feed.webp" alt="Feed da comunidade com trechos e resumos" data-s="5" loading="lazy">
          <img src="/assets/telas/pc-chat.webp" alt="Conversa entre leitores com foto, resposta e reações" data-s="6" loading="lazy">
        </div></div>
        <div class="base"></div>
      </div>
      <div class="phone">
        <div class="screen">
          <img src="/assets/telas/cel-estante.webp" alt="Estante do Folheia no celular" data-s="0">
          <img src="/assets/telas/cel-sinopse.webp" alt="Sinopse no celular" data-s="1" loading="lazy">
          <img src="/assets/telas/cel-leitor.webp" alt="Página virando no celular" data-s="2" loading="lazy">
          <img src="/assets/telas/cel-escuro.webp" alt="Leitor no modo escuro no celular" data-s="3" loading="lazy">
          <img src="/assets/telas/cel-progresso.webp" alt="Progresso de leitura no celular" data-s="4" loading="lazy">
          <img src="/assets/telas/cel-feed.webp" alt="Feed da comunidade no celular" data-s="5" data-m="5" loading="lazy">
          <img src="/assets/telas/cel-comentarios.webp" alt="Comentários e respostas" data-s="5" data-pc="5" loading="lazy">
          <img src="/assets/telas/cel-chat.webp" alt="Chat no celular" data-s="6" loading="lazy">
        </div>
      </div>
    </div>
    <div class="dots" aria-hidden="true"><b>01</b><span></span><b>07</b></div>
  </div>
</section>

<div class="content">
<section id="recursos">
  <h2 class="section-title">O que dá para fazer</h2>
  <div class="features">
    <div class="card"><strong>📚 Sua estante</strong><span>Seus livros ficam no seu aparelho, com capas, categorias automáticas e uma estante de madeira para navegar.</span></div>
    <div class="card"><strong>🔎 Sinopse sem spoiler</strong><span>Toque num livro e veja do que ele trata antes de abrir. Dá para corrigir título e autor, ou escrever a sua.</span></div>
    <div class="card"><strong>📖 Página que vira de verdade</strong><span>A folha dobra acompanhando o dedo ou o mouse. Modo texto com letra maior, zoom e modo escuro que preserva as figuras.</span></div>
    <div class="card"><strong>🔥 Seu ritmo de leitura</strong><span>Saudação pelo nome, sequência de dias lendo, horas por dia e por livro. Volte sempre de onde parou.</span></div>
    <div class="card"><strong>🖍️ Destaques e citações</strong><span>Marque trechos em quatro cores, inclusive em livros escaneados, e compartilhe a citação no feed com um toque.</span></div>
    <div class="card"><strong>🔄 PC e celular juntos</strong><span>Com uma conta grátis, progresso, horas e destaques sincronizam entre os aparelhos. Os arquivos dos livros nunca saem dos seus aparelhos.</span></div>
    <div class="card"><strong>📝 Resumos e análises</strong><span>Resuma capítulo por capítulo ou o livro inteiro, escreva análises e dê nota. Seu perfil vira um diário de leitura.</span></div>
    <div class="card"><strong>💬 Chat completo</strong><span>Fotos, vídeos e arquivos, resposta a uma mensagem específica e reações com emoji. Veja quem está online.</span></div>
    <div class="card"><strong>🔒 Perfil público ou privado</strong><span>No perfil privado, quem te encontra na busca precisa pedir para seguir antes de ver suas leituras.</span></div>
  </div>
</section>

<section class="steps">
  <h2 class="section-title">Como funciona</h2>
  <ol>
    <li><strong>Baixe o Folheia</strong><span>No computador ou no celular. É grátis.</span></li>
    <li><strong>Adicione seus livros</strong><span>Arraste seus PDFs e EPUBs. O app monta a estante, as capas e busca a sinopse sozinho.</span></li>
    <li><strong>Leia do seu jeito</strong><span>O Folheia guarda onde você parou e conta suas horas de leitura.</span></li>
  </ol>
</section>

<section id="apoie">
  <h2 class="section-title">Tudo grátis. Apoie se quiser 💚</h2>
  <div class="plans">
    <div class="plan">
      <h3>Grátis para todos</h3><p class="price">R$ 0</p>
      <ul><li>Livros ilimitados</li><li>Leitor completo, destaques e modo escuro</li><li>Sinopses, progresso e estatísticas</li><li>Comunidade e chat</li><li>Sincronização PC e celular e backup na nuvem</li><li>Alguns anúncios, nunca durante a leitura</li></ul>
    </div>
    <div class="plan featured">
      <h3>Apoie o Folheia</h3><p class="price">R$ 1,99<small>/mês</small></p>
      <p class="plan-lead">Tudo do grátis, trocando os anúncios pelo seu apoio.</p>
      <ul><li>Sem anúncios</li><li>Ajuda o app a crescer e a continuar grátis</li></ul>
    </div>
  </div>
</section>

<section id="baixar" class="download">
  <h2 class="section-title">Baixe o Folheia</h2>
  <div class="dls">
    {baixar('windows', ICON_WIN, 'Windows', 'Microsoft Store')}
    {baixar('android', ICON_AND, 'Android', 'Google Play')}
  </div>
</section>

<section class="faq">
  <h2 class="section-title">Perguntas frequentes</h2>
  <details><summary>Meus livros vão para a internet?</summary><p>Não. Os arquivos dos livros ficam só no seu aparelho. Na nuvem ficam apenas progresso, horas e destaques, e só se você entrar com uma conta para sincronizar.</p></details>
  <details><summary>Preciso criar conta?</summary><p>Não para ler. A conta é necessária para sincronizar entre aparelhos e para participar da comunidade.</p></details>
  <details><summary>Funciona sem internet?</summary><p>Sim. A leitura funciona totalmente offline. A sincronização acontece quando você volta a ficar online.</p></details>
  <details><summary>Quais formatos o Folheia abre?</summary><p>PDF, EPUB e livros escaneados (PDF com imagens das páginas).</p></details>
  <details><summary>O Folheia é pago?</summary><p>Não. Todo o app é grátis e sem limite de livros. Tudo é grátis, inclusive a sincronização entre PC e celular e o backup na nuvem. O app se mantém com alguns anúncios, nunca durante a leitura. Quem preferir pode trocar os anúncios pelo apoio: R$ 1,99/mês e o Folheia fica sem anúncios.</p></details>
  <details><summary>Como cancelo meu apoio?</summary><p>Quando quiser, sem multa, pelo app ou pela sua conta do Mercado Pago. O app fica sem anúncios até o fim do período já pago.</p></details>
</section>
</div>

<script>
(function () {{
  var ua = navigator.userAgent, os = /android/i.test(ua) ? 'android' : /iphone|ipad|ipod/i.test(ua) || (/macintosh/i.test(ua) && 'ontouchend' in document) ? 'ios' : /windows/i.test(ua) ? 'windows' : '';
  var el = os && document.querySelector('.dl[data-os="' + os + '"]');
  if (el) {{ el.classList.add('is-mine'); el.parentNode.insertBefore(el, el.parentNode.firstChild); }}

  var story = document.querySelector('.story'), stage = document.querySelector('.stage'), bar = document.querySelector('.dots span'), num = document.querySelector('.dots b');
  var N = 7, last = -1, imgs = document.querySelectorAll('.screen > img, .screen > .mini-app'), mq = matchMedia('(max-width: 820px)');
  function onScroll() {{
    var r = story.getBoundingClientRect(), span = story.offsetHeight - innerHeight;
    var prog = Math.min(1, Math.max(0, -r.top / span));
    var i = Math.min(N - 1, Math.floor(prog * N * 0.999));
    bar.style.setProperty('--p', prog);
    if (i !== last) {{ last = i; stage.dataset.scene = i; var mob = mq.matches;
      imgs.forEach(function (im) {{ var on = (' ' + im.dataset.s + ' ').indexOf(' ' + i + ' ') > -1; if (on && im.dataset.m && !mob) on = false; if (on && im.dataset.pc && mob) on = false; im.classList.toggle('on', on); }});
      stage.classList.toggle('both', i === 1 || i === 4 || i === 5 || (i === 6 && !mob)); num.textContent = '0' + (i + 1); document.body.classList.toggle('noite', i === 3); }}
    document.body.classList.toggle('na-historia', r.bottom > 70);
    stage.classList.toggle('hint-off', i === N - 1 || r.bottom < innerHeight * 1.05);
  }}
  addEventListener('scroll', onScroll, {{ passive: true }}); addEventListener('resize', onScroll); onScroll();

  // estante viva dentro do notebook: mesma interação do app (passar o mouse abre o livro)
  var mini = document.querySelector('.mini-app');
  if (mini) {{
    var inner = mini.querySelector('.mini-inner');
    var fit = function () {{ inner.style.transform = 'scale(' + (mini.clientWidth / 1100) + ')'; }};
    fit(); addEventListener('resize', fit);
    if (window.ResizeObserver) new ResizeObserver(fit).observe(mini);
    var t = mini.querySelector('[data-mini-title]'), m = mini.querySelector('[data-mini-meta]');
    var activate = function (b) {{
      mini.querySelectorAll('.rack-book').forEach(function (x) {{ x.classList.toggle('is-active', x === b); }});
      t.textContent = b.dataset.title; m.textContent = b.dataset.meta;
    }};
    mini.querySelectorAll('.rack-book').forEach(function (b) {{
      b.addEventListener('pointerenter', function (e) {{ if (e.pointerType === 'mouse') activate(b); }});
      b.addEventListener('click', function () {{ activate(b); }});
    }});
  }}
}})();
</script>'''

PRIVACIDADE = f'''<article class="doc">
<h1>Política de Privacidade</h1>
<p class="updated">Atualizada em {ATUALIZADO}</p>
<p>Esta política explica quais dados o <strong>Folheia</strong> (o "app") usa, por que usa e quais são os seus direitos, de acordo com a Lei Geral de Proteção de Dados (LGPD, Lei nº 13.709/2018). Para falar conosco sobre seus dados, escreva para <a href="mailto:{CONTATO}">{CONTATO}</a>.</p>

<h2>1. O que fica só no seu aparelho</h2>
<p>Os <strong>arquivos dos seus livros</strong> (PDF, EPUB, imagens) e as capas ficam guardados apenas no seu computador ou celular. Eles <strong>nunca</strong> são enviados aos nossos servidores. Usar o app sem conta também funciona: nesse caso, nada sai do seu aparelho. Os <strong>widgets</strong> da tela inicial do Android (livro atual, sequência, estante e trecho do dia) também usam só dados guardados no próprio celular.</p>

<h2>2. Dados que guardamos quando você cria uma conta</h2>
<ul>
  <li><strong>Conta:</strong> e-mail, nome de usuário e senha (a senha é guardada de forma criptografada pelo nosso provedor de autenticação; nem nós conseguimos vê-la).</li>
  <li><strong>Sincronização (com conta):</strong> título e autor dos livros, página e porcentagem lida, tempo de leitura por dia e os trechos que você destacou, para que fiquem iguais no PC e no celular.</li>
  <li><strong>Comunidade (só se você ativar o perfil de leitor):</strong> nome no perfil, bio, avatar ou foto, quem você segue, suas publicações (o que está lendo, impressões, resumos, análises, trechos, recomendações), curtidas, comentários, mensagens diretas e uma miniatura da capa dos livros que você publica.</li>
  <li><strong>Anexos do chat:</strong> fotos, vídeos e arquivos (até 15 MB cada) que você envia numa conversa. Eles ficam guardados de forma privada e só quem conversa consegue abrir.</li>
  <li><strong>Status online:</strong> o horário da última vez que o app esteve aberto, para mostrar aos seus amigos se você está online. Você pode ficar invisível.</li>
  <li><strong>Apoio mensal:</strong> se você apoiar o Folheia, guardamos se o apoio está ativo e até quando. Os dados do cartão ou do Pix são tratados diretamente pelo meio de pagamento, não por nós.</li>
  <li><strong>Denúncias:</strong> o motivo e o conteúdo denunciado, para analisarmos. Quando uma mensagem do chat é denunciada, guardamos uma cópia dela junto com a denúncia, mesmo que depois ela seja apagada.</li>
  <li><strong>Moderação:</strong> conteúdos denunciados passam por uma análise automática. O que claramente quebra as regras pode ser escondido na hora e, em casos graves, a conta na comunidade pode ser suspensa por alguns dias. Você recebe um aviso no app e pode contestar; uma pessoa revisa os casos duvidosos e as contestações.</li>
</ul>

<h2>3. Para que usamos</h2>
<ul>
  <li>Fazer o app funcionar: login, sincronização, comunidade, mensagens e assinatura (execução do contrato com você).</li>
  <li>Manter a segurança, evitar spam e abusos e cumprir obrigações legais (legítimo interesse e obrigação legal).</li>
  <li>Enviar e-mails necessários, como confirmação de conta e troca de senha. Não enviamos propaganda sem a sua autorização.</li>
</ul>
<p>Não vendemos seus dados e não os usamos para publicidade personalizada.</p>

<h2>4. Quem pode ver o quê</h2>
<ul>
  <li>Seus dados de sincronização só são vistos por você.</li>
  <li>Na comunidade, seu perfil público pode ser visto por outros leitores com conta. Com o <strong>perfil privado</strong>, só seguidores aprovados veem suas publicações.</li>
  <li>Mensagens diretas só são vistas por quem enviou e por quem recebeu.</li>
  <li>Quem você bloquear deixa de ver seu perfil e suas publicações.</li>
</ul>

<h2>5. Empresas que nos ajudam (operadores)</h2>
<ul>
  <li><strong>Supabase</strong>: banco de dados, login e armazenamento das fotos de perfil, miniaturas de capa e anexos do chat.</li>
  <li><strong>Resend</strong>: envio dos e-mails do app.</li>
  <li><strong>OpenAI</strong>: quando um conteúdo é <strong>denunciado</strong>, só esse conteúdo (texto e, se houver, a imagem) é enviado para uma análise automática de moderação, que ajuda a decidir se ele quebra as regras. Nada mais da sua conta vai junto, e o resultado fica registrado na denúncia. Também quando o app não acha a sinopse de um livro, só o <strong>título e o autor</strong> são enviados para uma IA pesquisar na web; a sinopse encontrada fica guardada para os próximos leitores do mesmo livro.</li>
  <li><strong>Mercado Pago</strong>: processamento dos pagamentos do apoio mensal ("Apoie o Folheia").</li>
  <li><strong>Microsoft Store e Google Play</strong>: distribuição do app (e, no Android, a cobrança da assinatura, quando disponível).</li>
  <li><strong>Google Books, Open Library e Wikipédia</strong>: quando você abre a apresentação de um livro, o app envia só o <strong>título e o autor</strong> para buscar uma sinopse curta. Nenhum dado seu ou do arquivo vai junto, e a sinopse fica guardada no seu aparelho.</li>
  <li><strong>GitHub Pages</strong>: hospedagem deste site.</li>
</ul>
<p>Alguns desses serviços podem armazenar dados fora do Brasil, sempre com proteções compatíveis com a LGPD.</p>

<h2>6. Por quanto tempo guardamos</h2>
<p>Os <strong>anexos do chat</strong> (fotos, vídeos e arquivos) são apagados automaticamente <strong>30 dias</strong> depois do envio; a mensagem continua na conversa, só o arquivo some. O resto fica enquanto sua conta existir. Ao excluir a conta, apagamos seus dados da nuvem na hora. Cópias de segurança do banco podem manter dados por até alguns dias até serem substituídas.</p>

<h2>7. Seus direitos</h2>
<p>Você pode pedir a qualquer momento: confirmação e acesso aos seus dados, correção, exclusão, portabilidade, informação sobre com quem compartilhamos e revogação de consentimentos. Muita coisa você mesmo faz no app (editar perfil, apagar publicações, excluir a conta). Para o resto, escreva para <a href="mailto:{CONTATO}">{CONTATO}</a>.</p>

<h2>8. Crianças e adolescentes</h2>
<p>A comunidade do Folheia não é destinada a menores de 13 anos. Adolescentes devem usar o app com o conhecimento e a autorização dos responsáveis. Mensagens diretas só são possíveis entre pessoas que se seguem mutuamente.</p>

<h2>9. Segurança</h2>
<p>Usamos conexões criptografadas, senhas com regras fortes e regras no banco de dados que impedem uma pessoa de ver ou alterar os dados de outra. Nenhum sistema é 100% invulnerável; se houver um incidente que afete seus dados, avisaremos.</p>

<h2>10. Mudanças nesta política</h2>
<p>Se mudarmos algo importante, avisaremos no app antes de a mudança valer.</p>
<p class="note">Este texto foi preparado para dar transparência sobre o funcionamento do app. Recomenda-se revisão por um profissional de direito antes da publicação nas lojas.</p>
</article>'''

TERMOS = f'''<article class="doc">
<h1>Termos de Uso</h1>
<p class="updated">Atualizados em {ATUALIZADO}</p>
<p>Ao usar o <strong>Folheia</strong>, você concorda com estes termos. Se não concordar, não use o app.</p>

<h2>1. O que é o Folheia</h2>
<p>Um leitor de livros digitais para os arquivos que <strong>você já possui</strong>, com acompanhamento de leitura, destaques, sincronização entre aparelhos e uma comunidade de leitores.</p>

<h2>2. Seus livros e direitos autorais</h2>
<ul>
  <li>Você é responsável pelos arquivos que adiciona. Use apenas livros que você tem o direito de ler.</li>
  <li>O Folheia não serve para distribuir livros: os arquivos nunca são enviados a outras pessoas.</li>
  <li>Na comunidade, é proibido publicar ou indicar links para cópias não autorizadas de livros. Trechos compartilhados devem ser curtos (citação), e resumos e análises devem ser escritos com as suas palavras.</li>
</ul>

<h2>3. Conta</h2>
<ul>
  <li>Mantenha sua senha em segredo. Você é responsável pelo que for feito com a sua conta.</li>
  <li>O nome de usuário não pode imitar outra pessoa ou marca, nem ser ofensivo.</li>
  <li>Você pode excluir sua conta a qualquer momento no app (menu da conta → Excluir conta).</li>
</ul>

<h2>4. Regras da comunidade</h2>
<p>Para a comunidade continuar boa para todo mundo, não é permitido:</p>
<ul>
  <li>Assédio, ameaças, discurso de ódio ou discriminação.</li>
  <li>Conteúdo sexual, violento ou impróprio.</li>
  <li>Spam, propaganda não autorizada, golpes ou links maliciosos.</li>
  <li>Pirataria de livros (veja o item 2).</li>
  <li>Expor dados pessoais de outras pessoas.</li>
</ul>
<p>Use os botões <strong>Denunciar</strong> e <strong>Bloquear</strong>. Conteúdos que violem estas regras podem ser removidos, e contas podem ser suspensas ou excluídas.</p>

<h2>5. App grátis e "Apoie o Folheia"</h2>
<ul>
  <li><strong>Grátis:</strong> todo o app, sem limite de livros: leitura completa, destaques, modo escuro, estatísticas, comunidade, sincronização entre aparelhos e backup na nuvem. Pode exibir anúncios fora da tela de leitura.</li>
  <li><strong>Apoie o Folheia (R$ 1,99/mês):</strong> um apoio voluntário ao projeto. A única diferença é que, para quem apoia, o app não exibe anúncios.</li>
  <li>O apoio renova automaticamente todo mês até ser cancelado. Você pode cancelar quando quiser; o app fica sem anúncios até o fim do período pago.</li>
  <li>Se o apoio acabar, nada é apagado: seus livros continuam no aparelho e a leitura continua funcionando.</li>
  <li>Pedidos de reembolso seguem o Código de Defesa do Consumidor, incluindo o direito de arrependimento em até 7 dias da contratação.</li>
</ul>

<h2>6. Disponibilidade</h2>
<p>Trabalhamos para o app funcionar sempre, mas podem ocorrer falhas e manutenções. A leitura funciona offline; recursos online (conta, sincronização, comunidade) dependem de internet. Recomendamos guardar cópias dos seus arquivos de livros.</p>

<h2>7. Mudanças</h2>
<p>Podemos atualizar o app e estes termos. Mudanças importantes serão avisadas no app.</p>

<h2>8. Contato</h2>
<p><a href="mailto:{CONTATO}">{CONTATO}</a>. Estes termos seguem as leis brasileiras.</p>
<p class="note">Recomenda-se revisão por um profissional de direito antes da publicação nas lojas.</p>
</article>'''

CONFIRMADO = '''<section class="panel">
  <div data-state="loading"><div class="icon">⏳</div><h1>Confirmando…</h1></div>
  <div data-state="ok" class="hidden"><div class="icon">✅</div><h1>E-mail confirmado!</h1>
    <p>Sua conta do Folheia está pronta. Volte ao app e toque em <strong>Entrar</strong> com seu e-mail ou nome de usuário.</p>
    <p class="muted">Pode fechar esta página.</p></div>
  <div data-state="error" class="hidden"><div class="icon">⚠️</div><h1>Não deu para confirmar</h1>
    <p id="errMsg"></p><p class="muted">Se precisar, crie a conta de novo no app ou fale com a gente.</p></div>
</section>'''

ASSINATURA = '''<section class="panel">
  <div class="icon">🎉</div><h1>Pagamento enviado!</h1>
  <p>Obrigado por <strong>apoiar o Folheia</strong> 💚. Volte ao app: em instantes os anúncios somem.</p>
  <p class="muted">Se ainda aparecerem anúncios, toque em <strong>Já paguei</strong> na tela "Apoie o Folheia". Você pode cancelar quando quiser, pelo app ou pela sua conta do Mercado Pago.</p>
</section>'''

SENHA = '''<section class="panel">
  <div data-state="loading"><div class="icon">⏳</div><h1>Abrindo…</h1></div>
  <div data-state="form" class="hidden"><div class="icon">🔑</div><h1>Crie uma senha nova</h1>
    <form id="pwForm" novalidate>
      <label>Senha nova<input name="pw" type="password" autocomplete="new-password" required></label>
      <ul class="rules"><li>8 caracteres ou mais</li><li>1 letra maiúscula</li><li>1 letra minúscula</li><li>2 números</li><li>1 caractere especial</li></ul>
      <label>Repita a senha<input name="pw2" type="password" autocomplete="new-password" required></label>
      <p class="error" id="formErr"></p>
      <button class="btn" type="submit" style="width:100%">Salvar senha</button>
    </form></div>
  <div data-state="ok" class="hidden"><div class="icon">✅</div><h1>Senha alterada!</h1>
    <p>Volte ao Folheia e entre com a senha nova.</p></div>
  <div data-state="error" class="hidden"><div class="icon">⚠️</div><h1>Link inválido</h1><p id="errMsg"></p></div>
</section>'''

EXCLUIR = f'''<article class="doc">
<h1>Como excluir sua conta</h1>
<p>Você pode excluir sua conta do Folheia a qualquer momento:</p>
<ol>
  <li>Abra o Folheia e entre na sua conta.</li>
  <li>Toque na sua foto ou inicial no topo da tela.</li>
  <li>Escolha <strong>Excluir conta</strong>, digite EXCLUIR e confirme.</li>
</ol>
<p>Isso apaga da nuvem, na hora: sua conta, perfil, publicações, comentários, curtidas, mensagens, progresso sincronizado, horas e destaques. Os livros e dados guardados no seu aparelho continuam lá até você desinstalar o app.</p>
<p>Se não conseguir acessar o app, peça a exclusão pelo e-mail <a href="mailto:{CONTATO}?subject=Excluir%20minha%20conta">{CONTATO}</a>, informando o e-mail da conta. Respondemos em até 15 dias.</p>
</article>'''

N404 = '''<section class="panel"><div class="icon">📕</div><h1>Página não encontrada</h1><p><a href="/">Voltar ao início</a></p></section>'''

pages = {
  'index.html': page('Folheia: sua biblioteca pessoal', INDEX, bodyclass='home'),
  'privacidade.html': page('Política de Privacidade · Folheia', PRIVACIDADE),
  'termos.html': page('Termos de Uso · Folheia', TERMOS),
  'excluir-conta.html': page('Excluir conta · Folheia', EXCLUIR),
  'confirmado.html': page('E-mail confirmado · Folheia', CONFIRMADO, scripts='<script src="/assets/auth.js"></script><script>Folheia.confirmPage()</script>'),
  'senha.html': page('Nova senha · Folheia', SENHA, scripts='<script src="/assets/auth.js"></script><script>Folheia.passwordPage()</script>'),
  'assinatura.html': page('Assinatura · Folheia', ASSINATURA),
  '404.html': page('Página não encontrada · Folheia', N404),
}
# Para o Google: endereço oficial de cada página, prévia ao compartilhar e páginas que não devem aparecer na busca.
BASE = 'https://folheiaapp.com.br'
import datetime
HOJE = datetime.date.today().isoformat()
PUBLICAS = ['index.html', 'privacidade.html', 'termos.html', 'excluir-conta.html']
for name, html in pages.items():
    url = BASE + ('/' if name == 'index.html' else '/' + name)
    extra = (f'<link rel="canonical" href="{url}">\n<meta property="og:type" content="website">\n'
             f'<meta property="og:site_name" content="Folheia">\n<meta property="og:url" content="{url}">\n'
             f'<meta property="og:image" content="{BASE}/assets/og.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
             f'<meta property="og:locale" content="pt_BR">\n<meta name="twitter:card" content="summary_large_image">\n')
    t = re.search(r'<title>(.*?)</title>', html).group(1); d = re.search(r'<meta name="description" content="(.*?)">', html).group(1)
    extra += f'<meta property="og:title" content="{t}">\n<meta property="og:description" content="{d}">\n'
    if name == 'index.html':
        extra += ('<script type="application/ld+json">' + json.dumps([
            {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Folheia', 'alternateName': 'Folheia App', 'url': BASE + '/'},
            {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'Folheia', 'url': BASE + '/', 'logo': BASE + '/assets/icone-512.png'},
            {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'Folheia', 'applicationCategory': 'BookApplication',
             'operatingSystem': 'Windows, Android', 'url': BASE + '/', 'image': BASE + '/assets/og.jpg',
             'downloadUrl': 'https://apps.microsoft.com/detail/9NP921K9VWKJ',
             'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'BRL'}}], ensure_ascii=False) + '</script>\n')
    if name not in PUBLICAS:
        extra = '<meta name="robots" content="noindex">\n'
    html = html.replace('<link rel="icon"', extra + '<link rel="icon"', 1)
    (ROOT / name).write_text(html, encoding='utf-8')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{BASE}{"/" if n == "index.html" else "/" + n}</loc><lastmod>{HOJE}</lastmod></url>\n' for n in PUBLICAS) + '</urlset>\n')
(ROOT / 'CNAME').write_text('folheiaapp.com.br\n')
(ROOT / '.nojekyll').write_text('')
print('ok', ', '.join(pages))
