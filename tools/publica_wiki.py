#!/usr/bin/env python3
"""Converte a pasta wiki/ no formato da aba Wiki do GitHub.

A aba Wiki é outro repositório Git, que ignora pastas: cada página vira um arquivo na raiz, com o nome tirado do título.
Os links entre páginas passam a apontar para esses nomes; os que saem da wiki (código e docs/), para o repositório.
O original continua sendo wiki/: o que for editado direto na aba Wiki é apagado na publicação seguinte.

Quem publica é a CI, depois dos testes, a cada mudança na main (.github/workflows/testes.yml). Este script só gera os
arquivos, não envia nada.

Uso:
    python tools/publica_wiki.py <pasta de destino, nova ou vazia> [--repo dono/nome]
"""
import argparse
import os
import pathlib
import posixpath
import re
import shutil
import sys
import urllib.parse

import gera_navegacao_wiki as navegacao

RAIZ = pathlib.Path(__file__).resolve().parent.parent
REPO_PADRAO = "otaviofranca/hermes-producao-ambulatorial"
LINK = re.compile(r"\]\(([^)\s]+)\)")
CERCA = re.compile(r"^\s*(```|~~~)")
CODIGO_EM_LINHA = re.compile(r"(`[^`]*`)")
EXTERNO = ("http://", "https://", "mailto:")
HIFEN = "‐"  # hífen que a wiki mostra no título; o "-" comum do nome do arquivo vira espaço
BARRA = "∕"  # a barra comum não cabe em nome de arquivo
AVISO = "Página gerada da pasta [wiki/]({url}) do repositório. Edite lá: o que for mudado aqui é apagado na publicação seguinte.\n"


def nome_da_pagina(titulo):
    limpo = re.sub(r'[\\:*?"<>|#%()\[\]`]', "", titulo).replace("/", BARRA)
    return "-".join(limpo.replace("-", HIFEN).split())


def nomes(wiki):
    """Caminho em wiki/ -> nome da página publicada. O início é a página Home; o índice também vira página."""
    paginas = [*navegacao.paginas(wiki), wiki / "_Sidebar.md"]
    mapa = {p.relative_to(wiki).as_posix(): nome_da_pagina(navegacao.titulo(p)) for p in paginas}
    mapa["README.md"] = "Home"
    usados = [n.casefold() for n in mapa.values()]
    repetidos = sorted({n for n in mapa.values() if usados.count(n.casefold()) > 1})
    if repetidos:
        raise ValueError(f"páginas com o mesmo título: {', '.join(repetidos)}")
    return mapa


def _destino(alvo, pasta, mapa, wiki, repo, raiz):
    """Novo endereço de um link relativo escrito numa página de wiki/<pasta>."""
    if alvo.startswith(EXTERNO) or alvo.startswith("#"):
        return alvo
    caminho, separador, ancora = alvo.partition("#")
    arquivo = (wiki / pasta / urllib.parse.unquote(caminho)).resolve()
    if arquivo.is_relative_to(wiki.resolve()):
        relativo = arquivo.relative_to(wiki.resolve()).as_posix()
        if relativo in mapa:
            return mapa[relativo] + separador + ancora
        if arquivo.is_file():  # imagens vão junto para o repositório da wiki
            return f"https://raw.githubusercontent.com/wiki/{repo}/{urllib.parse.quote(relativo)}"
    if not arquivo.exists() or not arquivo.is_relative_to(raiz.resolve()):
        raise ValueError(f"link sem destino em wiki/{posixpath.join(pasta, '')}: {alvo}")
    tipo = "tree" if arquivo.is_dir() else "blob"
    return f"https://github.com/{repo}/{tipo}/main/{urllib.parse.quote(arquivo.relative_to(raiz.resolve()).as_posix())}{separador}{ancora}"


def converte(texto, pasta, mapa, wiki, repo, raiz=RAIZ):
    """Reescreve os links de uma página, sem mexer nos blocos de código nem no código em linha."""
    def troca(achado):
        return f"]({_destino(achado.group(1), pasta, mapa, wiki, repo, raiz)})"

    dentro, saida = False, []
    for linha in texto.split("\n"):
        if CERCA.match(linha):
            dentro = not dentro
        elif not dentro:
            partes = CODIGO_EM_LINHA.split(linha)
            linha = "".join(p if i % 2 else LINK.sub(troca, p) for i, p in enumerate(partes))
        saida.append(linha)
    return "\n".join(saida)


def gera(destino, repo=REPO_PADRAO, raiz=RAIZ):
    """Grava as páginas e as imagens em destino e devolve quantas páginas saíram."""
    wiki = raiz / "wiki"
    if destino.exists() and any(destino.iterdir()):
        raise ValueError(f"a pasta de destino precisa estar vazia: {destino}")
    destino.mkdir(parents=True, exist_ok=True)
    mapa = nomes(wiki)
    # o índice sai duas vezes: como página e como menu lateral
    for origem, publicado in [*((o, f"{n}.md") for o, n in mapa.items()), ("_Sidebar.md", "_Sidebar.md")]:
        texto = (wiki / origem).read_text(encoding="utf-8")
        novo = converte(texto, posixpath.dirname(origem), mapa, wiki, repo, raiz)
        (destino / publicado).write_text(novo, encoding="utf-8", newline="\n")
    (destino / "_Footer.md").write_text(AVISO.format(url=f"https://github.com/{repo}/tree/main/wiki"), encoding="utf-8", newline="\n")
    if (wiki / "imagens").is_dir():
        shutil.copytree(wiki / "imagens", destino / "imagens")
    return len(mapa)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Converte wiki/ no formato da aba Wiki do GitHub (não envia nada)")
    ap.add_argument("destino", type=pathlib.Path, help="pasta nova ou vazia")
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY") or REPO_PADRAO, help="dono/nome no GitHub")
    args = ap.parse_args(argv)
    try:
        total = gera(args.destino, args.repo)
    except ValueError as erro:
        print(f"Wiki não gerada: {erro}", file=sys.stderr)
        return 1
    print(f"Wiki gerada: {total} páginas em {args.destino}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
