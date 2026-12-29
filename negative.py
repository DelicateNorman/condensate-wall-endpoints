"""Incorrect brackets, empty intervals and false energy normalizations."""

import json
from layer import verify

with open("layer.json") as f:
    data = json.load(f)
for changes in [
    dict(lo=data["hi"]),
    dict(hi=data["lo"]),
    dict(lo="1.5099906769450720891527769"),
    dict(hi="1.509990676945072089152771"),
    dict(claim=["0.6484406277001", "0.648441"]),
    dict(claim=["0.432293", "0.432294"]),
    dict(claim=["1.2968", "1.2969"]),
]:
    try:
        verify(**(data | changes))
    except AssertionError:
        continue
    raise ArithmeticError("bad bracket accepted")
print("Seven invalid brackets or normalizations rejected")
