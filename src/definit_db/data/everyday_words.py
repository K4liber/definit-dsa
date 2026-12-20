"""Words that are too general to belong to a definition.

A phrase of a definition (its name, an alias or a declared form) is searched for in every definition: a
mention of it has to be a reference or a declared plain mention. These words are different: they may be
used inside a reference as shorthand ("time" for ``time complexity``), but they are not searched for in
plain text. A word that is specialized deserves a definition instead of a place here, and a phrase is
never both a phrase of a definition and an everyday word.
"""

EVERYDAY_WORDS: tuple[str, ...] = (
    "buffer",
    "distance",
    "distances",
    "error",
    "errors",
    "full",
    "implementation",
    "implementations",
    "memory",
    "overhead",
    "space",
    "system",
    "systems",
    "time",
    "times",
    "value",
    "values",
)
