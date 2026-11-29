"""Replay a lost acknowledgement in the deliberately flawed reservation fixture."""

from seats import Store, reserve


def lose_acknowledgement(seat):
    raise TimeoutError(f"Lost acknowledgement for seat {seat}")


store = Store()
try:
    reserve(store, "reservation-1", lose_acknowledgement)
except TimeoutError as error:
    print(error)

retry_seat = reserve(store, "reservation-1", lambda seat: None)
print(f"Seat returned on retry: {retry_seat}")
print(f"Reservations after retry: {store.rows}")
