---
name: reconcile-tables
description: Use to reconcile tabular data, investigate discrepancies or generate a tailored comparison notebook or report. Covers schema, rows, aggregates, distributions and custom business checks.
---

# Reconcile tables

Start with the decision the comparison should support. Identify the inputs, expected relationship, acceptable differences and evidence that would answer the question. Use the user's terms for the sides. Choose the simplest checks that answer it. The cases below are examples. Design a different method whenever the task calls for one.

For a notebook, read the [worked example](references/example.md) for ideas and write a notebook suited to the requested environment. Add, remove, reorder or replace any cells, calculations or visualizations. Explain consequential choices and what the results can establish.

## Choose the comparison

- **Structure or coverage only.** Inspect metadata for schema checks. Stop after key coverage if that answers the question.
- **Rows with a shared identity.** Use the one-to-one checks below for the relevant fields. For several inputs, name the baseline or specify which pairs to compare.
- **Repeated rows or no reliable identifier.** If the question is whether the same rows occur equally often, align the fields, group by the complete compared row and compare frequencies. Preserve duplicate counts. Avoid inventing row pairs.
- **Different levels of detail.** Agree on grouping, units and aggregation. Compare at the shared level and explain which lower-level differences it can hide.
- **Custom checks.** Derive the metric from the question. Examples include missing time periods, a filtered subset, a derived field, or changes in a distribution. State the denominator and any agreed tolerance. Equal totals alone cannot establish row equality.

## Establish what should match

- Identify both inputs, their roles, the comparison window and expected population. Check freshness across environments. If one side is an intentional subset, show both directions of coverage and label expected exclusions separately.
- Use available catalog skills to inspect names, types and nullability. Map explicit pairs first, then unambiguous identical names. Check meaning, units and time zones. Propose uncertain renames with evidence and ask before using them. List unmapped, excluded and blocked fields separately.
- State what one row represents on each side. For keyed comparisons, verify the full business key, including differently named components. Ask about consequential ambiguities before relying on them. Continue independent checks where possible.

## Generate the requested output

For a notebook, put inputs, filters, key pairs, column pairs, exclusions, comparison rules and sample limit together near the top. Use the user's existing runtime and native operations where practical. Keep large joins and aggregations in the query engine. Collect only summaries and bounded examples.

Use read-only operations within the user's permissions. Generating a notebook does not require running it on live data. When only a screenshot is available, use it for layout and visible facts. Leave unknown inputs configurable.

## Default checks for a one-to-one comparison

1. **Schema first.** Show both names and types, nullability where known, and a comparison decision for each pair. Default to exact comparison. Make any casts, rounding, numeric tolerance or normalization explicit. Hold back incompatible fields until resolved. If a key conversion is needed, check for collisions and lost values before using it.
2. **Key quality.** Count total rows, rows with any null key component, distinct complete keys, duplicate groups and rows in those groups on each side. Show bounded examples. Never pick an arbitrary duplicate.
3. **Coverage.** Group by complete key on each side and join those counts with a full outer join. Report shared, new-only and reference-only keys, with each side's own distinct count as denominator. Sample both missing directions. Report shared keys with multiplicity above one on either side separately.
4. **Values.** Compare only keys occurring exactly once on each side. Reuse this join for all comparable fields. For each column show compared, matched, different, both null, new null only, reference null only, and unequal non-null values. Include match and difference percentages and match percentage excluding both-null pairs. Sort by highest discrepancy rate.
5. **Diagnostics.** For each key count differing columns and list their names. Summarize fully matching and differing keys. Show the full key, column, both values and reason for up to 10 differences **per column** by default. Rank within each column by key before limiting. Use full counts for statistics and mask sensitive samples as appropriate.

## Verify the report

Validate the assumptions and totals of the chosen method. For the one-to-one report, use these checks.

- Matched includes both-null pairs. Different is the sum of both one-sided null counts and unequal populated pairs. Check `compared = matched + different` for each column. Divide both counts by compared for the two raw rates.
- For the adjusted match rate, subtract both-null pairs from numerator and denominator. Keep one-sided nulls in the denominator. Show undefined rates as `N/A`. With no comparable keys or fields, report that limitation.
- Check that the sum of differences by key equals the sum by column before sampling. Separate absent keys, ambiguous keys and mismatched values. State exactly what was checked, skipped or left unverified.

For every method, keep real identifiers, rules, generated notebooks and results in the authorized working environment. Label illustrative results and distinguish generated code from executed checks.
