---
name: Candidaturas no LinkedIn
description: Procedimento para buscar vagas remotas no LinkedIn pelo navegador
  do OpenBot, triar, candidatar-se (Easy Apply ou site externo aprovado) e
  registrar cada vaga no CSV com relatório. Use em rotinas de candidaturas
  automáticas.
---

## Procedimento

1. Antes de qualquer ação, leia fatos-curriculo.md, perfil-respostas.md e o registro candidaturas.csv. Carregue as regras fixas do AGENTS.md do workspace. Não aja sem elas.
2. Use list_tabs e reaproveite a aba do LinkedIn já logada no navegador do OpenBot. Se não houver, abra uma. Se aparecer login, captcha, checkpoint ou atividade incomum, pare, não digite senha nem código, e avise.
3. Monte a busca pela URL com estes parâmetros: palavras-chave do cargo, f_WT=2 (remoto), f_TPR=r86400 (últimas 24 horas) e geoId do país alvo ({{VAGAS_GEO_ID}}). Sem geoId, o LinkedIn usa o local do perfil e traz vagas que exigem morar em outro país.
4. Percorra todas as páginas. Num run_script, role a lista até o último cartão e leia os cartões pelo atributo componentkey que começa com job-card-component-ref- seguido do jobId. O innerText traz título, empresa, local, salário e o selo Easy Apply. Avance pelo botão Next ao lado dos números de página, pois a página pode ter outro Next.
5. Triagem pelo cartão, antes de abrir a vaga: descarte presencial e híbrida, tipos de contrato que o usuário não aceita, níveis e áreas fora do alvo, empresas e setores a evitar, e jobIds já registrados no CSV.
6. Para as vagas restantes, abra linkedin.com/jobs/view/<jobId>/ e leia o texto antes de "More jobs". "Easy Apply to this job" indica Easy Apply. "Apply on company website" indica externa. Confirme salário, tipo de contrato e exigências de residência ou autorização de trabalho.
7. Decida pelas regras do AGENTS.md. Se a regra não for clara, marque como decide, nunca como aplicada.
8. Easy Apply: uma vaga por vez. Preencha só com dados de fatos-curriculo.md e perfil-respostas.md. Se faltar uma resposta, feche sem enviar e registre a pergunta exata no motivo. Desmarque "Follow company" e revise a tela final antes de enviar. Registre como aplicada somente depois de ver "Application submitted".
9. Vaga externa: envie só se o usuário já aprovou aquele item. Para achar o link real, decodifique o parâmetro url de linkedin.com/safety/go/, em vez de seguir o redirecionamento. Preencha só se o formulário pedir dados que já estão no currículo ou no perfil de respostas, e anexe o PDF do currículo sem editá-lo. Pare sem enviar se pedir criar conta ou login, pretensão não cadastrada, carta, teste, pergunta aberta, captcha ou verificação de robô, e registre a pergunta exata. Não tente de novo essas vagas sem resposta do usuário.
10. Nunca crie conta em nenhum site. Se o site exigir conta (como portais Workday), a vaga fica para o usuário.
11. Quando o usuário responder uma pergunta nova, use a resposta naquela vaga e pergunte se pode salvar em perfil-respostas.md para as próximas. Uma resposta dada só para uma vaga (por exemplo, outra pretensão salarial) não muda o perfil.
12. Antes de escrever no CSV, faça um backup com a data da execução. Acrescente uma linha por vaga avaliada, com status (aplicada, decide, pulada ou erro) e motivo. Depois de gravar, confira o final do arquivo e a contagem de linhas.

## Pitfalls
- timeoutMs do openbot_browser deve ser no máximo 120000. Valor maior faz a chamada ser rejeitada. Loops longos de edição podem estourar o tempo mesmo assim: divida em chamadas menores e confira o estado depois de um timeout, porque as ações anteriores ficam feitas.
- Abas paradas são descarregadas e perdem o que foi preenchido. Termine cada formulário na mesma sequência de chamadas; se a aba recarregou, abra o formulário de novo e confira tudo, inclusive experiências já corrigidas.
- No Easy Apply, as experiências e a formação vêm do perfil do LinkedIn e podem estar diferentes do currículo. Corrija na própria candidatura pelos dados do currículo, sem apagar entradas. "Delete education" e "Delete experience" pedem confirmação ("Remove from your application?") e não mudam o perfil; use só quando o usuário pedir.
- Botões e campos do Easy Apply mudam de id a cada renderização. Leia os ids de novo antes de cada passo e marque o botão certo com um atributo antes de clicar. Clique em rádio pelo input (setChecked), não pelo label, que pode estar coberto.
- Na tela de revisão, procure o checkbox "Follow <empresa>" e desmarque antes de "Submit application".
- O sandbox do run_script não tem CSS.escape e evaluate deve receber texto, não função com argumentos.
- Não chame openbot.tool_search ou openbot.tool_describe por dentro de tool_call. Chame-as diretamente.
- Ao enviar mensagem a outro agente, o campo text é obrigatório. Sem ele, o envio falha.
- Uma empresa só recebe candidatura uma vez a cada 30 dias, e a vaga já registrada não volta para a lista.
- Aprovação vale só para a lista numerada exata que foi enviada. Se não houver certeza de qual lista o usuário aprovou, não aplique e pergunte.
- Respostas de aprovação chegam pelo Manda-chuvas Linkedin. Envie a lista exata e a consequência de aprovar ou recusar por ele, sem postar diretamente em canais de notificação.

## Como o usuário quer o resultado
No relatório do chat, nesta ordem:
- "Apliquei em N vagas": empresa, cargo, salário mensal em USD e link de cada uma.
- "Precisam de você": lista numerada com empresa, cargo, salário como aparece, link e motivo. Diga que o usuário pode responder "aplica 1, 3" ou "pula 2".
- Uma linha com o total de puladas por motivo.
- Erros e bloqueios, se houver.

## Como checar
- Só diga "aplicada" se a tela de sucesso foi vista.
- O CSV tem uma linha nova por vaga avaliada, com status e motivo preenchidos.
- Nenhuma vaga externa foi enviada sem aprovação do usuário, e nenhuma conta foi criada.
