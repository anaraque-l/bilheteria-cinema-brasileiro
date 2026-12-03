# -*- coding: utf-8 -*-
"""A execucao oficial do projeto final: os oito modelos nos mesmos dez folds.

Este e o modulo que produz os numeros do relatorio. Tudo o que vem depois dele
e leitura: a comparacao estatistica, a ablacao, a tabela de custo e as secoes da
4. Nenhum desses sabe ajustar modelo, e nenhum deveria saber.

O DESENHO, E POR QUE ELE E ANINHADO
Dez folds estratificados por fora, uma busca de hiperparametro por dentro de
cada um. A busca so enxerga o treino do fold externo, e o teste daquele fold e
usado uma vez, para medir. A alternativa barata, que e buscar o hiperparametro
uma vez sobre a base inteira e depois reportar a validacao cruzada desse
vencedor, contamina a medida: o teste de cada fold ja participou da escolha, e
a AUC reportada e a de um modelo que viu a prova. Cawley e Talbot mostraram em
2010 que esse vies chega a ser maior que a diferenca entre os modelos sob
comparacao, o que inverteria o ranking que este projeto existe para produzir.

O PRECO DISSO, DITO DE FRENTE
Validacao aninhada responde quanto o procedimento acerta, nao qual
hiperparametro usar. Cada fold externo escolhe o seu, e eles nao precisam
coincidir. Por isso este modulo grava duas coisas diferentes: a escolha de cada
fold, que mede estabilidade e vai para a tabela da secao 3, e uma escolha unica
vinda de uma busca final sobre a base inteira, que e a que os modulos a jusante
consomem. Confundir as duas e o erro classico, e aqui elas moram em arquivos
separados de proposito.

O QUE ESTE MODULO GRAVA, QUE E CONTRATO COM TRES PESSOAS

  reports/final/resultados_folds.csv
      uma linha por modelo e fold, com as seis metricas e os tempos. E o que a
      analise estatistica le, e o que a tabela da seccao 4.1 agrega.

  reports/final/melhores.json
      um dicionario por modelo, so com chaves do formato do set a parametros do
      pipeline e so com valores que o JSON representa. E o que a ablacao aplica
      antes de medir cada celula.

  reports/final/melhores_por_fold.csv
      a escolha de cada fold externo, para a tabela de estabilidade.

  reports/final/pipelines.json
      o pre-processamento fixo de cada modulo e a opcao de balanceamento que a
      busca escolheu, que e o que a seccao 3 precisa descrever.

  reports/final/ambiente.json
      versoes e maquina, para que uma re-execucao em outro lugar seja comparavel
      ou saiba que nao e.

POR QUE O BALANCEAMENTO NAO ENTRA NO ARQUIVO DOS MELHORES
Parece omissao e e deliberado. A ablacao trata balanceamento como um dos quatro
fatores que ela liga e desliga; se ela recebesse junto o balanceamento escolhido
pela busca, estaria sobrescrevendo o proprio fator e mediria zero sem reclamar.
A escolha fica no arquivo dos pipelines, onde o relatorio a le e a ablacao nao.

A FALHA QUE ESTE MODULO NAO PODE TER
Uma execucao parcial que se pareca com uma completa. Cada modelo grava o seu
parcial assim que termina, e uma nova chamada reaproveita o que ja esta no
disco em vez de refazer. Modelo que falha entra no resumo de pulados com o
motivo, e nunca vira linha ausente em silencio.
"""

import argparse
import json
import platform
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from sklearn.metrics import get_scorer
from sklearn.model_selection import (GridSearchCV, RandomizedSearchCV,
                                     StratifiedKFold)

from e2 import base
from e2.espaco import opcoes
from final.ablacao import modulos

SEMENTE = base.SEMENTE
FOLDS_EXTERNOS = 10

# cinco e o que os modulos assumiram quando justificaram o tamanho das buscas.
# Mudar aqui sem mudar la faz a justificativa do relatorio descrever uma
# execucao que nao aconteceu
FOLDS_INTERNOS = 5

# as mesmas seis da leitura estatistica, e a ordem importa so para a tabela. A
# primeira e o criterio de selecao em toda busca deste projeto
METRICAS = ["roc_auc", "average_precision", "f1", "recall", "precision",
            "accuracy"]

SAIDA = base.RAIZ / "reports" / "final"
PARCIAIS = SAIDA / "parciais"

# um por vez por padrao. Nesta maquina a paralelizacao do joblib dentro de uma
# busca que ja usa varios nucleos derruba processo de trabalho sem mensagem
# util, e um vermelho assim custa horas para distinguir de defeito de codigo
TRABALHOS = 1


def metricas_combinam():
    """A lista daqui e a da leitura estatistica tem que ser a mesma.

    Sao duas definicoes da mesma coisa em arquivos diferentes, e divergencia
    entre elas nao quebra nada: a tabela sai com uma metrica a menos e ninguem
    percebe. O import e tardio de proposito, para que a execucao nao dependa das
    bibliotecas de figura que a leitura usa.
    """
    try:
        import analisar_final
    except ImportError as erro:
        return True, "leitura nao importavel aqui: %s" % erro
    delas = list(analisar_final.METRICAS)
    if delas != METRICAS:
        return False, "a leitura espera %s e a execucao grava %s" % (delas, METRICAS)
    return True, "as duas listas batem"


def buscador(modulo, interno=FOLDS_INTERNOS, trabalhos=TRABALHOS):
    """A busca que o proprio modulo pediu, exaustiva ou por sorteio.

    Quem decide e o modulo, nao este arquivo. Um orquestrador que escolhesse a
    estrategia por conta tornaria a justificativa escrita em cada modulo uma
    ficcao, e o enunciado pede justamente que a faixa e a forma da busca sejam
    justificadas junto do modelo.
    """
    busca = modulo.BUSCA
    estrategia = busca["estrategia"]
    criterio = busca.get("criterio", METRICAS[0])
    dentro = StratifiedKFold(n_splits=interno, shuffle=True,
                             random_state=SEMENTE)
    comum = {"scoring": criterio, "cv": dentro, "n_jobs": trabalhos,
             "refit": True, "error_score": "raise"}
    if estrategia == "grid":
        return GridSearchCV(modulo.pipeline(), modulo.GRADE, **comum)
    if estrategia == "aleatoria":
        sorteios = busca.get("sorteios")
        if not sorteios:
            raise ValueError(
                "%s pede busca aleatoria mas nao diz quantos sorteios"
                % modulo.__name__)
        return RandomizedSearchCV(modulo.pipeline(), modulo.GRADE,
                                  n_iter=sorteios, random_state=SEMENTE, **comum)
    raise ValueError("estrategia de busca desconhecida em %s: %s"
                     % (modulo.__name__, estrategia))


def conferir_particao(pares, n):
    """Treino e teste nunca se cruzam, e todo filme e testado exatamente uma vez.

    Vazamento de indice nao estoura em lugar nenhum: ele so devolve uma AUC alta
    demais, e uma AUC alta demais e exatamente o que este projeto ja mostrou ser
    o erro mais caro de cometer.
    """
    if len(pares) != FOLDS_EXTERNOS:
        raise ValueError("esperava %d folds e vieram %d"
                         % (FOLDS_EXTERNOS, len(pares)))
    vistos = []
    for i, (treino, teste) in enumerate(pares):
        if set(treino) & set(teste):
            raise ValueError("fold %d tem indice em treino e em teste" % i)
        vistos.extend(teste)
    if sorted(vistos) != list(range(n)):
        raise ValueError("a uniao dos testes nao cobre a base exatamente uma vez")
    return True


def nome_da_opcao(etapa, estimador):
    """Do objeto de volta para o nome com que o relatorio o chama.

    A busca devolve o estimador escolhido, e o texto da seccao 3 precisa dizer
    subamostragem, nao o repr de uma classe do imbalanced-learn.
    """
    for nome, construir in opcoes(etapa).items():
        if type(construir()) is type(estimador):
            return nome
    return repr(estimador)


def apenas_json(params):
    """So o que a ablacao pode aplicar depois de passar por um arquivo JSON.

    Dois descartes acontecem aqui, e os dois sao de proposito. O primeiro sao as
    chaves que nao sao do classificador, como a etapa de balanceamento, cujo
    valor e um objeto e cujo lugar nao e este arquivo. O segundo sao valores que
    o JSON nao representa. Tupla vira lista porque o scikit-learn aceita as
    duas, e e assim que o tamanho das camadas da rede sobrevive ao arquivo.
    """
    limpos, fora = {}, {}
    for chave, valor in params.items():
        if not chave.startswith("modelo__"):
            fora[chave] = valor
            continue
        if isinstance(valor, tuple):
            valor = list(valor)
        if isinstance(valor, (np.integer, np.floating)):
            valor = valor.item()
        try:
            json.dumps(valor)
        except TypeError:
            fora[chave] = valor
            continue
        limpos[chave] = valor
    return limpos, fora


def avaliar(estimador, X, y, teste):
    """As seis metricas do mesmo ajuste, mais o tempo de predicao.

    Cada scorer recebe o estimador e nao um vetor de previsao, porque a AUC e a
    precisao media precisam de probabilidade e as outras quatro precisam de
    rotulo. Deixar o scikit-learn decidir qual sair pedir evita a confusao de
    comparar metrica de limiar com metrica de ordenacao.
    """
    linha, inicio = {}, time.perf_counter()
    for metrica in METRICAS:
        linha[metrica] = float(get_scorer(metrica)(estimador, X.iloc[teste],
                                                   y[teste]))
    linha["tempo_predicao_s"] = round(time.perf_counter() - inicio, 3)
    return linha


def rodar_modelo(nome, modulo, X, y, pares, interno, trabalhos):
    """Um modelo nos dez folds externos, mais a busca final sobre a base inteira.

    A ordem e deliberada. Os dez folds primeiro, porque sao eles que produzem a
    medida honesta; a busca sobre a base inteira depois, porque ela nao e
    medida, e so a escolha que os modulos a jusante vao usar. Quem inverter a
    ordem e se cansar no meio fica com a escolha sem a medida, que e a metade
    inutil do par.
    """
    if hasattr(modulo, "checar_grade"):
        modulo.checar_grade()

    folds, escolhas = [], []
    with warnings.catch_warnings(record=True) as avisos:
        warnings.simplefilter("always", ConvergenceWarning)
        for i, (treino, teste) in enumerate(pares):
            busca = buscador(modulo, interno, trabalhos)
            inicio = time.perf_counter()
            busca.fit(X.iloc[treino], y[treino])
            tempo_busca = time.perf_counter() - inicio

            linha = {"modelo": nome, "fold": i, "n_treino": len(treino),
                     "n_teste": len(teste)}
            linha.update(avaliar(busca.best_estimator_, X, y, teste))
            linha["tempo_busca_s"] = round(tempo_busca, 3)
            linha["tempo_total_s"] = round(
                tempo_busca + linha["tempo_predicao_s"], 3)
            linha["criterio_interno"] = float(busca.best_score_)
            folds.append(linha)

            limpos, fora = apenas_json(busca.best_params_)
            escolha = {"modelo": nome, "fold": i}
            escolha.update({c: str(v) for c, v in limpos.items()})
            for etapa, estimador in fora.items():
                escolha[etapa] = nome_da_opcao(etapa, estimador)
            escolhas.append(escolha)

        # a busca final ve a base inteira e por isso nao mede nada. Ela existe
        # so para dar um hiperparametro unico a quem vem depois, e esta ressalva
        # esta escrita tambem no arquivo que ela grava
        final = buscador(modulo, interno, trabalhos)
        final.fit(X, y)
        nao_convergiu = sum(1 for a in avisos
                            if issubclass(a.category, ConvergenceWarning))

    melhores, fora_do_json = apenas_json(final.best_params_)
    pipeline = {
        "pre_processamento": dict(modulo.PRE_PROCESSAMENTO),
        "estrategia": modulo.BUSCA["estrategia"],
        "pontos": modulo.BUSCA.get("pontos"),
        "sorteios": modulo.BUSCA.get("sorteios"),
        "criterio_na_base_inteira": float(final.best_score_),
        "avisos_de_nao_convergencia": nao_convergiu,
        "escolhido_fora_do_classificador": {
            etapa: nome_da_opcao(etapa, estimador)
            for etapa, estimador in fora_do_json.items()},
    }
    return pd.DataFrame(folds), pd.DataFrame(escolhas), melhores, pipeline


def ambiente(interno, trabalhos):
    return {
        "semente": SEMENTE,
        "folds_externos": FOLDS_EXTERNOS,
        "folds_internos": interno,
        "trabalhos": trabalhos,
        "python": sys.version.split()[0],
        "plataforma": platform.platform(),
        "processador": platform.processor(),
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "sklearn": __import__("sklearn").__version__,
    }


def rodar(modelos=None, destino=SAIDA, interno=FOLDS_INTERNOS,
          trabalhos=TRABALHOS, refazer=False):
    """Os modelos pedidos, gravando parcial a cada um que termina."""
    combinam, recado = metricas_combinam()
    if not combinam:
        raise ValueError("metricas divergentes, %s" % recado)

    X, y, _ = base.carregar_xy()
    pares = base.folds(n_splits=FOLDS_EXTERNOS)
    conferir_particao(pares, len(y))

    destino.mkdir(parents=True, exist_ok=True)
    parciais = destino / "parciais"
    parciais.mkdir(exist_ok=True)

    disponiveis = modulos()
    alvos = modelos or sorted(disponiveis)
    folds, escolhas, melhores, pipelines, pulados = [], [], {}, {}, []

    for nome in alvos:
        if nome not in disponiveis:
            pulados.append({"modelo": nome, "motivo": "modulo ausente"})
            continue
        pronto = parciais / ("%s.json" % nome)
        if pronto.exists() and not refazer:
            guardado = json.loads(pronto.read_text(encoding="utf-8"))
            folds.append(pd.DataFrame(guardado["folds"]))
            escolhas.append(pd.DataFrame(guardado["escolhas"]))
            melhores[nome] = guardado["melhores"]
            pipelines[nome] = guardado["pipeline"]
            continue
        try:
            f, e, m, p = rodar_modelo(nome, disponiveis[nome], X, y, pares,
                                      interno, trabalhos)
        except Exception as erro:
            pulados.append({"modelo": nome, "motivo": "%s: %s"
                            % (type(erro).__name__, erro)})
            continue
        folds.append(f)
        escolhas.append(e)
        melhores[nome] = m
        pipelines[nome] = p
        pronto.write_text(json.dumps(
            {"folds": f.to_dict("records"), "escolhas": e.to_dict("records"),
             "melhores": m, "pipeline": p}, ensure_ascii=False, indent=2),
            encoding="utf-8")

    if folds:
        tabela = pd.concat(folds, ignore_index=True).sort_values(["modelo", "fold"])
        tabela.to_csv(destino / "resultados_folds.csv", index=False)
        pd.concat(escolhas, ignore_index=True).to_csv(
            destino / "melhores_por_fold.csv", index=False)
    else:
        tabela = pd.DataFrame()

    (destino / "melhores.json").write_text(
        json.dumps(melhores, ensure_ascii=False, indent=2), encoding="utf-8")
    (destino / "pipelines.json").write_text(
        json.dumps(pipelines, ensure_ascii=False, indent=2), encoding="utf-8")
    (destino / "ambiente.json").write_text(
        json.dumps(ambiente(interno, trabalhos), ensure_ascii=False, indent=2),
        encoding="utf-8")
    if pulados:
        pd.DataFrame(pulados).to_csv(destino / "pulados.csv", index=False)
    return tabela, pulados


def conferir(interno, trabalhos):
    """Tudo o que da para validar sem ajustar um modelo sequer.

    Existe porque a execucao inteira leva horas, e falhar na hora dois por causa
    de uma grade mal formada e caro de um jeito que nao precisa ser. Esta funcao
    toca os mesmos pontos que a execucao toca no comeco, e nenhum que custe.
    """
    linhas = []
    combinam, recado = metricas_combinam()
    linhas.append(["metricas", "ok" if combinam else "FALHA", recado])

    X, y, _ = base.carregar_xy()
    pares = base.folds(n_splits=FOLDS_EXTERNOS)
    conferir_particao(pares, len(y))
    linhas.append(["particao", "ok", "%d folds, %d filmes, nenhum cruzamento"
                   % (len(pares), len(y))])

    disponiveis = modulos()
    for nome in sorted(disponiveis):
        modulo = disponiveis[nome]
        try:
            if hasattr(modulo, "checar_grade"):
                modulo.checar_grade()
            buscador(modulo, interno, trabalhos)
            modulo.pipeline()
            linhas.append([nome, "ok", "%s, %s pontos"
                           % (modulo.BUSCA["estrategia"],
                              modulo.BUSCA.get("sorteios")
                              or modulo.BUSCA.get("pontos"))])
        except Exception as erro:
            linhas.append([nome, "FALHA", "%s: %s" % (type(erro).__name__, erro)])
    return pd.DataFrame(linhas, columns=["o que", "estado", "detalhe"])


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--modelos", nargs="*", help="so estes; o padrao e todos")
    p.add_argument("--interno", type=int, default=FOLDS_INTERNOS,
                   help="folds da busca dentro de cada fold externo")
    p.add_argument("--jobs", type=int, default=TRABALHOS,
                   help="processos da busca; acima de 1 por sua conta e risco")
    p.add_argument("--destino", default=str(SAIDA))
    p.add_argument("--refazer", action="store_true",
                   help="ignora os parciais ja gravados")
    p.add_argument("--conferir", action="store_true",
                   help="valida grades e particao sem ajustar nada")
    args = p.parse_args()

    if args.conferir:
        print(conferir(args.interno, args.jobs).to_string(index=False))
        return

    tabela, pulados = rodar(args.modelos, Path(args.destino), args.interno,
                            args.jobs, args.refazer)
    if not tabela.empty:
        resumo = tabela.groupby("modelo")[METRICAS[0]].agg(["mean", "std"])
        print(resumo.sort_values("mean", ascending=False).to_string())
    for linha in pulados:
        print("pulado  %s  %s" % (linha["modelo"], linha["motivo"]))


if __name__ == "__main__":
    main()
