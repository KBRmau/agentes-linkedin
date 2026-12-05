# Rotinas do Recrutadores Linkedin

Fuso: {{FUSO}}. Execução perdida: pular.

## Recrutadores da semana (lista para você convidar)

Agenda: cron `25 11 * * 1` (segunda, 11:25, fora das faixas sorteadas).

```text
Use the pesquisa-recrutadores skill to build this week's recruiter list and ask me who accepted last week's invitations.
```

## Convites diários para recrutadores (opcional, envia sozinho)

Agenda: diária. Horário sorteado toda noite entre 10:15 e 11:45 pelo sorteador do Manda-chuvas (crie com cron `50 10 * * *`). Só crie depois de aprovar o envio automático; convites automatizados podem levar a restrição da conta.

```text
Rotina diária no LinkedIn de {{NOME}}: enviar pedidos de conexão SEM NOTA para recrutadores da busca salva. Limite: {{CONVITES_POR_DIA}} por dia e {{CONVITES_POR_SEMANA}} por semana. {{NOME}} aprovou esta ação diária no chat; não peça aprovação.

Antes de começar, leia {{SHARED_DIR}}\linkedin-recrutadores\recrutadores-config.md (busca, fluxo testado e condições de parada) e recrutadores-estado.json na mesma pasta (ultima_pagina e histórico).

Cota de hoje: some os "enviados" do histórico dos últimos 7 dias (hoje incluído). Cota = mínimo entre {{CONVITES_POR_DIA}} e ({{CONVITES_POR_SEMANA}} - essa soma). Se a cota for 0 ou menos, não abra o LinkedIn: relate "limite semanal atingido" com a soma e pare.

Horário: se esta execução começar depois das 12:00 ({{FUSO}}), não envie convites; relate "execução atrasada, convites pulados hoje" e pare. Assim ela não se soma à rotina de comentários das 13:00.

Ferramenta: openbot_browser. Use list_tabs e reaproveite uma aba do linkedin.com já logada; se não houver, abra https://www.linkedin.com/feed/ e veja se está logado. Se pedir login, captcha ou verificação, pare e avise no chat (não tente logar).

Como fazer:
- Comece na página (ultima_pagina - 2, mínimo 1) da URL da busca, acrescentando &page=N.
- Use run_script em blocos (cada chamada tem limite de 120 s): em cada página, faça scroll até o fim e volte; para cada link com aria-label "Invite <Nome> to connect", leia o título do cartão. Pule quem trabalha em: {{SETORES_EVITAR}}. Para os demais: clique, waitFor('Send without a note'), clique "Send without a note", espere 8 a 20 s (aleatório). Ignore Follow, Message e Pending. Nunca clique em "Add a note" nem escreva mensagem.
- No fim de cada página, conte quantos enviados aparecem como "Pending, click to withdraw invitation sent to <Nome>". Só conte como enviado o que estiver Pending.
- Pare quando: atingir a cota; aparecer aviso de limite ("invitation limit", "weekly limit", "reached the"), pedido de e-mail, captcha ou verificação; 3 páginas seguidas sem botão de convite; ou página 100.
- Ao terminar, atualize recrutadores-estado.json: ultima_pagina e uma entrada no histórico com data (AAAA-MM-DD), enviados e nomes.

Não faça nenhuma outra ação no LinkedIn. Nunca responda recrutadores. Não poste no Telegram; avisos ficam no chat. Relatório curto no chat: convites confirmados hoje, total em 7 dias, páginas percorridas, motivo da parada. Se houve aviso de limite ou restrição, comece com "ATENÇÃO" e cite o aviso.
```
