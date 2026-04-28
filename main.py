
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv('movies.csv')



df['features'] = (
    df ['Genre'].astype(str) + ' ' +
    df ['Lead Studio'].astype(str) + ' ' +
    df['Year'].astype (str) + ' '+
    df ['Rotten Tomatoes %'].astype(str)

)

'transformando em numeros para ser mais simples para a ia'
vectorizer = CountVectorizer()
matriz = vectorizer.fit_transform(df['features'])
similaridade = cosine_similarity (matriz)

def recomendar(nome_filme):

    nome_filme = nome_filme.lower()

    # procurar filmes que CONTÊM o texto
    resultados = df[df['Film'].str.lower().str.contains(nome_filme)]

    if resultados.empty:
        print("Filme não encontrado")
        return

    # pegar o primeiro resultado encontrado
    idx = resultados.index[0]


    scores = list(enumerate(similaridade[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print(f"\nAqui estão sugestões de filmes parecidos com {df.iloc[idx]['Film']}:\n")

    for i in scores[1:6]:
        linha = df.iloc[i[0]]
        print(f'{linha['Film']} ({linha['Year']}) - ({linha['Genre']})')
    

while True:
    print()
    pesquisa = input(" Menu\n" \
    "1. pesquisar\n" \
    "2. sair\n").strip()

    if  pesquisa == "1":
        nome_filme = input("\nQual filme deseja pesquisar? - ").strip().title()
        recomendar(nome_filme)

    if pesquisa == "2":
        print("Encerrando...")
        break

    elif pesquisa == "":
        print("Você não digitou nada")
        continue

    elif pesquisa == "":
        print("Você não digitou nada")

    else:
        print("Opção inválida")