# -*- coding: utf-8 -*-
"""Figura da analise exploratoria: distribuicao do publico e concentracao.

Desenhada no tamanho fisico de uma coluna do relatorio, para que a fonte dos
eixos saia na mesma altura da legenda da figura.
"""
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
BASE = RAIZ / "data" / "processed" / "filmes.csv"
DESTINO = RAIZ / "reports" / "figuras" / "final" / "fig-ar-eda-publico.png"

LARGURA = 2.40
ALTURA = 1.30


def _virgula(fig):
    from matplotlib import ticker
    formato = ticker.FuncFormatter(lambda v, _: ("%g" % v).replace(".", ","))
    for ax in fig.axes:
        for eixo in (ax.xaxis, ax.yaxis):
            if type(eixo.get_major_formatter()) is ticker.ScalarFormatter:
                eixo.set_major_formatter(formato)


def monta():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.size": 5.0, "savefig.dpi": 500,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.alpha": .25, "grid.linewidth": .3,
                         "axes.linewidth": .4, "xtick.major.width": .4,
                         "ytick.major.width": .4, "xtick.major.size": 1.5,
                         "ytick.major.size": 1.5})

    dados = pd.read_csv(BASE)
    publico = dados["publico"].dropna()
    publico = publico[publico > 0].values

    fig, (esq, dir) = plt.subplots(1, 2, figsize=(LARGURA, ALTURA))

    log = np.log10(publico)
    esq.hist(log, bins=50, color="#3b6ea5", linewidth=0)
    mediana = np.log10(np.median(publico))
    fronteira = np.percentile(log, 68.7)
    esq.axvline(mediana, color="#c2521a", linestyle="--", linewidth=.7)
    esq.axvline(fronteira, color="#444444", linestyle=":", linewidth=.7)
    esq.annotate("mediana\n2.806", xy=(mediana, 1), xytext=(mediana - 2.6, 118),
                 color="#c2521a", fontsize=4.2, linespacing=1.1)
    esq.annotate("fronteira\nP68,7", xy=(fronteira, 1), xytext=(fronteira + 0.25, 118),
                 color="#444444", fontsize=4.2, linespacing=1.1)
    esq.set_xlabel("log10 do público")
    esq.set_ylabel("filmes")
    esq.set_title("distribuição do público", fontsize=5.0, loc="left", pad=2)

    ordenado = np.sort(publico)[::-1]
    acumulado = 100 * np.cumsum(ordenado) / ordenado.sum()
    fracao = 100 * np.arange(1, len(ordenado) + 1) / len(ordenado)
    dir.plot(fracao, acumulado, color="#3b6ea5", linewidth=.9)
    dir.plot([0, 100], [0, 100], color="#999999", linestyle=":", linewidth=.5)
    for pct, texto in ((1, "1% dos filmes,\n36% do público"),
                       (10, "10% dos filmes,\n91% do público")):
        i = max(0, int(round(len(ordenado) * pct / 100.0)) - 1)
        dir.plot([fracao[i]], [acumulado[i]], marker="o", markersize=1.8,
                 color="#c2521a")
        dir.annotate(texto, xy=(fracao[i], acumulado[i]),
                     xytext=(fracao[i] + 12, acumulado[i] - 26),
                     color="#c2521a", fontsize=4.2, linespacing=1.1)
    dir.set_xlabel("% dos filmes, do maior ao menor")
    dir.set_ylabel("% do público")
    dir.set_title("concentração do público", fontsize=5.0, loc="left", pad=2)

    _virgula(fig)
    fig.tight_layout(pad=0.25, w_pad=0.9)
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(DESTINO, bbox_inches="tight", pad_inches=0.01)
    plt.close(fig)
    print("ok: %s" % DESTINO)


if __name__ == "__main__":
    monta()
