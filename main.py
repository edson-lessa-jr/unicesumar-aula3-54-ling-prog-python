# Este é o arquivo principal que organiza e permite executar todos os exemplos da aula.
# Ele funciona como um menu interativo que importa e chama funções de outros arquivos.

# --- Importações ---
# Cada linha importa a função 'executar' de um arquivo de exemplo diferente.
# O 'as executar_ex##' renomeia cada função para evitar conflitos de nome,
# permitindo que todas sejam usadas neste mesmo script de forma organizada.
from ex01_for.exemplo_for import executar as executar_ex01
from ex02_while.exemplo_while import executar as executar_ex02
from ex03_loop_infinito.exemplo_loop_infinito import executar as executar_ex03
from ex04_real_uso.exemplo_real_uso import executar as executar_ex04
from ex05_laco_aninhado.exemplo_laco_aninhado import executar as executar_ex05
from ex06_entrada_usuario.exemplo_entrada_usuario import executar as executar_ex06

def mostrar_menu():
    """
    Esta função é responsável por imprimir o menu de opções para o usuário.
    Não recebe parâmetros e não retorna nenhum valor.
    """
    print("\n=== AULA 3 - ESTRUTURAS DE REPETIÇÃO ===")
    print("1 - Exemplo simples de uso FOR")
    print("2 - Exemplo clássico com WHILE (sentinela)")
    print("3 - Exemplo de Loop (quase) Infinito")
    print("4 - Exemplos reais de uso de loops")
    print("5 - Exemplo de laço aninhado")
    print("6 - Exemplo de repetição com entrada do usuário")
    print("0 - Sair")

def main():
    """
    Função principal que controla o fluxo do programa.
    Ela exibe o menu e executa a opção escolhida pelo usuário em um loop contínuo.
    """
    # 'while True' cria um loop infinito que manterá o programa rodando
    # até que a condição de saída (usuário digitar '0') seja atendida.
    while True:
        # Chama a função para mostrar as opções do menu na tela.
        mostrar_menu()
        
        # Pede ao usuário para escolher uma das opções do menu.
        opcao = input("Escolha uma opção: ")

        # --- Estrutura de Decisão (if/elif/else) ---
        # O programa verifica o valor da variável 'opcao' e executa o bloco de código correspondente.
        if opcao == "1":
            executar_ex01()  # Executa o exemplo do laço FOR.
        elif opcao == "2":
            executar_ex02()  # Executa o exemplo do laço WHILE.
        elif opcao == "3":
            executar_ex03()  # Executa o exemplo do loop infinito.
        elif opcao == "4":
            executar_ex04()  # Executa o exemplo de uso real.
        elif opcao == "5":
            executar_ex05()  # Executa o exemplo de laço aninhado.
        elif opcao == "6":
            executar_ex06()  # Executa o exemplo de entrada do usuário.
        elif opcao == "0":
            # Se a opção for '0', imprime uma mensagem de despedida e sai do loop.
            print("Encerrando o programa. Até a próxima!")
            break  # A instrução 'break' interrompe o laço 'while True'.
        else:
            # Se a opção não for nenhuma das válidas, informa o usuário e o loop recomeça.
            print("Opção inválida. Tente novamente.")

if __name__ == '__main__':
    main()