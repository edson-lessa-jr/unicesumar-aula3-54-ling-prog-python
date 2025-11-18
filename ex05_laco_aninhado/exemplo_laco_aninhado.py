# Este programa demonstra o uso de laços aninhados (um laço dentro do outro)
# para simular o funcionamento de um relógio, ilustrando como o laço interno
# executa todas as suas iterações para cada iteração do laço externo.

def executar():
    # Imprime uma introdução para explicar o que o programa faz e a analogia com o relógio.
    print("\n=== Ex05 - Relógio com Laços Aninhados ===")
    print("O laço de FOR externo representa o ponteiro das HORAS.")
    print("O laço interno representa o ponteiro dos MINUTOS.\n")
    print("Para o ponteiro das horas avançar uma única vez,")
    print("o ponteiro dos minutos precisa dar uma volta completa (0 a 59).\n")

    # O laço externo (outer loop) itera sobre as horas.
    # O `range(12, 14)` faz o laço executar apenas para a hora 12,
    # simplificando a demonstração.
    for hora in range(12, 14):  # Laço de fora (horas)
        print(f"--- Hora atual: {hora:02d} ---") # :02d formata o número para ter 2 dígitos

        # O laço interno (inner loop) itera sobre os minutos.
        # Para CADA hora, este laço executará 60 vezes, de 0 a 59.
        for minuto in range(60):  # Laço de dentro (minutos)
            # Imprime a hora e o minuto formatados.
            print(f"{hora:02d}:{minuto:02d}")

        # Esta mensagem é exibida após o laço de minutos terminar seu ciclo completo.
        print("\nO ponteiro dos minutos deu 60 voltas completas.")
        print("Agora o ponteiro das horas pode avançar para a próxima hora.\n")

    # Mensagem final para reforçar o conceito de laços aninhados.
    print("Observe que o laço interno executou MUITO mais vezes que o externo,")
    print("mostrando claramente como os laços aninhados funcionam.")
    input("\nPressione ENTER para continuar...")

