# API do Caderno

| Método | Caminho | O que faz | Sucesso | Erros possíveis |
|---|---|---|---|---|
| GET | /notas | Lista as anotações | 200 | |
| POST | /notas | Cria uma anotação | 201 | 422 |
| GET | /notas/{id} | Mostra uma anotação específica | 200 | 404 |
| PATCH | /notas/{id} | Edita parte de uma anotação | 200 | 404, 422 |
| DELETE | /notas/{id} | Apaga uma anotação | 204 | 404 |
| POST | /notas/{id}/resumo | Gera um resumo com IA | 200 | 404, 429, 502 |
- **404:** o ID informado não corresponde a nenhuma anotação.
- **422:** os dados enviados estão ausentes ou em formato inválido.
- **429:** o limite de chamadas à IA foi atingido.
- **502:** o serviço de IA falhou ou respondeu de forma inválida.