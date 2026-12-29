# Scaling to a 2.3 GB event log

## Concept

- **Streaming:** `json.load` builds the whole file in memory. `ijson` reads it piece by piece and yields one event at a time, so memory use stays low.
- **A stream can be read only once.** A second reader starts where the first one stopped. Each output file opens the log again.
- **Generators make the code reusable.** Functions that loop over events work the same on a list or on a stream.
- **Wide or long:** attributes can be columns (wide) or rows (long). Wide suits records that all have the same attributes, and long suits records with different ones.
- **Null is not zero:** `avg()` skips nulls. With missing offers stored as 0, the average offered amount would fall from 18,513.72 to 662.08.

## Decisions for this project

- BPI 2017 events are stored wide, because every event has the same 19 attributes. The order log's object attributes stay long.
- Each log has its own raw schema, because the table names are the same.
- The text `Unknown` stays in the raw tables and becomes null in staging with `nullif`.
- `fct_applications` holds a count of offers, and `fct_offers` holds one row per offer. Listing offers in the applications mart would repeat each application.
- The offer outcome comes from the `O_Accepted` event, not from the `accepted` attribute. The two disagree, and the log does not explain why.
- The marts are checked against each other: 17,228 approved applications and 17,228 accepted offers.

## Interview questions

1. How do you process a file that does not fit in memory?
2. A left join returns only nulls, without an error. What do you check first?
3. How do you treat values such as `Unknown` or 0 when they may mean "missing"?
