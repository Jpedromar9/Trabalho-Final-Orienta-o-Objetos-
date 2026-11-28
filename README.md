# Tech Library

Projeto acadêmico da **Tech Control** para a disciplina de Orientação a Objetos da UniAcademia. O sistema de console em Python foi planejado para consultar acervo e empréstimos, renovar empréstimos e calcular multas por atraso, com menus para cliente e bibliotecário.

## Equipe

| Integrante | Arquivos em Biblioteca/ | Responsabilidades |
|---|---|---|
| João Gabriel Coelho Guerson | model/Biblioteca.py | Carregamento, agrupamento, coordenação da autenticação, consultas, permissões, persistência, integração final e administração do GitHub. |
| João Pedro Marciano da Rocha | model/Usuario.py, model/Cliente.py, model/Bibliotecario.py e main.py | Classe abstrata, herança, polimorfismo, autenticação individual, menus, inicialização, interação e encerramento. |
| Otávio da Silva Teixeira | model/Livro.py, model/Emprestimo.py e tests/test_biblioteca.py | Associações, prazos, multas, regras de renovação, testes automatizados e cenários de integração. |

## Organização e referências

- Biblioteca/main.py será o ponto de entrada. Biblioteca/model/ contém as seis classes previstas, e Biblioteca/tests/ concentra os testes.
- [AGENTS.md](AGENTS.md) orienta o trabalho no clone. [REQUISITOS.md](REQUISITOS.md) reúne o escopo. [MODELAGEM.md](MODELAGEM.md) contém contratos e UML. [DECISOES.md](DECISOES.md) e [PROGRESSO.md](PROGRESSO.md) registram escolhas e andamento.
- O enunciado e os exemplos de aula serão distribuídos separadamente. Os TXT de dados e requirements.txt serão acrescentados nas etapas correspondentes, após verificar se os dados a compartilhar são fictícios ou autorizados e se estão livres de credenciais reais.

## Colaboração

[Repositório do Tech Library no GitHub](https://github.com/Jpedromar9/Trabalho-Final-Orienta-o-Objetos-)

Use commits com escopo claro e mensagens em português. Envie os commits à branch individual e abra pull request para main. Preserve os contratos em MODELAGEM.md e peça aprovação do grupo antes de propor mudanças.

A pasta TrabalhoFinalOO será a raiz local do projeto. O grupo usará o repositório público já criado por João Pedro no GitHub e discutirá se deve torná-lo privado. Após a autorização para implementar, cada integrante trabalha nos próprios arquivos em dev/joao-gabriel, dev/joao-pedro ou dev/otavio. A main recebe apenas alterações revisadas por pull request. Mudanças de contrato exigem comunicação e aprovação prévia do grupo. João Gabriel consolida os documentos centrais e coordena a integração. As etapas registram o progresso, e as tarefas podem avançar em paralelo conforme as dependências.

## Estado atual

Etapas 01 a 04 concluídas. A estrutura e a modelagem iniciais foram publicadas na main e nas três branches individuais no commit 345c738, com o histórico remoto preservado. O desenvolvimento paralelo foi autorizado para a frente de João Gabriel. Sua classe Biblioteca já implementa carregamento, agrupamento, autenticação coordenada, consultas, permissões, renovação e texto Sobre. A validação isolada com objetos simulados foi concluída. A execução completa depende das classes dos demais integrantes e da conferência do formato dos TXT oficiais.
