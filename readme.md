1.porque o validator fica salvo na migracao, ai o django acha que o campo mudou
mas ele so roda no python, o banco nem sabe dele, por isso o sql vem vazio
e no admin funciona porque o form do admin e feito em cima do model

2.ataque csrf, um site de fora faz o seu navegador mandar um post pro nosso usando o seu login
sem o token da erro 403 e nao salva nada

3.get nao deve mexer no banco, se apagasse no get qualquer link podia excluir o projeto
entao no get so aparece a pagina de confirmar, exclui mesmo no post

4.a) porque a pessoa pode digitar o endereco na mao, o botao sumir nao impede nada
quem barra e a view, que da 403 se nao for o autor

4.b) so uma chave aleatoria, nao tem nome nem senha
os dados mesmo ficam no banco, na tabela django_session

5.fica na sessao, no servidor (django_session)
na sessao o usuario nao consegue mexer, no cookie fica no navegador e ele pode ver e alterar

## Orientações dos templates fornecidos

Leva à página de cadastro de usuário

Leva à página de login

Desafio: projetos vistos recentemente por este visitante. Exibir este bloco somente quando houver projetos vistos.

Banner do projeto: exibir a imagem cadastrada (com o título no alt). Quando o projeto não tiver banner, manter o bloco abaixo.

Banner do projeto: exibir a imagem cadastrada (com o título no alt), dentro de `<div class="detalhe-banner">`, SOMENTE se o projeto tiver banner. A imagem deve usar a classe "banner".

Os botões Editar e Excluir só devem aparecer para o autor do projeto

Erros gerais: do formulário do projeto e do conjunto de integrantes

Campo do banner (imagem do projeto), com os seus erros

Leva à página de cadastro de projeto

Área do usuário: exibir SOMENTE UM dos dois estados abaixo, de acordo com a situação de quem está acessando.

Estado 2: usuário logado

Estado 1: visitante (não fez login)
