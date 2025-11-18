# Este programa demonstra um "loop infinito" controlado por uma condição.
# O loop continuará executando indefinidamente até que uma ação específica
# (neste caso, a entrada do usuário) altere a condição de parada.

def executar():
    # Imprime uma introdução para explicar a analogia do porteiro.
    print("\n=== Ex03 - Porteiro no Loop Infinito ===")
    print("Imagine um porteiro que nunca vai para casa.")
    print('A instrução dele é: "Enquanto a porta estiver aberta, vigie".')
    print("Se ninguém fechar a porta, ele fica lá para sempre.\n")

    # A variável 'porta_aberta' é um booleano (True ou False) que controla o laço.
    # É a nossa "condição de controle". Enquanto for True, o laço continua.
    porta_aberta = True
    
    # 'ciclos' é um contador para vermos quantas vezes o laço já executou.
    ciclos = 0

    # O laço 'while' verifica a condição 'porta_aberta' antes de cada execução.
    # Como 'porta_aberta' começa como True, o laço vai iniciar.
    while porta_aberta:
        ciclos += 1  # Incrementa o contador a cada "vigia"
        print(f"O porteiro está vigiando... ciclo {ciclos}")

        # Pede uma ação ao usuário. A resposta vai determinar se o laço continua.
        acao = input("Digite 'fechar' para fechar a porta ou ENTER para continuar vigiando: ")

        # Verifica se o usuário digitou "fechar". 
        # .lower() converte a entrada para minúsculas para garantir que "Fechar", "FECHAR", etc., também funcionem.
        if acao.lower() == "fechar":
            # Esta é a parte crucial: a condição de controle é alterada.
            # Ao definir 'porta_aberta' como False, na próxima vez que o 'while' for verificar a condição,
            # ela será falsa, e o laço será encerrado.
            porta_aberta = False

    # Esta linha só será executada quando o laço 'while' terminar.
    print("\nA porta foi fechada. O porteiro finalmente pode ir para casa!")
    input("\nPressione ENTER para continuar...")
