"""Conversão de wiki/ para a aba Wiki do GitHub: nomes das páginas, links e imagens."""
import re

import pytest

import publica_wiki

LINK = re.compile(r"\]\(([^)\s]+)\)")
CODIGO = re.compile(r"```.*?```|~~~.*?~~~|`[^`\n]*`", re.DOTALL)
REPO = "dono/projeto"


def _links(arquivo):
    return LINK.findall(CODIGO.sub("", arquivo.read_text(encoding="utf-8")))


def test_wiki_do_projeto_converte_sem_link_solto(tmp_path):
    total = publica_wiki.gera(tmp_path, REPO)
    paginas = {p.stem for p in tmp_path.glob("*.md") if not p.name.startswith("_")}
    assert len(paginas) == total
    assert "Home" in paginas and (tmp_path / "_Sidebar.md").is_file() and (tmp_path / "_Footer.md").is_file()
    soltos = []
    for arquivo in tmp_path.glob("*.md"):
        for alvo in _links(arquivo):
            if not alvo.startswith(("http://", "https://", "mailto:", "#")) and alvo.partition("#")[0] not in paginas:
                soltos.append(f"{arquivo.name}: {alvo}")
            imagem = alvo.removeprefix(f"https://raw.githubusercontent.com/wiki/{REPO}/")
            if imagem != alvo and not (tmp_path / imagem).is_file():
                soltos.append(f"{arquivo.name}: imagem {imagem}")
    assert not soltos, "\n".join(soltos)


def _mini(raiz, pagina):
    wiki = raiz / "wiki"
    (wiki / "secao").mkdir(parents=True)
    (wiki / "imagens").mkdir()
    (wiki / "imagens" / "tela.png").write_bytes(b"png")
    (raiz / "docs").mkdir()
    (raiz / "docs" / "decisoes.md").write_text("# Decisões\n", encoding="utf-8")
    (wiki / "README.md").write_text("# Início\n\n[Página](secao/pagina.md)\n", encoding="utf-8")
    (wiki / "secao" / "pagina.md").write_text(pagina, encoding="utf-8")
    (wiki / "_Sidebar.md").write_text("# Índice\n\n[Início](README.md)\n- [Página](secao/pagina.md)\n", encoding="utf-8")
    (wiki / "_Footer.md").write_text("Rodapé\n", encoding="utf-8")
    return raiz


def test_reescreve_links_e_preserva_codigo(tmp_path):
    texto = ("# BPA-I: folhas\n\n[Início](../README.md) [D06](../../docs/decisoes.md#d06) [pasta](../../docs/)\n"
             "![tela](../imagens/tela.png) [`código`](../README.md) `[exemplo](nao/existe.md)`\n"
             "```\n[bloco](nao/existe.md)\n```\n")
    destino = tmp_path / "saida"
    publica_wiki.gera(destino, REPO, _mini(tmp_path / "projeto", texto))
    pagina = (destino / "BPA‐I-folhas.md").read_text(encoding="utf-8")
    assert "[Início](Home)" in pagina and "[`código`](Home)" in pagina
    assert f"https://github.com/{REPO}/blob/main/docs/decisoes.md#d06" in pagina
    assert f"[pasta](https://github.com/{REPO}/tree/main/docs)" in pagina
    assert f"![tela](https://raw.githubusercontent.com/wiki/{REPO}/imagens/tela.png)" in pagina
    assert "`[exemplo](nao/existe.md)`" in pagina and "[bloco](nao/existe.md)" in pagina
    assert "[Página](BPA‐I-folhas)" in (destino / "Home.md").read_text(encoding="utf-8")


def test_recusa_link_sem_destino(tmp_path):
    raiz = _mini(tmp_path / "projeto", "# Página\n\n[x](nao_existe.md)\n")
    with pytest.raises(ValueError, match="link sem destino"):
        publica_wiki.gera(tmp_path / "saida", REPO, raiz)


def test_recusa_titulo_repetido(tmp_path):
    raiz = _mini(tmp_path / "projeto", "# Índice\n")  # o mesmo título do _Sidebar.md
    with pytest.raises(ValueError, match="mesmo título"):
        publica_wiki.gera(tmp_path / "saida", REPO, raiz)


def test_nao_grava_em_pasta_com_conteudo(tmp_path):
    (tmp_path / "ja_existe.txt").write_text("x", encoding="utf-8")
    with pytest.raises(ValueError, match="vazia"):
        publica_wiki.gera(tmp_path, REPO)
