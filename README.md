# API de Pedidos com JWT

Issue expiring JWTs and isolate customer orders by authenticated owner.

## Run locally

Use Python 3.12 in a virtual environment. Run `pip install -r requirements.txt`, `python check.py` and `flask --app app run`.

Local learning service. See [check.py](check.py) for sample requests. Set JWT_SECRET to keep sessions valid between restarts.

## Project structure

The service package separates orders rules from the web entry point. Database initialization is isolated in service/database.py.

## Verification

Run `python check.py` using the dependencies in requirements.txt.

<!-- fluxo -->
## Pedidos por usuário

Cadastre uma conta e use o JWT do login para pedir duas unidades de café. Confira a lista, acesse o pedido pelo ID e exclua-o.

### Regras de negócio

- A senha exige pelo menos dez caracteres. Um e-mail repetido retorna 409 e o token expira em 30 minutos.
- O produto precisa conter texto e a quantidade deve ser um inteiro positivo.
- Cada pedido pertence à conta identificada no JWT. Consultar ou excluir um pedido de outro titular retorna 404.

### Fluxo HTTP verificado

| Etapa | Ação | Requisição | HTTP |
| ---: | --- | --- | ---: |
| 1 | Criar conta | `POST /register` | 201 |
| 2 | Iniciar sessão | `POST /login` | 200 |
| 3 | Criar registro | `POST /orders` | 201 |
| 4 | Listar registros | `GET /orders` | 200 |
| 5 | Consultar por ID | `GET /orders/{id}` | 200 |
| 6 | Excluir pedido | `DELETE /orders/{id}` | 204 |

### Swagger e exemplos

O [contrato OpenAPI](docs/fluxo/openapi.json) reúne as operações do exemplo e as respostas da execução local em `http://127.0.0.1:5000`. Use credenciais de teste próprias e os valores de sessão devolvidos pela sua instância.

<details>
<summary>Abrir o contrato no Swagger UI local</summary>

Na raiz do repositório, execute o comando abaixo e abra [o Swagger UI](http://127.0.0.1:8091). O contêiner serve a documentação. Inicie a aplicação separadamente para consultar as rotas. As chamadas pelo navegador dependem das permissões de origem da API.

```sh
docker run --rm -p 127.0.0.1:8091:8080 \
  -v "$PWD/docs/fluxo:/exemplos:ro" \
  -e SWAGGER_JSON=/exemplos/openapi.json swaggerapi/swagger-ui
```

</details>

**1. Swagger UI com as operações de pedidos por usuário**

![Swagger UI com as operações de pedidos por usuário](docs/fluxo/1.png)

**2. Criar registro no Swagger UI**

![Criar registro no Swagger UI](docs/fluxo/2.png)
<!-- /fluxo -->
