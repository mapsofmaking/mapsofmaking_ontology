# Record standards (draft)

What the lab apps write in a pod, so that every app reads every record the same
way. Nothing here is final: addresses and fields can still change until the
drafts are approved.

| Standard | One record is |
|---|---|
| [Machine](machine/1/README.md) | one physical machine |
| [Machine status](machine-status/1/README.md) | whether that machine can be used now |
| [Equipment type](equipment-type/1/README.md) | a kind of machine, with default risk and skill |
| [Material type](material/1/README.md) | a material and what it must never be used with |
| [Skill](skill/1/README.md) | something a person can be signed off for |
| [Person](person/1/README.md) | someone the lab knows |
| [Event](event/1/README.md) | something on a date, training classes included |
| [Booking](booking/1/README.md) | one machine or room held for a while |

The shared lists are in [`lists/`](lists): 21 equipment types, 17 materials, 14 skills.
**Risk levels, skills and renewal periods are first proposals. Lab managers must
review them before any lab relies on them.**

## Rules

1. A record says which standard it follows, with `dct:conformsTo`.
2. An app keeps every field it does not know.
3. A version only gains optional fields. A new required field or a changed
   meaning makes version 2, and apps read both.
4. Terms and addresses are added, never renamed.

## Check a record

```
pip install rdflib pyshacl
python scripts/standards.py                 # all lists and examples
python scripts/standards.py --file x.ttl    # one record from a pod
```

To change a standard, edit its `shape.ttl`, add a good or bad example, then run
`python scripts/standards.py --write` to rewrite its page.
