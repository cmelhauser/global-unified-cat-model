# Versioned contracts

Machine-readable contracts live in `schemas/vN/`. A contract version is added
before its first producer or consumer, reviewed through a decision record, and
never changed incompatibly in place. A peril contract additionally requires an
accepted GF5 Global Context Contract and compatible peril-local D6 within the
D2--D7 package; GF0 does not select a schema. An accepted data-bearing GF4-DP
package may authorize only its exact controlled research analysis and does not by itself
authorize a versioned peril schema or producer/consumer. See the
[all-peril dependency map](../docs/PERIL_DEPENDENCY_MAP.md).

The first approved set will cover the sparse event payload, artifact manifest,
run manifest, feature-cache descriptor, and validation-result descriptor. Until
then this directory intentionally contains no speculative scientific schema.
