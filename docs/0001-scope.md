# ADR 0001 — Loopback-only HTTP collection

English | [Português (BR)](0001-scope.pt-BR.md)

Status: Accepted for v0.1.0.

Start with explicit loopback IP literals, HTTP only, one request per invocation, no redirects and no response body collection. This makes the initial integration tests deterministic and requires no external service. DNS, TLS, Docker and remote authorized scope management are deferred. HTTP headers are untrusted observations, not vulnerability verdicts. Future remote scope support requires a separate design and validation.
