# SPECTRE

English | [Português (BR)](README.pt-BR.md)

Evidence-oriented attack surface assessment toolkit. Early development: v0.1.0.

The initial implementation collects HTTP status and response headers from explicitly selected local lab services. It does not discover assets, scan remote networks or classify vulnerabilities yet.

## Run

Python 3.10 or later. From the project root, install with `python -m pip install .`, then start a local server in a separate terminal:

```sh
python -m http.server 8080 --bind 127.0.0.1
spectre http://127.0.0.1:8080/
```

Alternatively, without installing, on Linux/macOS: `PYTHONPATH=src python3 -m spectre.cli http://127.0.0.1:8080/`.

The JSON output records the target, UTC observation time, request method, response status and headers (or a connection error). Headers can contain sensitive values; inspect before publishing. A response status or header alone does not establish a vulnerability.

## Tests

```sh
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Integration tests start a real HTTP service on an ephemeral loopback port. No external network targets are contacted. A GitHub Actions workflow runs the test suite on push and pull requests.

## Design

- `scope.py`: explicit loopback-only scope validation.
- `http.py`: HTTP metadata collection, without redirect following or body processing.
- `cli.py`: argument handling and JSON output.
- `tests/`: scope validation and real HTTP integration tests.
- [ADR 0001](docs/0001-scope.md): initial scope decision.

Next milestones: authorized DNS and TLS collectors, containerized integration lab, inventory persistence, change detection, evidence-based findings. CLI localization is planned; JSON keys will remain language-independent.
