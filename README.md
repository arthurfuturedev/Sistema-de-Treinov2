# Sistema de Treinos

Aplicação de terminal em Python para academias e personal trainers, feita no primeiro ano da faculdade. Os dados ficam em arquivos JSON, então nada se perde ao fechar o programa.

## Funcionalidades (versão atual, `sistema_treinos.py`)

- **Exercícios:** cadastrar, listar, buscar por nome, editar e remover. Um exercício que está em uso em algum treino não pode ser apagado.
- **Treinos:** montar fichas com exercícios do catálogo, definindo séries, repetições e carga; ver o relatório de um treino em tabela; editar e remover.
- **Extras:** calculadora de IMC e um modo de execução que guia o treino exercício por exercício.

## Evolução

| Versão | O que mudou |
|---|---|
| [`historico/Sistema_Treinov2.py`](historico/Sistema_Treinov2.py) | Primeira versão: cadastro de alunos e treinos ligados pelo id do aluno. |
| [`sistema_treinos.py`](sistema_treinos.py) | Catálogo de exercícios reaproveitável, CRUD completo, relatório em tabela, checagem antes de remover, IMC e modo de execução do treino. |

## Como rodar

Requer Python 3. Sem dependências externas.

```bash
python sistema_treinos.py
```

Os arquivos `exercicios.json` e `treinos.json` são criados na primeira execução.
