import random

from valid_parentheses_stack import is_balanced


def _brute_force(text):
    simplified = "".join(c for c in text if c in "()[]{}")
    previous = None
    while previous != simplified:
        previous = simplified
        simplified = simplified.replace("()", "").replace("[]", "").replace("{}", "")
    return simplified == ""


class TestIsBalanced:
    def test_a_single_pair(self):
        assert is_balanced("()") is True

    def test_multiple_adjacent_pairs(self):
        assert is_balanced("()[]{}") is True

    def test_mismatched_bracket_types(self):
        assert is_balanced("(]") is False

    def test_interleaved_mismatched_brackets(self):
        assert is_balanced("([)]") is False

    def test_properly_nested_brackets(self):
        assert is_balanced("{[]}") is True

    def test_an_empty_string_is_trivially_balanced(self):
        assert is_balanced("") is True

    def test_an_unclosed_opening_bracket(self):
        assert is_balanced("(") is False

    def test_an_unmatched_closing_bracket(self):
        assert is_balanced(")") is False

    def test_non_bracket_characters_are_ignored(self):
        assert is_balanced("a(b)c[d]e") is True


class TestRandomStressAgainstIterativeSubstringRemoval:
    def test_many_random_strings_match_an_independent_reference(self):
        """The core correctness property: the single-stack
        approach must agree with a completely different technique
        - repeatedly removing any adjacent matched pair
        (`()`, `[]`, `{}`) from the string until nothing more can
        be removed, and checking whether the result is empty -
        across many random strings mixing brackets and other
        characters."""
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(0, 10)
            text = "".join(rng.choice("()[]{}xyz") for _ in range(n))
            assert is_balanced(text) == _brute_force(text)
