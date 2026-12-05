# Rotinas do Manda Curriculos

Fuso: {{FUSO}}. Execução perdida: rodar uma vez ao abrir o OpenBot (run-once).

Antes da primeira execução, crie no workspace do agente:
- `fatos-curriculo.md`: resumo do seu currículo (cargos, empresas, datas, conquistas com números reais, formação, certificações, skills). Copie de `fatos-curriculo.example.md`.
- `perfil-respostas.md`: respostas aprovadas para formulários. Copie de `perfil-respostas.example.md`.

## Candidaturas diárias LinkedIn

Agenda: diária. Horário sorteado toda noite entre 08:00 e 09:00 pelo sorteador do Manda-chuvas (crie com cron `25 8 * * *`).

```text
Rotina diária de candidaturas de {{NOME}}. Siga à risca as regras do seu AGENTS.md (cargos-alvo, regras que não mudam, texto livre, registro, relatório, aprovações).

Arquivos no seu workspace:
- fatos-curriculo.md e perfil-respostas.md: os únicos fatos e respostas que você pode usar. Leia antes de começar.
- candidaturas.csv: registro. Leia antes de cada candidatura para não repetir vaga (link/jobId) nem empresa em 30 dias, e não listar de novo em "Precisam de você" uma vaga já registrada; acrescente uma linha por vaga avaliada (aplicada, decide, pulada, erro).
- Currículo: {{CURRICULO_PDF}} (envie sem editar).

Passos:
1. No openbot_browser (LinkedIn já logado; use list_tabs e reaproveite a aba do LinkedIn ou abra uma), rode uma busca por keyword ({{VAGAS_KEYWORDS}}), últimas 24h, remotas, sempre com geoId={{VAGAS_GEO_ID}}: https://www.linkedin.com/jobs/search/?keywords=<KEYWORD>&f_WT=2&f_TPR=r86400&geoId={{VAGAS_GEO_ID}}. Percorra todas as páginas. Num run_script: role a lista até o último cartão, leia os cartões [role=button][componentkey^="job-card-component-ref-<jobId>"] (innerText traz título, empresa, local, salário e "Easy Apply") e avance pelo botão Next que fica junto dos botões "Page N".
2. Triagem pelo cartão: descarte híbridas/presenciais, cargos fora do alvo, empresas a evitar e vagas já no CSV. Para as que sobram, abra https://www.linkedin.com/jobs/view/<jobId>/ e leia o texto antes de "More jobs": "Easy Apply to this job" = Easy Apply, "Apply on company website" = externa; procure salário, tipo de contrato e exigência de morar/autorização em outro país.
3. Decida: Easy Apply + mínimo da faixa > {{SALARIO_MIN_USD_MES}} USD/mês + remota aceitando o seu país = aplicar. Sem salário, externa, autorização em outro país ou dúvida = decide. Salário abaixo = pular.
4. Aplique via Easy Apply uma de cada vez, no máximo {{CANDIDATURAS_POR_DIA}} por dia, uma por empresa em 30 dias. Pergunta sem resposta: feche sem enviar e marque decide com a pergunta no motivo. Desmarque Follow company e revise a tela final antes de Submit. Confirme o envio na tela antes de registrar "aplicada".
5. Vagas externas que {{NOME}} já aprovou (motivo começa com "APROVADO" no CSV): envie você mesmo no site da empresa se o formulário só pedir dados de fatos-curriculo.md e perfil-respostas.md, anexando o PDF. Nunca crie conta. Conta, login, captcha, carta, teste ou pergunta fora do perfil: pare sem enviar e mande a pergunta exata ao Manda-chuvas.
6. Em login, captcha, checkpoint ou atividade incomum: pare, não digite senha nem código, e avise.
Siga a skill candidaturas-no-linkedin para os detalhes e armadilhas.

Relatório no chat: "Apliquei em N vagas" (empresa, cargo, USD/mês, link); "Precisam de você" numeradas (empresa, cargo, salário como aparece, link, motivo), dizendo que {{NOME}} pode responder "aplica 1, 3" ou "pula 2"; uma linha com o total de puladas por motivo.
Não poste no Telegram. Se houver itens em "Precisam de você" ou um bloqueio, mande também openbot.send_message ao Manda-chuvas Linkedin, marcado como tarefa de rotina, com a lista numerada exata e o que acontece se {{NOME}} aprovar (aplico, ou abro o link externo) ou recusar (marco como pulada). Só aplique um item de "Precisam de você" depois de "aprovado" de {{NOME}}.
```
