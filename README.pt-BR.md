# SPECTRE

[English](README.md) | Português (BR)

Ferramenta de avaliação de superfície de ataque orientada por evidências. Em desenvolvimento inicial: v0.1.0.

A implementação inicial coleta o status HTTP e os cabeçalhos de resposta de serviços locais selecionados explicitamente. Ainda não descobre ativos, realiza varreduras de redes remotas ou classifica vulnerabilidades.

## Execução

Python 3.10 ou superior. Na raiz do projeto, instale com `python -m pip install .`. Inicie um servidor local em um terminal separado:

```sh
python -m http.server 8080 --bind 127.0.0.1
spectre http://127.0.0.1:8080/
```

Alternativamente, sem instalação, no Linux/macOS: `PYTHONPATH=src python3 -m spectre.cli http://127.0.0.1:8080/`.

A saída JSON registra o alvo, horário UTC da observação, método da requisição, status e cabeçalhos da resposta (ou um erro de conexão). Cabeçalhos podem conter informações sensíveis; revise antes de publicar. Um status ou cabeçalho isolado não comprova uma vulnerabilidade.

## Testes

```sh
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Os testes de integração iniciam um serviço HTTP real em uma porta temporária de loopback. Nenhum alvo externo é consultado. Um workflow do GitHub Actions executa a suíte em pushes e pull requests.

## Arquitetura

- `scope.py`: validação explícita de escopo, restrita a loopback.
- `http.py`: coleta de metadados HTTP, sem seguir redirecionamentos nem processar o corpo da resposta.
- `cli.py`: tratamento de argumentos e saída JSON.
- `tests/`: validação de escopo e testes reais de integração HTTP.
- [ADR 0001](docs/0001-scope.pt-BR.md): decisão inicial de escopo.

Próximas etapas: coletores DNS e TLS autorizados, laboratório de integração com containers, persistência de inventário, detecção de mudanças e achados baseados em evidências. A tradução da CLI está planejada; as chaves JSON permanecerão independentes do idioma.
