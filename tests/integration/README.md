# Integration tests

Add opt-in tests here only after an accepted GF5 Global Context Contract and a
compatible peril-local D2--D7 package accept the exact source, credentials
boundary, terms, and manifest behavior. Mark them `integration`; keep the
default quality gate offline and deterministic. GF0 and GF1--GF3 work do not
authorize an integration runner. An accepted data-bearing GF4-DP package can authorize only
the controlled checks enumerated in that package, not a reusable peril
integration runner. Follow the
[all-peril dependency map](../../docs/PERIL_DEPENDENCY_MAP.md).

Before adding one, document its fixture/query, network and credential policy,
provider terms check, cleanup/retention behavior, and explicit invocation. No
integration runner is authorized at version 0.1.2.
