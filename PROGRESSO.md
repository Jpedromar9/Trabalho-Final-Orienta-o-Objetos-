# Progresso

## 28/11/2026 — Inicialização

- Confirmado acesso de leitura e escrita na pasta TrabalhoFinalOO pelo teste com arquivo temporário.
- Identificados cinco PDFs e dois ZIPs em Fontes/. Consultado o enunciado e extraídos em memória os arquivos Python e TXT de aula e projeto aula (7 e 12 arquivos, respectivamente).
- Registrados requisitos, referências de aula, escolhas pendentes e uso de IA nos cinco documentos da raiz.

A inicialização documental foi concluída.

## 28/11/2026 — Etapas 01 e 02

- Etapa 01 concluída. Identidade da Tech Control e do Tech Library, história, equipe e posicionamento comercial registrados em DECISOES.md.
- Etapa 02 concluída. Requisitos, fontes, critérios de aceitação, escolhas aprovadas e pendências consolidados em REQUISITOS.md e DECISOES.md.
- Conferência documental dos exemplos de aula e da política de IA concluída. Critérios de aceitação serão executados quando houver implementação.

## 28/11/2026 — Etapa 03 concluída

| Situação | Caminhos relativos a Biblioteca/ |
|---|---|
| Existentes, vazios | main.py, model/Usuario.py, model/Cliente.py, model/Bibliotecario.py, model/Livro.py, model/Emprestimo.py, model/Biblioteca.py e tests/test_biblioteca.py |
| Futuros | usuarios.txt, livros.txt, emprestimos.txt, renovacoes.txt e requirements.txt |

Os três TXT de entrada aguardam localização dos exemplos oficiais e conferência do formato. renovacoes.txt será usado na persistência aprovada. requirements.txt será criado quando a Rich for incorporada após a validação do núcleo.

Para Git e GitHub, a pasta Biblioteca/ concentra o código e os testes. Quando o grupo autorizar, os três integrantes poderão trabalhar em branches por tarefa e revisar pull requests antes de integrar. Definir o conteúdo publicável antes do primeiro commit e manter USO_DE_IA.md fora do repositório e do pacote de entrega por padrão. A configuração do Git e a publicação ficam para depois.

## 28/11/2026 — Etapa 04 concluída

- Registrados em MODELAGEM.md os seis modelos, as assinaturas, o carregamento dos TXT, os fluxos e o UML preliminar.
- Documentada uma proposta de trabalho paralelo com responsabilidade por arquivo e cenários de integração. A divisão aguarda confirmação.
- Oito arquivos Python verificados vazios. A implementação, os TXT de dados, as dependências e a configuração do Git continuam pendentes.

## 28/11/2026 — Preparação para colaboração

- Divisão de responsabilidades aprovada e registrada em MODELAGEM.md. Contratos conferidos com o enunciado e os exemplos de aula.
- Criados README.md e .gitignore. Planejado o uso do repositório público já criado por João Pedro, com TrabalhoFinalOO como raiz local, branches individuais e revisão por pull request. A eventual mudança para privado será discutida pelo grupo.
- Git verificado. A vinculação ao remoto existente e a publicação aguardam autorização expressa. Os oito arquivos Python continuam vazios.

Na preparação para colaboração, a implementação ainda aguardava autorização expressa.

## 28/11/2026 — Integração com GitHub

- Git inicializado em TrabalhoFinalOO, com main como branch inicial e origin em https://github.com/Jpedromar9/Trabalho-Final-Orienta-o-Objetos-.
- A consulta às referências falhou na conexão de rede e o fetch recebeu acesso negado ao tentar abrir .git/FETCH_HEAD. O procedimento foi retomado manualmente no PowerShell.
- A lista local contém apenas os 15 caminhos autorizados para publicação. Fontes/ e USO_DE_IA.md foram confirmados como ignorados. Os oito arquivos Python estão vazios.

- Integração inicial concluída no PowerShell. O commit 345c738 preserva a base remota 6e845bf. As referências da main e das três branches individuais foram registradas em origin.

## 28/11/2026 — Desenvolvimento paralelo de João Gabriel

| Etapas | Entrega desta frente | Validação ou dependência |
|---|---|---|
| 10, 12 e 13 | Classe Biblioteca, leitura e agrupamento de TXT em objetos. | Validados isoladamente, inclusive registros inválidos, duplicatas e carga incompleta. |
| 11 | Contrato provisório dos TXT aplicado à leitura e à persistência. | Dados de teste usados apenas em diretório descartável. TXT definitivos aguardam os exemplos oficiais. |
| 14 e 15 | Coordenação do login com entrar() e contratos disponíveis para ambos os menus. | Delegação e perfis verificados com objetos simulados. A interação e os menus são de João Pedro. |
| 16 | Consulta de livros e de empréstimos com permissões por perfil e instância. | Ordenação, associação por identidade e restrições verificadas isoladamente. A saída no console depende dos menus e das representações de Livro e Emprestimo. |
| 17 | Renovação autorizada e gravação de renovacoes.txt antes de atualizar a memória. | Verificados bloqueios, recarga, preservação de outros contadores e falha simulada de substituição com memória e arquivo intactos. |
| 18 | textoSobre() centraliza a identidade, a história e as funções aprovadas. | Texto conferido. A opção de menu é da frente de João Pedro. |
| 19 | Tratamento de arquivos, linhas inválidas e recusas de consulta e renovação. | Compilação e assinaturas verificadas, além das checagens isoladas. Revisão ponta a ponta pendente. |

A implementação usa UTF-8 e também aceita o marcador BOM na leitura. Mantém a data no formato DD/MM/AAAA e a senha como texto, com preservação de valores como 001. Os contratos públicos de MODELAGEM.md foram mantidos.

### Cenários para a suíte de integração do Otávio

- Inicializar com os três TXT obrigatórios, sem renovacoes.txt. Cobrir arquivo obrigatório ausente, UTF-8 inválido e recarga após falha sem estado parcial.
- Carregar linhas válidas intercaladas com campos incorretos, tipos desconhecidos, códigos e logins duplicados, referências inexistentes e datas inválidas. Verificar mensagens com arquivo, linha e motivo.
- Agrupar pelo código do empréstimo, reutilizar os objetos carregados, rejeitar titular ou data divergente, livro repetido e quarto livro. Conferir que o registro válido anterior é preservado.
- Confirmar login válido e inválido, despacho do menu de cada perfil, consulta restrita ao cliente e consulta geral do bibliotecário. Recusar instâncias não registradas, renovação de empréstimo alheio e códigos inexistentes.
- Conferir prazo, multa no vencimento e depois dele, duas renovações, bloqueio da terceira e do atraso. Verificar nova execução, preservação de emprestimos.txt, restauração dos demais contadores e falha de escrita sem alteração de memória ou disco.
- Conferir Sobre, saída do programa e diagnóstico de opção inválida nos menus.

A frente de João Gabriel foi publicada em dev/joao-gabriel no commit bbc7f6e.

## 28/11/2026 — Etapa 11 concluída

- João Gabriel informou que, verbalmente, o professor orientou o grupo a produzir os próprios TXT conforme a metodologia de aula e a usar orientação a objetos. A decisão registra essa orientação como relato e mantém a estrutura escrita no enunciado.
- Criados usuarios.txt (10 clientes e 2 bibliotecários), livros.txt (30 obras), emprestimos.txt (15 empréstimos em 30 linhas) e renovacoes.txt (vazio). Dados demonstrativos em UTF-8, sem cabeçalho, com ponto e vírgula, códigos inteiros e datas DD/MM/AAAA.
- Validação independente confirmou quantidades, campos, unicidade, acentos, datas, perfis, integridade e limites de agrupamento. Biblioteca.py carregou a base sem avisos, com classes simuladas em memória. O teste confirmou 15 empréstimos na consulta geral e a preservação do zero inicial de uma senha.
- João Pedro informou que concluiu sua implementação. A implementação de Otávio e a validação integrada seguem pendentes. Cobrir restauração de contadores com dados temporários em testes automatizados e reconferir as datas da demonstração.
- Na revisão didática, avaliar yield, expressões regulares, uuid4(), Path, substituição por arquivo temporário e anotações de tipos mais avançadas. Priorizar clareza e aderência aos exemplos de aula, preservando requisitos e funcionamento.

## 29/11/2026 — Integração e revisão didática

- Integração local das três frentes na branch integracao. A frente de João Gabriel inclui bbc7f6e e d791965. A de João Pedro, 377b51d, entrou pelo merge f3c37b8. A de Otávio, 081fd0a, entrou pelo merge 6f9528e. Os merges ocorreram sem conflitos, segundo o integrante.
- João Gabriel informou aprovação dos 13 testes originais em Python 3.14.3 (0,109 s) e dos testes manuais de login, menus, acervo, consultas, prazos, multas, renovações, bloqueios, persistência, Sobre e encerramento. Após os testes, restaurou renovacoes.txt ao estado vazio.
- O diagnóstico apontou que uma renovação próxima ao limite de datetime podia ser gravada antes de falhar no cálculo do vencimento. A fórmula ficou centralizada em Emprestimo e agora é usada para validar o prazo inicial, a restauração de contadores e o candidato a renovação.
- A validação de formato usa strptime e comparação com DD/MM/AAAA. O leitor compartilhado reúne registros com append, e a consulta por cliente usa um for explícito. A lista mantém todos os registros do arquivo em memória durante a carga. Avisos de campos podem aparecer antes dos avisos de conteúdo.
- A gravação temporária, uuid4, Path.replace e finally preservam o arquivo anterior diante de falha de escrita e tratam a limpeza. Path também resolve os TXT a partir da pasta do programa. Assinaturas públicas, validações de identidade e coleções foram preservadas.
- Em Python 3.14.3, passaram oito testes de domínio executados diretamente e os 18 da suíte completa (13 originais e cinco regressões). Para a suíte completa, foi fornecido em memória um diretório descartável por teste de integração para lidar com a restrição de escrita do sandbox. As asserções foram executadas como estão no arquivo de testes. A carga demonstrativa também passou, com os quatro TXT intactos e renovacoes.txt vazio.

## 29/11/2026 — Inovação visual no console

- Base 15e924b na branch integracao. João Gabriel informou que a versão anterior passou em 18 testes diretamente no PowerShell com Python 3.14.3, em 0,128 s.
- Rich aplicado ao login, aos menus, à tabela do acervo, aos painéis de empréstimos e Sobre e às mensagens de renovação. Interface concentra a apresentação. Autenticação, autorização, cálculos e persistência continuam nas classes originais.
- A instalação independente pelo pip ficou bloqueada nesta sessão. A validação usou Rich 14.2.0 embutido no pip 25.3 do Python 3.14.3, somente em memória, e diretórios descartáveis para a suíte. Os 18 testes passaram sem alterações. As verificações complementares passaram em larguras de 24, 36, 42, 60 e 96 colunas, com acentos, textos longos e saída sem escapes em captura.
- Verificados login válido e inválido, menus dos perfis, acervo e empréstimos, Sobre, cliente sem empréstimos e mensagens de erro e sucesso em uma renovação feita em cópia temporária. Os quatro TXT demonstrativos ficaram intactos. A instalação independente e a conferência visual direta no terminal do grupo ficam pendentes.

## 29/11/2026 — Refinamento visual do console

- João Gabriel informou a instalação independente de Rich 14.2.0 via requirements.txt e o resultado de 18 testes aprovados em 0,123 s, diretamente no PowerShell. Na primeira interface, conferiu visualmente identificação e login, menu do cliente, empréstimos, acervo e Sobre.
- Interface.py passou a limitar larguras a 56 colunas no login, 60 no menu, 80 nos empréstimos, 88 no Sobre e 100 no acervo. O refinamento retirou fundos forçados, deu destaque aos cabeçalhos e números, separou história e equipe e acrescentou os estados Atrasado, Vence hoje e Em dia.
- Na versão refinada, a execução direta da suíte neste ambiente foi bloqueada pela permissão da pasta temporária padrão. Os mesmos 18 testes passaram com Rich 14.2.0 instalado e pastas descartáveis fornecidas em memória. A captura validou os limites, os textos completos, as cores e a ausência de escapes ANSI com cores desativadas em 24, 36, 42, 60, 96, 120 e 180 colunas. Os TXT demonstrativos mantiveram os mesmos hashes e renovacoes.txt permaneceu vazio.
