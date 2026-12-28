# Rocha & Queiroz Sociedade Médica

Código-fonte do site institucional. Publicação pendente de revisão cadastral.

O modelo em `src/modelo.html.in` inclui a ilustração e as fontes Manrope e Newsreader, com suas licenças. Funciona sem bibliotecas externas, formulários ou análise de tráfego no navegador.

## Preparação

1. Confira o registro da empresa no CRM-MT e a identificação do diretor técnico. Confira também se há exigência de especialidade e RQE e, se houver, inclua esses dados no modelo antes de publicar.
2. Crie localmente `dados.json` na raiz com os campos de texto `crm_pj`, `diretor`, `crm_medico` e `email`. Use somente os algarismos dos registros de Mato Grosso. Inclua apenas dados autorizados para divulgação.
3. Execute `python3 gerar.py` e confira a página em `docs/index.html`. O script verifica o preenchimento e o formato. A conferência documental é manual.
4. Após a revisão, envie a pasta `docs` ao ramo `main` e configure o GitHub Pages para servir apenas essa pasta. Verifique o HTTPS, os links internos e o e-mail publicado.

O repositório é público. Não inclua documentos, credenciais ou dados de pacientes.
