**Projeto de Web Scraping – Extração Automatizada de Dados de Contato**

Desenvolvimento de uma aplicação em Python para realizar a extração automatizada de informações de contato, especialmente números de telefone, a partir de páginas web.

O projeto utiliza as bibliotecas Requests e BeautifulSoup para realizar requisições HTTP, obter o conteúdo HTML das páginas e realizar a limpeza e preparação dos dados extraídos.

Como diferencial, integra a API da OpenAI para utilizar inteligência artificial na identificação e extração dos números de telefone presentes no conteúdo dos sites, considerando também informações disponíveis em links e parâmetros HTML, como referências a números de WhatsApp e telefones comerciais.

A aplicação recebe uma lista de URLs por meio de um arquivo `sites.txt`, processa cada endereço individualmente, identifica possíveis informações de contato e exporta os resultados para um arquivo CSV (`resultado_telefones.csv`).

**Tecnologias utilizadas:**
- Python
- Requests
- BeautifulSoup
- OpenAI API
- HTML Parsing
- Web Scraping
- CSV

**Objetivo:** desenvolver uma solução de automação para coleta e estruturação de dados públicos disponíveis na web, explorando a integração entre técnicas tradicionais de Web Scraping e inteligência artificial.
