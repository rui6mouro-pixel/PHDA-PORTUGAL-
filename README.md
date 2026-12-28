# PHDA Portugal

Sítio público de informação, livros de Rui P. Ribeiro e acesso ao Projeto Âncora.

## Estrutura

- `index.html`: página inicial e catálogo informativo, sem processamento de encomendas.
- `assets/site.css`: estilos da página inicial.
- `ancora/`: sete páginas de leitura pública do Projeto Âncora e respetiva folha de estilos.
- `scripts/check_site.py`: verificação local de ficheiros, ligações internas, títulos, idioma e limites do catálogo.

## Desenvolvimento

Não requer Node.js, serviços externos nem chaves de API.

```sh
python3 -m http.server 8000
python3 scripts/check_site.py
```

Abre `http://localhost:8000/`. As ligações a vendedores são externas; confirma-as antes de alterar as referências bibliográficas.

## Segurança e publicação

O antigo protótipo React gerava referências Multibanco e confirmações sem uma integração verificada de pagamentos. O catálogo atual não recolhe dados nem simula encomendas ou adesões. A versão anterior permanece no histórico Git.

Antes de implementar uma loja, é necessário validar o vendedor, as condições comerciais, os preços, os dados legais, a política de privacidade, o serviço real de pagamento, a confirmação pelo fornecedor e o fluxo de entrega. Não incluir chaves privadas no Git.

As páginas de saúde mental têm fins educativos. Qualquer alteração às afirmações clínicas, jurídicas ou bibliográficas exige comparação com os documentos de origem e revisão das fontes. A atualização editorial do Projeto Âncora é tratada separadamente no PR n.º 2. O kit operacional bilingue (plano de crise, verificador de processos, fontes e adaptação por país) encontra-se numa [proposta em revisão](https://github.com/rui6mouro-pixel/projeto--ncora-leges-artis/pull/1) do repositório dedicado. Não duplicar os instrumentos neste sítio; manter aqui apenas a leitura editorial e as ligações ao repositório Âncora.

## Manutenção

Executar o verificador antes de cada publicação. Confirmar também a experiência em telemóvel, teclado, leitores de ecrã e as páginas de compra externas; os testes locais não certificam conformidade WCAG.
