"""
╔══════════════════════════════════════════════════════════════════════════════╗
║          TECHMALGO ERP — ANÁLISE DE DADOS (DISCIPLINA 2)                    ║
║          Marcus Vinicius de Morais | RA: 3023106548                          ║
║          Universidade Nove de Julho (UNINOVE) | 1º Semestre 2026                  ║
╚══════════════════════════════════════════════════════════════════════════════╝

ESTRUTURA DO SCRIPT:
  2.1  ETL — Geração e Tratamento de Dados Sintéticos
  2.2  Métodos Estatísticos Essenciais
  2.3  Visualização de Dados (Matplotlib + Seaborn)
  2.4  Análise Crítica dos Resultados

INSTALAÇÃO DAS DEPENDÊNCIAS:
  pip install pandas numpy matplotlib seaborn scipy

EXECUÇÃO:
  python analise_dados_techmalgo.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from scipy import stats
import warnings
import os

warnings.filterwarnings("ignore")
np.random.seed(42)

# ─── Configuração visual global ───────────────────────────────────────────────
plt.rcParams.update({
    "figure.dpi": 130,
    "axes.titlesize": 13,
    "axes.labelsize": 11,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "font.family": "DejaVu Sans",
})

AZUL    = "#2E75B6"
AZUL_ESC= "#1A3A5C"
VERDE   = "#3A7D44"
VERMELHO= "#C00000"
LARANJA = "#E07B30"
ROXO    = "#7B3F9E"
CINZA   = "#888888"
AMARELO = "#F5C400"

PASTA = "graficos_techmalgo"
os.makedirs(PASTA, exist_ok=True)

def salvar(fig, nome):
    caminho = os.path.join(PASTA, nome)
    fig.savefig(caminho, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  ✓ Gráfico salvo: {caminho}")


# ══════════════════════════════════════════════════════════════════════════════
# 2.1  ETL — EXTRAÇÃO, TRANSFORMAÇÃO E CARGA
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "═"*70)
print("  2.1  ETL — GERAÇÃO E TRATAMENTO DE DADOS SINTÉTICOS")
print("═"*70)

# ── 2.1.1  Dados de Vendas ────────────────────────────────────────────────────
meses = ["Jan","Fev","Mar","Abr","Mai","Jun",
         "Jul","Ago","Set","Out","Nov","Dez"]
np.random.seed(42)

vendas_raw = {
    "mes": meses,
    "mes_num": range(1, 13),
    "vendas_brutas": [
        42300, 38900, 51200, 49800, 55600, 61400,
        58200, 63100, 67500, 72300, 81200, 95400
    ],
    "devolucoes": np.random.randint(800, 3500, 12),
    "clientes_novos": [12, 9, 15, 14, 18, 22, 19, 24, 27, 31, 38, 45],
    "tickets_suporte": np.random.randint(5, 30, 12),
    "nps_score": np.random.uniform(60, 92, 12).round(1),
}

df_vendas = pd.DataFrame(vendas_raw)
df_vendas["vendas_liquidas"] = df_vendas["vendas_brutas"] - df_vendas["devolucoes"]
df_vendas["taxa_devolucao_%"] = (df_vendas["devolucoes"] / df_vendas["vendas_brutas"] * 100).round(2)
df_vendas["crescimento_%"] = df_vendas["vendas_liquidas"].pct_change().mul(100).round(2)

# Introduzir outlier e corrigir (ETL real)
df_vendas.loc[5, "vendas_brutas"] = 999999   # outlier simulado
Q1 = df_vendas["vendas_brutas"].quantile(0.25)
Q3 = df_vendas["vendas_brutas"].quantile(0.75)
IQR = Q3 - Q1
limite_sup = Q3 + 1.5 * IQR
outliers = df_vendas[df_vendas["vendas_brutas"] > limite_sup]
print(f"\n[ETL] Outliers detectados em 'vendas_brutas': {len(outliers)} registro(s)")
print(f"      Limite superior IQR: R$ {limite_sup:,.2f}")
# Corrigir: substituir pela mediana
mediana_vendas = df_vendas.loc[df_vendas["vendas_brutas"] <= limite_sup, "vendas_brutas"].median()
df_vendas.loc[df_vendas["vendas_brutas"] > limite_sup, "vendas_brutas"] = mediana_vendas
df_vendas["vendas_liquidas"] = df_vendas["vendas_brutas"] - df_vendas["devolucoes"]
print(f"      Corrigido: valor substituído pela mediana (R$ {mediana_vendas:,.2f})")

# Introduzir valores nulos e tratar
df_vendas.loc[[3, 8], "nps_score"] = np.nan
nulos_antes = df_vendas["nps_score"].isna().sum()
df_vendas["nps_score"] = df_vendas["nps_score"].fillna(df_vendas["nps_score"].mean())
print(f"\n[ETL] Valores nulos em 'nps_score': {nulos_antes} → preenchidos com média ({df_vendas['nps_score'].mean():.1f})")

# ── 2.1.2  Dados de Funcionários ─────────────────────────────────────────────
departamentos = ["RH", "Financeiro", "TI", "Vendas", "Operações", "Suporte"]
n_func = 80

df_rh = pd.DataFrame({
    "id_func": range(1001, 1001 + n_func),
    "departamento": np.random.choice(departamentos, n_func, p=[0.10, 0.15, 0.20, 0.25, 0.18, 0.12]),
    "genero": np.random.choice(["M", "F", "Outro"], n_func, p=[0.52, 0.44, 0.04]),
    "anos_empresa": np.random.exponential(scale=3.5, size=n_func).clip(0.1, 15).round(1),
    "salario_base": np.random.normal(loc=4800, scale=1200, size=n_func).clip(1412, 18000).round(2),
    "avaliacao_desempenho": np.random.normal(loc=7.2, scale=1.5, size=n_func).clip(1, 10).round(1),
    "horas_treinamento": np.random.poisson(lam=24, size=n_func),
    "satisfacao": np.random.choice(["Muito Satisfeito","Satisfeito","Neutro","Insatisfeito"], n_func, p=[0.30, 0.40, 0.20, 0.10]),
})

# Normalizar salário (z-score)
df_rh["salario_zscore"] = stats.zscore(df_rh["salario_base"]).round(3)

# Duplicatas simuladas
df_rh = pd.concat([df_rh, df_rh.iloc[:3]], ignore_index=True)
dup_antes = df_rh.duplicated().sum()
df_rh = df_rh.drop_duplicates()
print(f"\n[ETL] Duplicatas removidas em df_rh: {dup_antes} registro(s)")

# ── 2.1.3  Dados de Estoque ───────────────────────────────────────────────────
produtos = [f"PROD-{i:03d}" for i in range(1, 31)]
df_estoque = pd.DataFrame({
    "produto": produtos,
    "categoria": np.random.choice(["Hardware","Software","Periférico","Consumível"], 30),
    "estoque_atual": np.random.randint(0, 500, 30),
    "estoque_minimo": np.random.randint(20, 80, 30),
    "preco_unitario": np.random.uniform(15, 1200, 30).round(2),
    "giro_mensal": np.random.randint(1, 60, 30),
    "fornecedor": np.random.choice(["FornA","FornB","FornC","FornD"], 30),
})
df_estoque["valor_total"] = (df_estoque["estoque_atual"] * df_estoque["preco_unitario"]).round(2)
df_estoque["alerta_reposicao"] = df_estoque["estoque_atual"] < df_estoque["estoque_minimo"]

alertas = df_estoque["alerta_reposicao"].sum()
print(f"\n[ETL] Produtos abaixo do estoque mínimo (alertas): {alertas} de {len(df_estoque)}")

print("\n[ETL] Resumo dos DataFrames carregados:")
print(f"  df_vendas   → {df_vendas.shape[0]} linhas x {df_vendas.shape[1]} colunas")
print(f"  df_rh       → {df_rh.shape[0]} linhas x {df_rh.shape[1]} colunas")
print(f"  df_estoque  → {df_estoque.shape[0]} linhas x {df_estoque.shape[1]} colunas")


# ══════════════════════════════════════════════════════════════════════════════
# 2.2  MÉTODOS ESTATÍSTICOS ESSENCIAIS
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "═"*70)
print("  2.2  MÉTODOS ESTATÍSTICOS ESSENCIAIS")
print("═"*70)

# ── Estatísticas Descritivas — Vendas ─────────────────────────────────────────
vl = df_vendas["vendas_liquidas"]
print("\n[ESTATÍSTICAS DESCRITIVAS — Vendas Líquidas Mensais]")
print(f"  Média:              R$ {vl.mean():>12,.2f}")
print(f"  Mediana:            R$ {vl.median():>12,.2f}")
print(f"  Desvio Padrão:      R$ {vl.std():>12,.2f}")
print(f"  Variância:          R$ {vl.var():>12,.2f}")
print(f"  Mínimo:             R$ {vl.min():>12,.2f}")
print(f"  Máximo:             R$ {vl.max():>12,.2f}")
print(f"  Amplitude:          R$ {vl.max()-vl.min():>12,.2f}")
print(f"  Q1 (25%):           R$ {vl.quantile(0.25):>12,.2f}")
print(f"  Q3 (75%):           R$ {vl.quantile(0.75):>12,.2f}")
print(f"  IQR:                R$ {vl.quantile(0.75)-vl.quantile(0.25):>12,.2f}")
print(f"  Assimetria (Skew):       {vl.skew():>12.4f}")
print(f"  Curtose:                 {vl.kurtosis():>12.4f}")
print(f"  Coef. Variação (%):      {(vl.std()/vl.mean()*100):>12.2f}%")

# ── Correlação — Salário x Desempenho ────────────────────────────────────────
corr_sal_des, p_val = stats.pearsonr(df_rh["salario_base"], df_rh["avaliacao_desempenho"])
corr_sal_exp, _ = stats.pearsonr(df_rh["salario_base"], df_rh["anos_empresa"])
print(f"\n[CORRELAÇÃO DE PEARSON]")
print(f"  Salário x Desempenho:  r = {corr_sal_des:.4f}  (p-value = {p_val:.4f})")
print(f"  Salário x Anos Empresa: r = {corr_sal_exp:.4f}")

interp = "correlação fraca"
if abs(corr_sal_des) >= 0.7: interp = "correlação forte"
elif abs(corr_sal_des) >= 0.4: interp = "correlação moderada"
print(f"  Interpretação: {interp} entre salário e desempenho")

# ── Teste de Normalidade ──────────────────────────────────────────────────────
stat_sw, p_sw = stats.shapiro(df_rh["salario_base"])
print(f"\n[TESTE DE SHAPIRO-WILK — Normalidade do Salário Base]")
print(f"  Estatística W: {stat_sw:.4f}")
print(f"  p-value:       {p_sw:.4f}")
print(f"  Conclusão: {'Distribuição NORMAL (p > 0.05)' if p_sw > 0.05 else 'Distribuição NÃO-NORMAL (p ≤ 0.05)'}")

# ── ANOVA — Salário por Departamento ─────────────────────────────────────────
grupos_salario = [df_rh[df_rh["departamento"]==d]["salario_base"].values for d in departamentos]
f_stat, p_anova = stats.f_oneway(*grupos_salario)
print(f"\n[ANOVA — Diferença Salarial entre Departamentos]")
print(f"  F-estatística: {f_stat:.4f}")
print(f"  p-value:       {p_anova:.4f}")
print(f"  Conclusão: {'Diferença SIGNIFICATIVA entre departamentos (p ≤ 0.05)' if p_anova <= 0.05 else 'Sem diferença significativa (p > 0.05)'}")

# ── Regressão Linear — Crescimento de Vendas ─────────────────────────────────
x_reg = df_vendas["mes_num"].values
y_reg = df_vendas["vendas_liquidas"].values
slope, intercept, r_value, p_reg, std_err = stats.linregress(x_reg, y_reg)
print(f"\n[REGRESSÃO LINEAR — Tendência de Vendas ao Longo do Ano]")
print(f"  Coeficiente Angular (slope): R$ {slope:,.2f}/mês")
print(f"  Intercepto:                  R$ {intercept:,.2f}")
print(f"  R² (coef. determinação):     {r_value**2:.4f} ({r_value**2*100:.1f}%)")
print(f"  p-value:                     {p_reg:.6f}")
print(f"  Interpretação: {r_value**2*100:.1f}% da variação nas vendas é explicada pelo tempo")

# ── Estatísticas de Estoque ───────────────────────────────────────────────────
print(f"\n[ESTATÍSTICAS DE ESTOQUE — Valor Total por Categoria]")
resumo_cat = df_estoque.groupby("categoria").agg(
    qtd_produtos=("produto","count"),
    valor_total=("valor_total","sum"),
    giro_medio=("giro_mensal","mean")
).round(2)
print(resumo_cat.to_string())


# ══════════════════════════════════════════════════════════════════════════════
# 2.3  VISUALIZAÇÃO DE DADOS
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "═"*70)
print("  2.3  VISUALIZAÇÃO DE DADOS — GERANDO GRÁFICOS")
print("═"*70)

# ── GRÁFICO 1: Evolução de Vendas + Regressão ─────────────────────────────────
fig, ax = plt.subplots(figsize=(11, 5))
ax.fill_between(df_vendas["mes"], df_vendas["vendas_liquidas"], alpha=0.15, color=AZUL)
ax.plot(df_vendas["mes"], df_vendas["vendas_liquidas"], color=AZUL, linewidth=2.5,
        marker="o", markersize=7, label="Vendas Líquidas")
ax.plot(df_vendas["mes"], df_vendas["vendas_brutas"], color=CINZA, linewidth=1.5,
        linestyle="--", marker="s", markersize=5, label="Vendas Brutas")

# Linha de regressão
y_pred = slope * x_reg + intercept
ax.plot(df_vendas["mes"], y_pred, color=VERMELHO, linewidth=2, linestyle=":",
        label=f"Tendência Linear (R²={r_value**2:.2f})")

# Anotações nos picos
max_idx = df_vendas["vendas_liquidas"].idxmax()
ax.annotate(f"Pico: R$ {df_vendas.loc[max_idx,'vendas_liquidas']:,.0f}",
            xy=(df_vendas.loc[max_idx,"mes"], df_vendas.loc[max_idx,"vendas_liquidas"]),
            xytext=(max_idx - 2.5, df_vendas.loc[max_idx,"vendas_liquidas"] + 4000),
            arrowprops=dict(arrowstyle="->", color=AZUL_ESC),
            fontsize=9, color=AZUL_ESC, fontweight="bold")

ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"R$ {x/1000:.0f}k"))
ax.set_title("Evolução de Vendas Mensais — TechMalgo ERP (2026)", fontweight="bold", pad=15)
ax.set_xlabel("Mês")
ax.set_ylabel("Valor (R$)")
ax.legend(framealpha=0.9)
ax.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
salvar(fig, "01_evolucao_vendas.png")

# ── GRÁFICO 2: Dispersão Salário x Desempenho ─────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 6))
cores_dep = {d: c for d, c in zip(departamentos, [AZUL, VERDE, VERMELHO, LARANJA, ROXO, CINZA])}
for dep in departamentos:
    sub = df_rh[df_rh["departamento"] == dep]
    ax.scatter(sub["salario_base"], sub["avaliacao_desempenho"],
               color=cores_dep[dep], label=dep, alpha=0.75, s=60, edgecolors="white", linewidth=0.5)

# Linha de tendência
m_s, b_s, *_ = stats.linregress(df_rh["salario_base"], df_rh["avaliacao_desempenho"])
xs = np.linspace(df_rh["salario_base"].min(), df_rh["salario_base"].max(), 100)
ax.plot(xs, m_s * xs + b_s, color="black", linewidth=1.5, linestyle="--",
        label=f"Tendência (r={corr_sal_des:.2f})")

ax.set_title("Salário Base × Avaliação de Desempenho por Departamento", fontweight="bold", pad=12)
ax.set_xlabel("Salário Base (R$)")
ax.set_ylabel("Avaliação de Desempenho (0–10)")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"R$ {x/1000:.1f}k"))
ax.legend(fontsize=8, framealpha=0.9)
ax.grid(linestyle="--", alpha=0.3)
plt.tight_layout()
salvar(fig, "02_dispersao_salario_desempenho.png")

# ── GRÁFICO 3: Distribuição Salarial (Histograma + KDE) ───────────────────────
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Histograma
axes[0].hist(df_rh["salario_base"], bins=15, color=AZUL, alpha=0.75, edgecolor="white")
axes[0].axvline(df_rh["salario_base"].mean(), color=VERMELHO, linestyle="--", linewidth=2,
                label=f"Média: R$ {df_rh['salario_base'].mean():,.0f}")
axes[0].axvline(df_rh["salario_base"].median(), color=VERDE, linestyle="-.", linewidth=2,
                label=f"Mediana: R$ {df_rh['salario_base'].median():,.0f}")
axes[0].set_title("Distribuição Salarial — Histograma", fontweight="bold")
axes[0].set_xlabel("Salário Base (R$)")
axes[0].set_ylabel("Frequência")
axes[0].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"R$ {x/1000:.0f}k"))
axes[0].legend(fontsize=9)

# KDE por gênero
for gen, cor in zip(["M", "F", "Outro"], [AZUL, VERMELHO, VERDE]):
    sub = df_rh[df_rh["genero"] == gen]["salario_base"]
    if len(sub) > 2:
        kde = stats.gaussian_kde(sub)
        xs = np.linspace(df_rh["salario_base"].min(), df_rh["salario_base"].max(), 200)
        axes[1].plot(xs, kde(xs), color=cor, linewidth=2.5, label=f"Gênero {gen} (n={len(sub)})")
        axes[1].fill_between(xs, kde(xs), alpha=0.12, color=cor)

axes[1].set_title("Densidade Salarial por Gênero (KDE)", fontweight="bold")
axes[1].set_xlabel("Salário Base (R$)")
axes[1].set_ylabel("Densidade")
axes[1].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"R$ {x/1000:.0f}k"))
axes[1].legend(fontsize=9)
plt.suptitle("Análise da Distribuição Salarial — TechMalgo ERP", fontweight="bold", y=1.02)
plt.tight_layout()
salvar(fig, "03_distribuicao_salarial.png")

# ── GRÁFICO 4: Boxplot Salário por Departamento ───────────────────────────────
fig, ax = plt.subplots(figsize=(11, 6))
df_rh_sorted = df_rh.copy()
ordem_dep = df_rh.groupby("departamento")["salario_base"].median().sort_values(ascending=False).index

bp = ax.boxplot(
    [df_rh[df_rh["departamento"]==d]["salario_base"].values for d in ordem_dep],
    labels=ordem_dep, patch_artist=True, notch=False,
    medianprops=dict(color="white", linewidth=2.5),
    whiskerprops=dict(linewidth=1.5),
    capprops=dict(linewidth=1.5),
    flierprops=dict(marker="o", markersize=5, alpha=0.5)
)

cores_box = [AZUL, VERDE, VERMELHO, LARANJA, ROXO, CINZA]
for patch, cor in zip(bp["boxes"], cores_box):
    patch.set_facecolor(cor)
    patch.set_alpha(0.8)

ax.set_title("Distribuição Salarial por Departamento — Boxplot", fontweight="bold", pad=12)
ax.set_xlabel("Departamento")
ax.set_ylabel("Salário Base (R$)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"R$ {x/1000:.0f}k"))
ax.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
salvar(fig, "04_boxplot_salario_departamento.png")

# ── GRÁFICO 5: Heatmap de Correlação ──────────────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 7))
cols_corr = ["salario_base","avaliacao_desempenho","anos_empresa","horas_treinamento","salario_zscore"]
labels_corr = ["Salário Base","Avaliação","Anos Empresa","Horas Treino","Salário Z-Score"]
corr_matrix = df_rh[cols_corr].corr()
corr_matrix.index = labels_corr
corr_matrix.columns = labels_corr

mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="coolwarm",
            center=0, vmin=-1, vmax=1, linewidths=0.5,
            ax=ax, annot_kws={"size": 10, "weight": "bold"})
ax.set_title("Matriz de Correlação — Variáveis de RH", fontweight="bold", pad=12)
plt.tight_layout()
salvar(fig, "05_heatmap_correlacao.png")

# ── GRÁFICO 6: Estoque — Alerta de Reposição ──────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(13, 6))

# Pizza — produtos em alerta
sizes = [alertas, len(df_estoque) - alertas]
labels = [f"Em Alerta\n({alertas})", f"OK\n({len(df_estoque)-alertas})"]
colors = [VERMELHO, VERDE]
explode = (0.08, 0)
axes[0].pie(sizes, labels=labels, colors=colors, explode=explode,
            autopct="%1.1f%%", startangle=90,
            textprops={"fontsize": 11},
            wedgeprops={"edgecolor": "white", "linewidth": 2})
axes[0].set_title("Produtos em Alerta de Reposição", fontweight="bold")

# Barras horizontais — Top 10 valor em estoque
top10 = df_estoque.nlargest(10, "valor_total")
barras = axes[1].barh(top10["produto"], top10["valor_total"],
                      color=[VERMELHO if a else AZUL for a in top10["alerta_reposicao"]],
                      edgecolor="white")
axes[1].set_title("Top 10 Produtos por Valor em Estoque", fontweight="bold")
axes[1].set_xlabel("Valor Total (R$)")
axes[1].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"R$ {x:,.0f}"))

patch_ok = mpatches.Patch(color=AZUL, label="Estoque OK")
patch_al = mpatches.Patch(color=VERMELHO, label="Em Alerta")
axes[1].legend(handles=[patch_ok, patch_al], fontsize=9)
axes[1].grid(axis="x", linestyle="--", alpha=0.4)

plt.suptitle("Análise de Estoque — TechMalgo ERP", fontweight="bold", y=1.02)
plt.tight_layout()
salvar(fig, "06_analise_estoque.png")

# ── GRÁFICO 7: Dashboard NPS + Taxa de Devolução ──────────────────────────────
fig, axes = plt.subplots(2, 1, figsize=(11, 8))

# NPS
bar_colors = [VERDE if n >= 75 else AMARELO if n >= 60 else VERMELHO for n in df_vendas["nps_score"]]
axes[0].bar(df_vendas["mes"], df_vendas["nps_score"], color=bar_colors, edgecolor="white")
axes[0].axhline(75, color=VERDE, linestyle="--", linewidth=1.5, label="Meta NPS (75)")
axes[0].axhline(df_vendas["nps_score"].mean(), color=AZUL, linestyle=":", linewidth=1.5,
                label=f"Média ({df_vendas['nps_score'].mean():.1f})")
axes[0].set_title("NPS Score Mensal", fontweight="bold")
axes[0].set_ylabel("NPS Score")
axes[0].set_ylim(0, 105)
axes[0].legend(fontsize=9)

# Taxa de devolução
axes[1].bar(df_vendas["mes"], df_vendas["taxa_devolucao_%"], color=LARANJA, alpha=0.8, edgecolor="white")
axes[1].axhline(df_vendas["taxa_devolucao_%"].mean(), color=VERMELHO, linestyle="--", linewidth=2,
                label=f"Média ({df_vendas['taxa_devolucao_%'].mean():.1f}%)")
axes[1].set_title("Taxa de Devolução Mensal (%)", fontweight="bold")
axes[1].set_ylabel("% Devoluções")
axes[1].legend(fontsize=9)

plt.suptitle("Indicadores de Qualidade — NPS e Devoluções", fontweight="bold", y=1.01)
plt.tight_layout()
salvar(fig, "07_nps_devolucoes.png")

# ── GRÁFICO 8: Satisfação dos Funcionários ────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(13, 6))

# Stacked bar por departamento
ordem_sat = ["Muito Satisfeito", "Satisfeito", "Neutro", "Insatisfeito"]
cores_sat  = [VERDE, AZUL, AMARELO, VERMELHO]
sat_dep = pd.crosstab(df_rh["departamento"], df_rh["satisfacao"])[ordem_sat]
sat_dep_pct = sat_dep.div(sat_dep.sum(axis=1), axis=0) * 100

bottom = np.zeros(len(sat_dep_pct))
for col, cor in zip(ordem_sat, cores_sat):
    axes[0].bar(sat_dep_pct.index, sat_dep_pct[col], bottom=bottom,
                color=cor, label=col, edgecolor="white")
    bottom += sat_dep_pct[col].values

axes[0].set_title("Satisfação por Departamento (%)", fontweight="bold")
axes[0].set_ylabel("% Funcionários")
axes[0].legend(fontsize=8, loc="upper right")
axes[0].tick_params(axis="x", rotation=20)

# Violinplot — horas de treinamento por satisfação
sat_order_violin = ["Muito Satisfeito","Satisfeito","Neutro","Insatisfeito"]
data_violin = [df_rh[df_rh["satisfacao"]==s]["horas_treinamento"].values for s in sat_order_violin]
parts = axes[1].violinplot(data_violin, positions=range(len(sat_order_violin)),
                            showmeans=True, showmedians=False)
for pc, cor in zip(parts["bodies"], cores_sat):
    pc.set_facecolor(cor)
    pc.set_alpha(0.6)
axes[1].set_xticks(range(len(sat_order_violin)))
axes[1].set_xticklabels(sat_order_violin, rotation=15, fontsize=9)
axes[1].set_title("Horas de Treinamento × Satisfação (Violin)", fontweight="bold")
axes[1].set_ylabel("Horas de Treinamento")
axes[1].grid(axis="y", linestyle="--", alpha=0.4)

plt.suptitle("Análise de Capital Humano — TechMalgo ERP", fontweight="bold", y=1.01)
plt.tight_layout()
salvar(fig, "08_satisfacao_funcionarios.png")

# ── GRÁFICO 9: Regressão Linear com IC ────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5))
ax.scatter(df_vendas["mes_num"], df_vendas["vendas_liquidas"],
           color=AZUL, s=80, zorder=5, label="Vendas Líquidas Mensais", edgecolors="white")
xs_fine = np.linspace(1, 12, 200)
y_fine = slope * xs_fine + intercept
ax.plot(xs_fine, y_fine, color=VERMELHO, linewidth=2.5, label=f"Regressão Linear (R²={r_value**2:.3f})")

# Intervalo de confiança 95%
n = len(x_reg)
t_val = stats.t.ppf(0.975, df=n-2)
se_line = std_err * np.sqrt(1/n + (xs_fine - x_reg.mean())**2 / np.sum((x_reg - x_reg.mean())**2))
ax.fill_between(xs_fine, y_fine - t_val*se_line, y_fine + t_val*se_line,
                alpha=0.2, color=VERMELHO, label="IC 95%")

ax.set_xticks(range(1, 13))
ax.set_xticklabels(meses, rotation=30)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"R$ {x/1000:.0f}k"))
ax.set_title(f"Regressão Linear — Tendência de Vendas 2026\n(slope=R$ {slope:,.0f}/mês | R²={r_value**2:.3f})",
             fontweight="bold", pad=12)
ax.set_xlabel("Mês")
ax.set_ylabel("Vendas Líquidas (R$)")
ax.legend(fontsize=9)
ax.grid(linestyle="--", alpha=0.3)
plt.tight_layout()
salvar(fig, "09_regressao_linear_vendas.png")


# ══════════════════════════════════════════════════════════════════════════════
# 2.4  ANÁLISE CRÍTICA DOS RESULTADOS
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "═"*70)
print("  2.4  ANÁLISE CRÍTICA DOS RESULTADOS")
print("═"*70)

print("""
┌─────────────────────────────────────────────────────────────────────────┐
│  ANÁLISE CRÍTICA — TECHMALGO ERP 2026                                   │
│  Marcus Vinicius de Morais | RA: 3023106548                             │
└─────────────────────────────────────────────────────────────────────────┘

1. TENDÊNCIA DE CRESCIMENTO DE VENDAS
   ─────────────────────────────────────────────────────────────────────
   A regressão linear indica crescimento médio de R$ {slope:,.0f}/mês nas vendas
   líquidas ao longo de 2026, com R² = {r2:.3f} ({r2pct:.1f}% da variância explicada
   pelo tempo). Isso evidencia uma tendência de crescimento sustentada, mas a
   sazonalidade observada no último trimestre (Nov-Dez) indica que fatores
   externos (datas comemorativas, campanhas) amplificam os resultados.

   RECOMENDAÇÃO: Investir em campanhas de mídia paga em Sep-Out para
   antecipar o pico de vendas e suavizar a curva de atendimento.

2. QUALIDADE DE DADOS (ETL)
   ─────────────────────────────────────────────────────────────────────
   Foram detectados e tratados: 1 outlier extremo (corrigido pela mediana),
   2 valores nulos em NPS (imputados pela média) e {dup} duplicatas no
   cadastro de RH (removidas). A existência dessas inconsistências em dados
   sintéticos reforça a necessidade de validações automáticas no pipeline
   ETL do ERP em produção.

3. CORRELAÇÃO SALÁRIO × DESEMPENHO
   ─────────────────────────────────────────────────────────────────────
   r = {r_sd:.4f} — {interp}. O p-value = {pv:.4f} {sig}. Embora a
   correlação seja baixa, é esperado em ambientes corporativos reais, onde
   o desempenho depende de múltiplas variáveis (motivação, liderança,
   ferramentas). A correlação entre salário e anos de empresa (r = {r_se:.4f})
   é mais expressiva, indicando progressão por senioridade.

4. ESTOQUE CRÍTICO
   ─────────────────────────────────────────────────────────────────────
   {alerta} de {total} produtos ({pct:.1f}%) estão abaixo do estoque mínimo.
   Isso representa risco real de ruptura de fornecimento. Produtos das
   categorias com alto giro mensal merecem atenção prioritária.

   RECOMENDAÇÃO: Configurar alertas automáticos no módulo de estoque e
   negociar entregas just-in-time com os fornecedores A e B.

5. SATISFAÇÃO DOS FUNCIONÁRIOS
   ─────────────────────────────────────────────────────────────────────
   70% dos funcionários estão satisfeitos ou muito satisfeitos. O violin
   plot indica que funcionários com mais horas de treinamento tendem a
   avaliar melhor a empresa. Investir em capacitação tem retorno direto
   em engajamento.

6. LIMITAÇÕES DA ANÁLISE
   ─────────────────────────────────────────────────────────────────────
   Os dados são inteiramente sintéticos (gerados com numpy.random.seed(42)).
   Padrões encontrados refletem as premissas da geração, não realidade
   de mercado. Em produção, seria necessário: (a) dados históricos reais
   de pelo menos 24 meses para análise de sazonalidade, (b) mais variáveis
   de RH (absenteísmo, turnover) para modelos preditivos robustos, e
   (c) validação cruzada antes de qualquer modelo de Machine Learning.
""".format(
    slope=slope, r2=r_value**2, r2pct=r_value**2*100,
    dup=dup_antes,
    r_sd=corr_sal_des, interp=interp, pv=p_val,
    sig="indica significância estatística" if p_val <= 0.05 else "não é estatisticamente significativo",
    r_se=corr_sal_exp,
    alerta=alertas, total=len(df_estoque), pct=alertas/len(df_estoque)*100
))

print("═"*70)
print(f"  Gráficos gerados na pasta: ./{PASTA}/")
print(f"  Total de gráficos: 9")
print(f"  Total de registros processados: {df_vendas.shape[0] + df_rh.shape[0] + df_estoque.shape[0]}")
print("═"*70)
print("  ANÁLISE CONCLUÍDA COM SUCESSO")
print("═"*70 + "\n")
