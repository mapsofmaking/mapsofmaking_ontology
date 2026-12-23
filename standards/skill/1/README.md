# Skill, version 1

Something a person can be signed off for, understood the same way in every lab.

- Address: `https://mapsofmaking.org/ns/standards/skill/1`
- Type: `lab:Skill`
- Status: draft

| Field | Property | Needed | Meaning |
|---|---|---|---|
| level | `lab:level` | required | 1 is under supervision, 2 is alone, 3 is able to teach |
| name | `skos:prefLabel` | required | At most one per language; English is required |
| safety-critical | `lab:safetyCritical` | required | Can a mistake injure someone? |
| ESCO skill | `skos:closeMatch` | optional | European skills classification |
| needs first | `lab:requires` | optional | Another skill |
| renew after | `lab:renewAfter` | optional | A duration such as P2Y |

An app keeps every other field it finds in the record.

Examples: [bad-level](examples/bad-level.ttl), [bad-safety-not-said](examples/bad-safety-not-said.ttl), [good](examples/good.ttl)

_Written from `shape.ttl` by `scripts/standards.py --write`._
