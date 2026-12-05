# agentes-linkedin

Seis agentes do OpenBot que cuidam de um perfil pessoal no LinkedIn: rascunham posts técnicos, sugerem o que comentar, preparam respostas a comentários, encontram recrutadores e se candidatam a vagas remotas. Toda ação pública passa pela sua aprovação, com duas exceções opcionais (convites sem nota e renovação do Open to Work), que você liga só se quiser.

| Agente | O que faz | Skills | Rotinas |
|---|---|---|---|
| Manda-chuvas Linkedin | Líder do canal: divide os pedidos, junta os resultados e leva as aprovações ao Telegram (opcional) | `rotina-de-engajamento-no-linkedin`, `open-to-work-no-linkedin` | rascunho semanal (seg 09:00), comentários no feed (diária 13:00), Open to Work (opcional) |
| Redator Linkedin | Rascunha posts em inglês e publica só depois do seu "pode publicar" | `rascunho-diario`, `publicar-aprovado` | rascunho semanal (seg 17:00) |
| Engajamento Linkedin | Lista de 5 a 8 posts para você curtir e comentar, com comentário sugerido | `lista-engajamento` | dias úteis 09:00 |
| Respostas Linkedin | Lê comentários nos seus posts, sugere respostas e digita as aprovadas | `responder-comentarios` | a cada 2 h, 9h às 21h |
| Recrutadores Linkedin | Lista semanal de recrutadores e, se você ligar, convites diários sem nota (padrão 8/dia, 50/semana) | `pesquisa-recrutadores` | seg 10:00; convites diários 10:00 (opcional) |
| Manda Curriculos | Busca vagas remotas das últimas 24h e se candidata via Easy Apply dentro das suas regras; vagas em site da empresa vão para você decidir e, depois do seu "aplica", ele mesmo envia se o formulário só pedir dados que já tem | `candidaturas-no-linkedin` | diária 08:00 (opcional) |

## Estrutura

```text
agents/<agente>/AGENTS.md          instruções do agente
agents/<agente>/skills/<skill>/    skills (SKILL.md)
agents/<agente>/routines.md        rotinas: nome, agenda e texto da instrução
canal.md                           instruções do canal "LinkedIn" com os 6 agentes
shared/linkedin-recrutadores/      config e estado dos convites a recrutadores
config/perfil.example.json         seus dados (nome, stack, fuso, caminhos)
scripts/render.py                  preenche os {{PLACEHOLDERS}} e gera build/
scripts/sorteador/                 sorteia todo dia o horário das rotinas que usam o LinkedIn, em faixas separadas
scripts/telegram/li_poll.py        leitor de aprovações do Telegram só para itens do LinkedIn (opcional)
```

## Requisitos

- OpenBot instalado, com o navegador do OpenBot logado na sua conta do LinkedIn.
- Python 3.10+ para o `render.py`.
- Para publicar posts: o post-pilot, um CLI em Python que publica pela API oficial do LinkedIn (comandos `add`, `show`, `approve`, `publish`, `trends`). Ele não faz parte deste repo. Sem ele, o Redator e o Manda-chuvas param no rascunho e você publica à mão.

## Instalação

1. Clone e gere os arquivos com seus dados:

   ```bash
   git clone https://github.com/<usuario>/agentes-linkedin.git
   cd agentes-linkedin
   cp config/perfil.example.json config/perfil.json   # edite com seus dados
   python scripts/render.py                           # gera build/
   ```

   `config/perfil.json` e `build/` estão no `.gitignore`.

2. No OpenBot, crie os 6 agentes com os nomes da tabela. Em cada um:
   - cole `build/agents/<agente>/AGENTS.md` nas Instruções do agente;
   - copie cada pasta de `build/agents/<agente>/skills/` para `.agents/skills/` e `.claude/skills/` na pasta de trabalho do agente (ou peça ao agente para registrar a skill);
   - crie as rotinas de `build/agents/<agente>/routines.md` com a mesma agenda, colando o bloco de texto como instrução.

3. Copie `build/shared/linkedin-recrutadores/` para a pasta Shared do OpenBot e renomeie `recrutadores-estado.example.json` para `recrutadores-estado.json`.

4. Crie um canal "LinkedIn" com os 6 agentes, Manda-chuvas como líder, e cole o texto de `build/canal.md` nas instruções.

5. Manda Curriculos: no workspace dele, crie `fatos-curriculo.md` e `perfil-respostas.md` a partir dos `.example.md` de `build/agents/manda-curriculos/`. O agente só usa esses fatos; o que faltar vai para você decidir.

6. Aprovações pelo Telegram (opcional): se você já tem um bot de aprovação no formato `tg_hitl.py` (comandos `ask`, `poll`, `close`, `notify`, com botões Aprovar, Editar e Recusar), preencha `TELEGRAM_SCRIPT` no perfil. O Manda-chuvas manda cada pedido com o status de todos os agentes e lê as respostas com `scripts/telegram/li_poll.py` (defina `TG_HITL_PATH`). Sem isso, tudo fica no chat do OpenBot.

Atalho: depois do passo 1, peça a um agente do OpenBot "siga o README de agentes-linkedin e instale os agentes a partir de build/". Ele consegue criar agentes, rotinas e o canal pelas ferramentas do OpenBot, pedindo sua confirmação.

## Cuidados

- Automatizar ações no LinkedIn pelo navegador vai contra o Contrato do Usuário do LinkedIn e pode levar a restrição da conta. Por isso quase tudo aqui é leitura e rascunho, e quem clica em curtir, comentar e responder é você. As rotinas que agem sozinhas (convites sem nota, Open to Work e candidaturas via Easy Apply) são opcionais e têm limites diários.
- Os seletores (textos de botões e `aria-label`) são da interface em inglês e foram testados em novembro de 2026. O LinkedIn muda a interface; ajuste quando uma rotina falhar.
- Os agentes nunca pedem senha nem token no chat. Login e verificação ficam com você no navegador.
- Os posts não inventam experiência, números ou projetos do seu empregador.
