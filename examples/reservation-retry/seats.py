class Store:
    def __init__(self):
        self.rows = []
        self.confirmations = {}

def reserve(store, request, acknowledge):
    if request in store.confirmations:
        return store.confirmations[request]
    seat = len(store.rows) + 1
    store.rows.append((request, seat))
    acknowledge(seat)
    store.confirmations[request] = seat
    return seat
