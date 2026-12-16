---
name: reconcile-tables
description: Use to compare two tables, snapshots or environments, validate a migration, or generate a reconciliation notebook or SQL report covering schema, key coverage and value differences.
---

# Reconcile tables

Match the requested scope. A schema check needs only metadata. A key coverage check can stop before comparing values. For a notebook, read the [worked example](references/example.md) and write a fresh notebook in the requested environment. Use the example for the calculations and report layout. Add, remove, reorder or rewrite cells to fit the task.

## Establish what should match

- Identify both inputs, their roles, the comparison window and expected population. Check freshness across environments. If one side is an intentional subset, show both directions of coverage and label expected exclusions separately.
- Use available catalog skills to inspect names, types and nullability. Map explicit pairs first, then unambiguous identical names. Check meaning, units and time zones. Propose uncertain renames with evidence and ask before using them. List unmapped, excluded and blocked fields separately.
- State what one row represents on each side. Verify the full business key, including differently named components. If the grains differ, propose a common grain and the aggregation rules. Ask about unresolved decisions before joining. With no reliable key, offer schema or aggregate checks and state the limit on row-level conclusions.

## Build the comparison

For a notebook, put inputs, filters, key pairs, column pairs, exclusions, comparison rules and sample limit together near the top. Use the user's existing runtime and native operations where practical. Keep large joins and aggregations in the query engine. Collect only summaries and bounded examples.

Use read-only operations within the user's permissions. Generating a notebook does not require running it on live data. When only a screenshot is available, use it for layout and visible facts. Leave unknown inputs configurable.

1. **Schema first.** Show both names and types, nullability where known, and a comparison decision for each pair. Default to exact comparison. Make any casts, rounding, numeric tolerance or normalization explicit. Hold back incompatible fields until resolved. If a key conversion is needed, check for collisions and lost values before using it.
2. **Key quality.** Count total rows, rows with any null key component, distinct complete keys, duplicate groups and rows in those groups on each side. Show bounded examples. Never pick an arbitrary duplicate.
3. **Coverage.** Group by complete key on each side and join those counts with a full outer join. Report shared, new-only and reference-only keys, with each side's own distinct count as denominator. Sample both missing directions. Report shared keys with multiplicity above one on either side separately.
4. **Values.** Compare only keys occurring exactly once on each side. Reuse this join for all comparable fields. For each column show compared, matched, different, both null, new null only, reference null only, and unequal non-null values. Include match and difference percentages and match percentage excluding both-null pairs. Sort by highest discrepancy rate.
5. **Diagnostics.** For each key count differing columns and list their names. Summarize fully matching and differing keys. Show the full key, column, both values and reason for up to 10 differences **per column** by default. Rank within each column by key before limiting. Use full counts for statistics and mask sensitive samples as appropriate.

## Verify the report

- Matched includes both-null pairs. Different is the sum of both one-sided null counts and unequal populated pairs. Check `compared = matched + different` for each column. Divide both counts by compared for the two raw rates.
- For the adjusted match rate, subtract both-null pairs from numerator and denominator. Keep one-sided nulls in the denominator. Show undefined rates as `N/A`. With no comparable keys or fields, report that limitation.
- Check that the sum of differences by key equals the sum by column before sampling. Separate absent keys, ambiguous keys and mismatched values. State exactly what was checked, skipped or left unverified.
- Keep real identifiers, rules, generated notebooks and results in the authorized working environment. Label illustrative results and distinguish generated code from executed checks.
