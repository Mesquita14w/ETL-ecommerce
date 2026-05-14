# 💻  ETL E-commerce Project

---

## 🔍 Visão Geral do Projeto

Projeto completo de ETL com construção de uma solução completa de data analytics para uma empresa fictícia de e-commerce.

---

## 🎯 Objetivo do Projeto

O projeto simula um ambiente corporativo contendo:

- **ETL**
- **Data Warehouse**
- **Modelagem**
- **KPIs de Negócio**
- **Dashboard Analítico**

---

## 🧠 Estratégia Técnica

Deve-se desenvolver soluções para lidar com os seguintes problemas:

- Dados Descentralizados
- Dificuldade em Gerar Relatórios
- Falta de Visibilidade Estratégica
- Demora na Tomada de Decisão

A solução consiste em um Pipeline Analítico com as seguintes etapas:

### 1️⃣ Geração de Dados
- Filtros com Faker
- Geração dos Dados com Random
- Criação de CSVs com Pandas

### 2️⃣ Modelagem Dimensional
- Construção de Data Warehouse com PostgreSQL
- Modelagem de Dados com SQL

### 3️⃣ ETL
- Extração, Transformação e Carga com SQLalchemy
- Integração direta com o Data Warehouse

### 4️⃣ KPIs de Negócio
- Criação de Queries para Análise de Negócio
- Definição de Métricas
- Dashboard Analítico com Pensamento de Negócio

---

## 📊 KPIs Desenvolvidos

- Faturamento Total
- Ticket Médio
- Top Produtos
- Faturamento por Categoria
- Vendas Mensais
- Métodos de Pagamento
- Clientes mais Valiosos

---

## 📂 Dados Utilizados
- **Fonte:** Faker
- **Link:**  
  👉 https://faker.readthedocs.io/en/master/  

A biblioteca é capaz de gerar dados sintéticos realistas.

---

## 🛠️ Tecnologias Utilizadas
Este projeto foi desenvolvido utilizando as seguintes ferramentas e bibliotecas:

- 🐍 **Python 3**
- 🏦​ **SQL**
- 📊 **Pandas** — Manipulação e análise de dados  
- 🔢 **Psycopg2** — Conexão Python --> PostgreSQL
- 📈 **Streamlit** — Interface Dashboard
- 🎨 **Plotly** — Visualizações Gráficas
- 🧠 **Faker** — Geração de Dados Sintéticos
- 📦 **SQLalchemy** — Interação com Banco de Dados

---

## 🚀 Por que este projeto é relevante?
✅ Demonstra domínio do Python e de Bibliotecas como **Pandas, Streamlit e SQLalchemy**  
✅ Aplica conceitos de ETL em um **Cenário Real de Negócio**  
✅ Mostra capacidade de SQL em **Modelagem e Construção de Data Warehouses e Bancos de Dados**

---

## 📌 Como executar o projeto:
1. Clone este repositório no Git
```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

2. Execute o arquivo requirements.txt no seu Terminal através do comando abaixo
```bash
pip install -r requirements.txt
```

3. Crie um Banco de Dados PostgreSQL no pgAdmin 4
```bash
CREATE DATABASE etl_ecommerce_project;
```

4. Execute o arquivo data.py no seu Terminal através do comando abaixo
```bash
python etl/data.py
```

5. Execute no seu pgAdmin 4 o script SQL do arquivo tables.sql
```bash
tables.sql
```

6. Coloque o seu usuário e senha do seu Banco de Dados nos arquivos load.py e app.py

7. Execute o arquivo load.py no seu Terminal através do comando abaixo
```bash
python etl/load.py
```

8. Execute no seu pgAdmin 4 cada uma das Queries SQL do arquivo kpi.sql
```bash
kpi.sql
```

9. Execute o arquivo app.py no seu Terminal através do comando abaixo
```bash
streamlit run dashboard/app.py
```

10. Abra o dashboard no seu navegador e pronto

---

## 👇 Gostou do meu projeto?
Considere dar uma estrela e me seguir aqui no Github e nas plataformas abaixo:
- LinkedIn: https://www.linkedin.com/in/matheus-mesquita-cintra-carvalho-a76509341/
- Kaggle: https://www.kaggle.com/mesquitam21

Abraços! 🚀