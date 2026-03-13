import importlib

import pytest


def test_dedupe_preserve_order_removes_duplicates():
    try:
        mod = importlib.import_module("tdd_demo.collections")
    except ImportError as exc:
        pytest.fail("the Expected module tdd_demo.collections to exist, got ImportError: {exc}")

    if not hasattr(mod, "dedupe_preserve_order"):
        pytest.fail("Expected function dedupe_preserve_order to be defined in tdd_demo.collections")

    dedupe_preserve_order = mod.dedupe_preserve_order

    assert dedupe_preserve_order([1, 2, 1, 3, 2, 4]) == [1, 2, 3, 4]
   
    assert dedupe_preserve_order(["a", "a", "b", "a"]) == ["a", "b"]
