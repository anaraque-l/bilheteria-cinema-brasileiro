# -*- coding: utf-8 -*-
"""Naive Bayes gaussiano, o modelo mais barato dos oito e o unico generativo.

Os outros sete aprendem a fronteira. Este aprende a distribuicao de cada classe
e deriva a fronteira dela, supondo que as colunas sao independentes dado o
rotulo. A suposicao e falsa aqui, e de propriedade conhecida: orcamento,
numero de salas e historico da distribuidora andam juntos. O modelo entra
assim mesmo, e entra como referencia, porque e o unico cujo custo de ajuste e
uma passada pelos dados somando media e variancia por coluna.

O QUE ELE MEDE QUE OS OUTROS NAO MEDEM
Se o Naive Bayes empatar com um modelo que custa quarenta vezes mais, o empate
e resultado: diz que o teto esta nos atributos pre-estreia e nao na capacidade
do algoritmo. E a comparacao que da sentido a tabela de custo da secao 4.4.

A PREVISAO QUE ESTE MODULO FAZ PARA A ABLACAO
Padronizar nao deveria mudar quase nada aqui, e isso e deducao e nao palpite.
A verossimilhanca gaussiana de uma coluna reescalada por um fator constante
tem a media e o desvio reescalados do mesmo jeito, e o termo que sobra na
razao entre as duas classes se cancela. Se o fator escala sair perto de zero
na ablacao, o modelo esta certo; se sair grande, ha algo na implementacao que
precisa ser olhado antes de escrever a conclusao.

O QUE QUEBRA ESSA INVARIANCIA, E E JUSTAMENTE O HIPERPARAMETRO
O scikit-learn soma var_smoothing vezes a maior variancia entre as colunas a
variancia de todas elas. Sem padronizacao essa maior variancia e a da coluna de
maior amplitude bruta, e o mesmo var_smoothing vira um piso enorme para as
colunas pequenas. Com padronizacao toda variancia vale 1 e o piso fica
uniforme. E por isso que este modulo reajusta o var_smoothing dentro de cada
celula da ablacao em vez de congela-lo: o parametro e a unica porta por onde a
escala entra.
"""

from imblearn.pipeline import Pipeline
from sklearn.naive_bayes import GaussianNB

from e2.espaco import ETAPAS, opcoes

# o mesmo vencedor da grade de 144 que os outros modulos usam, e manter e
# deliberado: o que a secao 4.1 compara e o algoritmo, entao o pipeline tem que
# ser identico nos oito. O encoding pelo alvo ainda ajuda por outro motivo aqui,
# que e devolver uma coluna por categoria em vez de dezenas de indicadoras
# fortemente correlacionadas entre si, que sao o pior caso da suposicao de
# independencia
PRE_PROCESSAMENTO = {
    "ausentes": "mediana_moda",
    "encoding": "alvo",
    "normalizacao": "padrao",
    "reducao": "sem",
    "balanceamento": "sem",
}

# sete ordens de grandeza, porque o valor util depende da variancia das colunas
# e nao se adivinha. O padrao do scikit-learn, 1e-9, esta dentro da faixa
SUAVIZACAO = [1e-11, 1e-10, 1e-9, 1e-8, 1e-7, 1e-6, 1e-5]

BALANCEAMENTO = ["sem", "subamostragem"]


def pipeline():
    """Um pipeline novo, com o pre-processamento fixo e o Naive Bayes no fim.

    O Pipeline e o do imbalanced-learn pelo mesmo motivo dos outros modulos: so
    ele aceita um sampler no meio, e o sampler so age no ajuste.
    """
    passos = [(etapa, opcoes(etapa)[PRE_PROCESSAMENTO[etapa]]()) for etapa in ETAPAS]
    return Pipeline(passos + [("modelo", GaussianNB())])


GRADE = {
    "modelo__var_smoothing": SUAVIZACAO,
    "balanceamento": [opcoes("balanceamento")[o]() for o in BALANCEAMENTO],
}

BUSCA = {
    "estrategia": "grid",
    "criterio": "roc_auc",
    "pontos": len(SUAVIZACAO) * len(BALANCEAMENTO),
    "motivo": (
        "Exaustiva, e quase de graça: são 14 pontos e cada ajuste é uma passada pelos "
        "dados somando média e variância por coluna. Sortear um espaço deste tamanho "
        "custaria o mesmo e cobriria menos."),
}

JUSTIFICATIVA = {
    "var_smoothing": (
        "De 1e-11 a 1e-5, sete ordens de grandeza em torno do padrão 1e-9. É o piso "
        "somado à variância de cada coluna, e existe para o caso em que uma coluna tem "
        "variância quase nula dentro de uma das classes — lá a densidade gaussiana "
        "dispara e uma única coluna passa a decidir a predição sozinha. O valor útil "
        "depende da escala das colunas, e com padronização toda variância vale 1, o que "
        "move a faixa inteira; por isso a busca varre, em vez de fixar."),
    "balanceamento": (
        "Sem reamostragem ou subamostragem aleatória. O Naive Bayes já lida com a "
        "prevalência pelo termo a priori, que ele estima do fold de treino, então a "
        "expectativa é de empate — e é exatamente por isso que vale medir: se a "
        "subamostragem vencer aqui, o ganho não veio da prevalência, veio de ter "
        "reestimado média e variância sobre um treino diferente."),
    "pre_processamento": (
        "Fixo no vencedor da grade de 144, igual aos outros sete módulos, porque é o que "
        "mantém a §4.1 comparando algoritmo e não pipeline. O encoding pelo alvo tem aqui "
        "uma vantagem a mais que não tinha no kNN: devolve uma coluna por variável "
        "categórica em vez de dezenas de indicadoras mutuamente excludentes, e indicadoras "
        "assim são o pior caso da suposição de independência condicional, porque saber "
        "que uma vale 1 determina que as outras valem 0."),
}

# o var_smoothing e a unica porta por onde a escala entra neste modelo, entao e
# ele que reajusta dentro da celula. Congela-lo faria o fator escala sair
# artificialmente grande, medindo o descasamento do piso em vez do efeito da
# padronizacao
GRADE_ABLACAO = {"modelo__var_smoothing": SUAVIZACAO}


def checar_grade():
    """A suavizacao e positiva e crescente, e o balanceamento existe no espaco.

    Suavizacao zero ou negativa estoura dentro do ajuste, depois de a busca ja
    ter gasto os pontos anteriores, e a mensagem do scikit-learn nao diz de qual
    ponto da grade veio.
    """
    if any(v <= 0 for v in SUAVIZACAO):
        raise ValueError("var_smoothing tem que ser positivo em todos os pontos")
    if SUAVIZACAO != sorted(SUAVIZACAO):
        raise ValueError("a faixa de var_smoothing nao esta em ordem crescente")
    disponiveis = opcoes("balanceamento")
    faltam = [o for o in BALANCEAMENTO if o not in disponiveis]
    if faltam:
        raise ValueError("balanceamento inexistente no espaco: %s" % faltam)
    return True
