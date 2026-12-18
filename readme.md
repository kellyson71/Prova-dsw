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
