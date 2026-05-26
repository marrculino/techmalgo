# 🏢 TechMalgo ERP — Projeto Integrador

**Universidade Nove de Julho (UNINOVE) — Gestão e Segurança da Informação**  
**1º Semestre / 2026**

---

## 👤 Identificação

| Campo | Dados |
|---|---|
| **Nome** | Marcus Vinicius de Morais |
| **RA** | 3023106548 |
| **Curso** | Gestão e Segurança da Informação |
| **Semestre** | 1º Semestre / 2026 |
| **Instituição** | Universidade Nove de Julho (UNINOVE) |

---

## 📋 Sobre o Projeto

O **TechMalgo ERP** é uma plataforma integrada de gestão empresarial desenvolvida como projeto interdisciplinar. O sistema unifica módulos de **Recursos Humanos**, **Financeiro**, **Estoque**, **Vendas/CRM** e **Segurança da Informação**, aplicando conceitos das 4 disciplinas do semestre.

---

## 📁 Estrutura do Repositório

```
techmalgo-erp/
│
├── docs/                                          # Documentação completa do projeto
│   ├── PARTE1_Documento_Entrega.docx              # Capa e identificação
│   ├── PARTE2_Disciplina1_Gestao_Projetos.docx    # TAP, EAP, Backlog, RACI, Gantt, Custos
│   ├── PARTE3_Disciplina2_Analise_Dados.docx      # ETL, Estatísticas, Visualizações
│   ├── PARTE4_Disciplina3_Seguranca_Informacao.docx # AES-256, RBAC, LGPD
│   └── PARTE5_Disciplina4_Pesquisa_Operacional.docx # PuLP, VPL, TIR, Fluxo de Caixa
│
├── src/
│   └── analise_dados_techmalgo.py                 # Script principal de análise de dados
│
├── graficos_techmalgo/                            # Gráficos gerados pelo script Python
│   └── (gerados automaticamente ao rodar o script)
│
├── requirements.txt                               # Dependências Python
├── .gitignore
└── README.md
```

---

## 🎓 Disciplinas Cobertas

### 📌 Disciplina 1 — Gestão de Projetos
- Termo de Abertura do Projeto (TAP)
- Estrutura Analítica do Projeto (EAP)
- Backlog com 12 User Stories priorizadas
- Matriz RACI de responsabilidades
- Cronograma Gantt (fevereiro–junho 2026)
- Orçamento estimado: R$ 45.320
- Registro de Riscos e Plano de Comunicação

### 📌 Disciplina 2 — Análise de Dados (Python)
- Pipeline ETL com detecção de outliers (IQR), tratamento de nulos e duplicatas
- Estatísticas descritivas: média, mediana, desvio padrão, assimetria, curtose
- Testes estatísticos: Shapiro-Wilk, ANOVA, Correlação de Pearson, Regressão Linear (R²=0,907)
- 9 visualizações profissionais com Matplotlib e Seaborn

### 📌 Disciplina 3 — Segurança da Informação
- Inventário de ativos com classificação de criticidade e risco
- Implementação da Tríade CID (Confidencialidade, Integridade, Disponibilidade)
- Criptografia AES-256 em modo GCM (PyCryptodome)
- Controle de acesso RBAC (4 perfis: Admin, Gerente, Operador, Auditor)
- Módulo LGPD: consentimento granular e direito ao esquecimento (Art. 7º e 18º)

### 📌 Disciplina 4 — Pesquisa Operacional
- Otimização por Programação Linear com PuLP/CBC
- Alocação ótima de 410h entre 6 módulos (valor máximo: 3.080 pontos)
- Análise de Fluxo de Caixa: VPL = R$ 28.680 | TIR = 162% a.a. | Payback = 7 meses
- Análise de sensibilidade e conexão interdisciplinar

---

## 🚀 Como Executar o Script Python

### 1. Pré-requisitos
- Python 3.10 ou superior
- pip atualizado

### 2. Instalar dependências
```bash
pip install -r requirements.txt
```

### 3. Executar a análise
```bash
python src/analise_dados_techmalgo.py
```

Os gráficos serão salvos automaticamente na pasta `graficos_techmalgo/`.

---

## 📊 Gráficos Gerados

| Arquivo | Tipo | Conteúdo |
|---|---|---|
| `01_evolucao_vendas.png` | Linha + Regressão | Tendência de vendas mensais com IC |
| `02_dispersao_salario_desempenho.png` | Scatter Plot | Salário × Desempenho por departamento |
| `03_distribuicao_salarial.png` | Histograma + KDE | Distribuição salarial por gênero |
| `04_boxplot_salario_departamento.png` | Boxplot | Dispersão salarial por departamento |
| `05_heatmap_correlacao.png` | Heatmap | Matriz de correlação de Pearson (RH) |
| `06_analise_estoque.png` | Pizza + Barras | Alertas de reposição e top 10 estoque |
| `07_nps_devolucoes.png` | Barras duplas | NPS mensal vs meta e taxa de devolução |
| `08_satisfacao_funcionarios.png` | Stacked + Violin | Satisfação e treinamento por departamento |
| `09_regressao_linear_vendas.png` | Scatter + Regressão | Regressão com intervalo de confiança 95% |

---

## 🔐 Tecnologias Utilizadas

| Categoria | Tecnologias |
|---|---|
| **Linguagem** | Python 3.10+ |
| **Análise de Dados** | Pandas, NumPy |
| **Visualização** | Matplotlib, Seaborn |
| **Estatística** | SciPy (stats) |
| **Otimização** | PuLP (solver CBC) |
| **Criptografia** | PyCryptodome (AES-256 GCM) |
| **Documentação** | Microsoft Word (.docx) |
| **Versionamento** | Git / GitHub |

---

## 📄 Declaração de Autenticidade

Este projeto foi desenvolvido por **Marcus Vinicius de Morais (RA: 3023106548)** de forma original e autoral, aplicando os conhecimentos adquiridos nas disciplinas do semestre. Todo o conteúdo — documentação, código-fonte e materiais complementares — é de minha autoria.

---

*São Paulo, 2026 — Universidade Nove de Julho (UNINOVE)*
