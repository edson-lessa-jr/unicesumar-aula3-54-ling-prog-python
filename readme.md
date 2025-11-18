# Aula 3 - Estruturas de Repetição: Automação de Processos
### Disciplina: Linguagem de Programação Python
### Professor: Edson Orivaldo Lessa Junior
### Ciclo: 54

--

## 🎓 O que você vai aprender aqui?

- **Laço `for`**: Como repetir uma ação para cada item de uma lista ou em uma contagem.
- **Laço `while`**: Como criar um loop que continua enquanto uma condição for verdadeira.
- **Loop Infinito Controlado**: Como usar um `while True` com uma condição de parada (`break`).
- **Laços Aninhados**: O que acontece quando colocamos um laço dentro do outro.
- **Entrada de Usuário**: Como combinar laços com a entrada de dados do usuário para criar programas interativos.
- **Boas Práticas**: Como validar dados e tratar erros simples.

---

## 📂 Estrutura do Projeto

O projeto é dividido em diretórios, onde cada um contém um exemplo prático e comentado:

```
.
├── ex01_for/
│   └── exemplo_for.py
├── ex02_while/
│   └── exemplo_while.py
├── ex03_loop_infinito/
│   └── exemplo_loop_infinito.py
├── ex04_real_uso/
│   └── exemplo_real_uso.py
├── ex05_laco_aninhado/
│   └── exemplo_laco_aninhado.py
├── ex06_entrada_usuario/
│   └── exemplo_entrada_usuario.py
└── main.py
```

O arquivo `main.py` serve como um menu para você escolher e executar cada um dos exemplos de forma organizada.

---

## 🚀 Como Executar os Exemplos

1. **Abra o terminal** no seu editor de código (como PyCharm ou VS Code).
2. **Execute o arquivo `main.py`** com o comando:
   ```bash
   python main.py
   ```
3. **Digite o número** do exemplo que você deseja ver e pressione `Enter`.

---

## 📚 Detalhes de Cada Exemplo

### 1. `ex01_for/exemplo_for.py`
   - **O que faz?** Mostra como usar o laço `for` para percorrer uma lista de nomes e para fazer uma contagem numérica.
   - **Conceito principal:** Iteração sobre sequências.

### 2. `ex02_while/exemplo_while.py`
   - **O que faz?** Calcula a média de idades inseridas pelo usuário, parando quando o usuário digita "0".
   - **Conceito principal:** Laço `while` com uma "sentinela" (condição de parada).

### 3. `ex03_loop_infinito/exemplo_loop_infinito.py`
   - **O que faz?** Simula um porteiro "preso" em um loop infinito até que alguém "feche a porta".
   - **Conceito principal:** `while True` e a importância da instrução `break`.

### 4. `ex04_real_uso/exemplo_real_uso.py`
   - **O que faz?** Um mini sistema de vendas que calcula o total, a média, o maior e o menor valor.
   - **Conceito principal:** Aplicação prática de laços com cálculos estatísticos e validação de dados.

### 5. `ex05_laco_aninhado/exemplo_laco_aninhado.py`
   - **O que faz?** Simula um relógio, onde o laço dos minutos precisa completar 60 voltas para o laço das horas avançar uma vez.
   - **Conceito principal:** Laços aninhados (um `for` dentro de outro `for`).

### 6. `ex06_entrada_usuario/exemplo_entrada_usuario.py`
   - **O que faz?** Simula um caixa de supermercado que registra preços de produtos até o usuário indicar que terminou.
   - **Conceito principal:** Tratamento de erros (`try-except`) e múltiplas condições de parada em um loop.

---

## 💡 Dica para os Estudos

- **Leia os comentários:** Cada arquivo `.py` está cheio de comentários que explicam o que cada linha de código faz.
- **Modifique e teste:** Não tenha medo de alterar os valores, as mensagens ou as condições dos laços. A melhor forma de aprender é experimentar!
- **Depure o código:** Use o "debugger" do seu editor para executar o código linha por linha e ver como as variáveis mudam de valor a cada passo do laço.

Bons estudos!
