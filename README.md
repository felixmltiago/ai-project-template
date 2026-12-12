# AI Project Template

Base para trabalhar com Codex e Claude Code no mesmo projeto.

## Começar

1. No GitHub, escolhe **Use this template → Create a new repository**.
2. Substitui o título e preenche [o contexto do projeto](docs/PROJECT.md).
3. Abre a raiz no Codex ou no Claude Code. Se o Claude pedir autorização para importar AGENTS.md, revê o ficheiro e aceita a importação.
4. Experimenta este pedido em qualquer dos assistentes.

> Lê AGENTS.md e docs/PROJECT.md. Identifica o primeiro resultado verificável, propõe o teste mais simples e implementa uma primeira versão. Regista como a posso testar.

## Mudar de assistente

Mantém as regras comuns em [AGENTS.md](AGENTS.md). O [CLAUDE.md](CLAUDE.md) importa essas regras. Atualiza [HANDOFF.md](docs/HANDOFF.md) ao interromper uma tarefa. Numa nova sessão, pede ao assistente que confirme o estado do código antes de retomar.

## Se a aplicação usar modelos

Guarda apenas as variáveis necessárias num .env local. Usa .env.example como referência. Define o fornecedor e o modelo na configuração e testa com respostas simuladas antes de usar APIs pagas. Este template não instala SDKs nem exige chaves para começar.
