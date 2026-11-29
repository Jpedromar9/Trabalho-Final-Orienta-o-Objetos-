# Decisões e referências

## Etapa 01 — Empresa e produto

| Item | Definição aprovada |
|---|---|
| Empresa | Tech Control |
| Produto | Tech Library |
| Slogan | Tecnologia a serviço do conhecimento. |
| Identidade visual | Azul-marinho #0B1120, azul tecnológico #2563EB, ciano #06B6D4 e branco-gelo #F8FAFC. Estilo tecnológico, moderno, minimalista e profissional. |
| João Gabriel Coelho Guerson | Líder de projeto e desenvolvedor |
| João Pedro Marciano da Rocha | Analista de sistemas e desenvolvedor |
| Otávio da Silva Teixeira | Analista de qualidade e desenvolvedor |

A Tech Control nasceu da iniciativa de três estudantes de Engenharia de Software, com o objetivo de desenvolver soluções tecnológicas acessíveis, eficientes e intuitivas para a gestão de organizações. Inspirada pelos desafios operacionais de bibliotecas de grande porte, a empresa desenvolveu o Tech Library, seu primeiro produto, voltado à modernização dos serviços bibliotecários e à autonomia dos usuários.

Inspirado na Biblioteca de Birmingham, o Tech Library será apresentado como protótipo funcional de uma solução comercial com potencial de expansão. O público inclui bibliotecas públicas, privadas e universitárias de diferentes portes, além de instituições de ensino. A proposta combina consulta aos próprios empréstimos, renovação sem atendimento presencial, consulta centralizada ao acervo, cálculo automático de prazos e multas, facilidade de uso e redução de tarefas manuais. O modelo comercial fictício prevê licenciamento com suporte opcional. Tratar escala empresarial como possibilidade futura sujeita a validação.

## Etapa 02 — Referências e escolhas

- A Lista 2, exercício 7 (pp. 12–13), orienta autenticação, perfis e menu polimórfico. O exercício 8 (pp. 14–16) orienta agrupamento, datas, multas, renovação e mensagens para registros inválidos. Os valores da biblioteca são os do enunciado específico.
- O ZIP 636daa8e… (aula) exemplifica uma classe por arquivo, principal(), super(), acessores, associação Pessoa–Dependente, add/remove, toString e __str__.
- O ZIP 865763ea… (projeto aula) inclui Funcionario, Estagiario, TXT em docs/, separação por ponto e vírgula e unittest em model/Teste.py. unittest serve para qualidade e já aparece em aula.
- A estrutura executável segue a p. 4 do enunciado. Para manter o padrão didático, evitar MVC, ORM, repositories, services, dataclasses, Pydantic e outras camadas sem necessidade demonstrada.
- As renovações ficam em renovacoes.txt, preservando os quatro campos de emprestimos.txt. Rich entra após validar as funcionalidades obrigatórias. O diagrama UML é opcional no enunciado e foi aprovado como complemento do projeto.

## Inconsistências verificadas nos exemplos

| Local | Achado a considerar na implementação |
|---|---|
| projeto aula/model/Pessoa.py, linhas 42–53 | A segunda definição de contratar substitui o método abstrato anterior. Manter uma declaração abstrata efetiva para o menu de Usuario. |
| PessoaJuridica.py nos dois ZIPs, linhas 8, 16 e 19 | cnpj é público. Aplicar atributos privados no sistema final. |
| main.py dos dois ZIPs, em finally | f.close() pode acessar f antes de sua inicialização quando open falha. Usar with open e reservar finally para uma ação garantida que realmente precise dele. |

## Etapa 04 — Contratos das classes

Os contratos, fluxos e UML preliminar estão em MODELAGEM.md. A modelagem concentra prazos e multas em Emprestimo e delega permissões e gravação de renovações à Biblioteca. A divisão por arquivo em MODELAGEM.md foi aprovada. A execução das etapas pode ocorrer em paralelo, após autorização e conforme as dependências. João Gabriel consolida os documentos e administra a integração com o repositório público já criado por João Pedro no GitHub. O grupo utilizará esse repositório e discutirá se deve torná-lo privado. A raiz local será TrabalhoFinalOO. Rich, logomarcas e apresentação terão responsáveis definidos posteriormente.

## Pendências

- Preparar a demonstração com a base produzida pelo grupo e rever as datas antes da apresentação. Segundo relato de João Gabriel, o professor orientou verbalmente que o grupo produza os próprios TXT conforme os projetos de aula e desenvolva o sistema com orientação a objetos. O enunciado escrito (p. 4) define a ordem dos campos, o agrupamento e a persistência. O grupo adotou UTF-8, ponto e vírgula, ausência de cabeçalho, códigos inteiros e datas DD/MM/AAAA. Os TXT dos ZIPs são referências didáticas.
- Confirmar com o professor a divergência de pontuação relatada entre o plano de ensino (50) e o enunciado do trabalho (60). Usar a distribuição do enunciado como referência.
- Produzir as duas logomarcas, adaptar a identidade visual ao console e detalhar a estratégia de venda para a turma e o professor.
- Validar os contratos na implementação, preparar os testes, atualizar o UML preliminar e produzir a apresentação nas etapas correspondentes.

## Revisão didática da integração

- A leitura usa strptime e comparação com a data padronizada para preservar o formato estrito e a validade de calendário. O leitor compartilhado usa lista e append por clareza. O consumo de memória cresce com o arquivo, e avisos estruturais podem aparecer antes dos avisos de conteúdo.
- Emprestimo valida o vencimento antes de aceitar um contador inicial, restaurado ou candidato. Path, uuid4, arquivo temporário, substituição e finally foram mantidos para localizar os dados e preservar a gravação segura.

## Inovação visual com Rich

O critério da p. 6 do enunciado incentivou o uso prático de uma biblioteca externa e uma identidade visual de console. Rich 14.2.0 foi escolhido por declarar suporte a Python 3.14. A única dependência externa direta está em requirements.txt na raiz. A classe Interface concentra Console, Panel, Table, Text e os estilos da paleta aprovada. Ela preserva a organização dos menus e usa os dados e estados fornecidos pelas classes de domínio. Rótulos explícitos dão suporte a terminais sem cores.

## Refinamento de contraste

A paleta institucional permanece como referência. No console, o branco-gelo é usado no conteúdo, e o ciano claro, em cabeçalhos e bordas. O fundo acompanha o terminal para manter a consistência no PowerShell. Verde, amarelo e vermelho claros reforçam os rótulos Em dia, Vence hoje e Atrasado. A interface consulta o atraso e o vencimento já calculados pelo domínio. Para manter o mesmo conjunto de campos em todos os painéis, exibe multa de R$ 0,00 nos casos sem atraso.

As larguras máximas são 56 no login, 60 no menu, 80 nos empréstimos, 88 no Sobre e 100 no acervo, sempre limitadas pelo espaço disponível. A tabela empilha os campos abaixo de 42 colunas disponíveis.
