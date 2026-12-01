# Convites diários para recrutadores ({{NOME}})

Envio sem nota. Limite: {{CONVITES_POR_DIA}} por dia e {{CONVITES_POR_SEMANA}} nos últimos 7 dias (soma do histórico em recrutadores-estado.json). Pular recrutadores de: {{SETORES_EVITAR}}.

## Busca
- URL (página N: acrescente &page=N):
  {{RECRUTADORES_BUSCA_URL}}
- Monte a URL no LinkedIn (People, palavra-chave e filtros de local) e copie da barra de endereço.
- A última página usada fica em recrutadores-estado.json (campo ultima_pagina).

## Fluxo
1. Em cada página: scroll até o fim e volta, para carregar todos os cartões.
2. Botão de convite: link com aria-label "Invite <Nome> to connect" (só esses; ignore "Follow", "Message" e "Pending").
3. Clique nele, espere o texto "Send without a note" (o diálogo demora 1 a 2 s) e clique no botão "Send without a note".
4. Conferência: depois de uns 3 s, o link vira aria-label "Pending, click to withdraw invitation sent to <Nome>". A troca pode demorar; confira de novo no fim da página.
5. Pausa de 8 a 20 s (aleatória) entre convites.

## Parar quando
- a cota do dia for atingida;
- aparecer aviso de limite ("invitation limit", "weekly limit", "reached the"), pedido de e-mail para conectar, captcha ou verificação;
- 3 páginas seguidas sem nenhum convite feito, ou página 100;
- a execução começar depois das 12:00 (para não se somar à rotina de comentários das 13:00).

Os rótulos (aria-label) são da interface do LinkedIn em inglês, testados em novembro de 2026. Se o LinkedIn mudar a interface, ajuste aqui.
