---
name: bootstrap-project
description: Preparar instruções e contexto de arranque para ChatGPT Projects ou Claude Projects a partir do âmbito confirmado.
---

# Preparar um Project

1. Confirma que context/project.md está concluído e recupera as plataformas escolhidas no setup. Se não estiverem indicadas, pergunta se o utilizador quer ChatGPT, Claude, ambos ou nenhum. Se nenhum, termina sem criar ficheiros.
2. Usa o repositório da cópia, context/project.md, context/current.md, context/storage.md e apenas preferências aprovadas. Confirma o nome do repositório. Exclui dados pessoais, links privados, credenciais e transcrições.
3. Cria bootstrap/ na raiz da cópia, ignorada pelo Git. Numa sessão sem disco persistente, disponibiliza os resultados como anexos ou blocos Markdown separados. Preserva personalizações anteriores, mostrando diferenças antes de substituir.
4. Para cada plataforma escolhida usa o modelo correspondente em skills/bootstrap-project/templates/. Substitui {{repo}} pelo proprietário e nome da cópia, {{objetivo}} pelo objetivo confirmado e {{idioma}} pela língua preferida. Adapta as instruções aos limites confirmados. Não inventes integrações.
5. Cria também project-summary.md com objetivo, âmbito, exclusões, critérios, progresso, próxima ação e data da versão. Identifica o SHA se verificado ou indica “rascunho local”. Cria setup-guide.md com os passos de cada plataforma selecionada. Explica como criar o Project, colar as instruções, anexar o resumo, autorizar fontes disponíveis e testar a leitura. Indica se os dados estão em local ou Drive. Nunca assumes acesso ao disco do utilizador.
6. Verifica que não restam marcadores, que cada ficheiro só contém dados permitidos e que apenas as plataformas escolhidas foram geradas. Entrega os ficheiros e sugere testar “Qual é a próxima ação e qual foi a fonte?”. O resumo é uma fotografia datada. Atualiza-o após mudanças relevantes. Não cries contas, ligações nem agendamentos.
