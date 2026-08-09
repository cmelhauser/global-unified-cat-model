# Versioned contracts

Machine-readable contracts live in `schemas/vN/`. A contract version is added
before its first producer or consumer, reviewed through a decision record, and
never changed incompatibly in place.

The first approved set will cover the sparse event payload, artifact manifest,
run manifest, feature-cache descriptor, and validation-result descriptor. Until
then this directory intentionally contains no speculative scientific schema.
