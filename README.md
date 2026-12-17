# Wordlist Generator

Gerador de wordlists de senhas a partir de palavras-chave (nomes, datas, 
times etc.), com variações de maiúsculas/minúsculas, leet speak (troca de 
caracteres parecidos) e sufixos comuns.

Em vez de gerar todas as combinações matemáticas possíveis, o script foca 
em variações que uma pessoa real provavelmente usaria ao criar uma senha.

## Como funciona

A partir das palavras informadas, o script testa:

- Todas as ordens possíveis entre as palavras
- Primeira letra maiúscula ou tudo minúsculo
- Troca de caracteres parecidos (`a`→`@`, `e`→`3`, `i`→`1`, `o`→`0`, `s`→`$`)
- Sufixos simples (números/símbolos como `123`, `007`, `!`)

## Uso

As palavras-chave podem ser passadas separadas por espaço ou por vírgula 
(ou misturando os dois):

```bash
python3 main.py palavra1 palavra2 palavra3
python3 main.py palavra1,palavra2,palavra3
python3 main.py joao maria 1990 -o wordlist.txt
```

### Argumentos

| Argumento      | Descrição                                          |
|----------------|-----------------------------------------------------|
| `words`        | Palavras-chave (separadas por espaço e/ou vírgula)   |
| `-o, --output` | Nome do arquivo de saída (padrão: `wordlist.txt`)    |

### Exemplo

```bash
python3 main.py joao maria 1990
```

Gera um arquivo `wordlist.txt` com combinações como `joao`, `Maria`, 
`j0ao1990`, `maria_joao123`, entre outras variações.

## Requisitos

- Python 3.6 ou superior
- Nenhuma dependência externa (usa apenas bibliotecas padrão)

## Licença

Todos os direitos reservados. Veja o arquivo [LICENSE](./LICENSE) para 
mais detalhes — uso, cópia, modificação ou redistribuição deste código 
requer autorização prévia do autor.
