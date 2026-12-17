"""Batch lookup for the catalog import job."""


def resolve(rows, queries):
    """Return the first price per query in order, or None if the product is absent.

    rows is a list of (name, price_in_cents) pairs. queries is a list of names.
    Prices are nonnegative integers. Match strings with strip() and casefold().
    Return a new list for each call. Do not change or retain the inputs.
    """
    result = []
    for query in queries:
        key = query.strip().lower()
        for name, price in rows:
            if name.strip().lower() == key:
                result.append(price)
                break
        else:
            result.append(None)
    return result
