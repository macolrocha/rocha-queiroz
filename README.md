# RQ Med • Rocha & Queiroz Sociedade Médica

A versão institucional é [docs/index.html](docs/index.html). A página contém a ilustração, as fontes com licenças e a marca Sonomavi. Não exige instalação ou processamento. Para testar, abra o arquivo no navegador. Revise a navegação, o contato e a seção de privacidade em telas estreitas e largas.

## Publicação

1. Em [Settings → Pages](https://github.com/macolrocha/rocha-queiroz/settings/pages), selecione **Deploy from a branch**, **main** e **/docs**. Salve.
2. Confirme **rqmed.com.br** em **Custom domain** antes de apontar o DNS. O arquivo [docs/CNAME](docs/CNAME) contém o domínio pretendido.
3. No Registro.br use quatro entradas A na raiz (nome vazio), uma por endereço. Para www use uma entrada CNAME.

| Tipo | Nome | Destino |
|---|---|---|
| A | raiz | 185.199.108.153 |
| A | raiz | 185.199.109.153 |
| A | raiz | 185.199.110.153 |
| A | raiz | 185.199.111.153 |
| CNAME | www | macolrocha.github.io. |

Preserve os MX, TXT e o CNAME de DKIM do iCloud. Confira as [instruções do GitHub](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site). Depois da emissão do certificado, ative **Enforce HTTPS** e teste os dois endereços em uma janela privada.

## Manutenção

O arquivo publicado é independente do modelo inicial. O gerador legado e seu modelo ficam disponíveis para consulta. Não substitua a página atual pela saída antiga. Mantenha documentos, credenciais e informações de pacientes fora do repositório público. Antes de divulgar serviços médicos, revise os requisitos cadastrais e de publicidade com o CRM. A página institucional apresenta a pesquisa sem oferta de atendimento.
