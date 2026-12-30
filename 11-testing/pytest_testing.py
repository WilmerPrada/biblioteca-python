"""
Testing Python code with pytest
================================

What this topic is
------------------
Tests are small programs that check your code does what you expect.
pytest is the most popular testing framework in Python: you write
plain functions whose names start with ``test_``, use the normal
``assert`` statement, and pytest discovers and runs them for you,
showing a clear report when something fails.

Why it matters
--------------
- It catches regressions: a change that breaks old behaviour.
- It documents how a function is supposed to be used.
- It lets you refactor with confidence.

Installing pytest (external dependency)
---------------------------------------
pytest is NOT part of the standard library. Install it with:

    pip install pytest

This file is designed so it also runs WITHOUT pytest installed:
the ``if __name__ == "__main__":`` block at the bottom executes the
same checks with plain Python. When pytest is available, run:

    pytest 11-testing/pytest_testing.py -v

Syntax at a glance
------------------
    def test_something():
        assert function_under_test() == expected_value

    # Checking that an error is raised:
    with pytest.raises(ValueError):
        function_that_should_fail()

    # Running one test with several inputs:
    @pytest.mark.parametrize("value,expected", [(2, 4), (3, 9)])
    def test_square(value, expected):
        assert square(value) == expected

    # A fixture prepares shared data for several tests:
    @pytest.fixture
    def sample_user():
        return {"name": "Ana", "age": 30}

Common mistakes
---------------
1. Naming the file or the function without the ``test_`` prefix:
   pytest will silently skip it and report "no tests ran".
2. Comparing floats with ``==`` (0.1 + 0.2 != 0.3). Use
   ``pytest.approx`` or ``math.isclose`` instead.
3. Writing one giant test that checks ten things: when it fails you
   do not know which part broke. Prefer small, focused tests.
4. Testing implementation details instead of behaviour, which makes
   every refactor break the tests even when the result is correct.
5. Forgetting that fixtures are recreated per test by default, so
   mutating fixture data does not leak into the next test.

© 2026 Wilmer Prada. All rights reserved.
"""

from __future__ import annotations

import math

# pytest is optional for running this file directly. When it is
# installed we use its real helpers; otherwise we fall back to tiny
# stand-ins so the examples below still execute.
try:
    import pytest
except ImportError:  # pragma: no cover - only without pytest
    pytest = None  # type: ignore[assignment]


# ---------------------------------------------------------------------------
# 1. The code under test (imagine this lives in your real project)
# ---------------------------------------------------------------------------

def apply_discount(price: float, percent: float) -> float:
    """Return ``price`` reduced by ``percent`` (0 to 100)."""
    if price < 0:
        raise ValueError("price cannot be negative")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return price * (1 - percent / 100)


def slugify(title: str) -> str:
    """Turn a title into a URL-friendly slug: 'Hello World' -> 'hello-world'."""
    return "-".join(title.strip().lower().split())


# ---------------------------------------------------------------------------
# 2. Basic tests: plain functions + assert
# ---------------------------------------------------------------------------

def test_apply_discount_reduces_the_price() -> None:
    assert apply_discount(100, 20) == 80.0
    # Expected: passes, 100 with 20% off is 80.


def test_apply_discount_with_zero_percent_keeps_price() -> None:
    assert apply_discount(49.99, 0) == 49.99


def test_slugify_lowercases_and_joins_with_hyphens() -> None:
    assert slugify("  Python For Everyone ") == "python-for-everyone"


# ---------------------------------------------------------------------------
# 3. Comparing floats safely
# ---------------------------------------------------------------------------

def test_float_results_need_approx() -> None:
    result = apply_discount(19.99, 15)
    # 19.99 * 0.85 is 16.9915, but binary floats are imprecise,
    # so never rely on exact equality for computed floats.
    if pytest is not None:
        assert result == pytest.approx(16.9915)
    else:
        assert math.isclose(result, 16.9915)


# ---------------------------------------------------------------------------
# 4. Checking that errors are raised
# ---------------------------------------------------------------------------

def test_negative_price_raises_value_error() -> None:
    if pytest is not None:
        with pytest.raises(ValueError, match="negative"):
            apply_discount(-10, 10)
    else:
        try:
            apply_discount(-10, 10)
        except ValueError:
            pass  # Expected path.
        else:  # pragma: no cover
            raise AssertionError("ValueError was not raised")


# ---------------------------------------------------------------------------
# 5. Parametrize: one test, many cases (pytest only)
# ---------------------------------------------------------------------------

if pytest is not None:

    @pytest.mark.parametrize(
        "price,percent,expected",
        [
            (100, 0, 100.0),
            (100, 50, 50.0),
            (200, 25, 150.0),
            (80, 100, 0.0),
        ],
    )
    def test_apply_discount_cases(price, percent, expected) -> None:
        assert apply_discount(price, percent) == expected

    # -----------------------------------------------------------------------
    # 6. Fixtures: shared setup, recreated for every test
    # -----------------------------------------------------------------------

    @pytest.fixture
    def cart() -> list[dict]:
        """A fresh shopping cart for each test that asks for it."""
        return [
            {"name": "keyboard", "price": 45.0},
            {"name": "mouse", "price": 25.0},
        ]

    def test_cart_total(cart) -> None:
        assert sum(item["price"] for item in cart) == 70.0

    def test_cart_can_be_modified_without_side_effects(cart) -> None:
        cart.append({"name": "monitor", "price": 180.0})
        assert len(cart) == 3
        # The next test still receives a 2-item cart, because the
        # fixture runs again from scratch.


# ---------------------------------------------------------------------------
# Run the same checks without pytest:  python pytest_testing.py
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    test_apply_discount_reduces_the_price()
    test_apply_discount_with_zero_percent_keeps_price()
    test_slugify_lowercases_and_joins_with_hyphens()
    test_float_results_need_approx()
    test_negative_price_raises_value_error()

    print("apply_discount(100, 20) =", apply_discount(100, 20))
    # Expected output: apply_discount(100, 20) = 80.0
    print("slugify('Python For Everyone') =", slugify("Python For Everyone"))
    # Expected output: slugify('Python For Everyone') = python-for-everyone
    print("All checks passed. Install pytest and run: pytest -v")
