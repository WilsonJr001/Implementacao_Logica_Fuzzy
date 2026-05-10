# Controle de Ventilador com Lógica Fuzzy 🌪️

Este projeto implementa um sistema especialista baseado em **Lógica Fuzzy** (Lógica Difusa) para o controle automático e inteligente da velocidade de um ventilador. O sistema avalia as condições do ambiente e ajusta a potência do motor visando o conforto térmico.

Projeto desenvolvido como parte da Atividade Avaliativa 03 da disciplina de Inteligência Artificial (ECOI22).

## 🧠 Como Funciona

O sistema utiliza a biblioteca `scikit-fuzzy` para construir um motor de inferência (Mamdani). Em vez de usar limites rígidos (lógica booleana clássica), o algoritmo utiliza graus de pertinência para tomar decisões mais suaves e orgânicas.

### Variáveis do Sistema
**Antecedentes (Entradas):**
* **Temperatura:** 0 a 40 °C (Baixa, Média, Alta)
* **Umidade:** 0 a 100 % (Baixa, Média, Alta)
* **Número de Pessoas:** 0 a 20 pessoas (Baixo, Médio, Alto)

**Consequente (Saída):**
* **Velocidade do Ventilador:** 0 a 100 % (Baixa, Média, Alta)

O motor de inferência avalia um conjunto de **10 regras fuzzy** que sobrepõem essas variáveis e calcula a velocidade ideal utilizando o método de defuzzificação do **Centróide** (Centro de Gravidade).

## 🚀 Tecnologias Utilizadas

* Python 3
* `scikit-fuzzy` (Lógica Fuzzy)
* `numpy` (Operações numéricas)
* `matplotlib` (Geração e plotagem de gráficos)
* `scipy` e `networkx` (Dependências do motor de inferência)

## ⚙️ Como Executar o Projeto

Recomenda-se executar este código dentro de um **Ambiente Virtual (venv)** para evitar conflitos de dependências no sistema operacional (PEP 668).

**1. Clone o repositório:**
```bash
git clone git@github.com:WilsonJr001/Implementa-o_Logica_Fuzzy.git
cd Implementa-o_Logica_Fuzzy
