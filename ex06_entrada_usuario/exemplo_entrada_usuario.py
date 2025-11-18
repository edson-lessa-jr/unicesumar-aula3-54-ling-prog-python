# Este programa simula um caixa de supermercado, demonstrando como lidar
# com a entrada de dados do usuário em um loop, validar as informações
# e tratar possíveis erros, como a digitação de texto em vez de números.

def executar():
    # Imprime uma introdução para contextualizar o usuário.
    print("\n=== Ex06 - Caixa de Supermercado ===")
    print("Simulação de um caixa passando produtos.")
    print("O caixa não sabe quantos itens você vai comprar.")
    print("Ele vai perguntando se há mais algum produto até você dizer 'não' ou 'fim'.\n")

    # Inicialização de variáveis:
    # 'total' acumulará a soma dos preços dos produtos. É float para lidar com centavos.
    total = 0.0
    # 'quantidade' contará o número de itens registrados.
    quantidade = 0

    # O laço 'while True' cria um loop que, a princípio, é infinito.
    # A saída do loop é controlada por uma condição interna (o 'break').
    while True:
        # Pede ao usuário para digitar o preço do produto.
        preco_str = input("Digite o preço do produto (ou 'fim' para encerrar): ")

        # Condição de parada (sentinela):
        # .strip() remove espaços em branco antes e depois da entrada.
        # .lower() converte a entrada para minúsculas.
        # 'in ["fim", "não", "nao"]' verifica se a entrada é uma das palavras de parada.
        if preco_str.strip().lower() in ["fim", "não", "nao"]:
            break  # Encerra o laço 'while' imediatamente.

        # O bloco 'try-except' é uma forma segura de lidar com operações que podem dar erro.
        try:
            # Tenta converter a string digitada para um número float (com casas decimais).
            # Se o usuário digitar "abc", por exemplo, isso vai gerar um erro 'ValueError'.
            valor = float(preco_str)

            # Validação de regra de negócio: preços não podem ser negativos.
            if valor < 0:
                print("Preço inválido (não pode ser negativo). Tente novamente.\n")
                # 'continue' pula o resto do código do loop e vai para a próxima iteração.
                continue

            # Se a conversão e a validação foram bem-sucedidas:
            # 1. Acumula o valor no total da compra.
            total += valor
            # 2. Incrementa o contador de itens.
            quantidade += 1

            # Fornece um feedback para o usuário após cada item registrado.
            # O ':.2f' formata o número para exibir sempre duas casas decimais (formato de dinheiro).
            print(f"Item registrado! Total parcial: R$ {total:.2f}\n")

        except ValueError:
            # Este bloco é executado se o 'float(preco_str)' falhar.
            # Informa ao usuário que a entrada foi inválida, sem quebrar o programa.
            print("Valor inválido. Digite um número válido ou 'fim'.\n")

    # Após o loop ser encerrado pelo 'break', o programa continua aqui.
    # Imprime o resumo final da compra.
    print("\n=== RESUMO DA COMPRA ===")
    print(f"Itens comprados: {quantidade}")
    print(f"Valor total: R$ {total:.2f}")

    # Mensagem final para reforçar o conceito aprendido.
    print("\nO processo terminou porque o cliente informou que não tinha mais produtos.\n")
    input("\nPressione ENTER para continuar...")
