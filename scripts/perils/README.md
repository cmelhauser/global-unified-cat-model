# Peril-local implementations

Peril code belongs in a named subdirectory only after an accepted GF5 Global
Context Contract and a compatible peril-local D2--D7 package authorize its
method. GF0 applies to every in-scope peril, but does not itself select or
authorize a peril implementation. An accepted data-bearing GF4-DP package may
authorize only the exact controlled global research analysis named in that package; it cannot
add a peril implementation here by itself. Follow the
[all-peril dependency map](../../docs/PERIL_DEPENDENCY_MAP.md).

Do not duplicate shared grid, I/O, manifest, or sparse-event logic here; those
belong to the shared layer described in `docs/ARCHITECTURE.md`.
