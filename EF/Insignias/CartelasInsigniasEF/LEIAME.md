# Cartelas e insígnias para colar — Ensino Fundamental (6.º ao 9.º ano)

## Como compilar
Um PDF por ano (o mais prático):
    pdflatex cartela-6ano.tex   (e 7ano, 8ano, 9ano)
    pdflatex colar-6ano.tex     (e 7ano, 8ano, 9ano)
Ou os quatro anos num PDF só:
    pdflatex cartelas.tex
    pdflatex colar.tex

O bóton final (Desbravador da Matemática) fica em `insignias/final-desbravador-da-matematica.pdf` e não entra nas cartelas.

## Folhas com 40 cópias por insígnia
Para imprimir 1 página por insígnia e por turma (até 40 alunos): `pdflatex colar40-6ano.tex` (e 7ano, 8ano, 9ano), ou `pdflatex colar40.tex` para os quatro anos. Cada página tem 5 colunas x 8 linhas de quadrados de 3,5 cm (o tamanho ideal para 40 cópias em A4).

Pacotes usados: graphicx, xcolor, pgf/pgffor, textpos, helvet (todos comuns no TeX Live/MiKTeX).

## Arquivos
- `preambulo.tex`  – configurações comuns. **Aqui se muda o tamanho das insígnias** (`\tam` e `\tamtxt`).
- `dados.tex`      – lista de insígnias de cada ano: `\ins{arquivo}{Assunto}`. Aqui se troca a ordem ou se acrescenta/remove uma insígnia. O segundo argumento não é impresso.
- `cartelas.tex`   – layout da cartela (colunas, espaçamento, textos).
- `colar.tex`      – layout da folha de colar (colunas, quantos conjuntos por folha, linhas de corte).
- `insignias/`         – insígnias coloridas (PDF vetorial).
- `insignias-cinza/`   – as mesmas em cinza, usadas nas cartelas.

## Trocar o tamanho (exemplo: 4 cm)
1. `preambulo.tex`: `\setlength{\tam}{40mm}` e `\tamtxt` → `4 $\times$ 4 cm`.
2. `cartelas.tex`: `\ncols`=4, `\cellw`=46.5mm, `\cellh`=55mm.
3. `colar.tex`: `\ncols`=4 e `\nsets`=1 (com 4 cm cabe um conjunto por folha).

## Editar o desenho de uma insígnia
Os desenhos originais são SVG (nos pacotes `insignias-fundamental.zip` e `insignias-ensino-medio.zip`), editáveis no Inkscape.
Depois de editar, exporte para PDF (ex.: `inkscape arquivo.svg --export-type=pdf`) e coloque na pasta `insignias/`.
Para a versão cinza da cartela, exporte uma cópia em tons de cinza para `insignias-cinza/` com o mesmo nome.

## Imprimir
Sempre em tamanho real (100%), sem "ajustar à página": o quadrado colorido precisa ter o mesmo tamanho da insígnia cinza.
