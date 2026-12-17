"""
cores.py — cores dos eixos e "tabela de anos" (rótulo na borda, cor do aro, prefixo dos arquivos).

PARA MUDAR O ANO ESCRITO NA BORDA OU A COR DO ARO de um ano inteiro: edite ANOS abaixo.
PARA MOVER UMA INSÍGNIA DE ANO (ex.: trigonometria do 3.º para o 2.º): em dados.py troque a
chave `ano` dela (de 'EM3' para 'EM2'). O rótulo, o aro, o nome do arquivo e as listas
do LaTeX acompanham sozinhos.
"""

# ---- Cores do fundo do medalhão, por eixo ----
NUM = '#b03a2e'   # Números            (vermelho)
ALG = '#6c3483'   # Álgebra e funções  (roxo)
GEO = '#1f618d'   # Geometria          (azul)
GRA = '#1e8449'   # Grandezas e medidas(verde)
EST = '#c27c0e'   # Estatística e probabilidade (âmbar)
FEC = '#1b2631'   # Selos de fechamento (azul-marinho)

EIXOS = {NUM: 'Números', ALG: 'Álgebra', GEO: 'Geometria', GRA: 'Grandezas e medidas',
         EST: 'Estatística e probabilidade', FEC: 'Fechamento'}

# ---- Aros ----
BRONZE, PRATA, OURO, PLATINA, DIAMANTE = '#cd7f32', '#c3cad2', '#f4c430', '#7ec8e3', '#eaf7ff'

# ---- Anos ----
# chave: (etapa, rótulo escrito no topo do aro, cor do aro, prefixo do nome dos arquivos, nome da lista no LaTeX)
# Dá para criar chaves novas (ex.: 'EM4') ou mudar o texto (ex.: tirar o "EF").
ANOS = {
    'EF6': dict(etapa='EF', rotulo='6.º ANO EF', aro=BRONZE,  prefixo='6ano', tex='listaseis'),
    'EF7': dict(etapa='EF', rotulo='7.º ANO EF', aro=PRATA,   prefixo='7ano', tex='listasete'),
    'EF8': dict(etapa='EF', rotulo='8.º ANO EF', aro=OURO,    prefixo='8ano', tex='listaoito'),
    'EF9': dict(etapa='EF', rotulo='9.º ANO EF', aro=PLATINA, prefixo='9ano', tex='listanove'),
    'EM1': dict(etapa='EM', rotulo='1.º ANO EM', aro=BRONZE,  prefixo='em1',  tex='listaemum'),
    'EM2': dict(etapa='EM', rotulo='2.º ANO EM', aro=PRATA,   prefixo='em2',  tex='listaemdois'),
    'EM3': dict(etapa='EM', rotulo='3.º ANO EM', aro=OURO,    prefixo='em3',  tex='listaemtres'),
}
