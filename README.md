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
- O enunciado e os exemplos de aula serão distribuídos separadamente. Os TXT demonstrativos estão em Biblioteca/. A dependência do console está declarada em requirements.txt.

## Colaboração

[Repositório do Tech Library no GitHub](https://github.com/Jpedromar9/Trabalho-Final-Orienta-o-Objetos-)

Use commits com escopo claro e mensagens em português. Envie os commits à branch individual e abra pull request para main. Preserve os contratos em MODELAGEM.md e peça aprovação do grupo antes de propor mudanças.

A pasta TrabalhoFinalOO será a raiz local do projeto. O grupo usará o repositório público já criado por João Pedro no GitHub e discutirá se deve torná-lo privado. Após a autorização para implementar, cada integrante trabalha nos próprios arquivos em dev/joao-gabriel, dev/joao-pedro ou dev/otavio. A main recebe apenas alterações revisadas por pull request. Mudanças de contrato exigem comunicação e aprovação prévia do grupo. João Gabriel consolida os documentos centrais e coordena a integração. As etapas registram o progresso, e as tarefas podem avançar em paralelo conforme as dependências.

## Estado atual

Etapas 01 a 04 concluídas. A estrutura e a modelagem iniciais foram publicadas na main e nas três branches individuais no commit 345c738, com o histórico remoto preservado. O desenvolvimento paralelo foi autorizado para a frente de João Gabriel. Sua classe Biblioteca já implementa carregamento, agrupamento, autenticação coordenada, consultas, permissões, renovação e texto Sobre. A validação isolada com objetos simulados foi concluída. A frente de João Gabriel foi publicada em dev/joao-gabriel no commit bbc7f6e. As três implementações foram integradas localmente na branch integracao, com os merges f3c37b8 e 6f9528e. A suíte revisada aprovou 18 testes em Python 3.14.3, incluindo cinco regressões de datas e leitura. A interface Rich passou na mesma suíte. Os resultados e o ambiente de teste estão em PROGRESSO.md.

## Base de demonstração

Usuários, senhas e empréstimos são fictícios. Os 30 livros têm títulos e autores reais. A base contém 10 clientes, 2 bibliotecários e 15 empréstimos distribuídos em 30 linhas. renovacoes.txt começa vazio e é preenchido pelo sistema.

| Login | Senha demonstrativa | Cenário |
|---|---|---|
| cliente1 | 0042 | Três empréstimos com um, dois e três livros. |
| cliente10 | demo10 | Cliente sem empréstimos. |
| biblio1 | demo11 | Consulta geral dos empréstimos. |

Entre 28 e 30/11/2026, o empréstimo 101 está atrasado, o 102 vence em 29/11 e o 103 está em dia e admite renovação. Em 30/11, a multa dos empréstimos 101 e 102 é de R$ 9,00 e R$ 3,00, respectivamente. Reconferir datas e contagens antes da apresentação.

## Instalação e execução

Na raiz do repositório, no PowerShell, com Python 3.14 instalado:

```powershell
py -3.14 -m pip install -r requirements.txt
py -3.14 Biblioteca/main.py
```

Para executar a suíte:

```powershell
Set-Location Biblioteca
py -3.14 -m unittest discover -s tests
```

O Rich apresenta os menus em painéis, o acervo em tabela e os empréstimos com indicação textual de atraso. Em terminais estreitos, a tabela empilha código, título e autor para preservar o conteúdo. O programa mantém input() e detecta o suporte do terminal a cores.
