"""The reference rules hold for the whole database: every mention of a definition is a reference or is declared.

The rules and the declarations they rest on (``forms``, ``plain_mentions``, ``EVERYDAY_WORDS``) are described in
``src/definit_db/find_missing_references.py``. ``check`` lists every violation: a new definition fails this test
until every definition it mentions is referenced or declared, and every word it uses is a phrase of a definition
or an everyday word.
"""

from definit_db.data.everyday_words import EVERYDAY_WORDS
from definit_db.find_missing_references import check
from definit_db.find_missing_references import load_definitions
from definit_db.find_missing_references import unused_everyday_words


def test_everyday_words_are_used_in_content() -> None:
    unused = unused_everyday_words(load_definitions(), EVERYDAY_WORDS)
    assert not unused, f"Unused everyday words: {', '.join(unused)}"


def test_every_mention_of_a_definition_is_a_reference_or_a_declared_plain_mention() -> None:
    problems = check(load_definitions())
    assert problems == [], "\n".join(problems)


def test_everyday_words_are_lowercase_and_sorted() -> None:
    assert list(EVERYDAY_WORDS) == sorted(set(EVERYDAY_WORDS))
    assert all(word == word.lower() for word in EVERYDAY_WORDS)
