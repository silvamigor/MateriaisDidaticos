"""
nucleo.py — peças de desenho usadas por todas as insígnias.

SISTEMA DE COORDENADAS DOS SÍMBOLOS
  O símbolo é desenhado numa caixa de aproximadamente -30..+30 (x e y), com o
  centro em (0, 0). Depois ele é ampliado 1,45x e colocado no centro do medalhão.
  y positivo = para BAIXO (como em todo SVG).

FUNÇÕES PARA DESENHAR (todas devolvem um trecho de SVG em texto)
  P(d, extra)          traço branco arredondado (caminho SVG "d"); `extra` troca atributos,
                       ex.: P('M0 0L10 10', 'stroke-width="3"')
  Rr(x, y, w, h, rx)   retângulo só com contorno (rx = arredondamento)
  C(cx, cy, r, cheio)  círculo; cheio=True preenche de branco, senão só contorno
  thin(d)              traço fino e semitransparente (eixos, linhas auxiliares)
  T(texto, tam, y, x, maxw)
                       texto convertido em CURVAS (não depende de fonte instalada).
                       `tam` = tamanho, `y` = linha de base, `x` = deslocamento horizontal,
                       `maxw` = largura máxima (o texto diminui sozinho se passar disso).
"""
import math, os, re, unicodedata
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

_AQUI = os.path.dirname(os.path.abspath(__file__))
_CAMINHOS = [os.path.join(_AQUI, 'fonts', 'DejaVuSerif-Bold.ttf'),
             '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf']
_FONTE = next(c for c in _CAMINHOS if os.path.exists(c))
_F = TTFont(_FONTE)
_gs = _F.getGlyphSet(); _cmap = _F.getBestCmap(); _upm = _F['head'].unitsPerEm; _hm = _F['hmtx']


def glifo(ch):
    """Contorno e largura de um caractere. Avisa se a fonte não tiver o caractere."""
    if ord(ch) not in _cmap:
        raise ValueError(f'A fonte não tem o caractere "{ch}" (U+{ord(ch):04X}). Troque por outro ou desenhe-o com P().')
    n = _cmap[ord(ch)]; p = SVGPathPen(_gs); _gs[n].draw(p)
    return p.getCommands(), _hm[n][0]


def T(texto, tam, y, x=0, maxw=66):
    itens = [glifo(c) for c in texto]; tot = sum(a for _, a in itens) / _upm
    tam = min(tam, maxw / tot); s = tam / _upm; L = tot * tam; px = x - L / 2; out = ''
    for d, a in itens:
        out += f'<path transform="translate({px:.2f},{y}) scale({s:.5f},{-s:.5f})" d="{d}"/>'; px += a * s
    return f'<g fill="#fff">{out}</g>'


def texto_arco(texto, tam, r, vao, topo=False):
    """Texto curvo em volta do medalhão (centro 100,100). topo=True: arco de cima."""
    itens = [glifo(c) for c in texto]; tot = sum(a for _, a in itens) / _upm
    tam = min(tam, vao * r / tot); s = tam / _upm; L = tot * tam; pos = -L / 2; out = ''
    for d, a in itens:
        w = a * s; sc = pos + w / 2
        th = (-math.pi / 2 + sc / r) if topo else (math.pi / 2 - sc / r)
        px = 100 + r * math.cos(th); py = 100 + r * math.sin(th)
        phi = math.degrees(th) + 90 if topo else math.degrees(th) - 90
        out += (f'<path transform="translate({px:.2f},{py:.2f}) rotate({phi:.2f}) '
                f'translate({-w/2:.2f},0) scale({s:.5f},{-s:.5f})" d="{d}"/>'); pos += w
    return out


_S = 'fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'


def P(d, extra=''):
    a = {'fill': 'none', 'stroke': '#fff', 'stroke-width': '5', 'stroke-linecap': 'round', 'stroke-linejoin': 'round'}
    for k, v in re.findall(r'([\w-]+)="([^"]*)"', extra): a[k] = v
    return f'<path d="{d}" ' + ' '.join(f'{k}="{v}"' for k, v in a.items()) + '/>'


def Rr(x, y, w, h, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" {_S}/>'


def C(cx, cy, r, cheio=False):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" ' + ('fill="#fff"' if cheio else _S) + '/>'


def elipse(cx, cy, rx, ry):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" {_S}/>'


def thin(d):
    return f'<path d="{d}" fill="none" stroke="#fff" stroke-width="2.5" opacity=".65"/>'


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()).strip('-')


def medalhao(nome, simbolo, corpo, aro, rotulo):
    """Monta o SVG completo: aro externo, corpo colorido, rótulo no topo, símbolo e nome no arco de baixo."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200"><title>{nome}</title>'
            f'<circle cx="100" cy="100" r="96" fill="#1c1c1c"/><circle cx="100" cy="100" r="92" fill="{aro}"/>'
            f'<circle cx="100" cy="100" r="80" fill="{corpo}" stroke="#1c1c1c" stroke-width="2"/>'
            f'<g fill="#1c1c1c">{texto_arco(rotulo, 11, 82, 1.6, topo=True)}</g>'
            f'<g transform="translate(100,80) scale(1.45)">{simbolo}</g>'
            f'<g fill="#fff">{texto_arco(nome.upper(), 14, 71, 3.0)}</g></svg>')
