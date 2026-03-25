# 🏠 Previsão de Preços de Casas na Califórnia  
### Machine Learning End-to-End com Scikit-Learn, Spark e Deploy com Streamlit

Este projeto apresenta um pipeline completo de **Ciência de Dados**, desde a análise exploratória até o deploy de um modelo preditivo em produção.

🔗 O objetivo é prever o preço de casas na Califórnia com base em características socioeconômicas e geográficas, simulando um cenário real do mercado imobiliário.

---

## 🚀 Visão Geral do Projeto

O projeto cobre todas as etapas de um fluxo de Machine Learning:

- 🔍 Análise Exploratória de Dados (EDA)  
- 🧠 Modelagem preditiva com Scikit-Learn  
- ⚡ Processamento distribuído com Spark (PySpark)  
- 🚀 Deploy de aplicação interativa com Streamlit  
- 🐳 Containerização com Docker  

---

## 📌 Contexto do Problema

A precificação de imóveis é influenciada por diversos fatores como renda média da região, localização e densidade populacional.

Modelos preditivos permitem:

- Estimar preços de forma mais precisa  
- Apoiar decisões no mercado imobiliário  
- Identificar padrões socioeconômicos relevantes  

Este projeto simula esse cenário utilizando o dataset clássico de **casas da Califórnia**.

---

## 🎯 Objetivo

Prever o valor das casas (`median_house_value`) com base em variáveis como:

- Renda mediana da região (`median_income`)  
- Idade média das casas (`housing_median_age`)  
- Número médio de cômodos (`total_rooms`)  
- População da região (`population`)  
- Localização geográfica (latitude e longitude)  

---

## 🔍 Análise Exploratória de Dados (EDA)

A etapa de EDA teve como foco entender o comportamento dos dados e identificar padrões relevantes.

📓 Notebook:  
`EDA_Preço_de_Casas_Califórnia.ipynb`

### Principais análises:

- Distribuição das variáveis  
- Correlação entre features  
- Identificação de outliers  
- Relação entre renda e preço das casas  

### 🔎 Principais insights

- A variável **renda mediana é o principal fator de influência no preço**  
- Localização geográfica tem forte impacto nos valores  
- Algumas variáveis apresentam assimetria significativa  
- Regiões mais populosas mostram maior variação de preços  

---

## 🧠 Modelagem

### 🔹 Abordagem Principal (Scikit-Learn)

Etapas:

- Preparação e limpeza dos dados  
- Engenharia de features  
- Treinamento de modelos de regressão  
- Avaliação com métricas de desempenho  

📓 Notebook:  
`ML_Regressão_Preço_Casas_Califórnia.ipynb`

---

### 🔹 Pipeline de Pré-processamento

Foi criada uma pipeline para garantir consistência entre treino e produção:

- Tratamento de dados numéricos  
- Padronização das variáveis  
- Preparação do formato de entrada  

---

### 🔹 Persistência do Modelo

Os artefatos do modelo são utilizados na aplicação para inferência:

- Pipeline de preprocessamento  
- Modelo treinado  

---

### ⚡ Versão com Spark (Big Data)

Implementação alternativa utilizando PySpark:

- Pipeline distribuído  
- Processamento em larga escala  
- Treinamento com MLlib  

📓 Notebook:  
`Spark - ML Regressão (preços casas califórnia).ipynb`

---

## 📊 Resultados

O modelo apresentou bom desempenho na tarefa de regressão, sendo capaz de capturar padrões relevantes nos dados.

*Métricas avaliadas incluem:*

- R² : 0.84  
- RMSE : 45306.94 
- MAE : 30775.56 

---

## ⚙️ Pipeline de Produção

Fluxo de predição:

1. Entrada de dados via arquivo CSV  
2. Leitura e validação dos dados  
3. Aplicação do preprocessamento  
4. Predição com o modelo treinado  
5. Retorno dos resultados ao usuário  

---

## 🚀 Deploy com Streamlit

Aplicação interativa para previsão em lote através de upload de CSV.

📄 Arquivo principal:  
`main.py`

### 🔄 Fluxo da aplicação:

1. Usuário faz upload de um arquivo CSV  
2. Os dados são exibidos na interface  
3. O modelo gera previsões  
4. Resultado é exibido e pode ser baixado  

---

## 🐳 Containerização com Docker

O projeto foi containerizado para garantir portabilidade e facilidade de execução em qualquer ambiente.

### 📦 Benefícios do Docker:

- Ambiente isolado e reprodutível  
- Fácil deploy em qualquer máquina  
- Evita problemas de dependências  

---

## ▶️ Como Executar o Projeto

### 🐳 Opção 1 — Docker (Recomendado)

```bash
git clone <url-do-repositorio>
cd <nome-do-projeto>
docker build -t casas-california .
docker run -p 8501:8501 casas-california
```

### Opção 2 — Execução Local

```bash
pip install -r requirements.txt
streamlit run main.py
```

## 🏗 Diferenciais Técnicos

- Pipeline completo de Machine Learning (EDA → Modelagem → Deploy)  
- Aplicação funcional com upload de CSV para predição em lote  
- Separação entre preprocessamento e modelo  
- Implementação com Spark para cenários de Big Data  
- Interface interativa com Streamlit  
- Containerização com Docker  
- Projeto estruturado para produção  

---

## 🛠 Stack Tecnológica

<div>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white">
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white">
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white">
  <img src="https://img.shields.io/badge/Apache_Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white">
  <img src="https://img.shields.io/badge/PySpark-FF9900?style=for-the-badge">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white">
</div>

---

## 📷 Preview da Aplicação

<img width="669" height="736" alt="image" src="https://github.com/user-attachments/assets/9300ba8a-7d25-4e67-996d-282804d82cb9" />

<img width="645" height="452" alt="image" src="https://github.com/user-attachments/assets/44bd0159-0422-41a7-b479-9571cd36428c" />

