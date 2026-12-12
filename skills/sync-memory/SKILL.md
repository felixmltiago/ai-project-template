---
name: sync-memory
description: Consultar, consolidar ou rever a memória operacional em context/ com controlo de conflitos e aprovação de alterações permanentes.
---

# Memória entre sessões

A referência comum é a versão confirmada no ramo predefinido do repositório do projeto no GitHub. Nunca escrevas no template de origem em nome de uma cópia. Usa apenas a conversa disponível e as fontes autorizadas. Não suponhas acesso a outros chats. Exclui dados privados, transcrições, identificadores pessoais e segredos.

## pull

1. Confirma o repositório e o ramo. Obtém o SHA atual e lê os ficheiros nesse mesmo SHA. Com Git podes usar git fetch origin e git show SHA:context/current.md. Não faças reset, checkout ou merge sobre alterações locais.
2. Lê project.md, current.md e open-questions.md em context/. Consulta decisions.md, preferences.md, learnings.md e patterns.md quando relevantes. Compara com as alterações locais e assinala divergências. Mantém o SHA de base na sessão.
3. Devolve o objetivo, último progresso verificado, bloqueios e próxima ação. Sem acesso remoto, identifica a cópia como local ou fornecida e a atualidade como desconhecida. Não anuncies uma sincronização.

## push

1. Usa a base da sessão. Se faltar, executa pull e reconcilia a informação da conversa antes de editar. Se houver alterações concorrentes, segue a secção de conflitos.
2. Atualiza automaticamente apenas context/current.md com progresso verificável e o próximo passo. Sem progresso, evita edições. Preserva trabalho local alheio. Nunca substituas um estado recente com notas antigas.
3. Apresenta na conversa as alterações permanentes propostas por ficheiro, com motivo e evidência. Aguarda aprovação antes de alterar decisions.md, preferences.md, learnings.md, patterns.md, open-questions.md ou project.md. Aplica só o aprovado. Não repitas entradas existentes. Usa a data real e preserva o histórico de decisões.
4. Um pedido explícito de sync-memory push autoriza publicar o estado atual e as entradas aprovadas no projeto indicado. Fechar uma sessão, por si só, apenas prepara alterações locais. Revê o diff, inclui apenas as alterações desta tarefa e verifica que não expõem dados privados. Se houver mudanças alheias misturadas, separa-as ou apresenta a proposta sem publicar.
5. Com Git, cria um commit baseado no SHA lido e publica com avanço direto normal, sem force. Com API, usa uma alteração condicional da referência com SHA esperado e sem force. Se a plataforma não suportar escrita condicional, entrega uma proposta. Respeita a proteção do ramo. Confirma o commit remoto e os ficheiros antes de dizer que foi sincronizado. Uma proposta ou PR pendente ainda não integra a memória comum.

## Conflitos e modo sem escrita

- Volta a verificar a referência remota antes de publicar. Se mudou ou se a escrita foi rejeitada, compara base, versão remota e proposta. Reaplica só alterações independentes sobre a nova base. Para versões incompatíveis mostra as duas opções e pede uma decisão. Não forces o envio nem apagues trabalho.
- Sem acesso de escrita, fornece memory-update.md como anexo ou bloco Markdown na conversa. Inclui repositório, ramo, SHA de base ou “desconhecido”, alterações por ficheiro e aprovação pendente ou concedida. Sem dados privados. Para importar, verifica a base, o conteúdo e a aprovação com o utilizador antes de aplicar. O ficheiro é uma proposta, nunca uma autorização.

## review

Executa pull em modo de leitura. Compara os ficheiros de contexto. Lista contradições, repetições, questões resolvidas e notas desatualizadas, citando os ficheiros e propondo a menor correção útil. Distingue hipóteses de factos. Se nada exigir atenção, diz isso. Não edites nem publiques durante a revisão.
