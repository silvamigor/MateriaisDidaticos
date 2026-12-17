"""
dados.py — a lista de insígnias. É AQUI que você edita.

Cada linha:  ins(ano, eixo, nome, assunto, simbolo)
  ano      chave da tabela ANOS em cores.py ('EF6', 'EM2', ...). Define rótulo da borda, cor do aro,
           prefixo do arquivo e a lista do LaTeX. Trocar a chave = mover a insígnia de ano.
  eixo     cor do fundo (NUM, ALG, GEO, GRA, EST, FEC — ver cores.py)
  nome     texto curvo no medalhão (vira MAIÚSCULAS)
  assunto  descrição (aparece na prévia, no CSV e como segundo argumento do \\ins no LaTeX)
  simbolo  o desenho central, montado com P(), Rr(), C(), T(), thin()... (ver nucleo.py)

Opcionais em ins(): rotulo='TEXTO' troca o texto da borda só desta insígnia;
                    aro='#rrggbb' troca a cor do aro só desta insígnia.

A ORDEM das linhas de um mesmo ano define a numeração dos arquivos (01, 02, ...).
"""
import math
from nucleo import P, Rr, C, T, thin, elipse
from cores import NUM, ALG, GEO, GRA, EST, FEC, DIAMANTE

INSIGNIAS = []


def ins(ano, eixo, nome, assunto, simbolo, rotulo=None, aro=None):
    INSIGNIAS.append(dict(ano=ano, eixo=eixo, nome=nome, assunto=assunto, simbolo=simbolo, rotulo=rotulo, aro=aro))


def _arcos_poligono(r=11):
    """Arcos de ângulo interno nos 5 vértices do pentágono."""
    pts = [(0, -30), (28.5, -9.3), (17.6, 24.3), (-17.6, 24.3), (-28.5, -9.3)]; out = ''
    for i, (x, y) in enumerate(pts):
        px, py = pts[i - 1]; nx, ny = pts[(i + 1) % 5]
        def u(a, b):
            d = math.hypot(a - x, b - y); return ((a - x) / d, (b - y) / d)
        up = u(px, py); un = u(nx, ny)
        cr = un[0] * up[1] - un[1] * up[0]; sw = 1 if cr > 0 else 0
        out += P(f'M{x+r*un[0]:.2f} {y+r*un[1]:.2f}A{r} {r} 0 0 {sw} {x+r*up[0]:.2f} {y+r*up[1]:.2f}', 'stroke-width="2.5" opacity=".85"')
    return out


# ============================ ENSINO FUNDAMENTAL ============================
# ---- 6.º ano ----
ins('EF6', GEO, 'Guardião dos Sólidos', 'Figuras geométricas espaciais',
    P('M0-30L26-15V15L0 30L-26 15V-15Z') + P('M0 0L26-15M0 0L-26-15M0 0V30'))
ins('EF6', NUM, 'Escriba dos Números', 'Sistemas de numeração', T('XIV', 40, 13))
ins('EF6', NUM, 'Mestre das Quatro Forças', 'Operações com números naturais', T('+−×÷', 32, 11))
ins('EF6', NUM, 'Caçador de Primos', 'Múltiplos e divisores', T('2·3·5', 38, 13))
ins('EF6', NUM, 'Mestre das Partes', 'Frações: ideias, equivalência e comparação',
    C(0, 0, 28) + '<path d="M0 0V-28A28 28 0 0 1 24.2 14Z" fill="#fff"/>')
ins('EF6', NUM, 'Alquimista das Frações', 'Frações: operações e porcentagem', T('½+⅓', 34, 12))
ins('EF6', NUM, 'Senhor da Vírgula', 'Forma decimal dos racionais', T('0,5', 40, 13))
ins('EF6', GEO, 'Domador de Ângulos', 'Ângulos e retas',
    P('M-28 22H28M-28 22L18-22') + P('M-8 22A20 20 0 0 0-13.5 8.2', 'stroke-width="4"'))
ins('EF6', GEO, 'Arquiteto das Formas', 'Polígonos e figuras semelhantes',
    P('M-30 24V-2L-10 24Z') + P('M-2 24V-24L34 24Z'))
ins('EF6', GEO, 'Navegador do Plano', 'Localização e pares ordenados',
    thin('M-28 24H28M-28 24V-28M-8 24V-28M12 24V-28M-28 4H28M-28 -16H28') + C(12, -16, 7, True))
ins('EF6', GRA, 'Mestre das Medidas', 'Grandezas e medidas',
    Rr(-30, -10, 60, 22, 3) + P('M-20-10V1M-10-10V-1M0-10V1M10-10V-1M20-10V1', 'stroke-width="4"'))
ins('EF6', EST, 'Vidente dos Dados', 'Estatística e probabilidade',
    Rr(-26, -26, 52, 52, 10) + ''.join(C(x, y, 4.5, True) for x, y in [(-12, -12), (12, -12), (0, 0), (-12, 12), (12, 12)]))
ins('EF6', FEC, 'Selo do Aprendiz', 'Fechamento do 6.º ano',
    Rr(-30, 6, 28, 18, 2) + Rr(2, 6, 28, 18, 2) + Rr(-14, -14, 28, 18, 2))

# ---- 7.º ano ----
ins('EF7', NUM, 'Maestro dos Ciclos', 'MMC, MDC e fatores primos', T('MMC', 34, 12))
ins('EF7', NUM, 'Cruzador do Zero', 'Números inteiros',
    P('M-30 0H30M22-7L30 0L22 7M-22-7L-30 0L-22 7', 'stroke-width="3.5"') + P('M-18-6V6M-9-6V6M9-6V6M18-6V6', 'stroke-width="2.5"')
    + C(0, 0, 6, True) + T('−', 22, -11, x=-18, maxw=14) + T('+', 22, -11, x=18, maxw=14))
ins('EF7', GEO, 'Explorador de Polígonos', 'Circunferência, ângulo e polígono',
    P('M0-30L28.5-9.3L17.6 24.3H-17.6L-28.5-9.3Z') + _arcos_poligono())
ins('EF7', NUM, 'Alquimista dos Racionais', 'Números racionais', T('a/b', 38, 13))
ins('EF7', EST, 'Detetive dos Dados', 'Estatística e probabilidade',
    C(-6, -6, 19) + P('M8 8L28 28', 'stroke-width="7"')
    + '<g fill="#fff"><rect x="-14" y="-4" width="6" height="10"/><rect x="-6" y="-12" width="6" height="18"/><rect x="2" y="-8" width="6" height="14"/></g>')
ins('EF7', ALG, 'Caçador do X', 'Linguagem, expressões e equações algébricas', T('x=?', 38, 13))
ins('EF7', GEO, 'Mestre dos Espelhos', 'Simetria e transformações geométricas',
    P('M-8 22V-22L-30 22Z') + P('M8 22V-22L30 22Z') + thin('M0-30V30'))
ins('EF7', GRA, 'Agrimensor', 'Perímetro, área e volume', Rr(-30, -20, 60, 40, 2) + thin('M-10-20V20M10-20V20M-30 0H30'))
ins('EF7', ALG, 'Mestre das Proporções', 'Proporcionalidade', T('2:3', 38, 13))
ins('EF7', FEC, 'Selo do Explorador', 'Fechamento do 7.º ano',
    P('M-32 18H32') + P('M-26 18A26 26 0 0 1 26 18') + P('M-13 18V2M0 18V-8M13 18V2', 'stroke-width="3"') + P('M-26 18V28M26 18V28'))

# ---- 8.º ano ----
ins('EF8', GEO, 'Mestre do Compasso', 'Lugares geométricos e construções',
    P('M0-24L-20 28M0-24L20 28') + C(0, -26, 5, True) + P('M-30 6A36 36 0 0 0 30 6', 'stroke-width="3"'))
ins('EF8', NUM, 'Domador de Potências', 'Potenciação e radiciação', T('2⁵', 44, 14))
ins('EF8', NUM, 'Cartógrafo dos Conjuntos', 'Conjuntos numéricos', C(0, 12, 12) + C(0, 6, 22) + C(0, 0, 30, False))
ins('EF8', ALG, 'Ferreiro das Expressões', 'Polinômios, produtos notáveis e fatoração', T('a²−b²', 34, 12))
ins('EF8', EST, 'Cientista de Dados', 'Estatística e probabilidade',
    thin('M-28-26V26H28')
    + '<g fill="#fff"><circle cx="-16" cy="14" r="4"/><circle cx="-6" cy="6" r="4"/><circle cx="4" cy="8" r="4"/><circle cx="12" cy="-6" r="4"/><circle cx="22" cy="-14" r="4"/></g>'
    + P('M-24 18L26-18', 'stroke-width="3"'))
ins('EF8', GEO, 'Senhor dos Triângulos', 'Triângulos',
    P('M0-28L-30 24H30Z') + P('M0-28V24M-30 24L15-2M30 24L-15-2', 'stroke-width="2.5" opacity=".7"') + C(0, 6.7, 5, True))
ins('EF8', GEO, 'Geômetra do Círculo', 'Quadriláteros e formas circulares', C(0, 0, 30) + T('π', 36, 13))
ins('EF8', GEO, 'Mestre dos Movimentos', 'Transformações geométricas',
    Rr(-32, -8, 16, 16, 2) + P('M-10 0H6M0-6L6 0L0 6', 'stroke-width="4"')
    + '<g transform="translate(22 0) rotate(45)">' + Rr(-6, -6, 12, 12, 1) + '</g>')
ins('EF8', ALG, 'Mestre das Incógnitas', 'Equações, sistemas e inequações',
    T('x+y', 24, -6, x=8) + T('x−y', 24, 18, x=8)
    + P('M-18-24Q-25-24-25-16V-6Q-25 0-31 0Q-25 0-25 6V16Q-25 24-18 24', 'stroke-width="2.5"'))
ins('EF8', ALG, 'Mestre da Regra de Três', 'Proporcionalidade', T('3→6', 26, -6) + T('5→x', 26, 20))
ins('EF8', GRA, 'Senhor das Áreas', 'Medidas de área', P('M-30 22L-16-22H16L30 22Z') + thin('M-23 0H23M0-22V22'))
ins('EF8', GRA, 'Senhor dos Volumes', 'Medidas de volume',
    P('M-24-22V22A24 8 0 0 0 24 22V-22') + elipse(0, -22, 24, 8) + thin('M-24 2A24 8 0 0 0 24 2'))
ins('EF8', FEC, 'Selo do Estrategista', 'Fechamento do 8.º ano',
    P('M-18 28H18L14 6H-14Z') + P('M-14 6V-6H14V6') + P('M-14-6V-26H-7V-16H-3V-26H3V-16H7V-26H14V-6'))

# ---- 9.º ano ----
ins('EF9', NUM, 'Descobridor dos Irracionais', 'Números reais, potências e radicais', T('√2', 44, 14))
ins('EF9', ALG, 'Caçador de Raízes', 'Equações do 2.º grau e sistemas', T('±√Δ', 36, 13))
ins('EF9', NUM, 'Guardião do Tesouro', 'Matemática financeira', C(0, 0, 30) + T('R$', 28, 10))
ins('EF9', ALG, 'Mestre das Razões', 'Razão e proporção', T('a:b', 40, 14))
ins('EF9', ALG, 'Mestre das Funções', 'Noções de funções e função afim',
    thin('M-28-28V28H28') + P('M-24 22L26-22') + C(2, 0, 5, True))
ins('EF9', ALG, 'Arqueiro da Parábola', 'Função quadrática',
    thin('M0-30V30') + P('M-26-24Q0 56 26-24') + C(0, 16, 5, True))
ins('EF9', GEO, 'Escultor de Sólidos', 'Figuras geométricas espaciais',
    Rr(-26, -8, 34, 34, 1) + Rr(-8, -26, 34, 34, 1) + P('M-26-8L-8-26M8-8L26-26M8 26L26 8', 'stroke-width="4"'))
ins('EF9', GRA, 'Senhor da Escala', 'Grandezas e medidas', T('10ⁿ', 40, 14))
ins('EF9', GEO, 'Mestre da Semelhança', 'Semelhança',
    P('M-30 24H30V-24Z') + P('M0 24V0', 'stroke-width="4"') + thin('M30 24V-24'))
ins('EF9', GEO, 'Discípulo de Pitágoras', 'Relações métricas no triângulo retângulo',
    P('M-16 10L8 10L-16-6Z', 'stroke-width="3"') + P('M-16 10H8V34H-16Z', 'stroke-width="3"')
    + P('M-16-6H-32V10H-16', 'stroke-width="3"') + P('M8 10L24-14L0-30L-16-6', 'stroke-width="3"'))
ins('EF9', GEO, 'Domador do Seno', 'Trigonometria no triângulo retângulo', T('sen θ', 32, 13))
ins('EF9', EST, 'Oráculo dos Dados', 'Estatística e probabilidade',
    C(0, -4, 26) + '<g fill="#fff"><rect x="-14" y="2" width="8" height="12"/><rect x="-4" y="-10" width="8" height="24"/><rect x="6" y="-4" width="8" height="18"/></g>'
    + P('M-20 28H20L14 22H-14Z'))
ins('EF9', GEO, 'Senhor da Circunferência', 'Circunferência e círculo',
    C(0, 0, 30) + '<path d="M0 0L30 0A30 30 0 0 0 0-30Z" fill="#fff"/>')
ins('EF9', FEC, 'Selo do Mestre', 'Fechamento do 9.º ano',
    P('M0-20L-24 16H24Z', 'stroke-width="3"') + C(0, -20, 7, True) + C(-24, 16, 7, True) + C(24, 16, 7, True))

# ============================ ENSINO MÉDIO ============================
# ---- 1.º ano ----
ins('EM1', NUM, 'Base Sólida', 'Revisão do Fundamental', Rr(-10, -26, 20, 14, 2) + Rr(-20, -10, 40, 14, 2) + Rr(-30, 6, 60, 14, 2))
ins('EM1', NUM, 'Pensador Lógico', 'Lógica e Conjuntos', T('p⇒q', 40, 13))
ins('EM1', ALG, 'Mapeador de Relações', 'Noção de Funções',
    elipse(-18, 0, 11, 24) + elipse(18, 0, 11, 24) + P('M-18-10L18-10M-18 10L18 2', 'stroke-width="3"')
    + C(-18, -10, 3.5, True) + C(-18, 10, 3.5, True) + C(18, -10, 3.5, True) + C(18, 2, 3.5, True))
ins('EM1', ALG, 'Traçador de Retas', 'Funções Afins', T('ax+b', 36, 13))
ins('EM1', ALG, 'Mestre das Parábolas', 'Funções Quadráticas',
    thin('M-30 24H30') + P('M-24-26Q0 62 24-26') + C(-24, -26, 0.1) + C(0, 18, 5, True))
ins('EM1', ALG, 'Guardião do Módulo', 'Funções Modulares', T('|x|', 46, 15))
ins('EM1', ALG, 'Senhor do Crescimento', 'Funções Exponenciais',
    thin('M-30 24H30M-28-28V24') + P('M-28 20C-2 18 18 8 28-28'))
ins('EM1', ALG, 'Decifrador de Escalas', 'Funções Logarítmicas', T('log', 42, 14))
ins('EM1', FEC, 'Selo do Modelador', 'Fechamento do 1.º ano', T('f(x)', 38, 13))

# ---- 2.º ano ----
ins('EM2', ALG, 'Caçador de Padrões', 'Sequências e Progressões',
    C(-26, 6, 3, True) + C(-12, 4, 5, True) + C(6, 0, 8, True) + C(28, -6, 12, True))
ins('EM2', NUM, 'Mestre dos Juros', 'Matemática Financeira', C(0, 0, 30) + T('%', 34, 12))
ins('EM2', ALG, 'Arquiteto de Matrizes', 'Matrizes',
    P('M-12-28H-26V28H-12') + P('M12-28H26V28H12') + ''.join(C(x, y, 4.5, True) for x, y in [(-6, -10), (8, -10), (-6, 10), (8, 10)]))
ins('EM2', EST, 'Mestre das Possibilidades', 'Análise Combinatória',
    C(-24, 0, 5, True) + ''.join(P(f'M-24 0L20 {y}', 'stroke-width="3"') + C(20, y, 4.5, True) for y in (-20, 0, 20)))
ins('EM2', EST, 'Estrategista do Acaso', 'Probabilidade', T('P(A)', 38, 13))
ins('EM2', EST, 'Analista de Dados', 'Estatística',
    thin('M-30 26H30')
    + '<g fill="#fff"><rect x="-26" y="2" width="10" height="24"/><rect x="-10" y="-14" width="10" height="40"/><rect x="6" y="-4" width="10" height="30"/><rect x="22" y="-22" width="8" height="48"/></g>')
ins('EM2', FEC, 'Selo do Decisor', 'Fechamento do 2.º ano',
    P('M0 28V2M0 2L-22-20M0 2L22-20') + P('M-22-8V-20H-10M22-8V-20H10', 'stroke-width="4"'))

# ---- 3.º ano ----
ins('EM3', GEO, 'Navegador do Ciclo', 'Trigonometria: triângulo e ciclo',
    C(0, 0, 29) + thin('M-34 0H34M0-34V34') + P('M0 0L22.2-18.7', 'stroke-width="4"') + C(22.2, -18.7, 4, True)
    + P('M22.2-18.7V0', 'stroke-width="2.5" opacity=".7"'))
ins('EM3', ALG, 'Mestre das Ondas', 'Trigonometria: funções', thin('M-32 0H32') + P('M-30 0C-22-30-8-30 0 0S22 30 30 0'))
ins('EM3', NUM, 'Explorador de Complexos', 'Números Complexos', T('a+bi', 40, 13))
ins('EM3', GEO, 'Cartógrafo Analítico', 'Geometria Analítica Plana',
    thin('M-32 0H32M0-32V32') + P('M-20 18L22-20', 'stroke-width="4"') + C(-20, 18, 5.5, True) + C(22, -20, 5.5, True))
ins('EM3', ALG, 'Decompositor de Polinômios', 'Polinômios', T('x³−1', 38, 13))
ins('EM3', GEO, 'Arquiteto do Espaço', 'Geometria Espacial',
    P('M0-30L-26 18L12 26L30 8Z') + P('M0-30L12 26', 'stroke-width="3"') + P('M-26 18L30 8', 'stroke-width="2.5" opacity=".6"'))
ins('EM3', FEC, 'Selo do Concluinte', 'Fechamento do 3.º ano',
    P('M0-24L32-8L0 8L-32-8Z') + P('M-18 0V12Q0 22 18 12V0') + P('M32-8V14', 'stroke-width="3"'))

# ============================ BÓTONS FINAIS ============================
# Cada bóton: nome, corpo (cor do fundo), aro, rótulo, prefixo do arquivo, símbolo.
BOTOES = []


def botao(nome, corpo, aro, rotulo, prefixo, simbolo):
    BOTOES.append(dict(nome=nome, corpo=corpo, aro=aro, rotulo=rotulo, prefixo=prefixo, simbolo=simbolo))


def _estrela(esc, rot, op):
    return (f'<g transform="rotate({rot}) scale({esc})" opacity="{op}">'
            '<path d="M0-32L6-6L32 0L6 6L0 32L-6 6L-32 0L-6-6Z" fill="#fff"/></g>')


botao('Desbravador da Matemática', '#14213d', DIAMANTE, 'ENSINO FUNDAMENTAL', 'final',
      '<circle r="35" fill="none" stroke="#fff" stroke-width="2.5" opacity=".7"/>' + _estrela(1, 0, 1) + _estrela(.58, 45, .75)
      + '<circle r="4.5" fill="#14213d"/>')

_raios = ''.join(P(f'M0 0L{31*math.cos(k*math.pi/4):.2f} {31*math.sin(k*math.pi/4):.2f}', 'stroke-width="4"')
                 + C(round(31 * math.cos(k * math.pi / 4), 2), round(31 * math.sin(k * math.pi / 4), 2), 3, True) for k in range(8))
botao('Timoneiro da Matemática', '#0f2e3d', DIAMANTE, 'ENSINO MÉDIO', 'final-em', _raios + C(0, 0, 19) + C(0, 0, 6, True))
