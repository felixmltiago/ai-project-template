# AI Project Template

Um segundo cérebro em Markdown para trabalhar com Codex e Claude Code. A memória acompanha o projeto quando mudas de assistente.

## Começar

1. Seleciona **Use this template → Create a new repository** e confirma a visibilidade.
2. Abre a raiz da cópia no assistente e experimenta o pedido abaixo.

> Executa commands/start.md. Quero obter [resultado] até [data]. Ajuda-me a definir como verificar se ficou pronto.

3. Para rever um resultado, pede «Executa commands/review.md sobre [ficheiro]».
4. Antes de mudar de assistente, pede «Executa commands/close.md». Guarda e sincroniza as alterações se mudares de máquina. Retoma com «Executa commands/start.md».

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
