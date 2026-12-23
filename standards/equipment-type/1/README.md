# Equipment type, version 1

A kind of machine or tool, with the defaults a lab starts from. A lab may always be stricter.

- Address: `https://mapsofmaking.org/ns/standards/equipment-type/1`
- Type: `lab:EquipmentType`
- Status: draft

| Field | Property | Needed | Meaning |
|---|---|---|---|
| name | `skos:prefLabel` | required | At most one per language; English is required |
| risk level | `lab:riskLevel` | required | lab:RiskLow, lab:RiskMedium or lab:RiskHigh |
| Wikipedia page | `skos:exactMatch` | recommended | What Open Know-Where uses to name it |
| process | `mom:process` | optional | The matching Maps of Making activity |
| service every | `lab:defaultServiceInterval` | optional | A duration such as P3M |
| skill needed | `lab:defaultSkill` | optional | Needed for high risk |

An app keeps every other field it finds in the record.

Examples: [bad-high-risk-without-skill](examples/bad-high-risk-without-skill.ttl), [bad-no-english-name](examples/bad-no-english-name.ttl), [good](examples/good.ttl)

_Written from `shape.ttl` by `scripts/standards.py --write`._
