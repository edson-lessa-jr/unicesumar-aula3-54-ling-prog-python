# Este programa simula um sistema de caixa que registra vendas diárias
# e, ao final, calcula e exibe um relatório de estatísticas.
# Ele demonstra o uso de laços, listas, tratamento de erros e formatação de saída.

def executar():
    # Imprime um cabeçalho para o usuário entender a interface.
    print("\n=== Ex04 - Sistema de Estatísticas de Vendas ===")
    print("Digite o valor das vendas do dia.")
    print("Use 'fim' para encerrar o lançamento e gerar o relatório.\n")

    # Inicializa uma lista vazia para armazenar os valores das vendas.
    vendas = []

    # Laço infinito (loop) para entrada de dados.
    # O laço só será interrompido quando o usuário digitar 'fim'.
    while True:
        # Pede ao usuário para inserir o valor da venda ou 'fim'.
        # .strip() remove espaços em branco do início e do fim.
        # .lower() converte a entrada para minúsculas para o 'fim' funcionar sempre.
        entrada = input("Valor da venda (ou 'fim'): ").strip().lower()

        # Condição de parada (sentinela): se o usuário digitar 'fim', o laço para.
        if entrada == "fim":
            break  # Interrompe o laço 'while'

        # Bloco 'try-except' para tratamento de erros.
        # O programa tenta converter a entrada em um número. Se não conseguir,
        # captura o erro (ValueError) e informa o usuário, sem quebrar o programa.
        try:
            valor = float(entrada)  # Tenta converter a entrada para um número float (decimal)
            
            # Validação para não permitir vendas com valor negativo.
            if valor < 0:
                print("Venda negativa não é permitida.")
                continue # Pula para a próxima iteração do laço
            
            # Adiciona o valor da venda à lista 'vendas'.
            vendas.append(valor)
        except ValueError:
            # Se a conversão para float falhar, esta mensagem é exibida.
            print("Entrada inválida. Digite um número ou 'fim'.")
            continue # Pula para a próxima iteração do laço

    # Imprime o cabeçalho do relatório final.
    print("\n=== RELATÓRIO FINAL ===")

    # Verifica se alguma venda foi registrada antes de calcular as estatísticas.
    if len(vendas) == 0:
        print("Nenhuma venda registrada.")
        return  # Encerra a função 'executar' aqui

    # --- Cálculos de Estatísticas ---
    # Funções de lista nativas do Python para cálculos rápidos e eficientes.
    total = sum(vendas)             # Soma todos os valores na lista.
    media = total / len(vendas)     # Calcula a média (total dividido pela quantidade).
    maior = max(vendas)             # Encontra o maior valor na lista.
    menor = min(vendas)             # Encontra o menor valor na lista.

    # Exibição dos resultados formatados.
    # f-string com :.2f formata o número para ter duas casas decimais.
    print(f"Quantidade de vendas: {len(vendas)}")
    print(f"Total vendido: R$ {total:.2f}")
    print(f"Média por venda: R$ {media:.2f}")
    print(f"Maior venda: R$ {maior:.2f}")
    print(f"Menor venda: R$ {menor:.2f}")

    # Tarefa automática: percorre a lista de vendas para classificar cada uma.
    print("\nClassificação automática das vendas:")
    for v in vendas:
        if v >= 300:
            print(f" - R$ {v:.2f}: Venda ALTA")
        elif v >= 100:
            print(f" - R$ {v:.2f}: Venda MÉDIA")
        else:
            print(f" - R$ {v:.2f}: Venda BAIXA")

    input("\nPressione ENTER para continuar...")