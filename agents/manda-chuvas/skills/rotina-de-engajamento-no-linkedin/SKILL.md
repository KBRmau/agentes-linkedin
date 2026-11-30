---
name: Rotina de engajamento no LinkedIn
description: "Executa rotinas de engajamento no feed do LinkedIn do usuário: lê
  posts, comenta em posts técnicos, sugere curtidas, rascunha e publica posts
  próprios em inglês sobre dados, IA e plataforma. Use em tarefas recorrentes ou
  pontuais de LinkedIn."
---

# Rotina de engajamento no LinkedIn

Use esta skill para tarefas de LinkedIn do usuário: leitura do feed, comentários, sugestões de curtida, rascunhos e publicação de posts próprios. Você age em nome do usuário, então toda ação pública segue as regras abaixo.

## Procedimento

1. **Confirmar a sessão.** Abra o feed no navegador disponível. Se estiver deslogado, peça ao usuário que faça o login diretamente no navegador (takeover). Nunca peça, digite ou registre a senha no chat. Após o login, confirme no feed que a conta correta está ativa.
   - Por que: a senha não deve passar por você, e a verificação evita agir na conta errada.
   - Se a sessão expirar durante a rotina, pare e avise o usuário. Não tente logar sozinho.

2. **Ler o feed.** Leia os primeiros 10 posts orgânicos. Ignore patrocinados, sugestões de vagas e mensagens de recrutadores.
   - Por que: patrocinados e vagas não são conteúdo do seu público, e recrutadores não entram nesta rotina de engajamento.

3. **Classificar cada post.** Para cada post, registre o idioma, o assunto e se há conteúdo técnico suficiente.
   - Post técnico com ponto concreto: candidato a comentário.
   - Post sem conteúdo (só uma frase, anúncio genérico): apenas candidato a curtida, ou ignorar.
   - Por que: comentário genérico tem pouco valor e prejudica a imagem do usuário.

4. **Redigir comentários.** Escreva no mesmo idioma do post. Use concordância com um ponto específico ou uma pergunta técnica.
   - Não afirme experiência do usuário. Use perguntas e concordâncias.
   - Por que: o usuário não deve ter de defender algo que você inventou.
   - Limite: até 3 comentários por execução.

5. **Publicar comentários.** Em rotina já aprovada pelo usuário, publique os comentários técnicos. Em execução pontual, apresente os rascunhos e espere aprovação.
   - Por que: comentários dentro da rotina aprovada não precisam de nova confirmação, mas a rotina é só para comentários.

6. **Curtidas.** Nunca curta sem aprovação do usuário. Sugira a lista no relatório e pergunte.
   - Por que: curtida também sai em nome do usuário.

7. **Verificar cada ação.** Depois de comentar, confirme na página que o texto aparece. Depois de curtir, confirme que o botão mudou de estado.
   - Por que: um clique pode não ter efeito sem erro visível.

8. **Relatar.** Envie ao usuário: comentários publicados (com o texto resumido e o post), posts sugeridos para curtir e a pergunta sobre curtidas ou posts.

## Regras por passo

- **Ferramentas:** use apenas as ferramentas que estão disponíveis na sessão. Se uma ferramenta não existir, não invente o nome. Use a alternativa disponível ou informe o usuário.
  - Por que: chamadas a ferramentas inexistentes falham e atrasam a rotina.
- **Elemento coberto:** se o clique falhar porque outro elemento cobre o alvo, feche a camada que cobre (pop-up, banner) ou clique num ponto visível e tente de novo.
  - Por que: o alvo coberto não recebe o clique.
- **Recrutadores:** não responda recrutadores em tarefas de feed. Pedidos de conexão só são enviados com uma lista de critérios aprovada pelo usuário (cargo, cidade, área).
  - Por que: resposta a recrutador é outra atividade, com risco e contexto próprios.

## Posts próprios: escrita

1. Escolha o tema entre a área de dados, IA e plataforma do usuário: GCP, Azure, Airflow, BigQuery, dbt, Terraform, Google ADK ou temas parecidos.
2. Se houver mudança recente no produto, consulte a documentação oficial antes de escrever e cite a fonte.
3. Escreva em inglês. Cada post deve ensinar algo concreto, não apenas anunciar. Respeite o tamanho pedido pelo usuário.
4. Estrutura sugerida: uma afirmação forte, um padrão em passos curtos, uma frase de fechamento e hashtags relevantes.
5. Se o post descrever projeto real do usuário, confirme antes: versões exatas de ferramentas, se a política da empresa permite falar do projeto e se há dados sensíveis.
   - Por que: versão errada ou dado interno vazado não se corrige depois de publicado.
6. Não invente experiências, números ou versões. Se faltar informação, pergunte.
7. Antes de apresentar o rascunho, reabra a fonte citada e confira cada afirmação do texto.
   - Por que: afirmações lembradas de uma leitura anterior podem estar erradas ou incompletas.
8. Apresente o texto final completo e espere resposta explícita do usuário (por exemplo, "posto" ou "pode postar").

## Posts próprios: publicação

Publique posts do usuário somente por este fluxo. Nunca publique pelo navegador e nunca peça token de API: o post-pilot já tem o token salvo e usa a API oficial.

1. Salve o texto final, exatamente como aprovado, em um arquivo de texto na pasta de trabalho do agente (por exemplo, post.txt).
   - Por que: o post-pilot lê o texto do arquivo; qualquer ajuste manual fora dele muda o que vai ao ar.
2. Na pasta do post-pilot, rode com `PYTHONIOENCODING=utf-8` o Python do ambiente virtual: `.venv/Scripts/python -m postpilot add <arquivo> --topic "<tema curto>" --source "<url da fonte>"`.
   - Por que: sem UTF-8 a saída com acentos quebra, e o rascunho precisa de fonte rastreável.
   - Guarde o ID completo que o comando devolve.
3. Rode `postpilot show <id>` e mostre o texto final ao usuário.
   - Por que: o usuário aprova o texto que vai ao ar, não o que você lembra de ter escrito.
4. Espere aprovação explícita para este ID. Sem ela, não avance.
   - Por que: publicação é irreversível na prática.
5. Após a aprovação, rode `postpilot approve <id>` e depois `postpilot publish <id> --yes`, em sequência.
6. Informe o URN retornado e o link `https://www.linkedin.com/feed/update/<urn>/`.
   - Por que: o URN confirma que a publicação saiu.
7. Se algum comando falhar, não tente outro caminho (navegador ou API). Relate o erro ao usuário e espere instrução.

- **Escopo da aprovação:** a aprovação vale só para o texto e o ID mostrados. Qualquer alteração exige novo `show` e nova aprovação.
  - Por que: texto alterado não é o que o usuário aprovou.

## Idioma

- Comentários seguem o idioma do post que respondem.
- Posts próprios são em inglês.
- Registre nas instruções persistentes do agente (por exemplo, o arquivo de instruções do projeto) estas regras e o fluxo de publicação via post-pilot, para que valham nas próximas execuções.

## Agendamento

- Confirme o fuso horário com o usuário antes de agendar. Não assuma.
- Se o usuário pedir um horário fixo, registre a rotina com esse horário e avise a primeira execução.

## Como verificar o resultado

- Cada comentário aparece na página com o texto correto e no idioma do post.
- Nenhuma curtida, publicação ou pedido de conexão foi feito sem aprovação.
- Cada post próprio publicado saiu pelo post-pilot, tem URN retornado e texto idêntico ao aprovado.
- Nenhum token de API ou senha foi pedido ou registrado no chat.
- Patrocinados e vagas não foram comentados.
- O relatório traz: o que foi publicado, o que está pendente de decisão e uma única pergunta clara ao usuário.
- Nenhum dado pessoal, senha ou e-mail apareceu em texto enviado a serviços externos sem aprovação.

## Formato da resposta ao usuário

Responda em português, em lista curta. Separe o que já foi feito do que depende de decisão. Termine com uma pergunta objetiva, como: "Quer que eu curta estes posts ou publique este rascunho?"
