# Machine, version 1

One physical machine in one lab. Two identical printers are two records.

- Address: `https://mapsofmaking.org/ns/standards/machine/1`
- Type: `inv:Machine`
- Status: draft

| Field | Property | Needed | Meaning |
|---|---|---|---|
| equipment type | `inv:equipmentType` | required | One entry of the equipment type list |
| in use | `inv:lifecycle` | required | inv:Planned, inv:InService or inv:Retired. Whether it works today is in Machine status |
| name | `schema:name` | required | What people in the lab call it |
| Wikipedia type | `schema:category` | recommended | Wikipedia address of the type, for Open Know-Where |
| standard | `dct:conformsTo` | recommended | The address of this standard |
| bookable | `inv:bookable` | optional | May it be reserved? |
| catalogue model | `inv:catalogueModel` | optional | The shared record of this make and model |
| created | `dct:created` | optional | When the record was first written; never changed |
| laser power | `inv:laserPower` | optional | In watts |
| make | `schema:manufacturer` | optional | As on the machine |
| materials | `inv:worksMaterial` | optional | Entries of the material list |
| model | `schema:model` | optional | As on the machine |
| modified | `dct:modified` | optional | Last change, by any app |
| room | `inv:room` | optional | The room record |
| serial number | `schema:serialNumber` | optional | Keep private |
| work height | `inv:workHeight` | optional | In millimetres |
| work length | `inv:workLength` | optional | In millimetres |
| work width | `inv:workWidth` | optional | In millimetres |
| quantity | `inv:quantity` | never | Not allowed: one record per physical machine |

An app keeps every other field it finds in the record.

Examples: [bad-no-type](examples/bad-no-type.ttl), [bad-quantity](examples/bad-quantity.ttl), [bad-size-without-unit](examples/bad-size-without-unit.ttl), [good](examples/good.ttl)

_Written from `shape.ttl` by `scripts/standards.py --write`._
