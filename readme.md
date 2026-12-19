# SGMostra

Sistema de inscrição de projetos na Mostra de Projetos 2026, com cadastro de usuários, login, integrantes e banner opcional.

## Como executar

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Acesso em http://127.0.0.1:8000/. Para entrar na administração, crio um usuário com `python manage.py createsuperuser`.

## Respostas

1. Entendo que o validator fica salvo na migração, então o Django identifica uma mudança no campo. Ele só roda no Python, sem alterar a estrutura do banco, por isso o SQL fica vazio. No admin funciona porque o formulário é feito a partir do model.

2. Eu uso o token para evitar um ataque CSRF, quando outro site tenta fazer o navegador enviar um POST usando o meu login. Sem o token, a requisição recebe erro 403 e não salva nada.

3. Eu deixo o GET apenas mostrar a confirmação, porque ele não deve excluir dados. Se a exclusão acontecesse no GET, abrir um link já poderia apagar o projeto. Por isso só excluo no POST.

4.a) Eu verifico o autor na view porque a pessoa pode digitar o endereço diretamente. Esconder o botão não impede o acesso; a view retorna 403 se o usuário logado não for o autor.

4.b) Com a configuração usada, eu encontro no cookie de sessão apenas uma chave aleatória, sem nome ou senha. Os dados ficam no servidor, na tabela django_session.

5. Eu guardo o histórico na sessão, no servidor, na tabela django_session. Assim, o visitante não consegue editar a lista diretamente, como poderia fazer se eu guardasse os projetos num cookie comum no navegador.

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
