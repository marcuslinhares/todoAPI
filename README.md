# todoAPI

Uma API de tarefas desenvolvida com Django REST Framework.

## O que faz

CRUD de usuários e de tarefas. Cada tarefa pertence a um usuário e tem um status de concluída.

- `User`: `id`, `name`, `email` (único), `password` (somente escrita)
- `Todo`: `id`, `name`, `done` (padrão `false`), `created_at`, `userId` (somente escrita, chave estrangeira para `User`), `userInfo` (dados do usuário, somente leitura)

## Tecnologias

- Python
- Django
- Django REST Framework
- SQLite

## Estrutura

```text
apiTodo/
  manage.py
  apiTodo/
    settings.py
    urls.py
  app/
    models/
      todoModel.py
      userModel.py
    serializers/
      todoSerializers.py
      userSerializers.py
    views/
      todoViews.py
      userViews.py
    urls/
      todoUrls.py
      userUrls.py
```

## Como rodar

```bash
git clone https://github.com/marcuslinhares/todoAPI.git
cd todoAPI

python -m venv venv
source venv/bin/activate  # no Windows: venv\Scripts\activate

pip install django djangorestframework

python apiTodo/manage.py migrate
python apiTodo/manage.py runserver
```

A API fica disponível em `http://127.0.0.1:8000/`.

## Endpoints

| Método | Rota | Descrição |
| ------ | ---- | --------- |
| GET, POST | `/todo/` | Lista tarefas / cria uma tarefa |
| GET, PUT, PATCH, DELETE | `/todo/{id}/` | Detalhe, atualização e remoção de uma tarefa |
| GET, POST | `/user/` | Lista usuários / cria um usuário |
| GET, PUT, PATCH, DELETE | `/user/{id}/` | Detalhe, atualização e remoção de um usuário |
| GET | `/admin/` | Admin do Django |

### Exemplos

Criar um usuário:

```bash
curl -X POST http://127.0.0.1:8000/user/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Maria", "email": "maria@example.com", "password": "senha123"}'
```

Criar uma tarefa:

```bash
curl -X POST http://127.0.0.1:8000/todo/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Estudar Django", "userId": 1}'
```

Listar tarefas:

```bash
curl http://127.0.0.1:8000/todo/
```

## Testes

```bash
python apiTodo/manage.py test
```
