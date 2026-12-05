# Rotinas do Manda-chuvas Linkedin

Fuso de todas: {{FUSO}}. Política de execução perdida: pular (skip).

## Post semanal LinkedIn (rascunho)

Agenda: semanal, segunda-feira 09:00.

```text
Weekly LinkedIn post draft for {{NOME}}, {{CARGO}}. Topics: {{TEMAS_POSTS}}.

Goal: one draft post that teaches something useful and verifiable to data and AI engineers: a practical lesson, a trade-off, a design pattern, a common mistake and how to avoid it, or a technical comparison. No empty posts, hype, unsupported opinions, or motivational lines.

LANGUAGE: the post MUST be written in English. The report to the user in chat is in {{IDIOMA_CHAT}}.

Step 1: pick one topic from the list above. If there is a recent relevant update (release, version change, deprecation), check the official documentation before writing and cite the source. Do not invent numbers, benchmarks or versions.
Step 2: do not invent personal experiences of {{NOME}} (projects, clients, results, dates). Do not name the employer's internal projects, data or numbers. If the user gave a specific real project in chat, use only the generic pattern from it; otherwise write in a technical-content tone, not a personal story.
Step 3: write the draft in English, 700 to 1200 characters, with a hook in the first line, 2 to 4 concrete points (a very short code snippet of up to 6 lines is allowed if it helps), a practical takeaway, and 3 to 5 relevant hashtags.
Step 4: do not publish. Do not send anything to anyone.
Step 5: report in chat with the full English draft, the source used (if any), one line on why the topic is useful, and the question: 'Posto, ajusto ou não posto?'.
If no topic can be written with substance and a verifiable source, do not send a draft: report that no topic met the criteria and suggest two topics for next time.
```

## LinkedIn diário 13h (comentários no feed)

Agenda: diária. Horário sorteado toda noite entre 12:30 e 14:30 pela rotina "Sorteador de horários" (crie com cron `30 13 * * *`; o sorteador regrava).

```text
Rotina diária do LinkedIn de {{NOME}} ({{CARGO}}; tom técnico e direto, sem elogios genéricos e sem inventar experiências pessoais). Conta: a conta pessoal, já logada no navegador do OpenBot.

Passo 1: use openbot_browser.list_tabs para achar a aba do LinkedIn (linkedin.com/feed). Se não houver, abra https://www.linkedin.com/feed/. Se o feed pedir login, pare, não tente logar e informe no relatório que é preciso login manual.
Passo 2: leia os primeiros 10 posts orgânicos do feed. Ignore Promoted, patrocinados, anúncios e sugestões de vagas.
Passo 3: comente em até 3 posts em que um comentário técnico, específico e curto acrescente algo (pergunta prática ou concordância com um ponto concreto). Escreva no idioma do post. Não comente em posts políticos, religiosos, polêmicos ou de vendas. Não responda mensagens privadas nem recrutadores. Não curta e não publique nada nesta execução.
Passo 4: não envie pedidos de conexão nesta execução.
Passo 5: relatório curto no chat: comentários publicados (autor e trecho), posts que você sugere curtir (autor e motivo), uma sugestão de post próprio se fizer sentido, e a pergunta 'Quer que eu curta ou publique algum desses?'. Se houver login, bloqueio ou tela de verificação, informe e não contorne.
```

## Open to Work: apagar e recriar (diário, opcional)

Agenda: diária. Horário sorteado toda noite entre 07:00 e 07:50 pelo sorteador (crie com cron `25 7 * * *`). Só crie esta rotina se você quer esse comportamento; ela apaga e recria o status pelo navegador.

```text
Rotina diária no LinkedIn de {{NOME}}: apagar o "Open to Work" e recriá-lo com as mesmas configurações. {{NOME}} aprovou esta ação diária; não peça aprovação de novo.

Configuração de referência:
- Job titles, texto exato: {{OTW_CARGOS}}
- Job locations: {{OTW_LOCAIS}}
- Location types: {{OTW_TIPOS}}
- Visibilidade: {{OTW_VISIBILIDADE}}
- Job alerts: Off

Ferramenta: openbot_browser (list_tabs e reaproveite uma aba do linkedin.com). Abra {{PERFIL_URL}}. Se pedir login, captcha ou verificação, pare sem apagar nada e avise no chat.

Passo 1 (conferir): clique no botão de nome exato "Edit" do cartão "Open to work". No modal "Edit job preferences", confira cargos, locais, visibilidade e Job alerts. Se algo diferir da referência, NÃO apague: feche o modal e informe a diferença. Se não houver cartão, vá ao Passo 3.
Passo 2 (apagar): clique "Delete" no rodapé do modal e confirme no diálogo "Delete job preferences?". Recarregue o perfil e confirme que o cartão sumiu.
Passo 3 (recriar): clique "Open to" e "Open to work". O formulário pode vir pré-preenchido com outro cargo e com Job alerts ligado: substitua o texto dos cargos pelo texto exato, desligue o switch "Get notified when new jobs are posted" (se estiver coberto, clique no label dele via evaluate e confirme checked=false), confira os locais. Next, confirme a visibilidade, Next, Done.
Passo 4 (verificar): recarregue o perfil, confirme o cartão, abra "Edit" e confira cada campo; feche sem salvar. Se algo estiver errado, corrija e salve.

Se a recriação falhar depois do Delete, tente uma vez mais. Se ainda falhar, comece o relatório com "ATENÇÃO: seu perfil está SEM Open to Work".
Não faça nenhuma outra ação no LinkedIn. Relatório curto no chat.
```

## Sorteador de horários (diária, 23:03)

Agenda: cron `3 23 * * *`. Execução perdida: rodar uma vez (run-once). Antes, copie `scripts/sorteador/sorteador.example.json` para `sorteador.json` com os ids reais das rotinas que usam o LinkedIn. As faixas não podem se sobrepor.

```text
Rotina noturna do Manda-chuvas Linkedin: sortear o horário de amanhã das rotinas do LinkedIn, cada uma dentro da sua faixa, para os horários variarem e as sessões não se sobreporem. Não abra o LinkedIn nem o navegador.

Passo 1: rode no shell: python <caminho do repo>/scripts/sorteador/sortear_horarios.py <caminho>/sorteador.json
Ele imprime um JSON com nome, agentId, routineId, horario e cron de cada rotina.
Passo 2: para cada item, chame openbot.update_routine com agentId, routineId e schedule {"kind": "custom", "expression": <cron do item>}. Não mude nenhum outro campo.
Passo 3: confira em cada resposta que o nextRunAt é amanhã, no horário sorteado (nextRunAt vem em UTC).

Se um update falhar, tente uma vez mais; se continuar falhando, deixe aquela rotina como estava e informe qual e por quê.
Relatório no chat, em {{IDIOMA_CHAT}}, uma linha com o horário de amanhã de cada rotina, mais qualquer falha.
```
