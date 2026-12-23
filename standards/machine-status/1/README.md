# Machine status, version 1

Whether a machine can be used now. Its own file, so that a volunteer can tag a machine without being able to edit it.

- Address: `https://mapsofmaking.org/ns/standards/machine-status/1`
- Type: `lab:MachineStatus`
- Status: draft

| Field | Property | Needed | Meaning |
|---|---|---|---|
| machine | `lab:machine` | required | The machine record |
| since | `dct:modified` | required | When the state was set |
| state | `lab:state` | required | lab:Working, lab:Limited or lab:OutOfOrder |
| standard | `dct:conformsTo` | recommended | The address of this standard |
| reason | `schema:description` | optional | Why. Needed unless the machine works |
| set by | `dct:creator` | optional | WebID of the person |

An app keeps every other field it finds in the record.

Examples: [bad-free-text-state](examples/bad-free-text-state.ttl), [bad-no-reason](examples/bad-no-reason.ttl), [good](examples/good.ttl)

_Written from `shape.ttl` by `scripts/standards.py --write`._
