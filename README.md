# valid-parentheses-stack

Checking whether a string of brackets - `()`, `[]`, `{}` - is
balanced, built entirely from scratch via a single stack.

## Decisions worth knowing

- **A stack's LIFO order exactly matches the problem's own
  structure**: the most recently opened bracket must always be the
  next one closed, which is precisely what a stack's "last pushed,
  first popped" behavior enforces naturally.
- **An opening bracket is pushed; a closing bracket must match
  whatever is currently on top of the stack**, popped immediately
  on a match - either an empty stack (nothing open to match) or a
  mismatched top bracket means the string is immediately
  unbalanced, and the check can return `False` right there without
  scanning the rest of the string.
- **Non-bracket characters are simply ignored** - this lets the
  check validate brackets embedded within arbitrary other text
  (source code, prose, etc.), rather than requiring the input to
  consist of brackets alone.
- **The string is balanced only if the stack is completely empty
  at the end** - any opening brackets left on the stack mean
  something was opened but never closed, which is its own
  distinct failure mode from a mismatched or premature closing
  bracket.

## Usage

```python
from valid_parentheses_stack import is_balanced

is_balanced("()[]{}")  # True
is_balanced("([)]")    # False
is_balanced("{[()]}")  # True
```

## Tests

`pytest` (10 tests) plus an end-to-end demo: a source-code-
bracket-validation scenario, classic balanced/unbalanced cases,
degenerate cases, and 300 random strings (mixing brackets and
other characters) matched against an independent iterative-
substring-removal reference.

- `test_many_random_strings_match_an_independent_reference` is the
  strongest available correctness check - confirming the single-
  stack approach agrees with a completely different technique
  (repeatedly removing matched adjacent pairs until nothing more
  can be removed) across many random strings.

## Known limitations

- Only recognizes `()`, `[]`, and `{}` as bracket pairs; any other
  paired-delimiter convention (angle brackets, custom markers)
  would need the `_CLOSING_TO_OPENING` mapping extended.
- Treats every non-bracket character as entirely irrelevant to
  balance; it does not validate any other aspect of the input
  (such as whether it is otherwise well-formed source code or
  text).
