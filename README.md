# GESTÃO DE EVENTOS — API

Projeto acadêmico desenvolvido em **FastAPI** para gerenciamento de usuários, eventos, categorias, inscrições, vagas e certificados.

## API publicada

- **API em produção:** https://gestao-de-eventos-feb9.onrender.com
- **Swagger/OpenAPI:** https://gestao-de-eventos-feb9.onrender.com/docs
- **Repositório GitHub:** https://github.com/Brunosantz/GESTAO-DE-EVENTOS

A aplicação está publicada no Render, utiliza conexão com PostgreSQL hospedado no Supabase e disponibiliza acesso por HTTPS.

## Tecnologias

- Python
- FastAPI
- Swagger/OpenAPI
- Pydantic
- SQLAlchemy
- SQLite (ambiente local, quando configurado)
- PostgreSQL (produção)
- Supabase
- Alembic
- JWT
- bcrypt
- Uvicorn
- Pytest

## Estrutura do projeto

```text
GESTAO-DE-EVENTOS/
├── main.py
├── GESTAO DE EVENTOS.py
├── requirements.txt
├── alembic.ini
├── .env.example
├── .gitignore
├── README.md
├── MATRIZ_PERMISSOES.md
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
└── tests/
    └── test_api.py
```

## Instalação

Clone o repositório:

```bash
git clone https://github.com/Brunosantz/GESTAO-DE-EVENTOS.git
cd GESTAO-DE-EVENTOS
```

Crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Configuração do ambiente

Crie o arquivo `.env` a partir do modelo:

```powershell
Copy-Item .env.example .env
```

Configure as variáveis de ambiente necessárias, incluindo:

- `DATABASE_URL`: endereço de conexão com o banco de dados.
- `JWT_SECRET_KEY`: chave secreta utilizada na autenticação JWT.

Utilize valores próprios e seguros. Nunca publique credenciais ou arquivos `.env` no GitHub.

## Banco de dados e migrations

Para criar ou atualizar a estrutura do banco:

```bash
python -m alembic upgrade head
```

Para verificar a migration atual:

```bash
python -m alembic current
```

Para consultar o histórico:

```bash
python -m alembic history
```

Para criar uma nova migration após alterações nos modelos:

```bash
python -m alembic revision --autogenerate -m "descricao_da_alteracao"
```

Depois, aplique a migration:

```bash
python -m alembic upgrade head
```

## Executar a API localmente

Na pasta raiz do projeto, execute:

```bash
python -m uvicorn main:app --reload
```

Quando aparecer a mensagem `Application startup complete`, a API estará iniciada.

A documentação local pode ser acessada em:

http://127.0.0.1:8000/docs

## API publicada

A aplicação está hospedada no Render:

- Endereço: https://gestao-de-eventos-feb9.onrender.com
- Documentação: https://gestao-de-eventos-feb9.onrender.com/docs
- Verificação de funcionamento: https://gestao-de-eventos-feb9.onrender.com/health

O banco de dados de produção utiliza PostgreSQL hospedado no Supabase.

## Funcionalidades

A API disponibiliza operações relacionadas a:

- Autenticação e usuários.
- Categorias.
- Eventos.
- Inscrições.
- Controle de vagas.
- Emissão e validação de certificados.

A documentação Swagger apresenta os endpoints disponíveis e permite executar requisições de teste.

## Fluxo de utilização

1. Utilize `POST /auth/register` para cadastrar um usuário.
2. Utilize `POST /auth/login` para realizar o login.
3. Autorize as requisições protegidas no Swagger utilizando o token Bearer.
4. Crie uma categoria.
5. Crie um evento.
6. Cadastre um participante.
7. Realize a inscrição do participante no evento.
8. Consulte as inscrições e a disponibilidade de vagas.
9. Emita um certificado para uma inscrição válida.
10. Valide o certificado utilizando seu código.

## Testes automatizados

Para executar os testes:

```bash
python -m pytest -v
```

**Resultado da última execução local:** 35 testes aprovados.

Para verificar se existem alterações nos modelos que precisam de migrations:

```bash
python -m alembic check
```

## Segurança e permissões

A API utiliza autenticação JWT, armazenamento seguro de senhas com bcrypt e controle de acesso conforme o perfil do usuário.

O cadastro público não permite criar diretamente um usuário com perfil `admin`. Uma tentativa de registrar esse perfil é convertida para `participante`.

As permissões de acesso estão documentadas no arquivo `MATRIZ_PERMISSOES.md`.

As chaves secretas e credenciais devem ser configuradas por variáveis de ambiente e nunca enviadas ao repositório.

## Regras de negócio

A aplicação contempla validações para regras como:

- Prevenção de inscrições duplicadas.
- Restrição de inscrições em eventos cancelados ou lotados.
- Controle de disponibilidade de vagas.
- Controle de permissões por perfil.
- Emissão e validação de certificados.
- Restrição de operações conforme o estado dos registros.

## Melhorias de qualidade

1. **Tratamento de erros:** utilização de códigos HTTP adequados para permissões insuficientes, registros não encontrados e conflitos.
2. **Validação das regras de negócio:** implementação de verificações para inscrições, vagas, eventos e certificados.
3. **Documentação da API:** organização dos endpoints e documentação interativa por Swagger/OpenAPI.
4. **Persistência:** configuração de banco PostgreSQL para o ambiente publicado e utilização de migrations com Alembic.
5. **Testes automatizados:** validação das funcionalidades por meio de testes com Pytest.