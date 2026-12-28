"""Gera a pasta docs para revisão antes de ativar o GitHub Pages."""
from html import escape
from pathlib import Path
import json
import re

base = Path(__file__).resolve().parent
arquivo = base / "dados.json"
if not arquivo.is_file():
    raise SystemExit("Aguardando dados.json com os dados públicos conferidos.")
dados = json.loads(arquivo.read_text(encoding="utf-8"))
pagina = (base / "src/modelo.html.in").read_text(encoding="utf-8")
campos = set(re.findall(r"@@([a-z_]+)@@", pagina))
if set(dados) != campos:
    raise SystemExit("Confira os campos de dados.json.")
for chave in campos:
    valor = dados[chave]
    if not isinstance(valor, str) or not valor.strip() or "@@" in valor:
        raise SystemExit(f"Confira o campo {chave}.")
    if chave in ("crm_pj", "crm_medico") and not re.fullmatch(r"[0-9]+", valor):
        raise SystemExit(f"Use apenas algarismos em {chave}.")
    if chave == "email" and not re.fullmatch(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", valor):
        raise SystemExit("Confira o e-mail.")
    pagina = pagina.replace("@@" + chave + "@@", escape(valor))
destino = base / "docs"
destino.mkdir(exist_ok=True)
(destino / "index.html").write_text(pagina, encoding="utf-8")
(destino / ".nojekyll").touch()
print("Página gerada localmente em docs/index.html. Revise antes de publicar.")
