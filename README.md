# dataset_filmes
# 🎬 Sistema de Recomendação de Filmes

Este é um **projeto acadêmico** desenvolvido em Python com o objetivo de aplicar conceitos básicos de Inteligência Artificial na recomendação de filmes.

O sistema é baseado em um **arquivo CSV** contendo informações sobre filmes.


## Funcionalidades

- Buscar filmes pelo nome (completo ou parcial)
- Recomendar filmes semelhantes
- Menu interativo no terminal
- Tratamento de erros de digitação simples


##  Como funciona a IA

O sistema utiliza:

- **CountVectorizer** → transforma texto em números
- **Cosine Similarity** → calcula similaridade entre filmes

Os dados usados para recomendação incluem:
- Gênero
- Estúdio
- Ano
- Avaliação (Rotten Tomatoes)


##  Tecnologias usadas

- Python
- pandas
- numpy
- scikit-learn


##  Instalação

1. Clone o projeto ou baixe os arquivos

2. Crie e ative um ambiente virtual:

```bash
python -m venv .venv
.venv\Scripts\activate

