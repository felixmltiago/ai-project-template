# AI Project Template

Um espaço de trabalho para começar um projeto e retomá-lo com Codex ou Claude Code.

## Primeiro arranque

1. Escolhe **Use this template → Create a new repository**. Confirma a visibilidade antes de criar a cópia.
2. Preenche [PROJECT.md](docs/PROJECT.md) ou começa com o pedido abaixo.
3. Guarda material privado em local/ e partilha apenas o que reviste e pretendes versionar.

> Lê AGENTS.md. Ajuda-me a definir o objetivo, as restrições e um primeiro resultado útil. Pergunta só o que faltar para começar. Atualiza docs/PROJECT.md e propõe o primeiro passo.

## Onde guardar cada coisa

| Local | Conteúdo |
| --- | --- |
| [docs/PROJECT.md](docs/PROJECT.md) | Objetivo, preferências e critérios de sucesso |
| [docs/HANDOFF.md](docs/HANDOFF.md) | Estado atual e próxima ação |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Escolhas importantes e respetivos motivos |
| [references/](references/) | Fontes revistas e autorizadas para o repositório |
| [prompts/](prompts/) | Pedidos reutilizáveis |
| work/ | Rascunhos locais |
| outputs/ | Resultados locais |
| local/ | Dados privados locais |

Cria as pastas locais quando forem necessárias. O Git ignora-as por defeito. O ficheiro .gitignore não cifra dados nem impede que um assistente leia ficheiros. Revê os conteúdos antes de os partilhares.

## Retomar com outro assistente

> Lê AGENTS.md, confirma o estado atual e continua a partir do próximo passo em docs/HANDOFF.md. Indica o que mudou e como verificaste o resultado.

Edita as regras comuns em [AGENTS.md](AGENTS.md). O [CLAUDE.md](CLAUDE.md) importa esse ficheiro. Se usares uma conversa sem acesso ao repositório, fornece apenas as instruções e o contexto que sejam necessários e seguros para partilhar.

A configuração de APIs em .env.example é opcional. A base não exige instalação de dependências.
