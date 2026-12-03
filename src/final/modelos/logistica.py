# -*- coding: utf-8 -*-
"""Regressao logistica, o modelo linear dos oito e o unico que explica a decisao.

Ela ajusta um peso por coluna e devolve a probabilidade pela funcao logistica
da soma ponderada. Isso a torna o unico modelo da comparacao cujo resultado
pode ser lido: o sinal e o tamanho de cada peso dizem como cada atributo
pre-estreia empurra a previsao. Num trabalho que pergunta o que separa o filme
visto do filme nao visto, isso nao e detalhe, e metade da resposta.

A FRONTEIRA DELA E UM HIPERPLANO, E ESSA E A HIPOTESE SOB TESTE
Se a logistica empatar com a floresta e com a MLP, a base nao tem interacao que
valha o custo do modelo nao linear, e o relatorio pode dizer isso com numero.
Se ficar claramente atras, a nao linearidade esta pagando, e a secao 4.4 tem de
dizer de quanto.

A PREVISAO QUE ESTE MODULO FAZ PARA A ABLACAO
Aqui a padronizacao nao e cosmetica, e e o oposto do Naive Bayes. A penalidade
soma o quadrado dos pesos tratando todas as colunas do mesmo jeito, e isso so
faz sentido se as colunas forem comparaveis. Sem padronizacao, a coluna de
amplitude grande recebe um peso numericamente pequeno e escapa da penalidade,
enquanto a coluna de amplitude pequena e punida por um peso que so e grande na
unidade dela. Entao o fator escala deve aparecer com efeito real neste modelo,
e o caminho por onde ele age e o C.

POR QUE liblinear E NAO saga
Os dois aceitam l1 e l2. O liblinear resolve o problema de forma exata num
espaco deste tamanho, dezoito colunas e dois mil e poucos filmes, sem depender
de o gradiente convergir dentro de um orcamento de iteracoes, o que tira do
resultado uma fonte de ruido que nao e do modelo. O preco e que ele penaliza
tambem o intercepto, e isso desloca um pouco a probabilidade prevista; como o
criterio de selecao e a AUC, que so olha a ordem dos filmes, o deslocamento nao
muda a comparacao.
"""

import numpy as np
from imblearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

from e2.espaco import ETAPAS, opcoes

# o mesmo vencedor da grade de 144 dos outros modulos. Aqui a padronizacao tem
# motivo proprio alem da comparabilidade entre modelos, que e tornar a
# penalidade comparavel entre colunas
PRE_PROCESSAMENTO = {
    "ausentes": "mediana_moda",
    "encoding": "alvo",
    "normalizacao": "padrao",
    "reducao": "sem",
    "balanceamento": "sem",
}

# C e o inverso da forca da penalidade: C pequeno encolhe os pesos e aproxima a
# previsao da prevalencia, C grande deixa o modelo seguir os dados. Sete ordens
# de grandeza cobrem o trecho em que a curva costuma achatar nas duas pontas
REGULARIZACAO = [10.0 ** e for e in range(-4, 3)]

SOLVER = "liblinear"
PENALIDADES = ["l1", "l2"]
PESO_DE_CLASSE = [None, "balanced"]
BALANCEAMENTO = ["sem", "subamostragem"]

# o liblinear resolve exato; o teto existe so para o caso patologico nao travar
# a busca inteira em silencio
MAXIMO_DE_ITERACOES = 2000


def pipeline():
    """Um pipeline novo, com o pre-processamento fixo e a logistica no fim."""
    passos = [(etapa, opcoes(etapa)[PRE_PROCESSAMENTO[etapa]]()) for etapa in ETAPAS]
    modelo = LogisticRegression(solver=SOLVER, max_iter=MAXIMO_DE_ITERACOES)
    return Pipeline(passos + [("modelo", modelo)])


GRADE = {
    "modelo__C": REGULARIZACAO,
    "modelo__penalty": PENALIDADES,
    "modelo__class_weight": PESO_DE_CLASSE,
    "balanceamento": [opcoes("balanceamento")[o]() for o in BALANCEAMENTO],
}

BUSCA = {
    "estrategia": "grid",
    "criterio": "roc_auc",
    "pontos": (len(REGULARIZACAO) * len(PENALIDADES)
               * len(PESO_DE_CLASSE) * len(BALANCEAMENTO)),
    "motivo": (
        "Exaustiva porque o espaço tem 56 pontos e cada ajuste do liblinear sobre 2.331 "
        "filmes e 18 colunas é da ordem de centésimos de segundo. Os quatro eixos não são "
        "independentes entre si — a penalidade muda qual C é bom, e as duas formas de "
        "tratar desbalanceamento se sobrepõem — e é esse acoplamento que torna a grade "
        "preferível ao sorteio neste tamanho."),
}

JUSTIFICATIVA = {
    "C": (
        "De 1e-4 a 1e2, sete ordens de grandeza. É o inverso da força da penalidade: no "
        "extremo baixo todos os pesos são empurrados para zero e a previsão converge para "
        "a prevalência de 25,3%; no extremo alto a penalidade some e o modelo segue os "
        "dados. Com 18 colunas e 2.331 filmes de treino por fold não há risco sério de "
        "decorar, então a expectativa é que a curva ache o topo na metade alta da faixa — "
        "mas o valor exato depende da escala das colunas, e é por isso que ele varre."),
    "penalty": (
        "L1 ou L2. A L2 encolhe todos os pesos; a L1 zera alguns, e o conjunto que ela "
        "zera é informação: diz quais atributos pré-estreia a logística descarta. Como o "
        "trabalho pergunta o que separa sucesso de fracasso, uma seleção implícita de "
        "atributos vale ser medida e não suposta."),
    "class_weight": (
        "Nenhum ou proporcional ao inverso da frequência da classe. Reponderar a perda e "
        "descartar linhas da maioria atacam o mesmo desbalanceamento por mecanismos "
        "diferentes: um muda quanto cada filme pesa, o outro muda quais filmes existem. "
        "Os dois entram na mesma grade de propósito, e o ponto em que ambos estão ligados "
        "é redundante por construção — se ele vencer, é sinal de ruído e não de efeito, e "
        "a regra de empate deve mostrar isso."),
    "solver": (
        "liblinear, fixo. Aceita as duas penalidades e resolve de forma exata num espaço "
        "de 18 colunas, o que tira do resultado a convergência como fonte de variação. A "
        "contrapartida conhecida é que ele penaliza também o intercepto, deslocando a "
        "probabilidade prevista; como a seleção é por AUC, que depende só da ordem entre "
        "os filmes, o deslocamento não afeta a comparação."),
    "pre_processamento": (
        "Fixo no vencedor da grade de 144, igual aos outros sete módulos. Aqui a "
        "padronização tem uma razão própria além de manter os pipelines comparáveis: a "
        "penalidade trata todas as colunas com o mesmo critério, e isso só é defensável "
        "se as colunas estiverem na mesma escala. Sem padronizar, o ano e a contagem de "
        "filmes da distribuidora seriam punidos de formas incomparáveis."),
}

# o C e por onde a escala age neste modelo, entao e ele que reajusta dentro da
# celula. Sem padronizacao o melhor C nao e o mesmo, porque a penalidade passa a
# atingir cada coluna com peso diferente; congelar o C mediria o descasamento da
# penalidade e chamaria isso de efeito da padronizacao
GRADE_ABLACAO = {"modelo__C": REGULARIZACAO}


def checar_grade():
    """O solver aceita as penalidades pedidas, e o C e positivo.

    Penalidade incompativel com o solver so estoura quando a busca chega naquele
    ponto, ja com os anteriores pagos, e a mensagem do scikit-learn nao diz de
    qual ponto da grade ela veio.
    """
    aceitas = {"liblinear": {"l1", "l2"}, "saga": {"l1", "l2", "elasticnet", None}}
    if SOLVER not in aceitas:
        raise ValueError("solver fora dos dois previstos neste modulo: %s" % SOLVER)
    fora = [p for p in PENALIDADES if p not in aceitas[SOLVER]]
    if fora:
        raise ValueError("o solver %s nao aceita a penalidade %s" % (SOLVER, fora))
    if any(c <= 0 for c in REGULARIZACAO):
        raise ValueError("C tem que ser positivo em todos os pontos da grade")
    if not np.all(np.diff(np.log10(REGULARIZACAO)) > 0):
        raise ValueError("a faixa de C nao esta em ordem crescente")
    disponiveis = opcoes("balanceamento")
    faltam = [o for o in BALANCEAMENTO if o not in disponiveis]
    if faltam:
        raise ValueError("balanceamento inexistente no espaco: %s" % faltam)
    return True
