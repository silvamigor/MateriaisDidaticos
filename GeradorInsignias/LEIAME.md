# Gerador de insígnias (editável)

Este pacote gera **todas** as insígnias (Ensino Fundamental, Ensino Médio e os dois bótons finais)
a partir de código. Você muda uma linha, roda um comando e as imagens são refeitas — com o ano
da borda, a cor do aro, os nomes de arquivo e as listas do LaTeX acompanhando.

Os SVGs gerados são **idênticos** aos que já foram entregues (conferido arquivo por arquivo), exceto
por um bloco `<metadata>` de assinatura que a plataforma acrescenta aos arquivos baixados.

## O que precisa ter instalado
- Python 3 e a biblioteca `fonttools`:  `pip install fonttools`
- Para gerar PDF (opcional), UMA destas opções:
  - `rsvg-convert` (pacote librsvg), ou
  - Inkscape, ou
  - `pip install playwright` + `playwright install chromium` (foi a opção usada nos testes aqui).
  (Se tiver as duas primeiras, o script as usa automaticamente; só o caminho do Playwright foi testado.)

## Uso rápido
    python3 gerar.py --tudo          # SVG + PDF + PDF cinza + listas LaTeX + prévia + lista.csv
    python3 gerar.py                 # só os SVGs (rápido, para testar uma mudança)
    python3 gerar.py --previa        # abra saida/previa.html no navegador para conferir tudo

Saídas (pasta `saida/`): `svg/`, `pdf/`, `svg-cinza/`, `pdf-cinza/`, `dados-ef.tex`, `dados-em.tex`,
`previa.html`, `lista.csv`.

## Arquivos
| Arquivo | Para quê |
|---|---|
| `dados.py` | **A lista de todas as insígnias e o código de cada desenho.** Uma chamada `ins(...)` por insígnia. |
| `cores.py` | Cores dos eixos e a tabela `ANOS` (texto da borda, cor do aro, prefixo do arquivo, lista do LaTeX). |
| `nucleo.py` | Funções de desenho (`P`, `Rr`, `C`, `T`, `thin`, `elipse`) e a montagem do medalhão. |
| `gerar.py` | O programa que produz as saídas. |
| `fonts/` | Fonte DejaVu Serif Bold (texto vira curva; ninguém precisa tê-la instalada). |

## Receitas

### 1. Mover uma insígnia de ano (ex.: trigonometria do 3.º para o 2.º ano do Médio)
Em `dados.py`, troque a chave do ano nas duas linhas de trigonometria:

    ins('EM2', GEO, 'Navegador do Ciclo', 'Trigonometria: triângulo e ciclo', ...
    ins('EM2', ALG, 'Mestre das Ondas',   'Trigonometria: funções', ...

Rode `python3 gerar.py --tudo`. Os arquivos passam a se chamar `em2-07-navegador-do-ciclo` etc.,
o aro vira o do 2.º ano, a borda diz "2.º ANO EM" e `dados-em.tex` já vem atualizado.
O selo de fechamento fica sempre por último no seu ano.

### 2. Mudar o texto da borda (ex.: tirar o "EF", ou usar "SÉRIE")
Em `cores.py`, edite `rotulo` na tabela `ANOS`:

    'EF6': dict(etapa='EF', rotulo='6.º ANO', aro=BRONZE, prefixo='6ano', tex='listaseis'),

Para uma única insígnia, use `rotulo='TEXTO'` na chamada `ins(...)`.

### 3. Mudar a cor do aro
Em `cores.py`, troque `aro=` do ano (cores prontas: BRONZE, PRATA, OURO, PLATINA, DIAMANTE, ou qualquer `'#rrggbb'`).
Para uma única insígnia, use `aro='#rrggbb'` em `ins(...)`.

### 4. Mudar um desenho
Cada insígnia tem o desenho na última parte da sua linha em `dados.py`. Exemplo (Traçador de Retas):

    ins('EM1', ALG, 'Traçador de Retas', 'Funções Afins', T('ax+b', 36, 13))

O símbolo é desenhado numa caixa de -30 a +30 (centro em 0,0; y cresce para baixo) e depois ampliado 1,45x.
Peças disponíveis:
- `T('texto', tamanho, y, x=0, maxw=66)` — texto em curvas
- `P('M0 0L10 10', 'stroke-width="3"')` — traço (comandos de caminho SVG)
- `Rr(x, y, largura, altura, arredondamento)` — retângulo de contorno
- `C(cx, cy, r, True)` — círculo cheio; sem o `True`, só contorno
- `elipse(cx, cy, rx, ry)` — elipse de contorno
- `thin('M...')` — traço fino semitransparente (eixos, linhas auxiliares)
Para qualquer outro desenho, escreva SVG direto como texto, ex.: `'<rect x="-10" y="-10" width="20" height="20" fill="#fff"/>'`.
Use branco (`#fff`) para combinar com o resto. Depois rode `python3 gerar.py --previa` e confira no navegador.

### 5. Criar uma insígnia nova
Acrescente uma linha `ins('EM2', ALG, 'Nome Novo', 'Assunto', <desenho>)` em `dados.py`.
Eixos (cor do fundo): `NUM, ALG, GEO, GRA, EST, FEC` (FEC = selo de fechamento).
Nomes muito longos diminuem sozinhos para caber no arco.

### 6. Criar um ano novo (ex.: 'EM4')
Acrescente uma linha em `ANOS` (`cores.py`) com `etapa`, `rotulo`, `aro`, `prefixo` e `tex`
(nome da lista no LaTeX, só letras). Depois use `'EM4'` nas insígnias.
Atenção: os projetos LaTeX (`CartelasInsigniasEF/EM`) conhecem só os anos já existentes; para um ano
novo é preciso acrescentar um caso no `\ifcase` de `cartelas.tex`, `colar.tex` e `colar40.tex`.

### 7. Levar as imagens para os projetos LaTeX
- `saida/pdf/*.pdf`        → pasta `insignias/` do projeto
- `saida/pdf-cinza/*.pdf`  → pasta `insignias-cinza/` do projeto
- `saida/dados-ef.tex`     → `dados.tex` do projeto EF;  `saida/dados-em.tex` → `dados.tex` do projeto EM
Apague os PDFs antigos antes de copiar (os nomes mudam quando uma insígnia muda de ano).

### 8. Alternativa visual
Os SVGs de `saida/svg/` também abrem no Inkscape para ajustes à mão. A vantagem do código é refazer tudo de
uma vez e manter os nomes consistentes.

## Cuidados
- Se usar um caractere que a fonte não tem, o programa avisa qual é; troque-o ou desenhe-o com `P()`.
- Os símbolos usam apenas branco sobre a cor do eixo; mantenha contraste ao inventar desenhos novos.
- O gerador não altera a tabela de pesos nem a planilha de notas; só as imagens e as listas do LaTeX.
