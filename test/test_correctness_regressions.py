import re

import pytest

from definit_db.data.field.index import get_index
from definit_db.questions import parse_question

_DEFINITIONS = {definition.key.uid: definition for definition in get_index().values()}


def _plain(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text).replace("`", "")
    return " ".join(text.split())


def _parsed(uid: str):
    return parse_question(_DEFINITIONS[uid].content, uid)


def _correct_option(uid: str) -> str:
    question = _parsed(uid).question
    return _plain(question.options[question.correct])


@pytest.mark.parametrize(
    ("uid", "letter", "snippets"),
    [
        ("mathematics/circumference", "A", ("15 units",)),
        ("mathematics/binary_tree_traversal", "A", ("X, Y, Z, W",)),
        ("mathematics/binary_heap", "C", ("root of 1", "children 3 and 2")),
        ("mathematics/infinity", "B", ("For any n in the set", "n+2 is also in the set")),
        ("computer_science/priority_queue", "A", ("X",)),
        ("computer_science/context", "A", ("parameters", "rules used to choose the next token")),
        ("computer_science/double", "B", ("allowing more significant digits",)),
        ("computer_science/training_data", "A", ("missing examples can give wrong answers on unseen cases",)),
        ("computer_science/subword_tokenization", "A", ("unknown tokens can still be needed",)),
        ("computer_science/quantization", "D", ("supported hardware", "quality may get worse")),
        ("computer_science/vector_database", "A", ("often without comparing the query",)),
        ("computer_science/chunking", "A", ("find a relevant part",)),
        ("computer_science/fine_tuning", "A", ("updating some or all parameters",)),
        ("computer_science/eval_dataset", "C", ("different cases can make scores hard to compare",)),
        ("computer_science/llm_as_a_judge", "C", ("can be faster and cheaper",)),
        ("computer_science/prompt_caching", "D", ("provider supports this technique", "shared beginning")),
        ("computer_science/throughput", "B", ("150 tokens per second",)),
        ("computer_science/vocabulary", "B", ("unknown token id",)),
        ("computer_science/tokenization", "B", ("Its fixed rules give the same tokens for the same text",)),
    ],
)
def test_corrected_answer_keys(uid: str, letter: str, snippets: tuple[str, ...]) -> None:
    question = _parsed(uid).question

    assert question.correct == "ABCD".index(letter)
    correct = _plain(question.options[question.correct])
    for snippet in snippets:
        assert snippet in correct


@pytest.mark.parametrize(
    ("uid", "snippets"),
    [
        ("mathematics/binary_tree_traversal", ("left children before right children",)),
        ("mathematics/binary_heap", ("property from the example", "at least as large")),
        ("computer_science/priority_queue", ("same priority in the order they arrived",)),
        ("computer_science/throughput", ("shared equally among the 20 requests",)),
        ("computer_science/tokenization", ("with fixed rules",)),
        ("computer_science/artificial_intelligence", ("learns patterns from data rather than only fixed rules",)),
    ],
)
def test_questions_state_the_assumptions_that_make_the_answer_unique(
    uid: str, snippets: tuple[str, ...]
) -> None:
    question = _plain(_parsed(uid).question.text)

    for snippet in snippets:
        assert snippet in question


@pytest.mark.parametrize(
    ("uid", "snippets"),
    [
        ("mathematics/big_o_notation", ("not only the worst-case growth rate",)),
        ("mathematics/nondeterministic_turing_machine", ("No known physical device implements",)),
        ("mathematics/amortized_time", ("over the sequence being analyzed",)),
        ("mathematics/logarithmic_complexity", ("in general, it adds a constant number of operations",)),
        ("mathematics/np_hard_class", ("it may not be possible to verify",)),
        ("mathematics/a_star_algorithm", ("If the search removes nodes and never uses them again",)),
        ("mathematics/leaf", ("no children and therefore no descendants",)),
        ("mathematics/tree", ("connected directed acyclic graph with exactly one node",)),
        ("mathematics/minimum_spanning_tree", ("connected, undirected weighted graph",)),
        ("mathematics/parent", ("zero, one, or multiple nodes directly above it",)),
        ("mathematics/child", ("one or more parent nodes in a general graph",)),
        ("mathematics/radix_sort", ("depends on k and the implementation",)),
        ("mathematics/partitioning", ("non-empty, pairwise disjoint subsets whose union is the original set",)),
        ("mathematics/half_and_half_approach", ("Merge sort applies", "combines both solutions")),
        ("computer_science/arithmetic_right_shift", ("with rounding down",)),
        ("computer_science/right_shift", ("For non-negative integer values",)),
        ("computer_science/stack_memory", ("automatic memory allocation",)),
        ("computer_science/unicode", ("not itself a character encoding",)),
        ("computer_science/utf", ("family of character encoding schemes",)),
        ("computer_science/boyer_moore_majority_vote_algorithm", ("second pass must verify",)),
        ("computer_science/double", ("additional exponent bits allow larger and smaller values",)),
        ("computer_science/artificial_intelligence", ("can follow explicit rules written by a person or learn patterns",)),
        ("computer_science/next_token_prediction", ("training task for such a language model",)),
        ("computer_science/generative_ai", ("rather than only returning a stored answer",)),
        ("computer_science/pretraining", ("common initial phase",)),
        ("computer_science/instruction_tuning", ("improves the ability",)),
        ("computer_science/knowledge_distillation", ("aims to approach the quality of the teacher",)),
        ("computer_science/max_tokens", ("can be cut off before a natural ending",)),
        ("computer_science/reasoning_model", ("Not every request gets better results",)),
        ("computer_science/model_provider", ("usually paid for according to the provider's rules",)),
        ("computer_science/throughput", ("can increase latency",)),
        ("computer_science/retrieval_augmented_generation", ("answers should still be checked",)),
    ],
)
def test_corrected_definition_claims(uid: str, snippets: tuple[str, ...]) -> None:
    content = _plain(_parsed(uid).content)

    for snippet in snippets:
        assert snippet in content


@pytest.mark.parametrize(
    ("uid", "claim"),
    [
        ("mathematics/big_o_notation", "characterizes the worst-case growth rate"),
        ("mathematics/nondeterministic_turing_machine", "none ever will"),
        ("mathematics/amortized_time", "over any sequence"),
        ("mathematics/half_and_half_approach", "Binary search"),
        ("computer_science/stack_memory", "static memory allocation"),
        ("computer_science/context", "nothing outside the context can"),
        ("computer_science/training_data", "cannot be learned from it"),
        ("computer_science/subword_tokenization", "covers every text"),
        ("computer_science/quantization", "runs faster on the same hardware"),
        ("computer_science/vector_database", "are found without comparing"),
        ("computer_science/chunking", "Chunking is needed because"),
        ("computer_science/fine_tuning", "are changed a little"),
        ("computer_science/generative_ai", "does not look the answer up in a database"),
        ("computer_science/pretraining", "first and largest phase"),
        ("computer_science/max_tokens", "is cut in the middle of a sentence"),
        ("computer_science/reasoning_model", "makes every request slower"),
        ("computer_science/model_provider", "has to be paid for"),
        ("computer_science/throughput", "the slower each single request is"),
    ],
)
def test_incorrect_absolute_claims_stay_removed(uid: str, claim: str) -> None:
    assert claim not in _plain(_parsed(uid).content)
