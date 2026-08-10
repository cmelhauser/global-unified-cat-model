# Integration tests

Add opt-in tests here only after a pilot D2--D7 package accepts the exact
source, credentials boundary, terms, and manifest behavior. Mark them
`integration`; keep the default quality gate offline and deterministic.

Before adding one, document its fixture/query, network and credential policy,
provider terms check, cleanup/retention behavior, and explicit invocation. No
integration runner is authorized in v0.0.1.
