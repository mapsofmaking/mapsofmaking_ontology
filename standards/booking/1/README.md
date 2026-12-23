# Booking, version 1

One machine or room, held for one person or one event. Kept in one file per thing and month.

- Address: `https://mapsofmaking.org/ns/standards/booking/1`
- Type: `schema:ReserveAction`
- Status: draft

| Field | Property | Needed | Meaning |
|---|---|---|---|
| end | `schema:endTime` | required | With its offset, after the start |
| for | `schema:agent` | required | A person or an event |
| start | `schema:startTime` | required | With its offset |
| state | `lab:state` | required | lab:Requested, lab:Confirmed or lab:Cancelled |
| what | `schema:object` | required | The machine or room record |
| created | `dct:created` | optional | When the record was first written; never changed |
| modified | `dct:modified` | optional | Last change, by any app |

An app keeps every other field it finds in the record.

Examples: [bad-no-end](examples/bad-no-end.ttl), [bad-overlap](examples/bad-overlap.ttl), [good](examples/good.ttl)

_Written from `shape.ttl` by `scripts/standards.py --write`._
