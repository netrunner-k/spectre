# ADR 0001 — Coleta HTTP restrita a loopback

[English](0001-scope.md) | Português (BR)

Status: Aceita para a v0.1.0.

Começar com endereços IP de loopback explícitos, apenas HTTP, uma requisição por execução, sem seguir redirecionamentos e sem coletar o corpo da resposta. Isso torna os testes iniciais de integração determinísticos e dispensa serviços externos. DNS, TLS, Docker e gestão de escopo remoto autorizado ficam para etapas posteriores. Cabeçalhos HTTP são observações não confiáveis por si só, não conclusões sobre vulnerabilidades. O suporte futuro a escopo remoto exige projeto e validação específicos.
