# Abre o CSV. O encoding ajuda a ler os acentos do arquivo salvo pelo Excel.
arquivo = open("COTACOES.csv", encoding="utf-8-sig")

# Lê a primeira linha (os títulos), sem guardar o conteúdo.
arquivo.readline()

# Os nomes ficam na mesma ordem que os preços na planilha.
fornecedores = ["Fornecedor A", "Fornecedor B", "Fornecedor C"]

# Percorre as linhas restantes do arquivo, uma por vez.
for linha_material in arquivo:
    # Tira a quebra de linha e separa as colunas nos pontos e vírgulas.
    colunas = linha_material.strip().split(";")

    # Se a primeira coluna estiver vazia, pula para a próxima linha.
    if not colunas[0].strip():
        continue

    # Pega os três preços: índices 2, 3 e 4. O índice 5 fica de fora.
    precos = colunas[2:5]

    # Começa uma lista vazia para os preços deste material.
    precos_numericos = []

    # Converte um preço de cada vez.
    for preco in precos:
        # Troca a vírgula por ponto e transforma o texto em número.
        numero = float(preco.replace(",", "."))

        # Guarda o número na lista, sem mudar a ordem dos fornecedores.
        precos_numericos.append(numero)

    # Depois de converter os três preços, encontra o menor.
    menor_preco = min(precos_numericos)

    # Descobre em que posição está o menor preço na lista.
    posicao = precos_numericos.index(menor_preco)

    # Usa a mesma posição para achar o nome do fornecedor.
    melhor_fornecedor = fornecedores[posicao]

    # Formata com duas casas e vírgula só para exibir o valor.
    preco_formatado = f"{menor_preco:.2f}".replace(".", ",")

    # Mostra o material (coluna 0), o fornecedor e o menor preço.
    print(f"{colunas[0]}: {melhor_fornecedor} por R$ {preco_formatado}")