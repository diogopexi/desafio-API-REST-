\# API Aladdin - Integração de Preços de Tapetes



API REST desenvolvida em Django que consulta e expõe os preços 

de tapetes de um serviço externo.



\## Tecnologias utilizadas



\- Python 3.14

\- Django 6.0

\- Django REST Framework

\- Requests



\## Como rodar o projeto



\### 1. Clone o repositório

```bash

git clone https://github.com/seu-usuario/seu-repositorio.git

cd seu-repositorio

```



\### 2. Crie e ative o ambiente virtual

```bash

python -m venv venv

venv\\Scripts\\activate

```



\### 3. Instale as dependências

```bash

pip install -r requirements.txt

```



\### 4. Rode o servidor

```bash

python manage.py migrate

python manage.py runserver

```



\## Como usar



\### Endpoint disponível



\*\*GET\*\* `/api/precos/`



GET http://127.0.0.1:8000/api/precos/?data=2026-05-31



### Exemplo de resposta
```json
{
    "data": "2026-05-31",
    "precos": [
        {
            "id": 1,
            "nome": "Triângulo",
            "tipo": 2,
            "valor_m2": 5.33
        }
    ]
}
```

## Status do projeto

🚧 Em desenvolvimento

