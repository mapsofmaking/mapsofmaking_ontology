# Event, version 1

Something on a date in a space. A training class is an event that also points to its course.

- Address: `https://mapsofmaking.org/ns/standards/event/1`
- Type: `schema:Event`
- Status: draft

| Field | Property | Needed | Meaning |
|---|---|---|---|
| publication | `mom:publicationStatus` | required | draft, published or closed |
| title | `schema:name` | required | What the public reads |
| standard | `dct:conformsTo` | recommended | The address of this standard |
| course | `lab:course` | optional | For a training class |
| created | `dct:created` | optional | When the record was first written; never changed |
| end | `schema:endDate` | optional | With its offset, after the start. Needed once published |
| machines | `mom:machine` | optional | Machine records it uses |
| modified | `dct:modified` | optional | Last change, by any app |
| sign-up link | `schema:url` | optional | Where to register |
| space | `mom:space` | optional | The space on the map |
| start | `schema:startDate` | optional | With its offset. Needed once published |
| status | `schema:eventStatus` | optional | A schema.org event status |

An app keeps every other field it finds in the record.

Examples: [bad-ends-before-start](examples/bad-ends-before-start.ttl), [bad-placeholder-address](examples/bad-placeholder-address.ttl), [bad-published-without-date](examples/bad-published-without-date.ttl), [bad-time-without-offset](examples/bad-time-without-offset.ttl), [good-draft-without-date](examples/good-draft-without-date.ttl), [good](examples/good.ttl)

_Written from `shape.ttl` by `scripts/standards.py --write`._
