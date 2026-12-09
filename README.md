# Sistema de Treinos

Aplicação de terminal em Python para academias e personal trainers: cadastra alunos (nome, idade e objetivo) e monta fichas de treino com exercícios, séries e repetições, vinculadas a cada aluno.

Os dados ficam salvos em arquivos JSON, então nada se perde ao fechar o programa.

## Funcionalidades

- Cadastro e listagem de alunos.
- Cadastro de treinos com quantos exercícios forem necessários, ligados ao aluno pelo `usuario_id` (como uma chave estrangeira).
- Listagem de todos os treinos com o nome do aluno, usando um dicionário id → nome para não percorrer a lista de alunos a cada treino.
- Validação de entrada numérica e persistência automática em `usuarios.json` e `treinos.json`.

## Como rodar

Requer Python 3. Sem dependências externas.

```bash
python Sistema_Treinov2.py
```

Os arquivos JSON do repositório trazem dois alunos e dois treinos de exemplo.
