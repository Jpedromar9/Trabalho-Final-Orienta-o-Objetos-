# Modelagem orientada a objetos — Tech Library

Contratos da Etapa 04 para implementação futura. Fontes de decisão: TrabalhoFinalOrientação.pdf, pp. 2–5, Lista2Orientação.pdf, exercícios 7 e 8, pp. 11–16 (contratos e exemplos de autenticação, associação, agrupamento e datas), e arquivos main.py e model/ dos dois ZIPs. Identidade e regras aprovadas em DECISOES.md e REQUISITOS.md. O enunciado do trabalho prevalece para perfis, prazos, multas e persistência.

## Convenções

Uma classe por arquivo em Biblioteca/model/. Classes em PascalCase, métodos em camelCase, atributos privados prefixados por dois sublinhados, construtores convencionais e representação por __str__(). As assinaturas abaixo descrevem contratos, com tipos e retornos, omitindo self. Os menus pertencem às subclasses, que usam super().__init__() para inicializar o estado herdado. As coleções devolvidas por consultas e getLivros() são novas listas com referências aos objetos existentes. Códigos e vínculos que identificam registros são definidos na construção. Getters e setters são definidos onde há necessidade de leitura ou mudança controlada.

### Usuario — Usuario.py

Representa os dados comuns de autenticação. Classe abstrata com abc.ABC e @abc.abstractmethod apenas sobre menu(). O perfil é representado pela classe concreta.

- Estado privado: __codigo (int), __nome (str), __login (str) e __senha (str).
- Construtor: __init__(codigo: int, nome: str, login: str, senha: str) → None. Inicializa os dados comuns, com login e senha tratados como texto.
- getCodigo() → int, getNome() → str e getLogin() → str. setNome(nome: str) → None aceita nome não vazio. Código e login permanecem estáveis após cadastro em memória. A senha é usada internamente na comparação, sem getter, setter ou exibição.
- autenticar(login: str, senha: str) → bool. Compara os dois valores, respeitando maiúsculas, minúsculas e zeros da senha.
- menu(biblioteca: Biblioteca) → None. Contrato abstrato que executa o menu do usuário já autenticado e retorna na saída.
- __str__() → str. Identificação com código e nome, herdada pelos dois perfis.
- Associação: zero ou mais usuários no cadastro da Biblioteca. Dependência de Biblioteca apenas como parâmetro do contrato. Sem constantes próprias.

### Cliente — Cliente.py

Especializa Usuario e executa o menu de autosserviço.

- Estado privado: os quatro atributos herdados. Sem atributos ou constantes próprios. __init__(codigo: int, nome: str, login: str, senha: str) → None delega à superclasse. Herda os acessores, autenticar() e __str__().
- menu(biblioteca: Biblioteca) → None. Opções 1 Visualizar Empréstimos, 2 Visualizar Livros, 3 Renovar Empréstimo, 4 Sobre e 5 Sair. Passa o próprio objeto às operações de empréstimo da Biblioteca. Lê e valida a opção e o código digitado, apresenta resultados e traduz recusas em mensagens. Retorna ao menu depois de cada ação, até Sair.
- Associação: um Cliente pode ter de zero a muitos Emprestimo. A consulta filtra por titular e a renovação verifica a titularidade na Biblioteca. O cliente mantém seus dados herdados, enquanto a coleção de empréstimos fica centralizada na Biblioteca.

### Bibliotecario — Bibliotecario.py

Especializa Usuario e executa o menu de consulta geral.

- Estado privado: os quatro atributos herdados. Sem atributos ou constantes próprios. __init__(codigo: int, nome: str, login: str, senha: str) → None delega à superclasse. Herda os acessores, autenticar() e __str__().
- menu(biblioteca: Biblioteca) → None. Opções 1 Visualizar Empréstimos, 2 Visualizar Livros, 3 Sobre e 4 Sair. Passa o próprio objeto à consulta geral da Biblioteca. Valida a opção, apresenta resultados e repete até Sair. O perfil tem acesso à consulta geral, ao acervo e ao Sobre.
- Associação: pertence ao cadastro da Biblioteca por herança. A consulta geral é uma dependência de uso, sem associação de titularidade com Emprestimo.

### Livro — Livro.py

Representa um item do acervo, compartilhado entre os objetos de empréstimo que o referenciam.

- Estado privado: __codigo (int), __titulo (str), __autor (str). Sem constantes.
- __init__(codigo: int, titulo: str, autor: str) → None. Inicializa identidade e dados bibliográficos.
- getCodigo() → int, getTitulo() → str, getAutor() → str. setTitulo(titulo: str) → None e setAutor(autor: str) → None validam texto não vazio. O código é estável. Os setters dão suporte ao modelo, e o console oferece somente consulta ao acervo.
- __str__() → str. Exibe código, título e autor.
- Associação: um Livro pode aparecer em zero ou mais empréstimos, e a Biblioteca guarda uma lista de livros. Sem dependência dos módulos de usuários ou empréstimos.

### Emprestimo — Emprestimo.py

Preserva a data original e concentra os limites, datas e multas. Guarda referências ao Cliente e aos objetos Livro, como na associação entre responsável e dependentes nos ZIPs e no exercício 8.

- Estado privado: __codigo (int), __cliente (Cliente), __dataEmprestimo (datetime, sem horário relevante), __livros (list de Livro), __renovacoes (int).
- Constantes de classe: PRAZO_INICIAL_DIAS (int, 14), DIAS_POR_RENOVACAO (int, 14), LIMITE_RENOVACOES (int, 2), MULTA_DIARIA_POR_LIVRO (float, 1.50), MIN_LIVROS (int, 1) e MAX_LIVROS (int, 3).
- __init__(codigo: int, cliente: Cliente, dataEmprestimo: datetime, primeiroLivro: Livro) → None. Exige titular e primeiro livro, normaliza a data e inicia com zero renovações.
- getCodigo() → int, getCliente() → Cliente, getDataEmprestimo() → datetime, getLivros() → list de Livro e getRenovacoes() → int. Código, titular e data original são fixos. setRenovacoes(quantidade: int) → None valida a faixa de zero a dois e é usado na restauração do TXT ou após gravação bem-sucedida.
- addLivro(livro: Livro) → bool. Inclui o objeto se houver espaço e seu código ainda estiver ausente. Retorna False sem mudanças em caso de repetição ou limite. removeLivro(livro: Livro) → bool. Remove pelo código se estiver presente e houver mais que MIN_LIVROS. Utilização interna do modelo, sem opção correspondente nos menus.
- dataDevolucao() → datetime. Soma à data original o prazo inicial e um período por renovação usando timedelta.
- diasAtraso(dataAtual: datetime) → int. Diferença em dias de calendário entre a data de referência e a devolução, com mínimo zero. No dia do vencimento, mesmo à noite, retorna zero.
- calcularMulta(dataAtual: datetime) → float. Multiplica dias de atraso, quantidade de livros e multa diária. Exibir valores em reais com duas casas decimais.
- proximaRenovacao(dataAtual: datetime) → int. Calcula o contador candidato sem mutação. Lança ValueError se estiver atrasado, se já atingiu duas renovações ou se o novo vencimento não for representável, nessa ordem.
- resumo(dataAtual: datetime, incluirCliente: bool) → str. Exibe identificação, livros, data original, vencimento e multa se positiva. Quando solicitado, inclui código e nome do titular. Formata datas com strftime. __str__() → str retorna uma identificação curta com código e titular, sem consultar a data atual.
- Associações: exatamente um Cliente e de um a três Livro. Usa os acessores de ambos. A Biblioteca mantém os empréstimos agrupados.

### Biblioteca — Biblioteca.py

Carrega e coordena as coleções, autentica, autoriza consultas e renovações e persiste o contador. As fórmulas pertencem a Emprestimo.

- Estado privado: __pastaDados (Path), __usuarios (dict de int para Usuario), __livros (list de Livro), __emprestimos (dict de int para Emprestimo).
- Constantes de classe: ARQUIVO_USUARIOS = usuarios.txt, ARQUIVO_LIVROS = livros.txt, ARQUIVO_EMPRESTIMOS = emprestimos.txt, ARQUIVO_RENOVACOES = renovacoes.txt e FORMATO_DATA = %d/%m/%Y, todas str. NOME_EMPRESA e NOME_PRODUTO (str) contêm a identidade aprovada.
- __init__(pastaDados: Path) → None. Recebe a pasta e inicializa coleções vazias. Sem setters para substituir as coleções ou para trocar o diretório. listarLivros() → list de Livro é o acesso de consulta ao acervo.
- addUsuario(usuario: Usuario) → bool. Acrescenta um usuário com código e login únicos. addLivro(livro: Livro) → bool. Inclui um livro com código único. Ambos devolvem False em conflito e preservam o primeiro registro aceito.
- carregarArquivos() → None. Lê os três arquivos obrigatórios e as renovações, nesta ordem de dependência. Usa as rotinas internas __carregarUsuarios() → None, __carregarLivros() → None, __carregarEmprestimos() → None e __carregarRenovacoes() → None. Refaz as coleções a cada carga, sem duplicar objetos. Se um arquivo obrigatório estiver ausente ou ilegível, a carga falha, limpa as coleções e sinaliza o arquivo ao chamador. Nenhum menu é aberto em uma carga incompleta.
- __buscarLivro(codigo: int) → Livro ou None. Localiza pelo código na lista do acervo. A busca de usuários e empréstimos é pelo código nos dicionários. entrar(login: str, senha: str) → Usuario ou None. Percorre os usuários e devolve o objeto carregado que autenticar as credenciais.
- listarEmprestimosCliente(cliente: Cliente) → list de Emprestimo. Retorna apenas os empréstimos do cliente informado, em ordem de código. listarTodosEmprestimos(bibliotecario: Bibliotecario) → list de Emprestimo. Retorna a consulta geral em ordem de código. Os dois contratos exigem a instância do perfil registrada na Biblioteca. Perfil ou instância inválida gera ValueError.
- renovarEmprestimo(cliente: Cliente, codigo: int, dataAtual: datetime) → datetime. Exige o cliente registrado e verifica a titularidade do empréstimo. Inexistente ou de outro cliente gera mensagem de indisponibilidade. Delega as regras ao objeto, grava o contador candidato, aplica o contador após êxito e devolve a nova data de devolução. Recusa de negócio lança ValueError e falha de escrita propaga OSError. Em ambos os casos, a data e a contagem anteriores ficam disponíveis.
- __gravarRenovacoes(codigo: int, quantidade: int) → None. Grava os contadores positivos já vigentes e o contador candidato no mesmo arquivo lógico. Escreve com with open em temporário na mesma pasta e substitui o arquivo de destino somente após fechar a gravação com sucesso. Usa finally para limpar o temporário e preservar o erro original em caso de falha. A persistência prevista é para uma execução do console por vez sobre o conjunto de TXT.
- textoSobre() → str. Monta nome da empresa, produto, história e nomes e funções completos da equipe com as informações aprovadas em DECISOES.md. __str__() → str. Retorna a identificação Tech Library | Tech Control para o cabeçalho.
- Associações: gerencia zero ou mais Usuario, Livro e Emprestimo, cada um registrado uma vez por código nesta instância. A criação dos perfis concretos acontece na leitura de usuarios.txt, único ponto que escolhe a classe a instanciar pelo campo tipo.

## Dependências e carregamento

main.py importa Biblioteca. Biblioteca importa os perfis, Livro e Emprestimo. Cliente e Bibliotecario importam Usuario. Emprestimo depende de Cliente e Livro. Nos módulos de perfis, o parâmetro biblioteca é recebido como objeto. Se for anotado, usar referência textual para o tipo Biblioteca, sem importá-la em tempo de execução. As duas formas de consulta são contratos distintos e o despacho do menu é uma única chamada. Essas escolhas mantêm o padrão dos imports dos ZIPs e evitam o ciclo Biblioteca → Cliente → Biblioteca.

A base demonstrativa do grupo usa UTF-8, registros sem cabeçalho, ponto e vírgula como separador e int para códigos, seguindo as referências de aula e a orientação verbal registrada em DECISOES.md. Datas em DD/MM/AAAA, convertidas com datetime.strptime. Login e senha permanecem str.

| Arquivo | Campos em ordem | Carregamento |
|---|---|---|
| usuarios.txt | código, nome, tipo, login, senha | Criar Cliente ou Bibliotecario para os tipos exatos Cliente e Bibliotecario. Rejeitar tipo desconhecido e código ou login duplicado. |
| livros.txt | código, título, autor | Criar Livro e adicionar ao acervo. Rejeitar código duplicado. |
| emprestimos.txt | código do empréstimo, código do cliente, código do livro, data original | Localizar Cliente e Livro já carregados. Usar o código do empréstimo como chave. Na primeira linha válida, criar Emprestimo com um livro. Nas demais, conferir titular e data e acrescentar o livro pelo addLivro(). |
| renovacoes.txt | código do empréstimo, quantidade de renovações | Restaurar contagem após montar os empréstimos. Arquivo ausente ou empréstimo sem registro começa com zero. Arquivo presente mas ilegível interrompe a carga. |

Linhas vazias são ignoradas. Campos são conferidos quanto à quantidade e ao conteúdo, e os códigos são convertidos antes de associar objetos. Avisar arquivo, número da linha e motivo para registro malformado, data inválida, referência inexistente ou de perfil incorreto, código conflitante, livro repetido ou quarta linha válida do mesmo empréstimo. O agrupamento mantém os registros válidos anteriores. Para renovações fora da faixa, sem empréstimo correspondente ou duplicadas, avisar e preservar a primeira contagem válida já lida, conforme a estratégia didática de tratamento por linha. Arquivos obrigatórios vazios são legíveis. Acervo e empréstimos vazios recebem mensagem de consulta vazia, e usuários vazios resultam em acesso negado. A ausência inicial de renovacoes.txt é a única ausência de arquivo tratada como estado inicial normal. Emprestimo usa a mesma fórmula para validar o prazo inicial, o contador restaurado e o candidato à renovação. Vencimentos fora do intervalo de datetime geram ValueError. Dados de teste serão identificados como fictícios.

## Fluxos

| Fluxo | Responsabilidade e sequência |
|---|---|
| Inicialização | principal() em main.py, chamada pela guarda de __main__, obtém a pasta do próprio main.py para funcionar a partir de qualquer diretório. Cria Biblioteca e chama carregarArquivos(). Em erro de abertura ou leitura, informa o arquivo e encerra. |
| Autenticação | principal() imprime a identificação da Biblioteca, solicita login e senha e chama entrar(). Usuario.autenticar() compara as credenciais. Se entrar() devolver None, principal() informa acesso negado e encerra a tentativa e o programa. |
| Menus | principal() chama usuario.menu(biblioteca) uma vez. O objeto concreto executa o laço do seu perfil. Uma opção inválida gera mensagem e retorno ao menu. |
| Acervo | Ambos os menus usam listarLivros(). Exibem a representação de Livro ou mensagem de acervo vazio. |
| Empréstimos | Cliente chama listarEmprestimosCliente(self). Bibliotecario chama listarTodosEmprestimos(self). Cada menu captura uma data de referência para toda a consulta e usa resumo() para exibir os registros. Bibliotecario pede que o resumo inclua o titular. |
| Prazos e multas | Emprestimo calcula vencimento e atraso com base na data original, no contador e na data da consulta. No console usa-se a data local atual. Os testes podem fornecer uma data fixa. |
| Renovação | Cliente lê e converte o código e chama renovarEmprestimo(). Biblioteca verifica o perfil, o vínculo e a existência, depois pede o contador candidato a Emprestimo. Grava, aplica a contagem e informa o novo vencimento somente após sucesso. Captura de ValueError ou OSError no menu informa a falha. |
| Sobre | Ambos os menus exibem textoSobre() da Biblioteca para compartilhar os dados de identidade e equipe. |
| Encerramento | Sair retorna de menu() a principal(), que termina normalmente. Cada renovação válida já está gravada no momento em que aparece como sucesso. |

## UML preliminar

Atributos com sinal de menos são privados, operações com sinal de mais são públicas e * indica operação abstrata. O símbolo $ indica constante de classe. Os contratos completos estão nas descrições das classes. Atualizar o diagrama após a implementação.

```mermaid
classDiagram
direction TB
class Usuario {
  <<abstract>>
  -int __codigo
  -str __nome
  -str __login
  -str __senha
  +__init__(codigo, nome, login, senha) None
  +getCodigo() int
  +getNome() str
  +getLogin() str
  +setNome(nome) None
  +autenticar(login, senha) bool
  +menu(biblioteca) None*
  +__str__() str
}
class Cliente {
  +__init__(codigo, nome, login, senha) None
  +menu(biblioteca) None
}
class Bibliotecario {
  +__init__(codigo, nome, login, senha) None
  +menu(biblioteca) None
}
class Livro {
  -int __codigo
  -str __titulo
  -str __autor
  +__init__(codigo, titulo, autor) None
  +getCodigo() int
  +getTitulo() str
  +getAutor() str
  +setTitulo(titulo) None
  +setAutor(autor) None
  +__str__() str
}
class Emprestimo {
  -int __codigo
  -Cliente __cliente
  -datetime __dataEmprestimo
  -list~Livro~ __livros
  -int __renovacoes
  +int PRAZO_INICIAL_DIAS$
  +int DIAS_POR_RENOVACAO$
  +int LIMITE_RENOVACOES$
  +float MULTA_DIARIA_POR_LIVRO$
  +int MIN_LIVROS$
  +int MAX_LIVROS$
  +__init__(codigo, cliente, dataEmprestimo, primeiroLivro) None
  +getCodigo() int
  +getCliente() Cliente
  +getDataEmprestimo() datetime
  +getLivros() list~Livro~
  +getRenovacoes() int
  +setRenovacoes(quantidade) None
  +addLivro(livro) bool
  +removeLivro(livro) bool
  +dataDevolucao() datetime
  +diasAtraso(dataAtual) int
  +calcularMulta(dataAtual) float
  +proximaRenovacao(dataAtual) int
  +resumo(dataAtual, incluirCliente) str
  +__str__() str
}
class Biblioteca {
  -Path __pastaDados
  -dict __usuarios
  -list~Livro~ __livros
  -dict __emprestimos
  +__init__(pastaDados) None
  -__buscarLivro(codigo) Livro
  -__carregarUsuarios() None
  -__carregarLivros() None
  -__carregarEmprestimos() None
  -__carregarRenovacoes() None
  -__gravarRenovacoes(codigo, quantidade) None
  +addUsuario(usuario) bool
  +addLivro(livro) bool
  +carregarArquivos() None
  +entrar(login, senha) Usuario
  +listarLivros() list~Livro~
  +listarEmprestimosCliente(cliente) list~Emprestimo~
  +listarTodosEmprestimos(bibliotecario) list~Emprestimo~
  +renovarEmprestimo(cliente, codigo, dataAtual) datetime
  +textoSobre() str
  +__str__() str
}
Usuario <|-- Cliente
Usuario <|-- Bibliotecario
Biblioteca "1" --> "0..*" Usuario : usuários
Biblioteca "1" --> "0..*" Livro : acervo
Biblioteca "1" --> "0..*" Emprestimo : registros
Emprestimo "0..*" --> "1" Cliente : titular
Emprestimo "0..*" --> "1..3" Livro : itens
```

## Revisão dos contratos para colaboração

- O enunciado (pp. 4–5) exige atributos privados com acesso por getX/setX. As Listas 1 (p. 2) e 2 (p. 1) orientam criar acessores conforme a necessidade. Códigos, titular e data original ficam estáveis após a construção. Login estável preserva a unicidade. A senha é usada apenas na autenticação, como no exercício 7, e fica fora da representação textual.
- O enunciado (p. 5) determina os prefixos add e remove para operações que modificam listas. Pessoa.py demonstra ambos em dependentes. O contrato removeLivro() em Emprestimo preserva o mínimo de um livro e cobre a remoção prevista no modelo. A Biblioteca carrega e consulta o acervo e os registros. O escopo do console não pede exclusão de usuários, livros do acervo ou empréstimos, portanto mantém-se o contrato atual.
- __str__() segue o exemplo Nota.py. O despacho pela mesma chamada menu(biblioteca) adapta o exercício 7 (pp. 11–13) ao menu executável do trabalho. O parâmetro recebe a Biblioteca sem importação circular em tempo de execução.
- A revisão confirmou o agrupamento e a persistência (p. 4), a abstração e as associações (p. 5) e a correspondência com a avaliação de OO, arquivos, regras e qualidade (pp. 6–7). As assinaturas públicas foram preservadas.

## Divisão de implementação aprovada

| Integrante | Arquivos sob responsabilidade | Trabalho e validação |
|---|---|---|
| João Gabriel Coelho Guerson | model/Biblioteca.py | Carregamento, autenticação coordenada, permissões, consultas, Sobre, persistência, integração final e administração do GitHub. Valida recuperação após reiniciar e falha de escrita. |
| João Pedro Marciano da Rocha | model/Usuario.py, model/Cliente.py, model/Bibliotecario.py e main.py | Classe abstrata, autenticação do objeto, menus e inicialização. Valida as opções dos dois perfis, o despacho de menu e o encerramento. |
| Otávio da Silva Teixeira | model/Livro.py, model/Emprestimo.py e tests/test_biblioteca.py | Acervo, associações, prazos, multas, renovação no domínio e montagem da suíte unittest. Recebe dos colegas os cenários de integração e controla a edição do arquivo de testes. |

Os caminhos da tabela são relativos a Biblioteca/. Após autorização para implementar, os três podem trabalhar em paralelo conforme as dependências. Cada integrante edita exclusivamente os arquivos Python da sua linha. João Pedro pode usar objetos simulados em verificações locais do menu. Otávio pode verificar as regras com um Cliente de teste e, depois, com o perfil concreto. João Gabriel pode escrever leitura e persistência contra as assinaturas documentadas antes de executar a integração com as classes prontas. Cada integrante usa a branch definida em AGENTS.md e integra por pull request revisado. Mudanças nos contratos compartilhados devem ser comunicadas e aprovadas pelo grupo antes de implementar. João Gabriel consolida os documentos centrais e coordena as alterações nos chamadores e nos testes com os responsáveis.

Integrar primeiro Usuario e perfis, Livro e Emprestimo, depois Biblioteca e, por fim, a execução de main.py e os testes de integração. Rodar unittest com dados fictícios em pasta temporária. Verificar login válido e negado, menus por perfil, consulta restrita e geral, agrupamento de linhas e descarte da quarta, multa no dia e após o vencimento, duas renovações válidas, bloqueio da terceira e da atrasada, tentativa em empréstimo alheio, falha de gravação com estado preservado e reload do contador. Todos devem revisar o conjunto e alternar quem explica cada fluxo na preparação para a apresentação.

## Apresentação do console

Interface, em model/Interface.py, encapsula o Console do Rich. main.py usa a instância compartilhada para o login. Usuario delega as listagens, e Cliente e Bibliotecario delegam a apresentação de menus, Sobre e mensagens. Interface usa os acessores de Livro e os métodos resumo() e diasAtraso() de Emprestimo para exibir dados já calculados. As seis classes principais preservam suas responsabilidades e seus contratos. O despacho continua por usuario.menu(biblioteca).
