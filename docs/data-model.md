# Data Model

The baseline schema is expressed as SQL migration placeholders and JSON
fixtures. Tables:

- `animals`
- `species`
- `pedigrees`
- `identifiers`
- `genetic_marker_placeholders`
- `races`
- `race_entries`
- `splits`
- `track_conditions`
- `show_events`
- `show_scores`
- `breeding_events`
- `vet_events`
- `training_sessions`
- `auctions`
- `price_indices`
- `analytics_runs`

Seed fixture keys:

- `animals`
- `pedigrees`
- `race_entries`

Every future ingestion path must record source permission, provenance,
timestamp, synthetic/public/private classification, and retention rules.
