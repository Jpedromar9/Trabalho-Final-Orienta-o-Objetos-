# Requisitos do Tech Library

Sistema de biblioteca em Python e console para o trabalho de Orientação a Objetos da UniAcademia, ministrado pelo professor Marcos Miguel. As referências a páginas nesta primeira seção apontam para Fontes/TrabalhoFinalOrientação.pdf.

Os contratos de implementação e o UML preliminar estão em MODELAGEM.md.

## Exigências do professor

| ID | Requisito e fonte | Critério de aceitação |
|---|---|---|
| RF01 | Tela inicial e autenticação em usuarios.txt (p. 2) | Exibir nome do sistema e da empresa e solicitar login e senha. Credenciais inválidas recebem mensagem de acesso negado e ficam sem acesso ao menu. Cada perfil válido abre seu menu. |
| RF02 | Menu do cliente (p. 3) | Exibir 1 Visualizar Empréstimos, 2 Visualizar Livros, 3 Renovar Empréstimo, 4 Sobre e 5 Sair. |
| RF03 | Menu do bibliotecário (p. 3) | Oferecer empréstimos, acervo, Sobre e Sair. A operação de renovar fica indisponível nesse perfil. |
| RF04 | Consulta de empréstimos (p. 3) | Cliente vê só os próprios empréstimos e bibliotecário vê os de todos. Cada entrada apresenta os livros, a data original, o vencimento e a multa, quando houver. |
| RF05 | Acervo (p. 3) | Ambos os perfis veem código, título e autor de cada livro. |
| RF06 | Renovação por código (p. 3) | Cliente informa o código e só renova se o empréstimo for seu, estiver em dia e o limite ainda não tiver sido atingido. Recusa mantém o estado anterior. |
| RF07 | Sobre e saída (pp. 2–3) | Ambos os perfis veem nome e história da empresa e nome completo e função de cada integrante. Sair encerra o programa. |
| RN01 | Prazo e renovações (p. 3) | Prazo inicial de 14 dias. Cada renovação soma 14 dias ao vencimento vigente, até duas vezes. Conferir vencimento em 14, 28 e 42 dias a partir da data original. Bloquear terceira renovação e renovação em atraso. |
| RN02 | Multa e quantidade (p. 3) | Aceitar empréstimos de 1 a 3 livros. Calcular R$ 1,50 por dia de atraso por livro. Dois livros com cinco dias de atraso geram R$ 15,00. Em dia, multa zero. Representar valores fixos por constantes. |
| DA01 | Ordem de campos dos TXT (p. 4) | usuarios.txt contém código, nome, tipo (Cliente ou Bibliotecario), login e senha. livros.txt contém código, título e autor. emprestimos.txt contém código do empréstimo, código do cliente, código do livro e data original. |
| DA02 | Agrupamento (p. 4) | Linhas de mesmo código formam um Emprestimo associado a um objeto Cliente e a uma lista de 1 a 3 objetos Livro. |
| DA03 | Persistência (p. 4) | Após reiniciar o programa, uma renovação gravada continua refletida no contador e no vencimento. O enunciado permite campo adicional ou arquivo separado. |
| OO01 | Estrutura e ponto de entrada (pp. 4–5) | Biblioteca/ contém main.py e os TXT. model/ contém Usuario.py, Cliente.py, Bibliotecario.py, Livro.py, Emprestimo.py e Biblioteca.py, uma classe por arquivo. principal() é chamada pela guarda de __main__. |
| OO02 | Encapsulamento e convenções (p. 5) | Atributos privados com __ e acessores getX/setX, classes em PascalCase, métodos em camelCase, add/remove para coleções e __str__ ou toString para exibição. Partes principais comentadas e sem duplicação de lógica. |
| OO03 | Abstração, herança e polimorfismo (p. 5) | Usuario deriva de abc.ABC, tem um método abstrato para menu e não pode ser instanciada diretamente. Cliente e Bibliotecario herdam de Usuario e a mesma chamada abre o menu do objeto concreto. |
| OO04 | Datas, coleções e arquivos (p. 5) | Cálculos com datetime. Acervo guarda lista de livros, com listas e dicionários onde couber. Leitura e escrita usam with open. Usar try/except/finally de forma apropriada e tratar arquivo ausente, linha malformada, data e opção de menu inválidas. |
| AC01 | Entrega e apresentação (pp. 1–2 e 6–7) | Enviar por e-mail até 30/11/2026 às 23h59 o projeto com código e TXT ou link Git, junto aos slides em PDF. Planejar 10 minutos com demonstração ao vivo, fala de todos, história, identidade, logomarcas, equipe, capturas do código comentadas e estratégia de venda. Todos devem responder às perguntas individuais sobre o código. |
| AC02 | Avaliação (pp. 6–7) | Revisar funcionamento (6), renovação e multa (4), OO (9), arquivos e exceções (4), qualidade e entrega (2), inovação (5) e apresentação, execução e conferência de conhecimento (30). Total de 60 pelo enunciado. |
| AC03 | Política de IA (OrientaçãoObjetosApoio1.pdf, pp. 8–9) | Citar ferramenta, versão efetiva e finalidade do auxílio. Cada integrante deve compreender e justificar o material entregue. Registrar a validação humana somente após sua realização. |

## Decisões aprovadas do projeto

| ID | Decisão e referência | Critério de aceitação |
|---|---|---|
| DP01 | Identidade aprovada na Etapa 01 | Usar Tech Control e Tech Library na identificação e usar história e equipe de DECISOES.md no Sobre. |
| DP02 | Menus e escopo aprovados, com Lista 2, ex. 7, como referência | Bibliotecário usa 1 Empréstimos, 2 Livros, 3 Sobre e 4 Sair. Após autenticar, chamar o menu polimorficamente. O menu trata opções inválidas e continua disponível até Sair. O escopo se limita às operações da tabela. |
| DP03 | Datas e regras centralizadas, com Lista 2, ex. 8, como referência | Usar strptime, strftime e timedelta. Comparar dias de calendário. No vencimento a multa é zero e no dia seguinte é de um dia. Preservar a data original e calcular prazo e multa no modelo. |
| DP04 | Arquivo separado de renovações, opção permitida na p. 4 | renovacoes.txt guarda código do empréstimo e contador. Empréstimo sem registro começa em zero. Contador permanece entre zero e dois. Só comunicar sucesso depois de gravar. Falha de escrita preserva o estado anterior. |
| DP05 | Formato adotado para a base do grupo | Usar UTF-8, ponto e vírgula, registros sem cabeçalho, códigos inteiros e DD/MM/AAAA. Identificar dados de usuários e empréstimos como fictícios. Ver DECISOES.md para a orientação verbal relatada. |
| DP06 | Validação de arquivos, com Lista 2, ex. 8, como referência | Detectar linha malformada, data inválida, referência inexistente, incompatibilidade de cliente ou data no mesmo código e excesso de livros. Informar o motivo dos registros inválidos ignorados e preservar os originais. |
| DP07 | Estilo didático dos ZIPs e Lista 1 | Empregar __init__, super().__init__, abc.ABC e @abc.abstractmethod, associações por objetos e exceções específicas quando apropriadas. Manter o código compatível com a estrutura simples das aulas. |
| DP08 | Inovação e qualidade aprovadas para fases futuras | Após validar o núcleo, usar Rich no banner, menus, tabelas e destaques de multas e prazos, declarar em requirements.txt e explicar seu papel na apresentação. Aplicar unittest para qualidade e elaborar UML compatível com a versão final. |
