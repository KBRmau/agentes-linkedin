---
name: Open to Work no LinkedIn
description: Apaga e recria o Open to Work do perfil do LinkedIn com as
  configurações salvas, comparando tudo antes de apagar e conferindo cada campo
  após recriar. Use em rotinas que renovam esse status pelo navegador do
  OpenBot.
---

## Objetivo
Recriar o Open to Work do perfil com a mesma configuração salva, sem alterar nada além disso.

## Pré-requisitos
- Confirme que existe um arquivo de configuração salvo com cargos, locais, visibilidade e job alerts. Se não existir, pare e peça as configurações ao usuário. Não recrie a partir de suposições.
- A sessão do LinkedIn deve estar logada no navegador do OpenBot.

## Procedimento
1. Localize a aba do LinkedIn com openbot_browser.list_tabs. Se não houver, abra a página do perfil. Se o LinkedIn pedir login, verificação ou captcha, pare, não contorne e avise o usuário que é preciso fazer login manual.
2. Abra o editor do Open to Work e leia o valor atual de cada campo: cargos, locais, visibilidade e job alerts.
3. Compare cada campo com o arquivo salvo. Se houver qualquer diferença, não apague nada. Liste as diferenças ao usuário e pergunte qual valor vale. Motivo: a diferença pode ser uma mudança intencional, e apagar sem comparar a perde.
4. Apague o Open to Work atual pelo caminho de edição e confirme a exclusão.
5. Recrie pelo botão Open to e pela opção de procurar trabalho. Preencha os campos a partir do arquivo salvo.
   - Pitfall: o formulário de recriação pode vir com valores diferentes dos salvos. Cargo e job alerts já vieram trocados ou ligados. Corrija cada campo antes de salvar.
   - Se um campo exigido não estiver no arquivo, use o padrão do LinkedIn e registre isso no relatório.
6. Antes de salvar, confira cada campo contra o arquivo. Corrija o que estiver diferente.
7. Salve e recarregue a página do perfil. Confirme no cartão a visibilidade e os locais esperados.
   - Pitfall: o cartão pode mostrar o estado anterior antes do recarregamento. Só confirme depois de recarregar.

## Tratamento de falhas
- Se o clique abrir a caixa de comentário ou de mensagem por engano, não digite nada. Feche a caixa e confirme que nada foi enviado. Motivo: qualquer texto digitado pode ser publicado.
- Se o alvo estiver coberto por outra camada, feche a camada antes de clicar. Não clique em coordenadas cobertas.
- Se a exclusão ocorrer e a recriação falhar, tente recriar uma vez com a configuração salva. Se falhar de novo, avise o usuário de imediato, como alerta urgente, dizendo que o perfil ficou sem Open to Work. Motivo: esse é o estado que o usuário mais precisa saber.
- Nunca altere outros campos do perfil.
- Não curta, comente nem publique nada nesta rotina.

## Como o usuário quer o resultado
- Envie um resumo curto no chat em que o usuário está: estado final de cada campo, se houve diferença encontrada e se houve falha.
- Envie avisos no mesmo canal do chat. Não use outros canais, a menos que o usuário peça.
- Não peça aprovação para etapas já autorizadas pela rotina. Pergunte só quando houver diferença ou falha.

## Verificação
- Após recarregar, confirme: o cartão está visível e cada campo (cargos, locais, visibilidade e job alerts) bate com o arquivo salvo.
- Se algum campo não bater, corrija e repita a conferência após recarregar.
- Só relate sucesso depois dessa conferência.
