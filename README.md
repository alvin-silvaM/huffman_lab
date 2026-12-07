# Huffman Lab — estudo da árvore de Huffman

Projeto em Python que constrói uma árvore de Huffman, gera códigos binários e permite codificar e decodificar textos. Este material dá prioridade à explicação das **estruturas de dados e dos algoritmos**, para apoiar o estudo e a apresentação.

## Executar

- Python 3.10 ou superior.
- Tkinter (normalmente incluído na instalação do Python).
- Não há dependências externas.

No terminal, dentro da pasta `huffman_lab`, execute:

```bash
python main.py
```

## 1. Ideia da codificação de Huffman

Huffman é uma técnica de compressão **sem perda**: depois de codificar, é possível recuperar exatamente o texto original. Ela atribui códigos binários menores aos caracteres mais frequentes e códigos maiores aos menos frequentes.

A árvore é uma árvore binária:

- Cada **folha** representa um caractere e guarda sua frequência.
- Cada **nó interno** representa a soma das frequências de seus dois filhos.
- Ao percorrer uma aresta para a esquerda, acrescentamos `0` ao código; para a direita, acrescentamos `1`.
- O caminho da raiz até uma folha forma o código daquele caractere.

Uma propriedade importante é que nenhum código completo é prefixo de outro. Isso permite decodificar os bits sem precisar separar os códigos com delimitadores.

## 2. Estrutura `No` — `models/no.py`

A classe `No` é a unidade básica da árvore. Cada objeto guarda:

| Atributo | Função |
|---|---|
| `frequencia` | Quantidade de ocorrências do caractere ou soma das frequências abaixo do nó. |
| `caractere` | Caractere representado. É `None` nos nós internos. |
| `esquerda` | Referência ao filho percorrido com o bit `0`. |
| `direita` | Referência ao filho percorrido com o bit `1`. |

### Método e propriedade

- `__init__`: inicializa os atributos do nó.
- `eh_folha`: propriedade (`@property`) que retorna `True` quando o nó contém um caractere. É acessada como `no.eh_folha`, sem parênteses.
- `__repr__`: fornece uma representação textual curta do objeto, útil durante testes e depuração.

**Como identificar os tipos de nó:** se `caractere` não é `None`, o nó é uma folha. Caso contrário, é um nó interno e seus filhos representam as partes que foram unidas.

## 3. Estrutura `ArvoreHuffman` — `models/arvore_huffman.py`

Essa classe conta as ocorrências, constrói a árvore e gera o dicionário de códigos. A biblioteca `collections.Counter` foi substituída por um dicionário comum, pois a contagem é simples: para cada caractere, incrementamos sua frequência.

### Atributos principais

- `texto`: texto usado para construir a árvore.
- `frequencias`: dicionário no formato `{caractere: quantidade}`.
- `raiz`: nó que representa a árvore inteira.
- `etapas`: estados intermediários da construção, usados pelo visualizador.
- `codigos`: dicionário no formato `{caractere: código_binário}`.

### Métodos principais

- `_contar_frequencias(texto)`: percorre o texto e conta cada caractere usando um dicionário.
- `_rotulo(no)`: produz uma descrição curta de um nó para as etapas exibidas na interface.
- `_construir()`: cria uma folha por caractere e constrói a árvore juntando os dois nós de menor frequência até restar apenas a raiz.
- `_gerar_codigos(no, prefixo)`: percorre recursivamente a árvore. Acrescenta `0` ao descer à esquerda e `1` ao descer à direita. Ao chegar a uma folha, salva o código do caractere.
- `obter_codigos()`: devolve uma cópia do dicionário de códigos.
- `obter_frequencias()`: devolve uma cópia das frequências.
- `obter_etapas()`: disponibiliza os estados registrados durante a construção.

### Por que usar `heapq`?

`heapq` implementa uma **fila de prioridade mínima** (min-heap). Ela permite retirar rapidamente o nó de menor frequência, que é exatamente o que o algoritmo precisa em cada combinação.

A cada repetição:

1. Retiramos da fila o nó de menor frequência.
2. Retiramos o próximo nó de menor frequência.
3. Criamos um nó pai cuja frequência é a soma dos dois.
4. Colocamos o pai de volta na fila.

O processo termina quando sobra um único nó: a raiz. Mantivemos `heapq` porque implementar corretamente uma fila de prioridade seria mais complexo e aumentaria bastante o código. Já `Counter` e `itertools.count` foram dispensados: a contagem é feita com um dicionário e o desempate usa um contador inteiro simples.

O segundo valor de cada item da fila é uma ordem de inserção. Ele desempata frequências iguais e evita que o Python precise comparar diretamente dois objetos `No`.

## 4. Classe `Codificador` — `services/codificador.py`

Recebe uma árvore pronta e executa as operações sobre os textos.

- `codificar(texto)`: consulta o dicionário da árvore e substitui cada caractere por sua sequência de `0` e `1`.
- `decodificar(bits)`: começa na raiz, segue à esquerda para `0` e à direita para `1`. Quando encontra uma folha, recupera o caractere e retorna à raiz para ler o próximo código.
- `comparar_tamanhos(texto, bits_codificados)`: compara o tamanho original em UTF-8 com o tamanho da sequência Huffman e calcula a economia percentual.

### Como interpretar a comparação

- **Antes:** quantidade de bytes do texto em UTF-8 multiplicada por 8.
- **Depois:** quantidade de bits produzidos pelo codificador de Huffman.
- **Economia:** `((antes - depois) / antes) * 100`.

A comparação considera apenas os dados. Ela **não** inclui informações adicionais que um arquivo comprimido real precisaria armazenar, como a árvore ou uma tabela de códigos. Por isso, a porcentagem exibida é uma comparação didática, não uma garantia do tamanho final de um arquivo.

## 5. Exemplo para estudar: `BANANA`

Frequências:

| Caractere | Frequência |
|---|---:|
| `A` | 3 |
| `N` | 2 |
| `B` | 1 |

A construção começa pelas duas menores frequências: `B (1)` e `N (2)`. Elas são unidas em um nó interno de frequência `3`. Depois, esse nó é unido à folha `A (3)`, formando a raiz de frequência `6`.

Com a regra esquerda `0` e direita `1`, um conjunto possível de códigos é:

| Caractere | Código |
|---|---|
| `A` | `0` |
| `B` | `10` |
| `N` | `11` |

Com a ordem de desempate usada neste projeto, `BANANA` é codificado como `10 0 11 0 11 0` (sem espaços entre os grupos na sequência real). Como `B` e `N` são unidos primeiro e o nó `A` tem a mesma frequência do novo nó interno, a ordem de inserção define qual deles fica à esquerda. O importante é que a árvore e os códigos gerados sejam usados juntos na decodificação.

## 6. Complexidade (com `n` caracteres distintos, `m` caracteres no texto e `b` bits codificados)

- Contagem de frequências: `O(m)`.
- Construção da árvore com heap: `O(n log n)`.
- Geração dos códigos: `O(n)`, pois visita os nós da árvore.
- Codificação: proporcional ao tamanho do texto e ao total de bits emitidos.
- Decodificação: `O(b)`, pois percorre uma aresta por bit.

## 7. Interface e demais arquivos

A interface foi mantida em Tkinter e apresenta a árvore por etapas, a tabela de frequências/códigos e o resultado da codificação. A parte visual não é o foco deste guia.

- `main.py`: inicia a aplicação.
- `ui/tela_principal.py`: janela, desenho da árvore e ações dos botões.
- `ui/animacoes.py`: avanço automático entre as etapas.
- `ui/componentes.py`: funções auxiliares para criar títulos e botões.
- `utils/constantes.py`: cores da interface.

## 8. Limite do exemplo de um único caractere

Se o texto tiver apenas um caractere distinto, a árvore será formada por uma única folha. Como não existe caminho entre raiz e folha, o programa atribui o código `0` a esse caractere. O decodificador trata esse caso separadamente.

## 9. Declaração de uso de IA

O enunciado do trabalho permite utilizar IA como apoio à construção da ferramenta, desde que o uso seja declarado no último slide. A equipe deve ajustar a declaração ao trabalho que realmente realizou. Exemplo:

> Foi utilizado o ChatGPT como apoio à revisão dos códigos em busca de inconsistências/erros e à implementação da interface gráfica interativa em Python.
