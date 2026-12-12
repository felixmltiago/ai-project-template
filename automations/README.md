# Automações opcionais

Estes ficheiros são modelos de instruções. O agendamento é feito na plataforma escolhida. Não há tarefas ativas por defeito.

## Configurar

1. Escolhe uma rotina útil, o horário e o fuso horário. Usa o calendário local para delimitar cada período.
2. Identifica a fonte autorizada, o resultado esperado, o destinatário e a condição de paragem. Mantém identificadores privados e credenciais fora do Git.
3. Escolhe cloud apenas se a tarefa conseguir consultar as fontes necessárias nesse ambiente. Para pastas locais, confirma que o dispositivo e a aplicação estarão disponíveis.
4. Faz um ensaio só de leitura com dados autorizados. Se não houver acesso, explica o bloqueio. Não substituas dados em falta por estimativas.
5. Mostra o texto, a frequência, o destino e as permissões ao utilizador. Obtém aprovação específica para ativar a rotina. Procura uma tarefa equivalente antes de a criar.
6. Confirma na plataforma o estado e a próxima execução. Explica como pausar ou cancelar. Se não conseguires verificar, indica que a ativação está por confirmar.

## Modelos

- [Diário](daily.md) para acompanhar alterações recentes.
- [Semanal](weekly.md) para rever progresso e definir prioridades.
- [Mensal](monthly.md) para avaliar tendências e decisões.

Por defeito, devolve o resumo ao próprio utilizador na plataforma. Não envies mensagens externas nem alteres as fontes. Para mudar o horário ou desativar uma tarefa existente, atualiza o agendamento na plataforma. Editar o Markdown por si só não muda uma tarefa já criada.
- [Revisão semanal da memória](memory-review.md) para detetar divergências sem fazer alterações. É independente do relatório semanal de progresso.
