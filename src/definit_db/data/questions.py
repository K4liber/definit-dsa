"""ABCD review questions asked instead of "Mark as learned".

Each definition in scope gets one question with four options (A-D). A question
may reference only definitions that are predecessors (transitive
prerequisites) of the definition it belongs to, so the learner has already
learned everything the question mentions. References use the same markdown
link syntax as definition contents: [label](field/name). The acyclic
principle, the ABCD shape and the scope are enforced by test/test_questions.py.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Question:
    """One ABCD question attached to a definition."""

    text: str
    options: tuple[str, str, str, str]
    correct: int  # Index of the correct option: 0 (A) to 3 (D).


# Questions exist only for the first definitions in topological order, so the
# experience can be reviewed before more questions are written. The scope
# grows as questions are added.
QUESTION_SCOPE = 100

QUESTIONS: dict[str, Question] = {
    "mathematics/additive_inverse": Question(
        text="Which number is the additive inverse of 7: the number that gives a sum of zero when added to 7?",
        options=("7", "0", "-7", "1/7"),
        correct=2,
    ),
    "computer_science/computational_state": Question(
        text="A light can only be on or off. What does its current state show?",
        options=(
            "The color of the light",
            "What will happen when we press the switch",
            "How many lights there are",
            "How old the light is",
        ),
        correct=1,
    ),
    "computer_science/state_transition": Question(
        text='Pressing a switch takes a light from off to on. What is this change from one [state](computer_science/computational_state) to another called?',
        options=(
            "A rule that never changes",
            "The [state](computer_science/computational_state) itself",
            "An unchanged state",
            "A transition",
        ),
        correct=3,
    ),
    "mathematics/object": Question(
        text="What makes something an object in a mathematical context?",
        options=(
            "It can be considered, named, or manipulated",
            "It has a physical shape",
            "It is written in Roman numerals",
            "It changes over time",
        ),
        correct=0,
    ),
    "mathematics/result": Question(
        text="Adding 2 and 3 by hand is a process that gives 5. When is 5 the result of this process?",
        options=(
            "Before the process starts",
            "Whenever the process is carried out differently",
            "At the end of the process, when what was being worked on is finished",
            "Only when the process gives a different [object](mathematics/object) each time",
        ),
        correct=2,
    ),
    "mathematics/order": Question(
        text='The letters "b", "a", "c" and "a", "c", "b" are the same three [objects](mathematics/object). When do the two groups have a different order?',
        options=(
            "Only when they contain different objects",
            "When at least two of the [objects](mathematics/object) have exchanged places",
            "When one group has more objects than the other",
            "Never: the same objects always have the same order",
        ),
        correct=1,
    ),
    "mathematics/symbol": Question(
        text='The mark "7", the Roman "VII" and the word "seven" are three different symbols for one number. Where does what a symbol stands for come from?',
        options=(
            "From its shape",
            "From the number of letters it has",
            "From its size",
            "From convention, not from its shape",
        ),
        correct=3,
    ),
    "mathematics/output": Question(
        text="For f(x) = x + 1, the value 4 comes out at the end when x is 3. What is 4?",
        options=(
            "The [result](mathematics/result) that f produces for x = 3",
            "The input that f works on",
            "A fixed value that never changes",
            "An [object](mathematics/object) that f manipulates",
        ),
        correct=0,
    ),
    "mathematics/outcome": Question(
        text="You need a 4 to win a game. You roll a die and it shows 4. Which statement is correct?",
        options=(
            "The outcome of the roll is a win and the outcome of the game is 4",
            "Both the roll and the game have outcome 4",
            "The outcome of the roll is 4, and the outcome of the game is a win",
            "Neither the roll nor the game has an outcome",
        ),
        correct=2,
    ),
    "mathematics/variation": Question(
        text="Which situation shows variation?",
        options=(
            "The number of days in a week, because it is always 7",
            "The daily temperature: 15 degrees on one day and 20 degrees on the next",
            "A fixed quantity used as a standard for measuring",
            "Two groups of [objects](mathematics/object) with the same arrangement",
        ),
        correct=1,
    ),
    "mathematics/observable": Question(
        text="Which of the following is observable?",
        options=(
            "Whether a light is on or off: anyone in the room can see it",
            "A quantity that cannot in principle be determined",
            "A phenomenon that no one can perceive or detect",
            "A value whose presence stays hidden forever",
        ),
        correct=0,
    ),
    "mathematics/point": Question(
        text="What is a point?",
        options=(
            "A flat surface that extends indefinitely",
            "A line with a length",
            "A circle with a radius",
            "An exact position: it has no size or shape",
        ),
        correct=3,
    ),
    "mathematics/unit": Question(
        text="A wait of 5 seconds is five times as long as a wait of one second. What is the second in this comparison?",
        options=(
            "A quantity that changes from one wait to the next",
            "A fixed quantity used as a standard for measuring other quantities of the same kind",
            "The result of measuring the wait",
            "A standard used only for measuring distances",
        ),
        correct=1,
    ),
    "mathematics/weight": Question(
        text="In a student's final grade, the exam counts with weight 3 and the homework with weight 1. What does this mean?",
        options=(
            "The homework counts three times as much as the exam",
            "Both count equally",
            "The exam counts three times as much as the homework",
            "The exam does not count at all",
        ),
        correct=2,
    ),
    "mathematics/operation": Question(
        text="Addition applied to the [objects](mathematics/object) 2 and 3 produces the [result](mathematics/result) 5. What is addition in this example?",
        options=(
            "An action performed on [objects](mathematics/object) to produce a [result](mathematics/result): an operation",
            "One of the objects it is applied to",
            "The result it produces",
            "A group of objects considered together",
        ),
        correct=0,
    ),
    "mathematics/expression": Question(
        text='What is "2 + 3"?',
        options=(
            "An [operation](mathematics/operation) with no objects",
            "A [result](mathematics/result) that needs no evaluation",
            "A combination of [objects](mathematics/object) and [operations](mathematics/operation) that represents a value and produces the [result](mathematics/result) 5 when evaluated",
            "A single [object](mathematics/object)",
        ),
        correct=2,
    ),
    "computer_science/syntax": Question(
        text="A language requires matching parentheses. Which text follows the rules for arranging [symbols](mathematics/symbol) into valid [expressions](mathematics/expression)?",
        options=("2 * (3 + 4", "2 * (3 + 4)", "(2 * 3 + 4", "2 * )3 + 4("),
        correct=1,
    ),
    "computer_science/parsing": Question(
        text='According to the [syntax](computer_science/syntax) of arithmetic, "3 * 4" is grouped together in "2 + 3 * 4" before addition. What is it called when we identify how the parts of a text fit together in this way?',
        options=(
            "Evaluating the [expression](mathematics/expression)",
            "Hashing the text",
            "Sorting the [symbols](mathematics/symbol)",
            "Parsing",
        ),
        correct=3,
    ),
    "mathematics/boolean_expression": Question(
        text="Which of the following is a boolean [expression](mathematics/expression)?",
        options=(
            "3 < 5, which evaluates to true",
            "2 + 3, which evaluates to 5",
            "x + 2, which represents a value",
            'The letter "a"',
        ),
        correct=0,
    ),
    "mathematics/condition": Question(
        text='A counter that stops at 5 checks "count <= 5" at each step: the action continues while it is true and stops when it is false. What is "count <= 5" here?',
        options=(
            "A fixed [object](mathematics/object) that never changes",
            "An [operation](mathematics/operation) on two numbers",
            "A [boolean expression](mathematics/boolean_expression) that is checked at a given moment and used to decide what happens next",
            "The [result](mathematics/result) of counting",
        ),
        correct=2,
    ),
    "mathematics/operand": Question(
        text="In the [expression](mathematics/expression) 2 + 3, the [operation](mathematics/operation) of addition is applied to 2 and 3. What are 2 and 3 called?",
        options=(
            "The results of the addition",
            "The operands: the [objects](mathematics/object) that the [operation](mathematics/operation) is applied to",
            "The operators of the addition",
            "The values the addition produces",
        ),
        correct=1,
    ),
    "mathematics/commutative_operation": Question(
        text="Why is addition a commutative [operation](mathematics/operation)?",
        options=(
            "Because 2 + 3 and 3 + 2 both give the [result](mathematics/result) 5: the [result](mathematics/result) does not depend on the [order](mathematics/order) of the [operands](mathematics/operand)",
            "Because it always produces the [result](mathematics/result) 5",
            "Because its [operands](mathematics/operand) are always equal",
            "Because it has only one [operand](mathematics/operand)",
        ),
        correct=0,
    ),
    "mathematics/collection": Question(
        text="The books placed on a single shelf are considered together as a group of [objects](mathematics/object). What is such a group called?",
        options=(
            "A single [object](mathematics/object)",
            "An action performed on objects",
            "The result of placing books",
            "A collection",
        ),
        correct=3,
    ),
    "mathematics/item": Question(
        text="In the [collection](mathematics/collection) (1, 2, 3), what is the number 2?",
        options=(
            "The whole [collection](mathematics/collection)",
            "An item: a single [object](mathematics/object) considered as one of the members of the [collection](mathematics/collection)",
            "A group of [objects](mathematics/object) considered together",
            "Something outside the [collection](mathematics/collection)",
        ),
        correct=1,
    ),
    "mathematics/multiplicity": Question(
        text="In the [collection](mathematics/collection) A, B, A, A, what is the multiplicity of the [item](mathematics/item) A: the number of times it occurs there?",
        options=("1", "2", "3", "0"),
        correct=2,
    ),
    "mathematics/sequence": Question(
        text="(3, 3, 5) and (5, 3, 3) contain the same [objects](mathematics/object), yet they are different sequences. Why?",
        options=(
            "Because a sequence is a [collection](mathematics/collection) in which repetitions are allowed and [order](mathematics/order) matters",
            "Because sequences never allow repetitions",
            "Because they contain different objects",
            "Because one of them is not a [collection](mathematics/collection)",
        ),
        correct=0,
    ),
    "mathematics/adjacent": Question(
        text='In the [sequence](mathematics/sequence) [a, b, c, d], which [elements](mathematics/item) are adjacent to "b": next to it according to the [order](mathematics/order)?',
        options=('"a" and "d"', '"a" and "c"', '"c" and "d"', 'Only "d"'),
        correct=1,
    ),
    "mathematics/finite_sequence": Question(
        text="What makes (2, 4, 6, 8, 10) a finite [sequence](mathematics/sequence)?",
        options=(
            "Its [elements](mathematics/item) are even numbers",
            "It has no [order](mathematics/order)",
            "It contains repetitions",
            "It has a finite number of [objects](mathematics/object): one could in principle count them and finish counting",
        ),
        correct=3,
    ),
    "mathematics/first_in_first_out": Question(
        text="A line of customers waiting at a counter follows a principle of [order](mathematics/order): the person who joined the line earliest is the first one served. Which principle is this?",
        options=("Last in first out", "First in first out", "Random order", "Priority order"),
        correct=1,
    ),
    "mathematics/relation": Question(
        text='"Is less than" applied to the [collection](mathematics/collection) (1, 2, 3) connects 1 to 2, 1 to 3, and 2 to 3. What is "is less than"?',
        options=(
            "An [object](mathematics/object) of the [collection](mathematics/collection)",
            "A single [item](mathematics/item) of the [collection](mathematics/collection)",
            "A relation: a connection or association between [elements](mathematics/item) of a [collection](mathematics/collection)",
            "A group of objects considered together",
        ),
        correct=2,
    ),
    "mathematics/trade_off": Question(
        text="Choosing a shorter but more expensive route instead of a longer but cheaper route involves a trade-off. Why?",
        options=(
            "Because a better [outcome](mathematics/outcome) in one respect (travel time) requires accepting a worse [outcome](mathematics/outcome) in another (cost)",
            "Because both routes give the same [outcome](mathematics/outcome) in every respect",
            "Because the shorter route is also cheaper",
            "Because no choice between [outcomes](mathematics/outcome) is involved",
        ),
        correct=0,
    ),
    "mathematics/hash": Question(
        text="Why can two different documents share the same hash?",
        options=(
            "Because a hash is always unique to one document",
            "Because documents of arbitrary size never differ",
            "Because the hash is a fixed-size value, much smaller than the [object](mathematics/object) it represents",
            "Because a hash has arbitrary size",
        ),
        correct=2,
    ),
    "mathematics/term": Question(
        text="In the [expression](mathematics/expression) 4x - 2y + 9, what are the terms: the parts joined by addition or subtraction?",
        options=("4, 2, and 9", "4x, -2y, and 9", "x and y only", "4x and 2y only"),
        correct=1,
    ),
    "mathematics/exponential": Question(
        text="Why is the [sequence](mathematics/sequence) 1, 2, 4, 8, 16 exponential?",
        options=(
            "Because each [term](mathematics/term) is obtained by multiplying the previous one by the same number: 2",
            "Because each [term](mathematics/term) is obtained by adding the same number",
            "Because all its terms are even",
            "Because it has five terms",
        ),
        correct=0,
    ),
    "mathematics/label": Question(
        text='The [object](mathematics/object) "3" can be given the name "x", so we can refer to it by name instead of by its value. What is "x"?',
        options=(
            "The value of the [object](mathematics/object)",
            "A group of [objects](mathematics/object) considered together",
            "An action performed on the [object](mathematics/object)",
            "A label: a [symbol](mathematics/symbol) attached to an [object](mathematics/object) to identify it",
        ),
        correct=3,
    ),
    "mathematics/reverse_polish_notation": Question(
        text='Reverse Polish notation writes a [sequence](mathematics/sequence) of [operands](mathematics/operand) and [operations](mathematics/operation) so that each [operation](mathematics/operation) appears after the [operands](mathematics/operand) it applies to. How is the [expression](mathematics/expression) "3 + 4" written in Reverse Polish notation?',
        options=("+ 3 4", "3 4 +", "3 + 4", "(3 + 4)"),
        correct=1,
    ),
    "mathematics/problem": Question(
        text="Which of the following is a problem: a question or a challenge defined in a formal way?",
        options=(
            '"Find a number that, when multiplied by itself, equals 9"',
            "The number 3",
            "A recipe for baking a cake",
            "The answer 5",
        ),
        correct=0,
    ),
    "mathematics/solution": Question(
        text='The [problem](mathematics/problem) "find a number that, when multiplied by itself, equals 9" can be answered with "3". What is "3"?',
        options=(
            "The [problem](mathematics/problem) itself",
            "The method used to arrive at the answer",
            "A solution: a value that satisfies the [problem](mathematics/problem), independent of the method used to arrive at it",
            "A [sequence](mathematics/sequence) of values that does not satisfy the [problem](mathematics/problem)",
        ),
        correct=2,
    ),
    "mathematics/resources": Question(
        text="Baking a cake uses 30 minutes of time, one oven, and the ingredients. A second recipe reaches the same [result](mathematics/result) in 20 minutes. What does the second recipe save?",
        options=(
            "The [result](mathematics/result)",
            "Resources: the things needed and used up to carry something out, such as time",
            "The number of cakes produced",
            "Nothing: both recipes are equally good",
        ),
        correct=1,
    ),
    "mathematics/efficiency": Question(
        text="Two ways of finding a name in a phone book reach the same [result](mathematics/result): reading every page from the first, or opening the book near the letter the name starts with. Why is the second way more efficient?",
        options=(
            "Because it reaches the [result](mathematics/result) with little waste of [resources](mathematics/resources): it reads a few pages instead of all two hundred",
            "Because it gives a different [result](mathematics/result)",
            "Because it needs more [resources](mathematics/resources) for the same [result](mathematics/result)",
            "Because phone books have no order",
        ),
        correct=0,
    ),
    "mathematics/node": Question(
        text='Consider three cities [labeled](mathematics/label) "A", "B", and "C", placed in a structure. What is each city in the structure?',
        options=(
            "A connection between two cities",
            "A [label](mathematics/label) of the structure",
            "A [symbol](mathematics/symbol) for a road",
            "A node: an abstract entity that can represent an [object](mathematics/object) or position in a structure",
        ),
        correct=3,
    ),
    "mathematics/edge": Question(
        text='Two cities "A" and "B" are each a [node](mathematics/node), and a road runs directly between them. What is the road?',
        options=(
            "Another [node](mathematics/node)",
            "An edge: a connection between two [nodes](mathematics/node) that defines a [relationship](mathematics/relation) between them",
            "A [label](mathematics/label) of a city",
            "A [collection](mathematics/collection) of cities",
        ),
        correct=1,
    ),
    "mathematics/edge_relaxation": Question(
        text="The estimate for u is 4 and the [edge](mathematics/edge) from u to v has [weight](mathematics/weight) 3. The current estimate for v is 9. What does relaxing the [edge](mathematics/edge) do?",
        options=(
            "It lowers the estimate for v to 4 + 3 = 7, because reaching u and then following the [edge](mathematics/edge) gives a lower cost",
            "It raises the estimate for v to 12",
            "It leaves the estimate for v at 9",
            "It sets the estimate for v to 3",
        ),
        correct=0,
    ),
    "mathematics/graph": Question(
        text='Three cities "A", "B", and "C" are [nodes](mathematics/node), and the roads "A-B" and "B-C" are [edges](mathematics/edge). What do these [nodes](mathematics/node) and [edges](mathematics/edge) together form?',
        options=(
            "A single [node](mathematics/node)",
            "A [collection](mathematics/collection) of roads without cities",
            'A graph that captures the [relation](mathematics/relation) "is connected by road to" across all three cities',
            "An [object](mathematics/object) without any connections",
        ),
        correct=2,
    ),
    "mathematics/dense_graph": Question(
        text="When is a [graph](mathematics/graph) dense?",
        options=(
            "When it contains no [edges](mathematics/edge)",
            "When it contains a large fraction of the possible [edges](mathematics/edge) between its [nodes](mathematics/node)",
            "When every [node](mathematics/node) has exactly one [edge](mathematics/edge)",
            "When its [nodes](mathematics/node) are cities",
        ),
        correct=1,
    ),
    "mathematics/directed_graph": Question(
        text="What makes a [graph](mathematics/graph) a directed graph?",
        options=(
            'Its [edges](mathematics/edge) have a direction: each [edge](mathematics/edge) connects an [ordered](mathematics/order) pair of [nodes](mathematics/node), as a one-way street from "A" to "B"',
            "It has no [edges](mathematics/edge)",
            "All its [edges](mathematics/edge) can be traveled in both directions",
            "Its [nodes](mathematics/node) have no labels",
        ),
        correct=0,
    ),
    "mathematics/in_degree": Question(
        text='Take a [directed graph](mathematics/directed_graph) with the [edges](mathematics/edge) "A→C" and "B→C". What is the in-degree of the [node](mathematics/node) "C": the number of [edges](mathematics/edge) that point into it?',
        options=("0", "1", "2", "3"),
        correct=2,
    ),
    "mathematics/square": Question(
        text="What is the square of 5?",
        options=(
            "5 + 5 = 10",
            "25: the [result](mathematics/result) of multiplying 5 by itself",
            "1/5",
            "5 × 2 = 10",
        ),
        correct=1,
    ),
    "mathematics/variable": Question(
        text="In the equation x + 2 = 5, what is x?",
        options=(
            "A [symbol](mathematics/symbol) that stands for a value that is not fixed: here an unknown value, 3",
            "A quantity that keeps the same value in every equation",
            "The [result](mathematics/result) 5",
            "The [square](mathematics/square) of 2",
        ),
        correct=0,
    ),
    "mathematics/constant": Question(
        text="In the [expression](mathematics/expression) 3x + 5, which values are constants?",
        options=(
            "x, because it can take different values",
            "3, x, and 5",
            "None of them",
            "3 and 5, because they keep the same value no matter what the [variable](mathematics/variable) x is",
        ),
        correct=3,
    ),
    "mathematics/product": Question(
        text="3 × 4 = 12. What is 12?",
        options=(
            "A number being multiplied",
            "The [result](mathematics/result) of applying the multiplication [operation](mathematics/operation) to 3 and 4: their product",
            "The sum of 3 and 4",
            "An [object](mathematics/object) that is multiplied by itself",
        ),
        correct=1,
    ),
    "mathematics/reciprocal": Question(
        text="What is the [product](mathematics/product) of a number and its reciprocal?",
        options=("0", "The number itself", "1", "It is always undefined"),
        correct=2,
    ),
    "mathematics/factor": Question(
        text="In 2 × (x + 1), what are the factors: the numbers or [expressions](mathematics/expression) multiplied together to form a [product](mathematics/product)?",
        options=(
            "2 and the entire [expression](mathematics/expression) (x + 1)",
            "Only 2",
            "x and 1",
            "The [product](mathematics/product) only",
        ),
        correct=0,
    ),
    "mathematics/exponent": Question(
        text="In 2^5, what does the exponent 5 say?",
        options=(
            "That the [result](mathematics/result) is 5",
            "That the base 2 is used as a [factor](mathematics/factor) five times in the [product](mathematics/product): 2 × 2 × 2 × 2 × 2 = 32",
            "That 2 is divided by 5",
            "That the base is 5",
        ),
        correct=1,
    ),
    "mathematics/logarithm": Question(
        text="The logarithm of a positive number x to a positive base b other than 1 is the [exponent](mathematics/exponent) y that makes b^y = x. What is the logarithm of 8 to base 2?",
        options=("2", "8", "3, because 2^3 = 8", "4"),
        correct=2,
    ),
    "mathematics/reordering": Question(
        text="The [sequence](mathematics/sequence) [1, 2, 3] can be reordered to [3, 1, 2]. What has changed?",
        options=(
            "Only the [order](mathematics/order) of the [items](mathematics/item): which [items](mathematics/item) are present stays the same",
            "The [items](mathematics/item) themselves",
            "The number of [items](mathematics/item)",
            "Nothing at all",
        ),
        correct=0,
    ),
    "mathematics/uniqueness": Question(
        text="The equation x + 5 = 8 has exactly one [solution](mathematics/solution): x = 3, and no other value works. What does this illustrate?",
        options=(
            "A [problem](mathematics/problem) with no answer",
            "Uniqueness: there is exactly one [object](mathematics/object) satisfying a given description",
            "A [sequence](mathematics/sequence) of solutions",
            "That every [object](mathematics/object) occurs at most once in a [collection](mathematics/collection)",
        ),
        correct=1,
    ),
    "mathematics/parent": Question(
        text='In a [graph](mathematics/graph) where "A" branches to "B" and "C", and "B" branches to "D", which [node](mathematics/node) is the parent of "D": the unique [node](mathematics/node) from which "D" can be reached by following exactly one [edge](mathematics/edge) upward?',
        options=('"A"', '"C"', '"B"', '"D" has no parent'),
        correct=2,
    ),
    "mathematics/child": Question(
        text='Where "A" branches to "B" and "C", and "B" branches to "D", what are the children of "A": the [nodes](mathematics/node) whose [parent](mathematics/parent) is "A"?',
        options=('"B" only', '"B" and "C"', '"B", "C", and "D"', '"D" only'),
        correct=1,
    ),
    "mathematics/distinctness": Question(
        text='Why does the [collection](mathematics/collection) {"a", "a", "b"} not have distinct [elements](mathematics/item)?',
        options=(
            'Because the two copies of "a" are equal, and distinctness means that no two [objects](mathematics/object) in a [collection](mathematics/collection) are equal to one another',
            "Because it has three [elements](mathematics/item)",
            'Because "a" and "b" differ',
            "Because it has no [order](mathematics/order)",
        ),
        correct=0,
    ),
    "mathematics/plane": Question(
        text="What is a plane?",
        options=(
            "An exact position with no size or shape",
            "A [point](mathematics/point) where two lines meet",
            "A flat, two-dimensional surface that extends indefinitely, on which [points](mathematics/point), lines, and figures are studied",
            "A finite sheet of paper and nothing more",
        ),
        correct=2,
    ),
    "mathematics/angle": Question(
        text="At 3 o'clock, the hands of a clock form an angle of 90°. What is an angle?",
        options=(
            "The amount of turn between two lines in a [plane](mathematics/plane) that meet at a common [point](mathematics/point)",
            "The length of the longer hand",
            "Only a full turn of 360°",
            "The [point](mathematics/point) where the hands meet",
        ),
        correct=1,
    ),
    "mathematics/perpendicular": Question(
        text="When are two lines perpendicular?",
        options=(
            "When they meet at an [angle](mathematics/angle) of 90°: a right [angle](mathematics/angle)",
            "When they never meet",
            "When they meet at an [angle](mathematics/angle) of 180°",
            "When turning one of them by 90° makes it parallel to the other",
        ),
        correct=0,
    ),
    "mathematics/set": Question(
        text='Why is (1, 1, 2, 3) not a valid set?',
        options=(
            "Because a set must contain exactly four things",
            "Because the [order](mathematics/order) of things matters in a set",
            "Because numbers cannot be members of a set",
            'Because a set is an [unordered](mathematics/order) [collection](mathematics/collection) of [distinct](mathematics/distinctness) things, and "1" appears twice',
        ),
        correct=3,
    ),
    "mathematics/probability_event": Question(
        text="When rolling a die, the event of rolling an even number consists of the [outcomes](mathematics/outcome) 2, 4, and 6. When does this event occur?",
        options=(
            "Only when the roll is 1",
            "When the actual [outcome](mathematics/outcome) belongs to that [set](mathematics/set), for example a roll of 4",
            "On every roll",
            "When the [set](mathematics/set) of [outcomes](mathematics/outcome) is empty",
        ),
        correct=1,
    ),
    "mathematics/search_frontier": Question(
        text="A [graph](mathematics/graph) search starts at A and finds B and C while exploring A. What does the frontier contain now?",
        options=(
            "The [set](mathematics/set) of [nodes](mathematics/node) B and C: already discovered but still waiting to have their [neighbors](mathematics/adjacent) explored",
            "Only A",
            "All [nodes](mathematics/node) of the [graph](mathematics/graph)",
            "Nothing: the search is finished",
        ),
        correct=0,
    ),
    "mathematics/space": Question(
        text="What is a space?",
        options=(
            "A single [point](mathematics/point) with no rules",
            "A flat surface with no [points](mathematics/point)",
            "A [set](mathematics/set) of [points](mathematics/point) with rules that describe how those [points](mathematics/point) relate to one another",
            "An [ordered](mathematics/order) [set](mathematics/set) of reference values",
        ),
        correct=2,
    ),
    "mathematics/scale": Question(
        text="Why can 20 °C and 30 °C be compared directly: 30 is warmer?",
        options=(
            "Because Celsius is the only possible [unit](mathematics/unit)",
            "Because they are numbers on the same scale, which fixes the zero point and the [unit](mathematics/unit)",
            "Because they are [ordered](mathematics/order) differently",
            "Because temperature has no zero point",
        ),
        correct=1,
    ),
    "mathematics/metric": Question(
        text="For a fleet of vehicles, fuel consumption in liters per 100 km gives each vehicle a number, such as 6.5 or 8.2, so that a vehicle rated 6.5 uses less fuel than one rated 8.2. What is this number?",
        options=(
            "A metric: a quantifiable measure, expressed as a number, that assigns a numerical value to each [object](mathematics/object) being studied so they can be compared on a common [scale](mathematics/scale)",
            "A [unit](mathematics/unit) of time",
            "The zero point of a scale",
            "A [set](mathematics/set) of vehicles",
        ),
        correct=0,
    ),
    "mathematics/intersection": Question(
        text="What is the intersection of the [sets](mathematics/set) A = (1, 2, 3) and B = (2, 3, 4)?",
        options=(
            "(1, 4)",
            "(1, 2, 3, 4)",
            "(2, 3): the [set](mathematics/set) of [elements](mathematics/item) that are in both A and B",
            "The empty [set](mathematics/set)",
        ),
        correct=2,
    ),
    "mathematics/disjoint_sets": Question(
        text="Why are the [sets](mathematics/set) {1, 2} and {3, 4} disjoint?",
        options=(
            "Because they have no [elements](mathematics/item) in common: their [intersection](mathematics/intersection) is empty",
            "Because they share the [element](mathematics/item) 2",
            "Because their [intersection](mathematics/intersection) is {1, 2}",
            "Because they are equal",
        ),
        correct=1,
    ),
    "mathematics/union": Question(
        text="What is the union of the [sets](mathematics/set) A = (1, 2, 3) and B = (2, 3, 4)?",
        options=(
            "(2, 3)",
            "(1, 4)",
            "The empty [set](mathematics/set)",
            "(1, 2, 3, 4): the [set](mathematics/set) of [elements](mathematics/item) that are in A or in B (or in both), without repetition",
        ),
        correct=3,
    ),
    "mathematics/finite_set": Question(
        text="What makes (2, 4, 6, 8, 10) a finite [set](mathematics/set)?",
        options=(
            "It has a finite number of [elements](mathematics/item): one could in principle count them and finish counting",
            "Its [elements](mathematics/item) are even numbers",
            "It has no [elements](mathematics/item)",
            "It contains repetitions",
        ),
        correct=0,
    ),
    "mathematics/subset": Question(
        text="Is the [set](mathematics/set) (1, 3) a subset of (1, 2, 3, 4)?",
        options=(
            "No, because 3 is not in (1, 2, 3, 4)",
            "Yes, because every [element](mathematics/item) of (1, 3) is also an [element](mathematics/item) of (1, 2, 3, 4)",
            "No, because a subset must be empty",
            "Yes, but only because both [sets](mathematics/set) have the same size",
        ),
        correct=1,
    ),
    "mathematics/function": Question(
        text="Take X = (1, 2, 3), Y = (2, 3, 4) and the rule f(x) = x + 1. Why is f a function from X to Y?",
        options=(
            "Because every [element](mathematics/item) of X is assigned two [elements](mathematics/item) of Y",
            "Because X and Y are equal",
            "Because f is a [relation](mathematics/relation) that assigns to each [element](mathematics/item) of X exactly one [element](mathematics/item) of Y: 1 maps to 2, 2 maps to 3, and 3 maps to 4",
            "Because f assigns no [element](mathematics/item) of Y to 3",
        ),
        correct=2,
    ),
    "mathematics/multiset": Question(
        text="How does a multiset differ from a [set](mathematics/set)?",
        options=(
            "A multiset is a [collection](mathematics/collection) that allows the same [element](mathematics/item) to occur more than once and records how many times each appears, while a [set](mathematics/set) contains only [distinct](mathematics/distinctness) [elements](mathematics/item)",
            "A multiset can never contain repeated [elements](mathematics/item)",
            "A multiset is always [ordered](mathematics/order), while a [set](mathematics/set) is not",
            "There is no difference",
        ),
        correct=0,
    ),
    "mathematics/constant_factor": Question(
        text="In f(n) = 5n², what is the constant factor?",
        options=(
            "n²",
            "5: the [constant](mathematics/constant) that multiplies the [term](mathematics/term) n², changing only the size of the [result](mathematics/result), not how fast it grows",
            "2",
            "f(n)",
        ),
        correct=1,
    ),
    "mathematics/input_data": Question(
        text="For the [function](mathematics/function) f(x) = x + 1, the number 3 is processed to produce the [output](mathematics/output) 4. What is 3?",
        options=(
            "The [output](mathematics/output) of the [function](mathematics/function)",
            "An [operation](mathematics/operation) of the [function](mathematics/function)",
            "The input data: the value that the [function](mathematics/function) operates on to produce an [output](mathematics/output)",
            "The [result](mathematics/result) of f(4)",
        ),
        correct=2,
    ),
    "mathematics/call": Question(
        text="For f(x) = x + 1, one use of the [function](mathematics/function) with [input](mathematics/input_data) 3 returns 4, and using the [function](mathematics/function) again with [input](mathematics/input_data) 5 returns 6. How many calls were made?",
        options=(
            "One",
            "Two: each call is a single use of the [function](mathematics/function) with its own [input](mathematics/input_data) and its own [result](mathematics/result)",
            "Four",
            "None",
        ),
        correct=1,
    ),
    "mathematics/bipartite_graph": Question(
        text='Students "S1", "S2" and clubs "C1", "C2" are [nodes](mathematics/node), and every [edge](mathematics/edge) links a student to a club, never one student to another. Why is this [graph](mathematics/graph) bipartite?',
        options=(
            "Because its [nodes](mathematics/node) can be divided into two [disjoint sets](mathematics/disjoint_sets), students and clubs, such that every [edge](mathematics/edge) connects a [node](mathematics/node) in one [set](mathematics/set) to a [node](mathematics/node) in the other [set](mathematics/set)",
            "Because it has exactly two [nodes](mathematics/node)",
            "Because every [edge](mathematics/edge) connects two students",
            "Because it contains a cycle",
        ),
        correct=0,
    ),
    "mathematics/path": Question(
        text='In a [graph](mathematics/graph) of cities "A", "B", "C", and "D" with the [edges](mathematics/edge) "A-B", "B-C", and "C-D", why is the [sequence](mathematics/sequence) A-B, B-C, C-D a path?',
        options=(
            "Because it starts and ends at the same [node](mathematics/node)",
            'Because it uses the [edge](mathematics/edge) "A-B" twice',
            "Because it is a [sequence](mathematics/sequence) of [edges](mathematics/edge) which joins a [sequence](mathematics/sequence) of [distinct](mathematics/distinctness) [nodes](mathematics/node): A, B, C, D, without repeating any of them",
            "Because it contains a cycle",
        ),
        correct=2,
    ),
    "mathematics/cycle": Question(
        text='In a [graph](mathematics/graph) of cities "A", "B", and "C" connected as A-B, B-C, and C-A, why is the [path](mathematics/path) A-B-C-A a cycle?',
        options=(
            "Because all its [nodes](mathematics/node) are [distinct](mathematics/distinctness)",
            'Because it is a non-empty [path](mathematics/path) in which only the first and last [nodes](mathematics/node) are equal: it starts and ends at "A" while visiting the others once',
            "Because it has no [edges](mathematics/edge)",
            'Because it visits "A" twice in the middle',
        ),
        correct=1,
    ),
    "mathematics/acyclic": Question(
        text="A → B → C contains no cycles. What happens when C → A is added?",
        options=(
            "It creates the [cycle](mathematics/cycle) A → B → C → A, so it is no longer acyclic",
            "It stays acyclic",
            "It removes every [cycle](mathematics/cycle)",
            "It becomes a [path](mathematics/path) whose [nodes](mathematics/node) are all [distinct](mathematics/distinctness)",
        ),
        correct=0,
    ),
    "mathematics/acyclic_graph": Question(
        text='Cities "A", "B", and "C" are connected as A-B and B-C, with no link back from "C" to "A". Why is this [graph](mathematics/graph) acyclic?',
        options=(
            "Because it has exactly three [nodes](mathematics/node)",
            "Because every pair of [nodes](mathematics/node) is connected",
            "Because it contains no [cycles](mathematics/cycle): to return to the starting [node](mathematics/node) you would have to use at least one [edge](mathematics/edge) twice",
            'Because it has a link from "C" back to "A"',
        ),
        correct=2,
    ),
    "mathematics/directed_acyclic_graph": Question(
        text='Three tasks "A", "B", and "C" are [nodes](mathematics/node), where the [edges](mathematics/edge) "A→B" and "B→C" mean "must finish before". Why is this [directed graph](mathematics/directed_graph) acyclic?',
        options=(
            "Because it has no [edges](mathematics/edge)",
            "Because following the arrows you can never return to a task you already completed, so it contains no [cycle](mathematics/cycle)",
            "Because every task depends on itself",
            "Because the arrows form a loop",
        ),
        correct=1,
    ),
    "mathematics/graph_distance": Question(
        text='Take a [graph](mathematics/graph) of cities "A", "B", and "C" with the [edges](mathematics/edge) "A-B", "B-C", and "A-C". The [path](mathematics/path) A-B-C uses two [edges](mathematics/edge), but the direct [edge](mathematics/edge) "A-C" uses one. What is the graph distance between "A" and "C"?',
        options=(
            "2",
            "3",
            "0",
            "1: the length of the shortest [path](mathematics/path) between the two [nodes](mathematics/node)",
        ),
        correct=3,
    ),
    "mathematics/subgraph": Question(
        text='Start with a [graph](mathematics/graph) of cities "A", "B", "C", and "D" with the [edges](mathematics/edge) "A-B", "B-C", and "C-D". Keeping only the [nodes](mathematics/node) "A", "B", "C" together with the [edges](mathematics/edge) "A-B" and "B-C" gives what?',
        options=(
            "A subgraph: a [graph](mathematics/graph) formed from a [subset](mathematics/subset) of the [nodes](mathematics/node) and [edges](mathematics/edge) of another [graph](mathematics/graph)",
            "The same [graph](mathematics/graph)",
            "A cycle",
            "A single [node](mathematics/node) without [edges](mathematics/edge)",
        ),
        correct=0,
    ),
    "mathematics/connected_graph": Question(
        text='Consider a [graph](mathematics/graph) of cities "A", "B", and "C" with the [edges](mathematics/edge) "A-B" and "B-C". Why is it a connected graph?',
        options=(
            "Because some pair of [nodes](mathematics/node) has no [path](mathematics/path) between them",
            "Because every [node](mathematics/node) is isolated",
            'Because every pair of [nodes](mathematics/node) is connected by a [path](mathematics/path): "A" reaches "C" through the [path](mathematics/path) A-B-C',
            "Because it contains a cycle",
        ),
        correct=2,
    ),
    "mathematics/weighted_graph": Question(
        text='In a [graph](mathematics/graph) of cities "A", "B", and "C", the [edges](mathematics/edge) "A-B" and "B-C" are [labeled](mathematics/label) with the numbers 5 and 3, representing the kilometers between the [nodes](mathematics/node). What makes this a weighted graph?',
        options=(
            "Its [nodes](mathematics/node) have numerical names",
            "Each [edge](mathematics/edge) has an associated numerical value called a [weight](mathematics/weight), here representing a distance",
            "It has no [edges](mathematics/edge)",
            "Traveling A-B-C costs 5 × 3 kilometers",
        ),
        correct=1,
    ),
    "mathematics/tree": Question(
        text="What restriction turns a [directed acyclic graph](mathematics/directed_acyclic_graph) into a tree?",
        options=(
            "A [child](mathematics/child) can only have one [parent](mathematics/parent), while each [node](mathematics/node) can have zero or more [child nodes](mathematics/child)",
            "Every [node](mathematics/node) must have at least two [children](mathematics/child)",
            "The [graph](mathematics/graph) must contain a cycle",
            "Every [node](mathematics/node) must have no [parent](mathematics/parent)",
        ),
        correct=0,
    ),
    "mathematics/n_ary_tree": Question(
        text="In an n-ary [tree](mathematics/tree) with n = 3, what is the maximum number of [children](mathematics/child) that a [node](mathematics/node) can have?",
        options=("2", "Any number of [children](mathematics/child)", "3", "1"),
        correct=2,
    ),
    "mathematics/binary_tree": Question(
        text="A binary [tree](mathematics/tree) is a special case of an [n-ary tree](mathematics/n_ary_tree) with which n?",
        options=(
            "n = 1",
            "n = 2: each [node](mathematics/node) has at most two [children](mathematics/child), referred to as the left [child](mathematics/child) and the right [child](mathematics/child)",
            "n = 3",
            "Any n",
        ),
        correct=1,
    ),
    "mathematics/binary_tree_traversal": Question(
        text='A procedure visits each [node](mathematics/node) of a [binary tree](mathematics/binary_tree) in a specified [order](mathematics/order): a [node](mathematics/node) is visited before its [children](mathematics/child). For the [binary tree](mathematics/binary_tree) where "A" has [children](mathematics/child) "B" and "C", in which [order](mathematics/order) are the [nodes](mathematics/node) reported?',
        options=('"B", "C", "A"', '"C", "B", "A"', '"B", "A", "C"', '"A", "B", "C"'),
        correct=3,
    ),
    "mathematics/complete_binary_tree": Question(
        text="What makes a [binary tree](mathematics/binary_tree) a complete binary tree?",
        options=(
            "Every level, except possibly the last, is completely filled, and all [nodes](mathematics/node) are as far left as possible: at the last level the [nodes](mathematics/node) are filled from left to right",
            "Every [node](mathematics/node) has exactly two [children](mathematics/child)",
            "All [nodes](mathematics/node) sit at the last level",
            "It has no [nodes](mathematics/node)",
        ),
        correct=0,
    ),
    "mathematics/root": Question(
        text='In a [tree](mathematics/tree) where [node](mathematics/node) "A" is the [parent](mathematics/parent) of "B" and "C", and "B" is the [parent](mathematics/parent) of "D", which [node](mathematics/node) is the root?',
        options=(
            '"D"',
            '"B" and "C"',
            '"A": the [unique](mathematics/uniqueness) [node](mathematics/node) with no [parent](mathematics/parent)',
            "Every [node](mathematics/node) is a root",
        ),
        correct=2,
    ),
    "mathematics/node_depth": Question(
        text="On the [path](mathematics/path) A → B → C starting at the [root](mathematics/root) A, what is the depth of the [node](mathematics/node) C?",
        options=(
            "0",
            "2: the number of [edges](mathematics/edge) on the [path](mathematics/path) from the [root](mathematics/root) to C",
            "1",
            "3",
        ),
        correct=1,
    ),
    "mathematics/ancestor": Question(
        text='In a [tree](mathematics/tree) where [root](mathematics/root) "A" is the [parent](mathematics/parent) of "B", and "B" is the [parent](mathematics/parent) of "D", which [nodes](mathematics/node) are ancestors of "D"?',
        options=(
            '"B" and "A": any [node](mathematics/node) on the [path](mathematics/path) from the [root](mathematics/root) to "D"',
            'Only "D" itself',
            '"A" only',
            'No [node](mathematics/node) is an ancestor of "D"',
        ),
        correct=0,
    ),
    "mathematics/descendant": Question(
        text='In a [tree](mathematics/tree) where "A" is the [parent](mathematics/parent) of "B" and "C", and "B" is the [parent](mathematics/parent) of "D" and "E", what are the descendants of "B"?',
        options=(
            '"A"',
            '"B", "D", and "E"',
            '"D" and "E": the [nodes](mathematics/node) that can be reached by repeatedly moving from "B" to one of its [children](mathematics/child)',
            '"C"',
        ),
        correct=2,
    ),
    "mathematics/leaf": Question(
        text='Picture a small [tree](mathematics/tree) where [node](mathematics/node) "A" branches to "B" and "C". Which [nodes](mathematics/node) are leaves?',
        options=(
            '"A" only',
            '"B" and "C": the [nodes](mathematics/node) that do not have any [children](mathematics/child)',
            "All three [nodes](mathematics/node)",
            "No [node](mathematics/node)",
        ),
        correct=1,
    ),
    "mathematics/tree_height": Question(
        text="A [tree](mathematics/tree) with just a [root](mathematics/root) has height 0. If its longest [path](mathematics/path) from the [root](mathematics/root) to a [leaf](mathematics/leaf) is A → B → C, what is its height?",
        options=(
            "1",
            "3",
            "0",
            "2: the largest number of [edges](mathematics/edge) on a [path](mathematics/path) from the [root](mathematics/root) to a [leaf](mathematics/leaf)",
        ),
        correct=3,
    ),
}
