#!/usr/bin/env python3
"""
gerar.py — gera as insígnias a partir de dados.py e cores.py.

Uso:
  python3 gerar.py                 só os SVGs           -> saida/svg/
  python3 gerar.py --pdf           + PDFs coloridos     -> saida/pdf/
  python3 gerar.py --cinza         + PDFs cinza (cartela) -> saida/pdf-cinza/
  python3 gerar.py --tex           + listas do LaTeX    -> saida/dados-ef.tex, saida/dados-em.tex
  python3 gerar.py --previa        + página para conferir no navegador -> saida/previa.html
  python3 gerar.py --tudo          tudo isso, mais lista.csv
  python3 gerar.py --saida OUTRA   escolhe a pasta de saída
"""
import argparse, csv, os, re, shutil, subprocess, sys
from nucleo import medalhao, slug
from cores import ANOS, EIXOS
import dados


def montar_tudo():
    """Devolve lista de dicts: arquivo, svg, etapa, ano, ordem, nome, assunto, eixo, aro, rotulo.
    Dentro de cada ano, o selo de fechamento (eixo FEC) vai sempre por último, qualquer que seja a ordem em dados.py."""
    from cores import FEC
    itens = []
    for chave, a in ANOS.items():
        do_ano = [d for d in dados.INSIGNIAS if d['ano'] == chave]
        do_ano = [d for d in do_ano if d['eixo'] != FEC] + [d for d in do_ano if d['eixo'] == FEC]
        for n, d in enumerate(do_ano, 1):
            rotulo = d['rotulo'] or a['rotulo']; aro = d['aro'] or a['aro']
            itens.append(dict(arquivo=f"{a['prefixo']}-{n:02d}-{slug(d['nome'])}", etapa=a['etapa'], ano=chave, ordem=n,
                              nome=d['nome'], assunto=d['assunto'], eixo=EIXOS[d['eixo']], aro=aro, rotulo=rotulo, corpo=d['eixo'],
                              svg=medalhao(d['nome'], d['simbolo'], d['eixo'], aro, rotulo)))
    desconhecidos = {d['ano'] for d in dados.INSIGNIAS} - set(ANOS)
    if desconhecidos: sys.exit(f'Chave(s) de ano não cadastrada(s) em cores.py (ANOS): {sorted(desconhecidos)}')
    for b in dados.BOTOES:
        itens.append(dict(arquivo=f"{b['prefixo']}-{slug(b['nome'])}", etapa='BOTÃO', ano='', ordem=0, nome=b['nome'],
                          assunto='Bóton de conclusão', eixo='Final', aro=b['aro'], rotulo=b['rotulo'], corpo=b['corpo'],
                          svg=medalhao(b['nome'], b['simbolo'], b['corpo'], b['aro'], b['rotulo'])))
    return itens


def cinza(svg, itens):
    """Versão apagada (cinza) usada nas cartelas."""
    corpos = {i['corpo'] for i in itens}; aros = {i['aro'] for i in itens}
    for c in corpos: svg = svg.replace(f'fill="{c}"', 'fill="#a9a9a9"')
    for c in aros: svg = svg.replace(f'fill="{c}"', 'fill="#d8d8d8"')
    return svg.replace('#1c1c1c', '#7a7a7a')


def svgs_para_pdf(pares):
    """pares = [(svg, pdf)]. Usa rsvg-convert, Inkscape ou Playwright (o que houver instalado)."""
    if shutil.which('rsvg-convert'):
        for s, p in pares: subprocess.run(['rsvg-convert', '-f', 'pdf', '-o', p, s], check=True)
        return 'rsvg-convert'
    if shutil.which('inkscape'):
        for s, p in pares: subprocess.run(['inkscape', s, '--export-type=pdf', f'--export-filename={p}'], check=True)
        return 'inkscape'
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit('Para gerar PDF instale rsvg-convert, Inkscape ou "pip install playwright" (e "playwright install chromium").')
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        for s, p in pares:
            svg = open(s, encoding='utf-8').read()
            pg.set_content('<html><head><style>@page{margin:0}html,body{margin:0;padding:0;overflow:hidden;height:200px;width:200px}svg{display:block}</style></head><body>' + svg + '</body></html>')
            pg.pdf(path=p, width='200px', height='200px', print_background=True)
        b.close()
    return 'playwright'


def escrever_tex(itens, saida):
    for etapa, arq in (('EF', 'dados-ef.tex'), ('EM', 'dados-em.tex')):
        L = ('% Gerado por gerar.py — substitui o dados.tex do projeto LaTeX correspondente.\n'
             '% \\ins{arquivo (sem .pdf)}{assunto}\n')
        for chave, a in ANOS.items():
            if a['etapa'] != etapa: continue
            L += f"\n% {a['rotulo']}\n\\newcommand{{\\{a['tex']}}}{{%\n"
            for i in itens:
                if i['ano'] == chave: L += f"  \\ins{{{i['arquivo']}}}{{{i['assunto']}}}%\n"
            L += '}\n'
        open(os.path.join(saida, arq), 'w', encoding='utf-8').write(L)


def escrever_csv(itens, saida):
    with open(os.path.join(saida, 'lista.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, delimiter=';'); w.writerow(['etapa', 'ano', 'ordem', 'arquivo', 'nome', 'assunto', 'eixo', 'rotulo'])
        for i in itens: w.writerow([i['etapa'], i['ano'], i['ordem'], i['arquivo'], i['nome'], i['assunto'], i['eixo'], i['rotulo']])


def escrever_previa(itens, saida):
    cel = ''.join(f"<figure>{i['svg'].replace('width=\"200\" height=\"200\"', 'width=\"150\" height=\"150\"')}"
                  f"<figcaption><b>{i['nome']}</b><br>{i['assunto']}<br><small>{i['arquivo']}</small></figcaption></figure>" for i in itens)
    html = ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Prévia das insígnias</title><style>'
            'body{font-family:sans-serif;margin:16px;background:#f6f3ec}'
            '.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:14px}'
            'figure{margin:0;text-align:center;background:#fff;padding:10px;border-radius:10px}'
            'figcaption{font-size:12px;margin-top:4px}</style></head><body><h1>Prévia das insígnias</h1><div class="g">' + cel + '</div></body></html>')
    open(os.path.join(saida, 'previa.html'), 'w', encoding='utf-8').write(html)


def principal():
    ap = argparse.ArgumentParser(description='Gerador de insígnias')
    ap.add_argument('--saida', default='saida'); ap.add_argument('--pdf', action='store_true')
    ap.add_argument('--cinza', action='store_true'); ap.add_argument('--tex', action='store_true')
    ap.add_argument('--previa', action='store_true'); ap.add_argument('--tudo', action='store_true')
    a = ap.parse_args()
    if a.tudo: a.pdf = a.cinza = a.tex = a.previa = True
    itens = montar_tudo(); saida = a.saida
    shutil.rmtree(saida, ignore_errors=True); os.makedirs(saida + '/svg')
    for i in itens: open(f"{saida}/svg/{i['arquivo']}.svg", 'w', encoding='utf-8').write(i['svg'])
    print(f'{len(itens)} SVGs em {saida}/svg')
    if a.pdf:
        os.makedirs(saida + '/pdf'); m = svgs_para_pdf([(f"{saida}/svg/{i['arquivo']}.svg", f"{saida}/pdf/{i['arquivo']}.pdf") for i in itens])
        print(f'PDFs coloridos em {saida}/pdf (via {m})')
    if a.cinza:
        os.makedirs(saida + '/svg-cinza'); os.makedirs(saida + '/pdf-cinza'); pares = []
        for i in itens:
            if i['etapa'] == 'BOTÃO': continue
            s = f"{saida}/svg-cinza/{i['arquivo']}.svg"; open(s, 'w', encoding='utf-8').write(cinza(i['svg'], itens))
            pares.append((s, f"{saida}/pdf-cinza/{i['arquivo']}.pdf"))
        m = svgs_para_pdf(pares); print(f'PDFs cinza em {saida}/pdf-cinza (via {m})')
    if a.tex: escrever_tex(itens, saida); print(f'Listas LaTeX: {saida}/dados-ef.tex e dados-em.tex')
    if a.previa: escrever_previa(itens, saida); print(f'Prévia: {saida}/previa.html')
    if a.tudo: escrever_csv(itens, saida); print(f'Lista: {saida}/lista.csv')


if __name__ == '__main__':
    principal()
