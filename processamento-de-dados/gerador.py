# Gerador

# Gerador para Leitura Preguiçosa (Lazy Evaluation). 
def le_arq_grande(arquivo):
    """Um gerador que faz Leitura Preguiçosa (Lazy Evaluation) 
    de arquivos. (apenas para fins didáticos)"""

    # Faz um loop infinito para a leitura total do arquivo.
    while True:

        # Lê a linha
        dado = arquivo.readline()

        # Quebra o laço quando retorna "vazio" indicando o fim do arquivo.
        if not dado:
            break

        # Retorna o conteúdo linha a linha, preservando o consumo baixo de memória.
        yield dado