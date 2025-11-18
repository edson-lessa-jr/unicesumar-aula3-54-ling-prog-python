# Este programa demonstra dois usos comuns do laço de repetição 'for' em Python.
# O laço 'for' é usado para iterar sobre uma sequência (como uma lista ou uma faixa de números).

def executar():
    # Imprime um cabeçalho para o exemplo.
    print("\n=== Ex01 - Exemplo simples de uso FOR ===")

    # --- Exemplo 1: Iterando sobre uma lista ---
    # 'convidados' é uma lista de strings.
    convidados = ["Ana", "Bruno", "Carla", "Diego", "Eduarda"]
    
    print("\nIterando sobre uma lista de convidados:")
    # O laço 'for' vai percorrer cada item da lista 'convidados'.
    # A cada iteração, a variável 'nome' receberá o valor do item atual da lista.
    for nome in convidados:
        # A f-string (string formatada) permite inserir o valor da variável 'nome' diretamente no texto.
        print(f" - Olá, {nome}!")

    # Pausa a execução e espera o usuário pressionar ENTER.
    input("\nPressione ENTER para ver uma contagem:")

    # --- Exemplo 2: Iterando sobre uma sequência de números com range() ---
    # A função 'range(1, 6)' gera uma sequência de números que começa em 1 e termina ANTES do 6 (ou seja, de 1 a 5).
    print("\nContagem de 1 a 5:")
    for i in range(1, 6):
        # A cada iteração, a variável 'i' receberá o próximo número da sequência gerada pelo range.
        print(i)

    # Pausa final antes de terminar o programa.
    input("\nPressione ENTER para continuar...")


