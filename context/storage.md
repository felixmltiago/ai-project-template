---
storage: pending
status: pending
---

# Armazenamento

Escolhe local ou google-drive no primeiro arranque. Usa o nome do repositório, sem o proprietário nem o sufixo .git. Obtém o nome dos metadados do repositório ou do remoto origin sem imprimir URLs. Se não for possível, confirma o nome com o utilizador.

| Opção | Raiz |
| --- | --- |
| local | local/<repo>/ na raiz da cópia |
| google-drive | AI Workspace/<repo>/ no Drive autorizado |

Dentro da raiz usa _inbox/ para entradas, documents/ para documentos, photos/ para imagens, data/ para dados estruturados e outputs/ para resultados. Mantém no Git apenas a opção e o estado. Não registes nomes de ficheiros pessoais, identificadores, links privados ou credenciais.

## Preparação após aprovação

- Localmente, executa `python scripts/init_local.py NOME_DO_REPO` na raiz, substituindo o argumento. Sem Python, cria as mesmas pastas com as ferramentas locais. Só marca ready depois de verificar a estrutura. Se estiveres numa sessão cloud, explica que o disco da sessão não corresponde ao computador pessoal. Não cries uma cópia temporária como se fosse permanente.
- No Drive, confirma a conta e a raiz autorizadas. Verifica se o conector permite listar e criar pastas. Procura cada componente dentro do respetivo pai. Reutiliza pastas do mesmo projeto, cria só as que faltam e verifica o resultado. Perante duplicados, conflitos ou identidade incerta, pede a escolha da pasta. Não alteres a partilha.
- Atualiza storage com a opção escolhida e status com ready ou pending. Se o acesso faltar, indica o bloqueio e deixa a preparação pendente sem mudar de fornecedor. Retoma com commands/storage.md. O estado ready não garante acesso noutra sessão. Confirma sempre a raiz antes de operar.
