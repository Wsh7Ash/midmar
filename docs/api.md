# API

OpenAPI 3.1 lives at `docs/openapi.yaml`. The standard local endpoints are:

- `GET /health`
- `GET /api/v1/summary`
- `GET /api/v1/samples`
- `POST /api/v1/demo/run`

Project-specific contract endpoints:

- `POST /v1/animals`
- `GET /v1/animals/{id}/pedigree`
- `POST /v1/races`
- `POST /v1/analytics-runs`
- `GET /v1/auctions/index`
- `POST /v1/import/csv`
- `GET /v1/export/csv`

The MVP returns synthetic mock-adapter payloads for contract endpoints that are
not part of the core local demo path. These responses are intentional: they let
client code exercise workflows without connecting to regulated, private, or
unsafe external systems.
