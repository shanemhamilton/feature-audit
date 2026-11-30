# Try an audit on a reservation retry

This intentionally flawed, in-memory example is small enough to audit in one sitting. A reservation request has a stable ID. Repeating it after a lost acknowledgement should reserve exactly one seat.

From this directory run `python3 -m unittest -v`. The existing test passes because it does not interrupt the acknowledgement step.

## Audit only

> Use $feature-audit on reservation retries in this example. Run a control and a failure case, inspect the resulting reservations, and report findings only.

## Stabilize and improve (`harden`)

> Use $feature-audit on reservation retries in this example in harden mode. Fix the confirmed idempotency defect first, promote the lost-acknowledgement replay into `test_seats.py`, and recommend recovery copy before retrying.

To replay the failure that motivated this example, run `python3 replay.py`. The replay simulates a timeout between saving the first seat and returning confirmation, then retries the same request. The output shows the seat assigned on retry and the final stored rows.
