#!/usr/bin/env python3
"""
CTF Wordlist Generator
=======================
Gera uma wordlist enxuta e realista a partir de palavras-chave (nomes,
datas, times etc), testando:
  - todas as ordens possíveis entre as palavras
  - primeira letra maiúscula ou tudo minúsculo
  - troca de caracteres parecidos (a->@, e->3, i->1, o->0, s->$)
  - alguns sufixos simples (números/símbolos)

Não tenta gerar TODAS as combinações matemáticas possíveis (isso gera
lixo que ninguém digitaria) -- gera só o que uma pessoa real provavelmente
usaria. Pode faltar uma variação ou outra, de propósito.

Uso:
    python3 main.py palavra1,palavra2,palavra3
    python3 main.py joao maria 1990 -o wordlist.txt
"""

import argparse
import itertools
import sys

LEET = {"a": "@", "e": "3", "i": "1", "o": "0", "s": "$"}
SUFFIXES = ["", "1", "12", "123", "007", "!", "@", "123!"]
SEPARATORS = ["", "_"]


def leet(word):
    return "".join(LEET.get(ch.lower(), ch) for ch in word)


def styles(word):
    """As 3 formas que uma pessoa realmente digita: minúsculo, Capitalizado
    e leet (troca de caractere)."""
    return {word.lower(), word.capitalize(), leet(word.lower())}


def parse_words(raw_args):
    words = []
    for arg in raw_args:
        words += [w.strip() for w in arg.split(",") if w.strip()]
    return words


def generate(words):
    """
    Testa as palavras sozinhas, depois em pares, depois em trios... até
    todas juntas. Ex: com [joao, maria, 1990] gera:
      - cada uma sozinha (joao, maria, 1990)
      - pares em toda ordem (joaomaria, mariajoao, joao1990, 1990joao...)
      - as 3 juntas em toda ordem (joaomaria1990, 1990joaomaria...)
    """
    result = set()
    for r in range(1, len(words) + 1):
        for order in itertools.permutations(words, r):
            parts_options = [list(styles(w)) for w in order]
            for combo in itertools.product(*parts_options):
                for sep in SEPARATORS:
                    base = sep.join(combo)
                    for suffix in SUFFIXES:
                        result.add(base + suffix)
    return result


def main():
    parser = argparse.ArgumentParser(
        description="Gerador de wordlist realista para CTF.",
        epilog="Ex: python3 main.py joao,maria,1990",
    )
    parser.add_argument("words", nargs="+", help="Palavras-chave (vírgula e/ou espaço)")
    parser.add_argument("-o", "--output", default="wordlist.txt")
    args = parser.parse_args()

    words = parse_words(args.words)
    if not words:
        print("[!] Nenhuma palavra-chave informada.")
        sys.exit(1)

    print(f"[*] Palavras: {words}")
    result = sorted(generate(words), key=len)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write("\n".join(result) + "\n")

    print(f"[+] {len(result)} senhas geradas em {args.output}")


if __name__ == "__main__":
    main()