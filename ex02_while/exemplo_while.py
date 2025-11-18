# Este programa calcula a média de idades inseridas pelo usuário.
# Ele demonstra o uso de um laço 'while' com uma "sentinela" (um valor específico
# que sinaliza o fim da entrada de dados) e validação de entrada.

def executar():
    # Imprime um cabeçalho para o usuário.
    print("\n=== Ex02 - WHILE com sentinela ===")

    # Inicializa as variáveis:
    # 'soma' para acumular a soma das idades.
    # 'qtd' para contar quantas idades foram inseridas.
    soma = 0
    qtd = 0

    # Inicia um laço infinito. O laço em si não tem uma condição de parada,
    # mas usamos a instrução 'break' dentro dele para sair.
    while True:
        # Pede ao usuário para digitar uma idade ou '0' para sair.
        x = input("Idade (0 para sair): ")

        # Condição de parada (sentinela): se o usuário digitar "0",
        # a instrução 'break' interrompe o laço 'while'.
        if x == "0":
            break

        # Validação de entrada: verifica se a entrada é composta apenas por dígitos.
        # Se não for um dígito, a instrução 'continue' pula para a próxima
        # iteração do laço, ignorando o código abaixo.
        if not x.isdigit():
            print("Entrada inválida. Por favor, digite um número.")
            continue

        # Se a entrada for válida (um número e não "0"), ela é processada:
        # 1. Converte a string 'x' para um número inteiro.
        # 2. Adiciona o valor à 'soma'.
        # 3. Incrementa a quantidade 'qtd'.
        soma += int(x)
        qtd += 1

    # Após o laço terminar, calcula a média.
    # Usa uma expressão condicional (operador ternário) para evitar divisão por zero
    # se nenhuma idade for inserida.
    # Se 'qtd' for maior que 0, calcula 'soma / qtd'.
    # Caso contrário, o resultado é a string "Nenhum dado".
    media = soma / qtd if qtd > 0 else "Nenhum dado"
    
    # Imprime o resultado final.
    print("Média =", media)
    input("\nPressione ENTER para continuar...")

