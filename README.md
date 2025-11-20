# Segmentação de clientes com técnicas de clusterização e visualização em Power BI

### Contexto

A empresa analisada é um marketplace global com forte atuação no Reino Unido, especializado na venda online de diversos tipos de produtos. Diante do aumento da concorrência no comércio eletrônico e da elevação dos custos de aquisição de novos clientes, a retenção e a fidelização tornaram-se fatores essenciais para sustentar a lucratividade e a vantagem competitiva da organização.

Com base nesse cenário, a equipe estratégica planeja implantar o programa de fidelização **“Clientes Insider”**, voltado a oferecer benefícios e promoções exclusivas para os clientes de maior valor, com o intuito de fortalecer a recorrência de compra e o engajamento.

### Problema de Negócio

Embora a empresa disponha de um histórico detalhado de transações realizadas entre **novembro de 2016 e dezembro de 2017**, não há um método estruturado para identificar com precisão quais clientes apresentam maior relevância estratégica para participar do programa de fidelidade. A ausência dessa segmentação impede o direcionamento eficaz de ações de marketing e limita o potencial de retorno das campanhas de retenção.

### Objetivo do Projeto

O objetivo deste projeto é **analisar o comportamento de compra dos clientes** a partir dos dados históricos de transações, com o propósito de **identificar e caracterizar o grupo “Clientes Insider”** ou seja, o conjunto de clientes mais valiosos para a empresa. O estudo fornecerá **insumos quantitativos e descritivos** que apoiarão a tomada de decisão das equipes de marketing e relacionamento.

### Descrição dos Dados

**Fonte de Dados**

O conjunto de dados utilizado neste projeto é composto por registros de transações comerciais ocorridas entre **novembro de 2016 e dezembro de 2017**.

Os dados para esse projeto foram extraídos da plataforma Kaggle no link abaixo:

https://www.kaggle.com/datasets/carrie1/ecommerce-data/data

**Variáveis Principais**

- **InvoiceNo** — Identificador único da transação (fatura).
- **StockCode** — Código do produto comercializado.
- **Description** — Descrição textual do produto.
- **Quantity** — Quantidade de unidades compradas.
- **InvoiceDate** — Data e horário da transação.
- **UnitPrice** — Preço unitário do produto.
- **CustomerID** — Identificador único do cliente.
- **Country** — País de residência do cliente.

O conjunto de variáveis permite construir indicadores de comportamento de compra, frequência, valor e diversidade de consumo, que servirão de base para a **segmentação e identificação dos clientes estratégicos** do programa **Clientes Insider**.

---

# Planejamento da solução

## Produto final

O principal entregável do projeto consiste em um **relatório analítico** que descreve o **perfil dos clientes elegíveis ao programa de fidelização “Clientes Insider”**.

O documento apresentará uma **análise quantitativa e qualitativa** dos segmentos de clientes identificados durante o processo de modelagem e clusterização, destacando suas principais características comportamentais e econômicas.

Além da descrição textual, será disponibilizado um **dashboard interativo** que sintetiza as métricas e indicadores utilizados na segmentação, permitindo à equipe de negócios **explorar visualmente os perfis e comparar grupos de clientes de forma dinâmica**.

## Algoritmos ensaiados e técnicas utilizadas

**Técnicas:** Estatísticas RFM para geração de variáveis e redução de dimensionalidade no espaço de dados com PCA.

**Algoritmos:** K-Means , Gaussian Mixture Model (GMM), Hierarchical Clustering, Spectral Clustering, HDBSCAN.
**Métricas de performance:** Silhouette Score e Métrica Hopkins na exploração do espaço de dados.

## Principais ferramentas utilizadas

Python 3.11, Pandas, Scipy, Scikit-learn, Matplotlib, Seaborn, Plotly e Power BI.

# Desenvolvimento

## Estratégia da solução

O procedimento para o desenvolvimento da solução foi estruturado para se adequar ao método CRISP-DS para projetos de desenvolvimento de algoritmos de machine learning, o que permite o aprimoramento cíclico dos resultados até a obtenção de métricas satisfatórias. Os passos seguidos foram:

- **Passo 1: Pré-processamento** - Carregamento e verificação dos dados brutos, renomeação de variáveis, verificação de tipos de variáveis, busca e tratamento de valores faltantes, verificação de dados duplicados e demais tratamentos prévios.
- **Passo 2: Exploração e Transformação de Dados** - Mindmap de dados, criação de variáveis derivadas (feature engineering), análise exploratória de dados (EDA), reescalamento dos dados para serem trabalhados com métodos algorítmicos, criação e exploração do espaço de dados com dimensionalidade reduzida.
- **Passo 3: Clusterização com Machine Learning (1)** - Agrupamento dos dados em espaços de diferentes dimensionalidades por meios algorítmicos e métricas de performance e exploração dos perfis encontrados.
- **Passo 4: Seleção de Variáveis** - Seleção de variáveis relevantes com base na exploração realizada nos passos 2 e 3 e reconstrução dos espaços de dados.
- **Passo 5: Clusterização com Machine Learning (2)** - Agrupamento dos dados por meios algorítmicos nos novos espaços de diferentes dimensionalidades gerados após a seleção de variáveis, métricas de performance e exploração dos perfis encontrados.
- **Passo 6: Caracterização dos Perfis** - Seleção e execução do método de agrupamento, levantamento das características quantitativas dos perfis encontrados, descrição qualitativa dos perfis e exportação de dados para dashboard em Power BI.

Cada passo, foi realizado dentro de um jupyter notebook, podendo ser acessados na pasta notebooks.

![image.png](img/01.PNG)

## Discussão

### Limpeza dos dados.

Durante a etapa de pré-processamento dos dados foram observadas diversas **particularidades dentro do registro de transações**, muitas das quais tiveram que passar por algum **tratamento**. Dentre elas, pode-se constatar a presença de transações sem identificação de clientes e transações com valores monetários ou de quantidade de produtos negativos. Para tratar destas particularidades, foi necessária uma investigação a respeito de sua natureza. Pode-se identificar essa natureza por meio dos **códigos de produtos** usados nestas transações, muitos possuíam termos como **'S', 'AMAZONFEE', 'DCGSSBOY', 'DCGSSGIRL', 'PADS', 'B', 'CRUK', 'BANK CHARGES’** etc.. O tratamento foi feito de forma individualizada para cada um destes códigos.

| Código ou padrão | Significado assumido e observações | Ação tomada |
|------------------|------------------------------------|--------------|
| POST | Transações de taxa de envio; não representam um produto. ('description': Discount) | Pode ser representativo para o comportamento dos clientes. Mantido |
| D | Representa um desconto global ou específico. Valor negativo. ('description': Discount) | Pode ser representativo para o comportamento dos clientes. Mantido |
| DOT | Indica transações do canal de e-commerce. ('description': DOTCOM POSTAGE) | Pode ser representativo para o comportamento dos clientes. Mantido |
| M | Inserções manuais no sistema ou amostras. ('description': Manual) | Pode ser representativo para o comportamento dos clientes. Mantido |
| m | Erro de digitação - Igual ao M. ('description': Manual) | Pode ser representativo para o comportamento dos clientes. Corrigido para M e Mantido |
| S | Amostras. ('description': SAMPLES) | Não representativo para o comportamento dos clientes. Excluído. |
| AMAZONFEE | Taxa cobrada por vendas intermediadas pela Amazon. ('description': AMAZON FEE) | Não representativo para o comportamento dos clientes. Excluído. |
| DCGSSBOY | Itens promocionais (“gift sets”) para meninos — não produtos individuais. ('description': BOYS PARTY BAG) | Não representativo para o comportamento dos clientes. Excluído. |
| DCGSSGIRL | Itens promocionais (“gift sets”) para meninas — não produtos individuais. ('description': GIRLS PARTY BAG) | Não representativo para o comportamento dos clientes. Excluído. |
| PADS | Algum tipo de item administrativo ou de embalagem. ('description': PADS TO MATCH ALL CUSHIONS) | Não representativo para o comportamento dos clientes. Excluído. |
| B | Ajustes de dívidas. ('description': Adjust bad debt) | Não representativo para o comportamento dos clientes. Excluído. |
| CRUK | Comissão para CRUK. ('description': CRUK Commission) | Não representativo para o comportamento dos clientes. Excluído. |
| BANK CHARGES | Cobranças bancárias. ('description': Bank Charges) | Não representativo para o comportamento dos clientes. Excluído. |

Para tratar dos demais valores nulos no campo identificador de clientes, foi feito um estudo onde constatou-se que seria possível, para evitar uma perda significativa de dados, considerar que cada 'invoice_no' (número de fatura) sem um cliente associado seria uma compra associada a um **novo cliente "sintético"**, porém essa abordagem aumentaria o número de clientes que realizaram apenas uma compra e também desconsidera a possibilidade de alguma dessas compras pertencerem a clientes já existentes na base. Considerando que **apenas 8%** dos clientes **identificados** realizaram **apenas uma compra** e que a representatividade financeira das compras **sem clientes associados** é relativamente **baixa** dentro do registro de transações, a adoção de tal estratégia introduziria um comportamento **fictício e não coerente** com o comportamento da base conhecida. Sendo assim, decidiu-se que a melhor abordagem seria **descartar** os registros **sem clientes associados**. 

Após esse processo, obteve-se uma base de dados de transações com todos os clientes identificados e apenas com transações relevantes para a identificação de um perfil comportamental.

## Mapeamento e geração de variáveis

Na etapa de **exploração e entendimento dos dados**, foi desenvolvido um **mapa conceitual (mindmap)** para representar as variáveis do modelo e suas inter-relações, com o objetivo de orientar a análise exploratória e a criação de **variáveis derivadas** relevantes ao estudo.

![image.png](img/features_map.png)

Considerando que o propósito do projeto é identificar **perfis comportamentais de clientes**, a base transacional original, composta por registros de compras individuais, foi **transformada em uma base analítica agregada por cliente**, consolidando indicadores representativos de seu comportamento de compra.

**Descrição das variáveis derivadas:**

- **Qualidade do Cliente**
    - **avg_ticket**: Valor médio por compra do cliente descontando devoluções e descontos.
    - **net_value**: Valor total gasto pelo cliente em compras descontando valores devolvidos e descontados.
- **RFM de Compras (Positivo)**
    - **purchase_recency**: Dias desde a última compra (desconsiderando descontos e devoluções) até a data de referência da análise (ex: data máxima da base).
    - **purchase_recency**: Dias desde a última compra (desconsiderando descontos e devoluções) até a data de referência da análise (ex: data máxima da base).
    - **purchase_frequency**: Número de compras (faturas de compra distintas) do cliente.
    - **purchase_monetary**: Valor total gasto pelo cliente em compras.
- **RFM de Devoluções (Negativo)**
    - **return_recency**: Dias desde a última devolução (desconsiderando compras e descontos) até a data de referência da análise (ex: data máxima da base).
    - **return_frequency**: Número de devoluções (faturas de devolução distintas) do cliente.
    - **return_monetary**: Valor total retornado ao cliente por devoluções.
- **Características Financeiras**
    - **high_value_ratio**: Percentual de faturas de compra do cliente que possuem valor total acima do quarto quartil da distribuição de valores de faturas.
    - **discount_value_ratio**: Percentual do valor total descontado (D) em relação ao valor total de comprado.
    - **post_value_ratio**: Percentual do valor total das postagens (POST) em relação ao valor total de comprado (subtraindo postagens de devolução).
    - **dotcom_value_ratio**: Percentual do valor total das compras via dotcom (DOT) em relação ao valor total de comprado.
    - **manual_value_ratio**: Percentual do valor total das compras de inserção manual (M) (subtraindo devoluções manuais) em relação ao valor total de comprado.
- **Características Comportamentais**
    - **product_diversity**: Quantidade de produtos diferentes que o cliente comprou.
    - **product_repurchase_rate**: Quantidade de produtos únicos recomprados em relação ao total de produtos únicos comprados.
    - **domestic_rate**: Percentual de compra domésticas (realizadas no Reino Unido) realizadas pelo cliente.

Durante a etapa de **engenharia de variáveis**, foram identificados **valores ausentes** em algumas variáveis derivadas, exigindo a aplicação de regras específicas de tratamento, conforme a natureza de cada métrica:

- **Variáveis *purchase_recency* e *return_recency***:
    
    Os valores nulos indicam clientes que **nunca realizaram compras ou devoluções**. Para representar adequadamente a ausência desses eventos, foi atribuído um **valor elevado** equivalente ao número de dias entre a **data mais recente e a mais antiga** do conjunto de dados, **acrescido de 100 dias**. Esse acréscimo garante uma separação temporal entre clientes com eventos registrados e aqueles sem histórico de ocorrência.
    
- **Variáveis *purchase_frequency*, *return_frequency*, *purchase_monetary*, *return_monetary*, *high_value_ratio*, *product_diversity*, *product_repurchase_rate*, *discount_value_ratio*, *post_value_ratio* e *dotcom_value_ratio***:
    
    Nessas variáveis, os valores ausentes representam **eventos inexistentes**, como ausência de compras, devoluções ou descontos aplicados. Como tais métricas expressam **frequência ou intensidade de eventos**, os valores nulos foram substituídos por **zero (0)**, indicando a **não ocorrência** do comportamento medido.
    

## Exploração das variáveis derivadas

Na etapa de **análise exploratória das variáveis derivadas**, observou-se que a maior parte das variáveis apresenta **alta concentração de valores em torno de um único ponto**, acompanhada da presença de **outliers**. No contexto de **clusterização**, esses outliers podem ser úteis para a formação de **novos grupos de clientes**, representando comportamentos diferenciados.

Também foi identificada **alta correlação entre determinadas variáveis**, indicando possíveis **redundâncias** que poderão impactar a definição dos eixos de segmentação.

A análise de **gráficos de dispersão bivariados** revelou que os dados **não formam agrupamentos de formato esférico**, concentrando-se majoritariamente em uma única região do espaço de variáveis. Esse padrão sugere que os **limites entre os clusters não serão bem definidos**, configurando um **desafio adicional para a etapa de modelagem e identificação dos grupos de clientes**.

![image.png](img/02.png)

*Histogramas univariados do conjunto de dados*

![image.png](img/03.png)

*Gráficos box-plot para detecção de outliers*

![image.png](img/04.png)

*Diagrama de correlações*

![image.png](img/05.png)

*Gráficos de dispersão bivariados*

## Redução da dimensionalidade do espaço de dados

Considerando que o conjunto de dados é composto por **mais de três variáveis** e que **não há separação visual clara entre os pontos**, adotou-se uma abordagem experimental para a etapa de **clusterização**, testando o desempenho do modelo em **três diferentes representações do espaço de dados**:

1. **Espaço original** — contendo as variáveis reescaladas;
2. **Espaço bidimensional** — obtido por **redução de dimensionalidade via PCA**;
3. **Espaço tridimensional** — também derivado do **PCA**.

O **método de Análise de Componentes Principais (PCA)** foi aplicado para condensar a informação contida nas variáveis originais, preservando o máximo de variância possível. A **análise da variância explicada cumulativa** indicou que:

- o **espaço bidimensional** retém aproximadamente **80% da variância total**;
- o **espaço tridimensional** retém cerca de **92% da variância**.

As métricas de Hopkins calculadas para os três espaços apresentaram valores satisfatórios, confirmando a presença de estrutura de agrupamento e a viabilidade de aplicar algoritmos de clusterização em cada um deles.

A análise dos **pesos (loadings)** das componentes principais revelou que as variáveis ***return_recency***, ***high_value_ratio*** e ***domestic_rate*** exercem **maior influência** na definição dos eixos principais, enquanto ***discount_value_ratio***, ***dotcom_value_ratio***, ***manual_value_ratio*** e ***return_monetary*** possuem **menor contribuição** na composição das dimensões reduzidas.

![image.png](img/06.png)

*Gráfico de variância explicada acumulada*

![image.png](img/07.png)

*Espaço de dados PCA bidimensional*

![image.png](img/08.PNG)

*Espaço de dados PCA tridimensional*

## Processo de clusterização

O processo de **clusterização** foi conduzido a partir da **avaliação comparativa de múltiplos algoritmos** aplicados sobre diferentes **números predefinidos de clusters**. A seleção do modelo ideal considerou um conjunto equilibrado de critérios:

- **Desempenho quantitativo**, medido pelo **Silhouette Score médio**;
- **Análise gráfica do Silhouette Score** para avaliar a separação entre clusters;
- **Interpretação dos perfis de clientes**, por meio de tabelas com **médias e somas das variáveis por cluster**;
- **Análise visual dos agrupamentos** nos espaços de dados reduzidos via **PCA** (bidimensional e tridimensional).

![image.png](img/09.png)

*Exemplo de gráfico de Silhouette Score Médio por número de clusters testados*

![image.png](img/10.png)

*Exemplo de gráficos de análise de Silhouette Score*

Durante a **primeira rodada de testes**, observou-se um comportamento particular no **espaço tridimensional do PCA**, onde o terceiro eixo é fortemente influenciado pela variável ***domestic_rate***. Embora numérica, essa variável se comporta de forma **categórica**, assumindo apenas os valores **0 (clientes estrangeiros)** e **1 (clientes domésticos)**. Essa característica gerou uma divisão visual nítida no espaço tridimensional, formando **dois planos paralelos**: um representando os clientes do **Reino Unido** e outro os **clientes internacionais**.

Notou-se que os **agrupamentos eram praticamente simétricos** entre os dois planos ou seja, cada cluster de clientes domésticos possuía um **“espelho” comportamental** entre os clientes estrangeiros. Esse comportamento fica bastante visível em uma iteração dos testes onde divide-se o espaço em 8 clusters.

![image.png](img/11.PNG)

*Exemplo de uma iteração da clusterização do espaço tridimensional em 8 clusters aproximadamente simétricos*

Essa constatação indicou que, embora a variável ***domestic_rate*** segmentasse bem o espaço, **ela não representava uma diferença significativa no comportamento de compra**, evidenciando **similaridade entre clientes domésticos e estrangeiros**.

Com base nessa análise, foi realizada uma **etapa de seleção de variáveis**, na qual a variável ***domestic_rate*** foi **excluída** do conjunto de dados. Adicionalmente, descartaram-se as variáveis ***discount_value_ratio***, ***dotcom_value_ratio*** e ***manual_value_ratio***, identificadas por meio dos **pesos do PCA (loadings)** como **pouco contributivas** para a variabilidade e separação dos dados.

Após a remoção dessas variáveis, os **espaços de dados foram reconstruídos**. Essa atualização resultou em **maior explicação da variância**: aproximadamente **90% para o espaço bidimensional** e **98% para o tridimensional**, indicando **melhor estruturação dos dados**.

![image.png](img/12.png)

*Gráfico de variância explicada acumulada*

![image.png](img/13.png)

*Espaço de dados PCA bidimensional*

![image.png](img/14.PNG)

*Espaço de dados PCA tridimensional*

Na **segunda rodada de testes**, compararam-se os diferentes modelos e configurações. O **método Hierarchical Clustering**, com **k = 5 clusters**, aplicado sobre o **espaço bidimensional do PCA**, apresentou o **melhor equilíbrio entre interpretabilidade e desempenho quantitativo**. O modelo produziu separações coerentes e consistentes no espaço projetado, alcançou um Silhouette Score satisfatório em relação às demais abordagens testadas e possibilitou a **identificação de um segmento crítico de clientes**, considerado **prioritário para estratégias de retenção e fidelização**.

![image.png](img/15.png)

*Gráfico de análise de Silhouette Score para o algoritmo selecionado*

![image.png](img/16.png)

*Espaço de dados PCA bidimensional com os clusters identificados*

# Resultados

A partir dos resultados gerados pelo algoritmo de clusterização, os **dados segmentados por clusters** foram exportados para uma plataforma de visualização, especificamente o **Power BI**. Essa etapa permitiu a análise detalhada e interpretativa dos grupos identificados, possibilitando **caracterizar e explicar os diferentes perfis de clientes** com base em suas métricas comportamentais e econômicas.

![image.png](img/17.PNG)

*Dashboard com gráficos de cada variável relevante dividido por cluster*

## Nomeação e Caracterização dos Clusters de Clientes

- **Cluster 1 – Clientes INSIDER**
    - Representa **13% da base total** de clientes e responde por aproximadamente **52% da receita**. Esse grupo apresenta ticket médio elevado (≈ R$507,00) e proporção de **compras de produtos de alto valor relativamente elevada** (high_value_ratio = 0,64). Os clientes deste cluster possuem **alta frequência de compra** (8,79) e **baixa recência média** (52,1 dias), indicando forte engajamento e comportamento de recompra consistente. A amplitude do portfólio de produtos adquiridos reforça o caráter diversificado de consumo. **Por concentrar mais da metade da receita total em apenas 13% da base total**, esses clientes são considerados críticos para o negócio, recomendando-se a priorização de estratégias de retenção e fidelização no programa Clientes INSIDER.
- **Cluster 2 – Base Engajada**
    - Compreende cerca de **20% da base** e é responsável por **19% da receita**. Apesar do **ticket médio reduzido**, apresenta **alta frequência de compra e baixa recência**, o que evidencia forte engajamento. Os clientes tendem a adquirir produtos de **baixo valor unitário**, mas com **elevada variedade e taxa de recompra**. A principal diferença em relação ao Cluster 1 está no menor poder aquisitivo, o que limita o valor agregado por transação.
- **Cluster 3 – Base Simples**
    - Abrange aproximadamente **50% da base**, porém contribui com **apenas 12% da receita** total. Caracteriza-se por **baixo ticket médio**, **baixa frequência de compra**, **alta recência (clientes pouco ativos)**, **baixa diversidade de produtos** e **baixa taxa de recompra**. O comportamento desse grupo indica baixo valor estratégico, representando clientes com engajamento limitado e reduzido potencial de monetização no curto prazo.
- **Cluster 4 – Clientes Estratégicos**
    - Composto por **7,3% da base** e responsável por cerca de **7% da receita**, esse grupo apresenta **o maior ticket médio** e quase **exclusividade em produtos de alto valor** (high_value_ratio = 0,99). Apesar disso, a **baixa frequência de compra** e a **alta recência** indicam **inatividade prolongada**. Trata-se de um público com alto potencial de valor, sugerindo foco em ações de reativação e campanhas de marketing direcionadas para reconversão.
- **Cluster 5 – Clientes Prata**
    - Representa aproximadamente **10% da base** e contribui com **10% da receita**. Possui **perfil intermediário** entre os clusters INSIDER e Engajada, com **ticket médio elevado** e **frequência de compra moderado**. Exibe **equilíbrio** entre **produtos de alto e baixo valor** (high_value_ratio = 0,41) e **comportamento de compra relativamente diversificado**. Esse grupo apresenta potencial de ascensão mediante estímulos adequados de engajamento e retenção.

![image.png](img/18.PNG)

*Gráficos de radar com as principais características de cada perfil de cliente*

# Conclusão

O projeto atingiu seu objetivo principal de identificar e caracterizar os grupos de clientes mais valiosos e estratégicos para o programa de fidelização Clientes Insider.

A aplicação de técnicas de análise exploratória, engenharia de variáveis e redução de dimensionalidade (PCA) permitiu compreender de forma aprofundada o comportamento de compra dos clientes e estruturar um espaço de dados adequado para o uso de algoritmos de clusterização.

Os resultados revelaram **cinco perfis distintos de clientes**, entre os quais o **Cluster 1 – Clientes INSIDER** se destacou como o grupo mais relevante para o negócio, concentrando **mais da metade da receita total em apenas 13% da base de clientes**. Esse achado reforça a importância da fidelização e retenção desse público como estratégia prioritária de geração de valor.

Os demais clusters forneceram uma visão abrangente sobre diferentes níveis de engajamento e valor de consumo, oferecendo subsídios práticos para a **personalização de campanhas de marketing**, **programas de reativação** e **estratégias de crescimento do ciclo de vida do cliente**.

De forma geral, o projeto consolidou uma base analítica robusta e um modelo de segmentação escalável, que poderá ser continuamente aprimorado com novos dados transacionais e comportamentais, servindo como ferramenta estratégica de suporte à tomada de decisão e otimização do relacionamento com clientes.

# Próximos passos

Como continuidade do projeto, podem ser implementadas ações voltadas à evolução e operacionalização do modelo de segmentação de clientes. Os principais próximos passos podem incluir:

- Desenvolvimento de um processo de **deploy do modelo de clusterização**, permitindo sua integração com sistemas corporativos e atualização periódica da segmentação à medida que novos dados de transação forem incorporados.
- Testar **métodos alternativos de redução de dimensionalidade**, como t-SNE e UMAP, a fim de comparar o desempenho e a separabilidade dos clusters em relação ao modelo atual baseado em PCA.
- Estabelecer um processo de **monitoramento de performance dos clusters** ao longo do tempo, verificando possíveis mudanças de comportamento dos clientes e necessidade de readequação do modelo.

Essas iniciativas visam transformar o modelo desenvolvido em uma ferramenta dinâmica e operacional, capaz de suportar decisões de marketing em tempo real e evoluir de forma contínua conforme a empresa amplia sua base de dados e suas estratégias de fidelização.

---

# Instalação

## Passo 1

Criar um ambiente virtual em uma plataforma de sua escolha usando a **versão 3.11.13** do Python.

## Passo 2

Instalar os pacotes necessários através do seguinte comando:

```python
pip install -r requirements.txt
```

O comando deve ser executado a partir do diretório raiz do projeto, onde está localizado o arquivo requirements.txt.

## Passo 3

O projeto está instalado.