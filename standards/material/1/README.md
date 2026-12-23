# Material type, version 1

A material people work with, and what it must never be used for.

- Address: `https://mapsofmaking.org/ns/standards/material/1`
- Type: `lab:MaterialType`
- Status: draft

| Field | Property | Needed | Meaning |
|---|---|---|---|
| name | `skos:prefLabel` | required | At most one per language; English is required |
| Wikipedia page | `skos:exactMatch` | recommended | What Open Know-Where uses to name it |
| never with | `lab:neverWith` | optional | A process that is dangerous with this material |
| part of | `skos:broader` | optional | A wider material |

An app keeps every other field it finds in the record.

Examples: [bad-never-with-as-text](examples/bad-never-with-as-text.ttl), [good](examples/good.ttl)

_Written from `shape.ttl` by `scripts/standards.py --write`._
