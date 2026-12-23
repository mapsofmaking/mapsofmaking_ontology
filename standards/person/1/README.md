# Person, version 1

Someone the lab knows. Has a pod or not.

- Address: `https://mapsofmaking.org/ns/standards/person/1`
- Type: `vcard:Individual`
- Status: draft

| Field | Property | Needed | Meaning |
|---|---|---|---|
| name | `vcard:fn` | required | Name to show |
| standard | `dct:conformsTo` | recommended | The address of this standard |
| WebID | `<http://www.w3.org/ns/solid/terms#webid>` | optional | Only if they have a pod |
| created | `dct:created` | optional | When the record was first written; never changed |
| email | `vcard:hasEmail` | optional | A node with vcard:value, a mailto: address |
| language | `schema:knowsLanguage` | optional | Language for messages, such as fr |
| modified | `dct:modified` | optional | Last change, by any app |
| phone | `vcard:hasTelephone` | optional | A node with vcard:value, a tel: address |

An app keeps every other field it finds in the record.

Examples: [bad-email-as-text](examples/bad-email-as-text.ttl), [bad-no-name](examples/bad-no-name.ttl), [good](examples/good.ttl)

_Written from `shape.ttl` by `scripts/standards.py --write`._
