"""Checking whether a string of brackets - `()`, `[]`, `{}` - is
balanced (every opening bracket closed in the correct order by a
matching closing bracket, with nothing left open at the end),
built from scratch via a single stack: this is the canonical use
case a stack's LIFO order is suited for, since the *most recently
opened* bracket must always be the *next one closed*."""

from __future__ import annotations

__all__ = ["is_balanced"]

_CLOSING_TO_OPENING = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    """Returns whether `text` is a balanced sequence of brackets.

    Every opening bracket is pushed onto a stack. Every closing
    bracket must match the bracket on top of the stack (popped
    immediately on a match) - if the stack is empty (a closing
    bracket with nothing open to match) or the top doesn't match
    the closing bracket's expected opening bracket, the string is
    immediately unbalanced. Characters that are not brackets at
    all are simply ignored, letting this check brackets embedded
    within arbitrary other text. At the very end, the string is
    balanced only if the stack is completely empty - any opening
    brackets left unmatched mean something was opened but never
    closed.
    """
    stack: list[str] = []

    for character in text:
        if character in "([{":
            stack.append(character)
        elif character in _CLOSING_TO_OPENING:
            if not stack or stack.pop() != _CLOSING_TO_OPENING[character]:
                return False

    return not stack
