# AI Project Template

Um segundo cérebro em Markdown para trabalhar com Codex e Claude Code. A memória acompanha o projeto quando mudas de assistente.

## Primeiro arranque

1. Usa **Use this template → Create a new repository** e clona a cópia.
2. Abre a raiz no Codex ou no Claude Code. Se o Claude pedir para importar AGENTS.md, revê e aceita a importação.
3. Envia o primeiro pedido, por exemplo «Quero organizar um projeto novo». O assistente segue [setup.md](commands/setup.md) e conduz a entrevista [grill-me](skills/grill-me/SKILL.md) por rondas. Se o assistente não carregar as instruções, pede «Lê AGENTS.md e executa commands/setup.md».
4. Confirma o resumo para guardar o âmbito e a próxima ação. Sem confirmação, a entrevista não grava respostas. Se interromperes, retoma na mesma conversa.

A entrevista é iniciada pelo assistente. Clonar não executa scripts. As [skills incluídas](skills/SOURCE.md) dispensam instalação global. O estado em context/project.md é do projeto. Se partilhares a configuração concluída num commit, os próximos clones retomam o trabalho. Para rever o âmbito, pede explicitamente «Reabre commands/setup.md».

Para rever uma entrega, pede «Executa commands/review.md sobre [ficheiro]». Antes de mudar de assistente, usa commands/close.md e sincroniza as alterações necessárias. Retoma com commands/start.md.

## O que fica em memória

| Ficheiro | Pergunta a que responde |
| --- | --- |
| [project.md](context/project.md) | Qual é o objetivo e quais são os limites? |
| [current.md](context/current.md) | Onde ficámos e o que se segue? |
| [decisions.md](context/decisions.md) | O que decidimos e porquê? |
| [patterns.md](context/patterns.md) | O que já funcionou várias vezes? |

## Como adaptar

- [AGENTS.md](AGENTS.md) reúne as regras comuns. [CLAUDE.md](CLAUDE.md) importa-as.
- [agents/](agents/) define perspetivas como planeamento e revisão.
- [commands/](commands/) contém pedidos curtos para iniciar, rever ou fechar uma sessão.
- [skills/](skills/) descreve procedimentos reutilizáveis. Cria outro quando uma tarefa repetida justificar passos e verificações próprios.
- [references/](references/) guarda fontes selecionadas.

Os comandos são pedidos em linguagem natural que apontam para ficheiros. Os papéis e procedimentos funcionam por leitura explícita, sem depender de atalhos nativos ou da instalação de extensões. Numa conversa sem acesso ao repositório, fornece apenas os ficheiros relevantes.

## Privacidade

Cria local/ para dados privados, work/ para rascunhos e outputs/ para entregáveis locais quando precisares. O Git ignora estas pastas por defeito. Isso não impede a leitura por ferramentas locais. Revê o que partilhas e versionas. O ficheiro .env.example é opcional para projetos que usem APIs.


## Armazenamento e entrada de ficheiros

O setup propõe a mesma estrutura em local/<repo>/ ou em AI Workspace/<repo>/ no Google Drive. Cada projeto tem a sua própria _inbox/, documents/, photos/, data/ e outputs/. O nome vem do repositório criado a partir do template.

- Para preparar ou voltar a verificar o destino, pede «Executa commands/storage.md».
- Coloca os ficheiros em _inbox/ e pede «Executa commands/inbox.md». Revê os movimentos propostos antes de os aprovar.

O processamento é a pedido. O Drive exige um conector autorizado com as operações necessárias. Os dados locais ficam fora do Git e não acompanham clones ou sessões cloud. Consulta [storage.md](context/storage.md).

## Automações opcionais

Durante a entrevista podes escolher um [resumo diário](automations/daily.md), uma [revisão semanal](automations/weekly.md) ou um [balanço mensal](automations/monthly.md). Também podes começar sem rotinas. Os horários são exemplos. A ativação exige configurar e confirmar cada tarefa na plataforma. Consulta o [guia de automações](automations/README.md).

## Usar o mesmo projeto em vários assistentes

Durante o primeiro arranque escolhe ChatGPT Projects, Claude Projects, ambos ou nenhum. Podes repetir [bootstrap-project](skills/bootstrap-project/SKILL.md) mais tarde. A skill prepara as instruções das plataformas escolhidas, project-summary.md e setup-guide.md em bootstrap/ ou como anexos. A pasta é ignorada pelo Git. Cria o Project na plataforma, coloca as instruções e anexa o resumo. A ligação ao GitHub depende dos acessos de cada sessão.

| Pedido | Resultado esperado |
| --- | --- |
| [sync-memory pull](skills/sync-memory/SKILL.md) | Consultar a memória mais recente disponível e identificar a sua origem |
| sync-memory push | Publicar progresso verificado e alterações aprovadas ou devolver uma proposta se faltar acesso |
| sync-memory review | Detetar conflitos e notas obsoletas sem editar |
| bootstrap-project | Gerar ou atualizar os materiais para as plataformas escolhidas |

O estado atual pode ser preparado automaticamente ao fechar a sessão. A memória permanente exige aprovação, incluindo [preferências](context/preferences.md), [aprendizagens](context/learnings.md) e [questões em aberto](context/open-questions.md). Antes de mudar de assistente, pede sync-memory push e verifica se o commit foi confirmado. Na nova sessão, pede sync-memory pull. Se receberes memory-update.md, entrega-o ao assistente com acesso ao repositório para comparar e rever antes de aplicar.

A [revisão semanal da memória](automations/memory-review.md) é opcional. Estes pedidos são instruções em linguagem natural para o assistente. Não há sincronização em segundo plano nem instalação automática de comandos nativos.
