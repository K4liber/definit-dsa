"""The index of every definition.

There is one index for both fields: a definition references definitions of any field by importing their
modules, so the definitions of `mathematics` and of `computer_science` import each other and cannot be loaded
through an index per field. Only the tools that read the database import this module; a definition never does.
Six names exist in both fields; their constants are imported here under the name of their field.
"""

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field.computer_science.definitions.algorithms.bit.bit_manipulation import BIT_MANIPULATION
from definit_db.data.field.computer_science.definitions.algorithms.bit.xor_swap_algorithm import XOR_SWAP_ALGORITHM
from definit_db.data.field.computer_science.definitions.algorithms.boyer_moore_majority_vote import (
    BOYER_MOORE_MAJORITY_VOTE,
)
from definit_db.data.field.computer_science.definitions.algorithms.floyds_tortoise_and_hare_algorithm import (
    FLOYDS_TORTOISE_AND_HARE_ALGORITHM,
)
from definit_db.data.field.computer_science.definitions.algorithms.in_place_algorithm import IN_PLACE_ALGORITHM
from definit_db.data.field.computer_science.definitions.algorithms.kadanes_algorithm import KADANES_ALGORITHM
from definit_db.data.field.computer_science.definitions.algorithms.problems.graph_labeling.graph_coloring import (
    GRAPH_COLORING,
)
from definit_db.data.field.computer_science.definitions.algorithms.problems.graph_labeling.graph_labeling import (
    GRAPH_LABELING,
)
from definit_db.data.field.computer_science.definitions.algorithms.problems.graph_labeling.vertex_coloring import (
    VERTEX_COLORING,
)
from definit_db.data.field.computer_science.definitions.algorithms.problems.hash.hash_collision import HASH_COLLISION
from definit_db.data.field.computer_science.definitions.algorithms.problems.hash.rolling_hash import ROLLING_HASH
from definit_db.data.field.computer_science.definitions.algorithms.searching.string.rabin_karp_algorithm import (
    RABIN_KARP_ALGORITHM,
)
from definit_db.data.field.computer_science.definitions.algorithms.sliding_window_technique import (
    SLIDING_WINDOW_TECHNIQUE,
)
from definit_db.data.field.computer_science.definitions.algorithms.two_pointers_technique import TWO_POINTERS_TECHNIQUE
from definit_db.data.field.computer_science.definitions.artificial_intelligence.index import (
    artificial_intelligence_index,
)
from definit_db.data.field.computer_science.definitions.computation.mapreduce import MAPREDUCE
from definit_db.data.field.computer_science.definitions.data_structure.collection.cache.lru_cache import LRU_CACHE
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.associative_array import (
    ASSOCIATIVE_ARRAY,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.bag import BAG
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.collection import (
    COLLECTION as COMPUTER_SCIENCE_COLLECTION,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.hash_set import HASH_SET
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.hash_table import (
    HASH_TABLE,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.priority_queue import (
    PRIORITY_QUEUE,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.queue import QUEUE
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.set import (
    SET as COMPUTER_SCIENCE_SET,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.stack import STACK
from definit_db.data.field.computer_science.definitions.data_structure.collection.fundamental.trie import TRIE
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.array import ARRAY
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.circular_linked_list import (
    CIRCULAR_LINKED_LIST,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.linked_list import LINKED_LIST
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.list import LIST
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.subarray import SUBARRAY
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.anagram import ANAGRAM
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.ascii import ASCII
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.character_encoding import (
    CHARACTER_ENCODING,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.extended_ascii import (
    EXTENDED_ASCII,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.isomorphic_string import (
    ISOMORPHIC_STRING,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.levenshtein_distance import (
    LEVENSHTEIN_DISTANCE,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.regular_expression import (
    REGULAR_EXPRESSION,
)
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.string import STRING
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.substring import SUBSTRING
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.unicode import UNICODE
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.utf import UTF
from definit_db.data.field.computer_science.definitions.data_structure.collection.string.utf_8 import UTF_8
from definit_db.data.field.computer_science.definitions.data_structure.fundamental.abstract_data_type import (
    ABSTRACT_DATA_TYPE,
)
from definit_db.data.field.computer_science.definitions.data_structure.fundamental.bit_field import BIT_FIELD
from definit_db.data.field.computer_science.definitions.data_structure.fundamental.map import MAP
from definit_db.data.field.computer_science.definitions.data_structure.fundamental.primitive_data_type import (
    PRIMITIVE_DATA_TYPE,
)
from definit_db.data.field.computer_science.definitions.data_structure.operation.head_insertion import HEAD_INSERTION
from definit_db.data.field.computer_science.definitions.data_structure.operation.string_concatenation import (
    STRING_CONCATENATION,
)
from definit_db.data.field.computer_science.definitions.data_structure.primitive.boolean import BOOLEAN
from definit_db.data.field.computer_science.definitions.data_structure.primitive.character import CHARACTER
from definit_db.data.field.computer_science.definitions.data_structure.primitive.integer import (
    INTEGER as COMPUTER_SCIENCE_INTEGER,
)
from definit_db.data.field.computer_science.definitions.fundamental.application import APPLICATION
from definit_db.data.field.computer_science.definitions.fundamental.application_programming_interface import (
    APPLICATION_PROGRAMMING_INTERFACE,
)
from definit_db.data.field.computer_science.definitions.fundamental.arithmetic_right_shift import ARITHMETIC_RIGHT_SHIFT
from definit_db.data.field.computer_science.definitions.fundamental.assertion import ASSERTION
from definit_db.data.field.computer_science.definitions.fundamental.authentication import AUTHENTICATION
from definit_db.data.field.computer_science.definitions.fundamental.auxiliary_space import AUXILIARY_SPACE
from definit_db.data.field.computer_science.definitions.fundamental.binary_fractions import BINARY_FRACTIONS
from definit_db.data.field.computer_science.definitions.fundamental.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.definitions.fundamental.bit import BIT
from definit_db.data.field.computer_science.definitions.fundamental.bitmask import BITMASK
from definit_db.data.field.computer_science.definitions.fundamental.bitwise_operation import BITWISE_OPERATION
from definit_db.data.field.computer_science.definitions.fundamental.branch import BRANCH
from definit_db.data.field.computer_science.definitions.fundamental.bug import BUG
from definit_db.data.field.computer_science.definitions.fundamental.byte import BYTE
from definit_db.data.field.computer_science.definitions.fundamental.cache import CACHE
from definit_db.data.field.computer_science.definitions.fundamental.call_stack import CALL_STACK
from definit_db.data.field.computer_science.definitions.fundamental.clustering import CLUSTERING
from definit_db.data.field.computer_science.definitions.fundamental.code import CODE
from definit_db.data.field.computer_science.definitions.fundamental.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.definitions.fundamental.computer import COMPUTER
from definit_db.data.field.computer_science.definitions.fundamental.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.definitions.fundamental.computing import COMPUTING
from definit_db.data.field.computer_science.definitions.fundamental.conceptual_test import CONCEPTUAL_TEST
from definit_db.data.field.computer_science.definitions.fundamental.concurrency import CONCURRENCY
from definit_db.data.field.computer_science.definitions.fundamental.core import CORE
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.data_schema import DATA_SCHEMA
from definit_db.data.field.computer_science.definitions.fundamental.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.definitions.fundamental.data_type import DATA_TYPE
from definit_db.data.field.computer_science.definitions.fundamental.dataset import DATASET
from definit_db.data.field.computer_science.definitions.fundamental.deallocation import DEALLOCATION
from definit_db.data.field.computer_science.definitions.fundamental.deep_copy import DEEP_COPY
from definit_db.data.field.computer_science.definitions.fundamental.disk import DISK
from definit_db.data.field.computer_science.definitions.fundamental.division_by_zero import DIVISION_BY_ZERO
from definit_db.data.field.computer_science.definitions.fundamental.double import DOUBLE
from definit_db.data.field.computer_science.definitions.fundamental.edge_case import EDGE_CASE
from definit_db.data.field.computer_science.definitions.fundamental.file_storage import FILE_STORAGE
from definit_db.data.field.computer_science.definitions.fundamental.float import FLOAT
from definit_db.data.field.computer_science.definitions.fundamental.floating_point_precision import (
    FLOATING_POINT_PRECISION,
)
from definit_db.data.field.computer_science.definitions.fundamental.hamming_weight import HAMMING_WEIGHT
from definit_db.data.field.computer_science.definitions.fundamental.hardware import HARDWARE
from definit_db.data.field.computer_science.definitions.fundamental.heap_memory import HEAP_MEMORY
from definit_db.data.field.computer_science.definitions.fundamental.heap_overflow import HEAP_OVERFLOW
from definit_db.data.field.computer_science.definitions.fundamental.hexadecimal_code import HEXADECIMAL_CODE
from definit_db.data.field.computer_science.definitions.fundamental.if_statement import IF_STATEMENT
from definit_db.data.field.computer_science.definitions.fundamental.input_output import INPUT_OUTPUT
from definit_db.data.field.computer_science.definitions.fundamental.json import JSON
from definit_db.data.field.computer_science.definitions.fundamental.key import KEY
from definit_db.data.field.computer_science.definitions.fundamental.logical_right_shift import LOGICAL_RIGHT_SHIFT
from definit_db.data.field.computer_science.definitions.fundamental.lopsided import LOPSIDED
from definit_db.data.field.computer_science.definitions.fundamental.machine import MACHINE
from definit_db.data.field.computer_science.definitions.fundamental.mantissa import MANTISSA
from definit_db.data.field.computer_science.definitions.fundamental.memory_address import MEMORY_ADDRESS
from definit_db.data.field.computer_science.definitions.fundamental.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.definitions.fundamental.memory_buffer import MEMORY_BUFFER
from definit_db.data.field.computer_science.definitions.fundamental.memory_management import MEMORY_MANAGEMENT
from definit_db.data.field.computer_science.definitions.fundamental.null import NULL
from definit_db.data.field.computer_science.definitions.fundamental.object import OBJECT as COMPUTER_SCIENCE_OBJECT
from definit_db.data.field.computer_science.definitions.fundamental.operating_system import OPERATING_SYSTEM
from definit_db.data.field.computer_science.definitions.fundamental.operation import (
    OPERATION as COMPUTER_SCIENCE_OPERATION,
)
from definit_db.data.field.computer_science.definitions.fundamental.over_optimization import OVER_OPTIMIZATION
from definit_db.data.field.computer_science.definitions.fundamental.parallelism import PARALLELISM
from definit_db.data.field.computer_science.definitions.fundamental.parsing import PARSING
from definit_db.data.field.computer_science.definitions.fundamental.pixel import PIXEL
from definit_db.data.field.computer_science.definitions.fundamental.pointer import POINTER
from definit_db.data.field.computer_science.definitions.fundamental.process import PROCESS
from definit_db.data.field.computer_science.definitions.fundamental.processor import PROCESSOR
from definit_db.data.field.computer_science.definitions.fundamental.program import PROGRAM
from definit_db.data.field.computer_science.definitions.fundamental.programming_language import PROGRAMMING_LANGUAGE
from definit_db.data.field.computer_science.definitions.fundamental.programming_model import PROGRAMMING_MODEL
from definit_db.data.field.computer_science.definitions.fundamental.pseudocode import PSEUDOCODE
from definit_db.data.field.computer_science.definitions.fundamental.random_access_memory import RANDOM_ACCESS_MEMORY
from definit_db.data.field.computer_science.definitions.fundamental.reverse_engineering import REVERSE_ENGINEERING
from definit_db.data.field.computer_science.definitions.fundamental.right_shift import RIGHT_SHIFT
from definit_db.data.field.computer_science.definitions.fundamental.separate_chaining import SEPARATE_CHAINING
from definit_db.data.field.computer_science.definitions.fundamental.shallow_copy import SHALLOW_COPY
from definit_db.data.field.computer_science.definitions.fundamental.signed_integer import SIGNED_INTEGER
from definit_db.data.field.computer_science.definitions.fundamental.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.computer_science.definitions.fundamental.special_case import SPECIAL_CASE
from definit_db.data.field.computer_science.definitions.fundamental.stack_memory import STACK_MEMORY
from definit_db.data.field.computer_science.definitions.fundamental.stack_overflow import STACK_OVERFLOW
from definit_db.data.field.computer_science.definitions.fundamental.state_transition import STATE_TRANSITION
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.computer_science.definitions.fundamental.string_prefix import STRING_PREFIX
from definit_db.data.field.computer_science.definitions.fundamental.syntax import SYNTAX
from definit_db.data.field.computer_science.definitions.fundamental.test import TEST
from definit_db.data.field.computer_science.definitions.fundamental.test_case import TEST_CASE
from definit_db.data.field.computer_science.definitions.fundamental.thread import THREAD
from definit_db.data.field.computer_science.definitions.fundamental.twos_complement import TWOS_COMPLEMENT
from definit_db.data.field.computer_science.definitions.fundamental.unsigned_integer import UNSIGNED_INTEGER
from definit_db.data.field.computer_science.definitions.fundamental.variable import (
    VARIABLE as COMPUTER_SCIENCE_VARIABLE,
)
from definit_db.data.field.computer_science.definitions.fundamental.volatile import VOLATILE
from definit_db.data.field.computer_science.definitions.fundamental.whitespace import WHITESPACE
from definit_db.data.field.computer_science.definitions.fundamental.worker import WORKER
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.admissible_heuristic import (
    ADMISSIBLE_HEURISTIC,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.amortized_time import AMORTIZED_TIME
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.asymptotic_efficiency import (
    ASYMPTOTIC_EFFICIENCY,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.asymptotic_runtime import ASYMPTOTIC_RUNTIME
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.best_case import BEST_CASE
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.best_conceivable_runtime import (
    BEST_CONCEIVABLE_RUNTIME,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.bottleneck import BOTTLENECK
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.brute_force import BRUTE_FORCE
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.bud import BUD
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.co_np_class import CO_NP_CLASS
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.complexity import COMPLEXITY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.complexity_theory import COMPLEXITY_THEORY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.constant_factor import CONSTANT_FACTOR
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.divide_and_conquer import DIVIDE_AND_CONQUER
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.dynamic_programming import DYNAMIC_PROGRAMMING
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.edge_relaxation import EDGE_RELAXATION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.expected_case import EXPECTED_CASE
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.greedy_algorithm import GREEDY_ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.heuristic import HEURISTIC
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.invariant import INVARIANT
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.linear_time_complexity import (
    LINEAR_TIME_COMPLEXITY,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.logarithmic_complexity import (
    LOGARITHMIC_COMPLEXITY,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.lower_order_term import LOWER_ORDER_TERM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.mathematical_programming import (
    MATHEMATICAL_PROGRAMMING,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.memoization import MEMOIZATION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.multidimensional_dynamic_programming import (
    MULTIDIMENSIONAL_DYNAMIC_PROGRAMMING,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.np_class import NP_CLASS
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.np_complete_class import NP_COMPLETE_CLASS
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.np_hard_class import NP_HARD_CLASS
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.objective_function import OBJECTIVE_FUNCTION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.off_by_one import OFF_BY_ONE
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.one_dimensional_dynamic_programming import (
    ONE_DIMENSIONAL_DYNAMIC_PROGRAMMING,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.p_class import P_CLASS
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.partition_pivot import PARTITION_PIVOT
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.performance import PERFORMANCE
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.precomputation import PRECOMPUTATION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.real_life_efficiency import (
    REAL_LIFE_EFFICIENCY,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.real_world_performance import (
    REAL_WORLD_PERFORMANCE,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.resources import RESOURCES
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.search_frontier import SEARCH_FRONTIER
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.sieve_of_eratosthenes import (
    SIEVE_OF_ERATOSTHENES,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.solution_certificate import (
    SOLUTION_CERTIFICATE,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.space_complexity import SPACE_COMPLEXITY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.time_vs_space_tradeoff import (
    TIME_VS_SPACE_TRADE_OFF,
)
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.worst_case import WORST_CASE
from definit_db.data.field.mathematics.definitions.algorithm.graph.a_star_algorithm import A_STAR_ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.graph.bellman_ford_algorithm import BELLMAN_FORD_ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.graph.cycle_detection import CYCLE_DETECTION
from definit_db.data.field.mathematics.definitions.algorithm.graph.dijkstras_algorithm import DIJKSTRAS_ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.graph.floyd_warshall_algorithm import (
    FLOYD_WARSHALL_ALGORITHM,
)
from definit_db.data.field.mathematics.definitions.algorithm.graph.kahns_algorithm import KAHNS_ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.searching.backtracking import BACKTRACKING
from definit_db.data.field.mathematics.definitions.algorithm.searching.bidirectional_bfs import BIDIRECTIONAL_BFS
from definit_db.data.field.mathematics.definitions.algorithm.searching.bidirectional_search import BIDIRECTIONAL_SEARCH
from definit_db.data.field.mathematics.definitions.algorithm.searching.binary_search import BINARY_SEARCH
from definit_db.data.field.mathematics.definitions.algorithm.searching.bisect import BISECT
from definit_db.data.field.mathematics.definitions.algorithm.searching.breadth_first_search import BREADTH_FIRST_SEARCH
from definit_db.data.field.mathematics.definitions.algorithm.searching.depth_first_search import DEPTH_FIRST_SEARCH
from definit_db.data.field.mathematics.definitions.algorithm.sorting.bubble_sort import BUBBLE_SORT
from definit_db.data.field.mathematics.definitions.algorithm.sorting.bucket_sort import BUCKET_SORT
from definit_db.data.field.mathematics.definitions.algorithm.sorting.heap_sort import HEAP_SORT
from definit_db.data.field.mathematics.definitions.algorithm.sorting.merge_sort import MERGE_SORT
from definit_db.data.field.mathematics.definitions.algorithm.sorting.patience_sorting import PATIENCE_SORTING
from definit_db.data.field.mathematics.definitions.algorithm.sorting.quick_sort import QUICK_SORT
from definit_db.data.field.mathematics.definitions.algorithm.sorting.radix_sort import RADIX_SORT
from definit_db.data.field.mathematics.definitions.algorithm.sorting.selection_sort import SELECTION_SORT
from definit_db.data.field.mathematics.definitions.algorithm.sorting.sorting import SORTING
from definit_db.data.field.mathematics.definitions.algorithm.sorting.topological_sort import TOPOLOGICAL_SORT
from definit_db.data.field.mathematics.definitions.algorithm.strategy.bottom_up_approach import BOTTOM_UP_APPROACH
from definit_db.data.field.mathematics.definitions.algorithm.strategy.half_and_half_approach import (
    HALF_AND_HALF_APPROACH,
)
from definit_db.data.field.mathematics.definitions.algorithm.strategy.top_down_approach import TOP_DOWN_APPROACH
from definit_db.data.field.mathematics.definitions.analysis.asymptotic_behavior import ASYMPTOTIC_BEHAVIOR
from definit_db.data.field.mathematics.definitions.analysis.upper_bound import UPPER_BOUND
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.computation.deterministic_turing_machine import (
    DETERMINISTIC_TURING_MACHINE,
)
from definit_db.data.field.mathematics.definitions.computation.nondeterministic_turing_machine import (
    NONDETERMINISTIC_TURING_MACHINE,
)
from definit_db.data.field.mathematics.definitions.computation.turing_machine import TURING_MACHINE
from definit_db.data.field.mathematics.definitions.fundamental.additive_inverse import ADDITIVE_INVERSE
from definit_db.data.field.mathematics.definitions.fundamental.adjacent import ADJACENT
from definit_db.data.field.mathematics.definitions.fundamental.and_operator import AND_OPERATOR
from definit_db.data.field.mathematics.definitions.fundamental.angle import ANGLE
from definit_db.data.field.mathematics.definitions.fundamental.axis import AXIS
from definit_db.data.field.mathematics.definitions.fundamental.bayes_theorem import BAYES_THEOREM
from definit_db.data.field.mathematics.definitions.fundamental.bijection import BIJECTION
from definit_db.data.field.mathematics.definitions.fundamental.binomial import BINOMIAL
from definit_db.data.field.mathematics.definitions.fundamental.binomial_coefficient import BINOMIAL_COEFFICIENT
from definit_db.data.field.mathematics.definitions.fundamental.boolean_expression import BOOLEAN_EXPRESSION
from definit_db.data.field.mathematics.definitions.fundamental.bound import BOUND
from definit_db.data.field.mathematics.definitions.fundamental.boundary import BOUNDARY
from definit_db.data.field.mathematics.definitions.fundamental.call import CALL
from definit_db.data.field.mathematics.definitions.fundamental.cartesian_plane import CARTESIAN_PLANE
from definit_db.data.field.mathematics.definitions.fundamental.circumference import CIRCUMFERENCE
from definit_db.data.field.mathematics.definitions.fundamental.coefficient import COEFFICIENT
from definit_db.data.field.mathematics.definitions.fundamental.collection import COLLECTION as MATHEMATICS_COLLECTION
from definit_db.data.field.mathematics.definitions.fundamental.combination import COMBINATION
from definit_db.data.field.mathematics.definitions.fundamental.combinatorics import COMBINATORICS
from definit_db.data.field.mathematics.definitions.fundamental.commutative_operation import COMMUTATIVE_OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.composite_number import COMPOSITE_NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.condition import CONDITION
from definit_db.data.field.mathematics.definitions.fundamental.conditional_probability import CONDITIONAL_PROBABILITY
from definit_db.data.field.mathematics.definitions.fundamental.constant import CONSTANT
from definit_db.data.field.mathematics.definitions.fundamental.control_structure import CONTROL_STRUCTURE
from definit_db.data.field.mathematics.definitions.fundamental.cosine import COSINE
from definit_db.data.field.mathematics.definitions.fundamental.decimal_expansion import DECIMAL_EXPANSION
from definit_db.data.field.mathematics.definitions.fundamental.degree_of_a_polynomial import DEGREE_OF_A_POLYNOMIAL
from definit_db.data.field.mathematics.definitions.fundamental.determinism import DETERMINISM
from definit_db.data.field.mathematics.definitions.fundamental.diameter import DIAMETER
from definit_db.data.field.mathematics.definitions.fundamental.digit import DIGIT
from definit_db.data.field.mathematics.definitions.fundamental.disjoint_sets import DISJOINT_SETS
from definit_db.data.field.mathematics.definitions.fundamental.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.definitions.fundamental.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.definitions.fundamental.divisor import DIVISOR
from definit_db.data.field.mathematics.definitions.fundamental.domain import DOMAIN
from definit_db.data.field.mathematics.definitions.fundamental.expected_value import EXPECTED_VALUE
from definit_db.data.field.mathematics.definitions.fundamental.exponent import EXPONENT
from definit_db.data.field.mathematics.definitions.fundamental.exponential import EXPONENTIAL
from definit_db.data.field.mathematics.definitions.fundamental.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.definitions.fundamental.expression import EXPRESSION
from definit_db.data.field.mathematics.definitions.fundamental.factor import FACTOR
from definit_db.data.field.mathematics.definitions.fundamental.factorial import FACTORIAL
from definit_db.data.field.mathematics.definitions.fundamental.fibonacci import FIBONACCI
from definit_db.data.field.mathematics.definitions.fundamental.finite_sequence import FINITE_SEQUENCE
from definit_db.data.field.mathematics.definitions.fundamental.finite_set import FINITE_SET
from definit_db.data.field.mathematics.definitions.fundamental.first_in_first_out import FIRST_IN_FIRST_OUT
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.hash import HASH
from definit_db.data.field.mathematics.definitions.fundamental.hash_function import HASH_FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.histogram import HISTOGRAM
from definit_db.data.field.mathematics.definitions.fundamental.independence import INDEPENDENCE
from definit_db.data.field.mathematics.definitions.fundamental.index import INDEX
from definit_db.data.field.mathematics.definitions.fundamental.infinity import INFINITY
from definit_db.data.field.mathematics.definitions.fundamental.information import INFORMATION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.instruction import INSTRUCTION
from definit_db.data.field.mathematics.definitions.fundamental.integer import INTEGER as MATHEMATICS_INTEGER
from definit_db.data.field.mathematics.definitions.fundamental.intersection import INTERSECTION
from definit_db.data.field.mathematics.definitions.fundamental.interval import INTERVAL
from definit_db.data.field.mathematics.definitions.fundamental.irrational import IRRATIONAL
from definit_db.data.field.mathematics.definitions.fundamental.isomorphism import ISOMORPHISM
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.iteration import ITERATION
from definit_db.data.field.mathematics.definitions.fundamental.last_in_first_out import LAST_IN_FIRST_OUT
from definit_db.data.field.mathematics.definitions.fundamental.limit import LIMIT
from definit_db.data.field.mathematics.definitions.fundamental.logarithm import LOGARITHM
from definit_db.data.field.mathematics.definitions.fundamental.logical_operator import LOGICAL_OPERATOR
from definit_db.data.field.mathematics.definitions.fundamental.lookup_table import LOOKUP_TABLE
from definit_db.data.field.mathematics.definitions.fundamental.loop import LOOP
from definit_db.data.field.mathematics.definitions.fundamental.majority_element import MAJORITY_ELEMENT
from definit_db.data.field.mathematics.definitions.fundamental.mathematical_constant import MATHEMATICAL_CONSTANT
from definit_db.data.field.mathematics.definitions.fundamental.matrix import MATRIX
from definit_db.data.field.mathematics.definitions.fundamental.median import MEDIAN
from definit_db.data.field.mathematics.definitions.fundamental.merge import MERGE
from definit_db.data.field.mathematics.definitions.fundamental.metric import METRIC
from definit_db.data.field.mathematics.definitions.fundamental.modulo_operation import MODULO_OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.multiplicity import MULTIPLICITY
from definit_db.data.field.mathematics.definitions.fundamental.multiset import MULTISET
from definit_db.data.field.mathematics.definitions.fundamental.mutual_exclusivity import MUTUAL_EXCLUSIVITY
from definit_db.data.field.mathematics.definitions.fundamental.natural_number import NATURAL_NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.not_operator import NOT_OPERATOR
from definit_db.data.field.mathematics.definitions.fundamental.nth_root import NTH_ROOT
from definit_db.data.field.mathematics.definitions.fundamental.numeral_system import NUMERAL_SYSTEM
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT as MATHEMATICS_OBJECT
from definit_db.data.field.mathematics.definitions.fundamental.observable import OBSERVABLE
from definit_db.data.field.mathematics.definitions.fundamental.operand import OPERAND
from definit_db.data.field.mathematics.definitions.fundamental.operation import OPERATION as MATHEMATICS_OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.or_operator import OR_OPERATOR
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.fundamental.outcome import OUTCOME
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.palindrome import PALINDROME
from definit_db.data.field.mathematics.definitions.fundamental.partitioning import PARTITIONING
from definit_db.data.field.mathematics.definitions.fundamental.peak import PEAK
from definit_db.data.field.mathematics.definitions.fundamental.perfect_square import PERFECT_SQUARE
from definit_db.data.field.mathematics.definitions.fundamental.permutation import PERMUTATION
from definit_db.data.field.mathematics.definitions.fundamental.perpendicular import PERPENDICULAR
from definit_db.data.field.mathematics.definitions.fundamental.pi import PI
from definit_db.data.field.mathematics.definitions.fundamental.plane import PLANE
from definit_db.data.field.mathematics.definitions.fundamental.point import POINT
from definit_db.data.field.mathematics.definitions.fundamental.polynomial import POLYNOMIAL
from definit_db.data.field.mathematics.definitions.fundamental.prime_factorization import PRIME_FACTORIZATION
from definit_db.data.field.mathematics.definitions.fundamental.prime_number import PRIME_NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.probability import PROBABILITY
from definit_db.data.field.mathematics.definitions.fundamental.probability_event import PROBABILITY_EVENT
from definit_db.data.field.mathematics.definitions.fundamental.product import PRODUCT
from definit_db.data.field.mathematics.definitions.fundamental.pure_function import PURE_FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.quadrant import QUADRANT
from definit_db.data.field.mathematics.definitions.fundamental.radix import RADIX
from definit_db.data.field.mathematics.definitions.fundamental.randomness import RANDOMNESS
from definit_db.data.field.mathematics.definitions.fundamental.real_number import REAL_NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.reciprocal import RECIPROCAL
from definit_db.data.field.mathematics.definitions.fundamental.recurrence import RECURRENCE
from definit_db.data.field.mathematics.definitions.fundamental.reflection import REFLECTION
from definit_db.data.field.mathematics.definitions.fundamental.relation import RELATION
from definit_db.data.field.mathematics.definitions.fundamental.reordering import REORDERING
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.fundamental.rotation import ROTATION
from definit_db.data.field.mathematics.definitions.fundamental.scale import SCALE
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE
from definit_db.data.field.mathematics.definitions.fundamental.set import SET as MATHEMATICS_SET
from definit_db.data.field.mathematics.definitions.fundamental.sine import SINE
from definit_db.data.field.mathematics.definitions.fundamental.space import SPACE
from definit_db.data.field.mathematics.definitions.fundamental.square import SQUARE
from definit_db.data.field.mathematics.definitions.fundamental.square_root import SQUARE_ROOT
from definit_db.data.field.mathematics.definitions.fundamental.subsequence import SUBSEQUENCE
from definit_db.data.field.mathematics.definitions.fundamental.subset import SUBSET
from definit_db.data.field.mathematics.definitions.fundamental.symbol import SYMBOL
from definit_db.data.field.mathematics.definitions.fundamental.symmetry import SYMMETRY
from definit_db.data.field.mathematics.definitions.fundamental.table import TABLE
from definit_db.data.field.mathematics.definitions.fundamental.trade_off import TRADE_OFF
from definit_db.data.field.mathematics.definitions.fundamental.transformation import TRANSFORMATION
from definit_db.data.field.mathematics.definitions.fundamental.translation import TRANSLATION
from definit_db.data.field.mathematics.definitions.fundamental.transposing import TRANSPOSING
from definit_db.data.field.mathematics.definitions.fundamental.unary_operation import UNARY_OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.uniform_distribution import UNIFORM_DISTRIBUTION
from definit_db.data.field.mathematics.definitions.fundamental.union import UNION
from definit_db.data.field.mathematics.definitions.fundamental.uniqueness import UNIQUENESS
from definit_db.data.field.mathematics.definitions.fundamental.unit import UNIT
from definit_db.data.field.mathematics.definitions.fundamental.variable import VARIABLE as MATHEMATICS_VARIABLE
from definit_db.data.field.mathematics.definitions.fundamental.variation import VARIATION
from definit_db.data.field.mathematics.definitions.fundamental.vector import VECTOR
from definit_db.data.field.mathematics.definitions.fundamental.venn_diagram import VENN_DIAGRAM
from definit_db.data.field.mathematics.definitions.fundamental.weight import WEIGHT
from definit_db.data.field.mathematics.definitions.fundamental.window import WINDOW
from definit_db.data.field.mathematics.definitions.fundamental.xor import XOR
from definit_db.data.field.mathematics.definitions.graph.acyclic import ACYCLIC
from definit_db.data.field.mathematics.definitions.graph.acyclic_graph import ACYCLIC_GRAPH
from definit_db.data.field.mathematics.definitions.graph.adjacency_list import ADJACENCY_LIST
from definit_db.data.field.mathematics.definitions.graph.adjacency_matrix import ADJACENCY_MATRIX
from definit_db.data.field.mathematics.definitions.graph.bipartite_graph import BIPARTITE_GRAPH
from definit_db.data.field.mathematics.definitions.graph.connected_graph import CONNECTED_GRAPH
from definit_db.data.field.mathematics.definitions.graph.cycle import CYCLE
from definit_db.data.field.mathematics.definitions.graph.dense_graph import DENSE_GRAPH
from definit_db.data.field.mathematics.definitions.graph.directed_acyclic_graph import DIRECTED_ACYCLIC_GRAPH
from definit_db.data.field.mathematics.definitions.graph.directed_graph import DIRECTED_GRAPH
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE
from definit_db.data.field.mathematics.definitions.graph.graph import GRAPH
from definit_db.data.field.mathematics.definitions.graph.graph_distance import GRAPH_DISTANCE
from definit_db.data.field.mathematics.definitions.graph.in_degree import IN_DEGREE
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.graph.path import PATH
from definit_db.data.field.mathematics.definitions.graph.subgraph import SUBGRAPH
from definit_db.data.field.mathematics.definitions.graph.weighted_graph import WEIGHTED_GRAPH
from definit_db.data.field.mathematics.definitions.notations.label import LABEL
from definit_db.data.field.mathematics.definitions.notations.reverse_polish_notation import REVERSE_POLISH_NOTATION
from definit_db.data.field.mathematics.definitions.notations.scientific_notation import SCIENTIFIC_NOTATION
from definit_db.data.field.mathematics.definitions.notations.term import TERM
from definit_db.data.field.mathematics.definitions.problem.base_case import BASE_CASE
from definit_db.data.field.mathematics.definitions.problem.complement_problem import COMPLEMENT_PROBLEM
from definit_db.data.field.mathematics.definitions.problem.constraint import CONSTRAINT
from definit_db.data.field.mathematics.definitions.problem.criterion import CRITERION
from definit_db.data.field.mathematics.definitions.problem.delivery_route_problem import DELIVERY_ROUTE_PROBLEM
from definit_db.data.field.mathematics.definitions.problem.feasible_solution import FEASIBLE_SOLUTION
from definit_db.data.field.mathematics.definitions.problem.mathematical_induction import MATHEMATICAL_INDUCTION
from definit_db.data.field.mathematics.definitions.problem.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.definitions.problem.optimal_substructure import OPTIMAL_SUBSTRUCTURE
from definit_db.data.field.mathematics.definitions.problem.overlapping_subproblems import OVERLAPPING_SUBPROBLEMS
from definit_db.data.field.mathematics.definitions.problem.polynomial_reduction import POLYNOMIAL_REDUCTION
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM
from definit_db.data.field.mathematics.definitions.problem.problem_space import PROBLEM_SPACE
from definit_db.data.field.mathematics.definitions.problem.recursion import RECURSION
from definit_db.data.field.mathematics.definitions.problem.reduction import REDUCTION
from definit_db.data.field.mathematics.definitions.problem.solution import SOLUTION
from definit_db.data.field.mathematics.definitions.problem.subproblem import SUBPROBLEM
from definit_db.data.field.mathematics.definitions.problem.subset_sum import SUBSET_SUM
from definit_db.data.field.mathematics.definitions.tree.ancestor import ANCESTOR
from definit_db.data.field.mathematics.definitions.tree.avl_tree import AVL_TREE
from definit_db.data.field.mathematics.definitions.tree.b_tree import B_TREE
from definit_db.data.field.mathematics.definitions.tree.balanced_binary_tree import BALANCED_BINARY_TREE
from definit_db.data.field.mathematics.definitions.tree.binary_heap import BINARY_HEAP
from definit_db.data.field.mathematics.definitions.tree.binary_search_tree import BINARY_SEARCH_TREE
from definit_db.data.field.mathematics.definitions.tree.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.definitions.tree.binary_tree_traversal import BINARY_TREE_TRAVERSAL
from definit_db.data.field.mathematics.definitions.tree.child import CHILD
from definit_db.data.field.mathematics.definitions.tree.complete_binary_tree import COMPLETE_BINARY_TREE
from definit_db.data.field.mathematics.definitions.tree.descendant import DESCENDANT
from definit_db.data.field.mathematics.definitions.tree.full_binary_tree import FULL_BINARY_TREE
from definit_db.data.field.mathematics.definitions.tree.heap_tree import HEAP_TREE
from definit_db.data.field.mathematics.definitions.tree.height_balanced_binary_search_tree import (
    HEIGHT_BALANCED_BINARY_SEARCH_TREE,
)
from definit_db.data.field.mathematics.definitions.tree.in_order_traversal import IN_ORDER_TRAVERSAL
from definit_db.data.field.mathematics.definitions.tree.interval_tree import INTERVAL_TREE
from definit_db.data.field.mathematics.definitions.tree.leaf import LEAF
from definit_db.data.field.mathematics.definitions.tree.lowest_common_ancestor import LOWEST_COMMON_ANCESTOR
from definit_db.data.field.mathematics.definitions.tree.max_heap import MAX_HEAP
from definit_db.data.field.mathematics.definitions.tree.min_heap import MIN_HEAP
from definit_db.data.field.mathematics.definitions.tree.minimum_spanning_tree import MINIMUM_SPANNING_TREE
from definit_db.data.field.mathematics.definitions.tree.n_ary_tree import N_ARY_TREE
from definit_db.data.field.mathematics.definitions.tree.node_depth import NODE_DEPTH
from definit_db.data.field.mathematics.definitions.tree.parent import PARENT
from definit_db.data.field.mathematics.definitions.tree.perfect_binary_tree import PERFECT_BINARY_TREE
from definit_db.data.field.mathematics.definitions.tree.post_order_traversal import POST_ORDER_TRAVERSAL
from definit_db.data.field.mathematics.definitions.tree.pre_order_traversal import PRE_ORDER_TRAVERSAL
from definit_db.data.field.mathematics.definitions.tree.quadtree import QUADTREE
from definit_db.data.field.mathematics.definitions.tree.red_black_tree import RED_BLACK_TREE
from definit_db.data.field.mathematics.definitions.tree.root import ROOT
from definit_db.data.field.mathematics.definitions.tree.subtree import SUBTREE
from definit_db.data.field.mathematics.definitions.tree.tree import TREE
from definit_db.data.field.mathematics.definitions.tree.tree_height import TREE_HEIGHT
from definit_db.data.field.mathematics.definitions.tree.tree_rotation import TREE_ROTATION
from definit_db.data.field.mathematics.definitions.tree.unbalanced_binary_tree import UNBALANCED_BINARY_TREE

DEFINITIONS: list[Definition] = [
    ADDITIVE_INVERSE,
    ADMISSIBLE_HEURISTIC,
    COMPUTATIONAL_STATE,
    DATA_SCHEMA,
    DEGREE_OF_A_POLYNOMIAL,
    DENSE_GRAPH,
    DISJOINT_SETS,
    EDGE_RELAXATION,
    EXPONENTIATION,
    INVARIANT,
    JSON,
    LINEAR_TIME_COMPLEXITY,
    LOGARITHM,
    MEMORY_ADDRESS,
    MEMORY_BUFFER,
    MODULO_OPERATION,
    MULTIPLICITY,
    NODE_DEPTH,
    PARSING,
    PARTITION_PIVOT,
    PROBABILITY_EVENT,
    SEARCH_FRONTIER,
    SEPARATE_CHAINING,
    SHALLOW_COPY,
    SIGNED_INTEGER,
    SINE,
    SOLUTION_CERTIFICATE,
    STATE_TRANSITION,
    STRING_PREFIX,
    SYNTAX,
    TREE_HEIGHT,
    UNSIGNED_INTEGER,
    WHITESPACE,
    MATHEMATICS_OBJECT,
    RESULT,
    ORDER,
    SYMBOL,
    MATHEMATICS_VARIABLE,
    OUTPUT,
    OUTCOME,
    VARIATION,
    OBSERVABLE,
    ITEM,
    INFORMATION,
    BOOLEAN_EXPRESSION,
    CONDITION,
    SEQUENCE,
    RECURRENCE,
    ADJACENT,
    FINITE_SEQUENCE,
    CONSTANT,
    DIGIT,
    RECIPROCAL,
    EXPONENT,
    COEFFICIENT,
    FIBONACCI,
    FIRST_IN_FIRST_OUT,
    ANGLE,
    PERPENDICULAR,
    POINT,
    SPACE,
    PLANE,
    UNIT,
    AXIS,
    VECTOR,
    MATRIX,
    WEIGHT,
    SCALE,
    METRIC,
    TRANSPOSING,
    INSTRUCTION,
    ITERATION,
    CONTROL_STRUCTURE,
    INDEX,
    LOOP,
    LAST_IN_FIRST_OUT,
    LIMIT,
    MATHEMATICS_OPERATION,
    OPERAND,
    EXPRESSION,
    COMMUTATIVE_OPERATION,
    RELATION,
    MATHEMATICS_SET,
    INTERSECTION,
    UNION,
    FINITE_SET,
    SUBSET,
    MATHEMATICS_COLLECTION,
    TRADE_OFF,
    TABLE,
    LOOKUP_TABLE,
    FUNCTION,
    HASH,
    HASH_FUNCTION,
    PURE_FUNCTION,
    CALL,
    COSINE,
    TERM,
    EXPONENTIAL,
    POLYNOMIAL,
    MULTISET,
    LABEL,
    REVERSE_POLISH_NOTATION,
    SCIENTIFIC_NOTATION,
    CONSTANT_FACTOR,
    LOWER_ORDER_TERM,
    ASYMPTOTIC_BEHAVIOR,
    BOUND,
    BOUNDARY,
    UPPER_BOUND,
    BIG_O_NOTATION,
    ASYMPTOTIC_EFFICIENCY,
    COMPUTATION,
    TURING_MACHINE,
    DETERMINISTIC_TURING_MACHINE,
    NONDETERMINISTIC_TURING_MACHINE,
    PROBLEM,
    PROBLEM_SPACE,
    COMPLEMENT_PROBLEM,
    INPUT_DATA,
    IRRATIONAL,
    CRITERION,
    OPTIMAL_SOLUTION,
    OPTIMAL_SUBSTRUCTURE,
    SOLUTION,
    SUBPROBLEM,
    OVERLAPPING_SUBPROBLEMS,
    RESOURCES,
    ALGORITHM,
    HEURISTIC,
    EFFICIENCY,
    COMPLEXITY,
    COMPLEXITY_THEORY,
    BOTTLENECK,
    AMORTIZED_TIME,
    ASYMPTOTIC_RUNTIME,
    TIME_COMPLEXITY,
    SPACE_COMPLEXITY,
    TIME_VS_SPACE_TRADE_OFF,
    LOGARITHMIC_COMPLEXITY,
    REAL_WORLD_PERFORMANCE,
    REAL_LIFE_EFFICIENCY,
    BEST_CONCEIVABLE_RUNTIME,
    BRUTE_FORCE,
    BUD,
    DYNAMIC_PROGRAMMING,
    ONE_DIMENSIONAL_DYNAMIC_PROGRAMMING,
    MULTIDIMENSIONAL_DYNAMIC_PROGRAMMING,
    MEMOIZATION,
    PRECOMPUTATION,
    CO_NP_CLASS,
    NP_CLASS,
    NP_COMPLETE_CLASS,
    NP_HARD_CLASS,
    OPTIMIZATION,
    P_CLASS,
    PERFORMANCE,
    A_STAR_ALGORITHM,
    DIJKSTRAS_ALGORITHM,
    BELLMAN_FORD_ALGORITHM,
    FLOYD_WARSHALL_ALGORITHM,
    CYCLE_DETECTION,
    KAHNS_ALGORITHM,
    GRAPH,
    NODE,
    EDGE,
    ADJACENCY_LIST,
    ADJACENCY_MATRIX,
    ACYCLIC,
    ACYCLIC_GRAPH,
    BIPARTITE_GRAPH,
    CYCLE,
    DIRECTED_ACYCLIC_GRAPH,
    DIRECTED_GRAPH,
    GRAPH_DISTANCE,
    IN_DEGREE,
    PATH,
    SUBGRAPH,
    CONNECTED_GRAPH,
    WEIGHTED_GRAPH,
    ANCESTOR,
    DESCENDANT,
    PARENT,
    CHILD,
    AVL_TREE,
    B_TREE,
    BALANCED_BINARY_TREE,
    FULL_BINARY_TREE,
    PERFECT_BINARY_TREE,
    BINARY_SEARCH_TREE,
    BINARY_TREE,
    BINARY_TREE_TRAVERSAL,
    HEIGHT_BALANCED_BINARY_SEARCH_TREE,
    IN_ORDER_TRAVERSAL,
    PRE_ORDER_TRAVERSAL,
    POST_ORDER_TRAVERSAL,
    COMPLETE_BINARY_TREE,
    BINARY_HEAP,
    MIN_HEAP,
    MAX_HEAP,
    INTERVAL_TREE,
    N_ARY_TREE,
    LEAF,
    LOWEST_COMMON_ANCESTOR,
    ROOT,
    MINIMUM_SPANNING_TREE,
    QUADTREE,
    QUADRANT,
    RED_BLACK_TREE,
    SUBTREE,
    TREE,
    TREE_ROTATION,
    UNBALANCED_BINARY_TREE,
    HEAP_TREE,
    REDUCTION,
    POLYNOMIAL_REDUCTION,
    SUBSET_SUM,
    DELIVERY_ROUTE_PROBLEM,
    BASE_CASE,
    MATHEMATICAL_INDUCTION,
    RECURSION,
    GREEDY_ALGORITHM,
    DIVIDE_AND_CONQUER,
    SORTING,
    QUICK_SORT,
    SELECTION_SORT,
    PROBABILITY,
    DOMAIN,
    DISTRIBUTION,
    RANDOMNESS,
    UNIFORM_DISTRIBUTION,
    MERGE,
    MERGE_SORT,
    BUCKET_SORT,
    INFINITY,
    SQUARE,
    NTH_ROOT,
    SQUARE_ROOT,
    PERFECT_SQUARE,
    MATHEMATICS_INTEGER,
    NATURAL_NUMBER,
    DIVISOR,
    PRIME_NUMBER,
    COMPOSITE_NUMBER,
    PRIME_FACTORIZATION,
    FACTORIAL,
    COMBINATORICS,
    COMBINATION,
    BINOMIAL,
    BINOMIAL_COEFFICIENT,
    PRODUCT,
    FACTOR,
    REORDERING,
    DISTINCTNESS,
    UNIQUENESS,
    DETERMINISM,
    BIJECTION,
    ISOMORPHISM,
    RADIX,
    NUMERAL_SYSTEM,
    RADIX_SORT,
    BUBBLE_SORT,
    HEAP_SORT,
    PATIENCE_SORTING,
    TOPOLOGICAL_SORT,
    BACKTRACKING,
    BINARY_SEARCH,
    BISECT,
    BIDIRECTIONAL_BFS,
    BIDIRECTIONAL_SEARCH,
    BREADTH_FIRST_SEARCH,
    DEPTH_FIRST_SEARCH,
    BOTTOM_UP_APPROACH,
    TOP_DOWN_APPROACH,
    HALF_AND_HALF_APPROACH,
    MATHEMATICAL_PROGRAMMING,
    CONSTRAINT,
    OBJECTIVE_FUNCTION,
    FEASIBLE_SOLUTION,
    OFF_BY_ONE,
    BEST_CASE,
    WORST_CASE,
    EXPECTED_CASE,
    EXPECTED_VALUE,
    PERMUTATION,
    INTERVAL,
    LOGICAL_OPERATOR,
    NOT_OPERATOR,
    OR_OPERATOR,
    XOR,
    AND_OPERATOR,
    UNARY_OPERATION,
    REAL_NUMBER,
    SIEVE_OF_ERATOSTHENES,
    VENN_DIAGRAM,
    BAYES_THEOREM,
    CONDITIONAL_PROBABILITY,
    INDEPENDENCE,
    MUTUAL_EXCLUSIVITY,
    PARTITIONING,
    MEDIAN,
    PEAK,
    HISTOGRAM,
    MAJORITY_ELEMENT,
    PALINDROME,
    MATHEMATICAL_CONSTANT,
    CIRCUMFERENCE,
    DECIMAL_EXPANSION,
    DIAMETER,
    PI,
    SUBSEQUENCE,
    WINDOW,
    CARTESIAN_PLANE,
    TRANSFORMATION,
    REFLECTION,
    ROTATION,
    TRANSLATION,
    SYMMETRY,
    COMPUTER_SCIENCE_OBJECT,
    DATA,
    DATASET,
    DATA_STRUCTURE,
    DATA_TYPE,
    COMPUTER_SCIENCE_OPERATION,
    BIT,
    BYTE,
    BINARY_REPRESENTATION,
    HEXADECIMAL_CODE,
    BINARY_FRACTIONS,
    BITWISE_OPERATION,
    BITMASK,
    HAMMING_WEIGHT,
    BUG,
    APPLICATION,
    APPLICATION_PROGRAMMING_INTERFACE,
    ARITHMETIC_RIGHT_SHIFT,
    HARDWARE,
    COMPUTER,
    CODE,
    COMPUTER_MEMORY,
    COMPUTING,
    DISK,
    DIVISION_BY_ZERO,
    FILE_STORAGE,
    INPUT_OUTPUT,
    POINTER,
    PIXEL,
    CONCURRENCY,
    CORE,
    PARALLELISM,
    PROCESSOR,
    PROGRAM,
    SOFTWARE_SYSTEM,
    PROGRAMMING_LANGUAGE,
    PROGRAMMING_MODEL,
    OVER_OPTIMIZATION,
    PSEUDOCODE,
    BRANCH,
    IF_STATEMENT,
    KEY,
    RANDOM_ACCESS_MEMORY,
    RIGHT_SHIFT,
    REVERSE_ENGINEERING,
    HEAP_MEMORY,
    HEAP_OVERFLOW,
    LOGICAL_RIGHT_SHIFT,
    STACK_MEMORY,
    CALL_STACK,
    CACHE,
    STACK_OVERFLOW,
    STORAGE,
    ASSERTION,
    AUTHENTICATION,
    TEST,
    CONCEPTUAL_TEST,
    TEST_CASE,
    EDGE_CASE,
    SPECIAL_CASE,
    MEMORY_ALLOCATION,
    MEMORY_MANAGEMENT,
    DEALLOCATION,
    COMPUTER_SCIENCE_VARIABLE,
    VOLATILE,
    TWOS_COMPLEMENT,
    DEEP_COPY,
    ABSTRACT_DATA_TYPE,
    BIT_FIELD,
    COMPUTER_SCIENCE_COLLECTION,
    MAP,
    MAPREDUCE,
    PRIMITIVE_DATA_TYPE,
    ASSOCIATIVE_ARRAY,
    HASH_TABLE,
    HASH_SET,
    LRU_CACHE,
    BAG,
    COMPUTER_SCIENCE_SET,
    ARRAY,
    SUBARRAY,
    LINKED_LIST,
    CIRCULAR_LINKED_LIST,
    LIST,
    PRIORITY_QUEUE,
    QUEUE,
    STACK,
    BOOLEAN,
    CHARACTER,
    COMPUTER_SCIENCE_INTEGER,
    CHARACTER_ENCODING,
    ASCII,
    EXTENDED_ASCII,
    UTF,
    UTF_8,
    UNICODE,
    REGULAR_EXPRESSION,
    STRING,
    ISOMORPHIC_STRING,
    ANAGRAM,
    LEVENSHTEIN_DISTANCE,
    STRING_CONCATENATION,
    HEAD_INSERTION,
    SUBSTRING,
    TRIE,
    GRAPH_LABELING,
    GRAPH_COLORING,
    VERTEX_COLORING,
    HASH_COLLISION,
    ROLLING_HASH,
    RABIN_KARP_ALGORITHM,
    BIT_MANIPULATION,
    XOR_SWAP_ALGORITHM,
    BOYER_MOORE_MAJORITY_VOTE,
    FLOYDS_TORTOISE_AND_HARE_ALGORITHM,
    IN_PLACE_ALGORITHM,
    KADANES_ALGORITHM,
    TWO_POINTERS_TECHNIQUE,
    SLIDING_WINDOW_TECHNIQUE,
    FLOAT,
    FLOATING_POINT_PRECISION,
    DOUBLE,
    MANTISSA,
    AUXILIARY_SPACE,
    CLUSTERING,
    LOPSIDED,
    NULL,
    WORKER,
    PROCESS,
    THREAD,
    MACHINE,
    OPERATING_SYSTEM,
    *artificial_intelligence_index,
]

_index: dict[DefinitionKey, Definition] = {definition.key: definition for definition in DEFINITIONS}


def get_index() -> dict[DefinitionKey, Definition]:
    return _index
