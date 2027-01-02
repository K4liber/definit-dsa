"""The index of every definition.

There is one index for both fields: a definition references definitions of any field by importing their
modules, so the definitions of `mathematics` and of `computer_science` import each other and cannot be loaded
through an index per field. Only the tools that read the database import this module; a definition never does.
Six names exist in both fields; their constants are imported here under the name of their field.
"""

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field.computer_science.abstract_data_type import ABSTRACT_DATA_TYPE
from definit_db.data.field.computer_science.anagram import ANAGRAM
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.application_programming_interface import APPLICATION_PROGRAMMING_INTERFACE
from definit_db.data.field.computer_science.arithmetic_right_shift import ARITHMETIC_RIGHT_SHIFT
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.computer_science.ascii import ASCII
from definit_db.data.field.computer_science.assertion import ASSERTION
from definit_db.data.field.computer_science.associative_array import ASSOCIATIVE_ARRAY
from definit_db.data.field.computer_science.authentication import AUTHENTICATION
from definit_db.data.field.computer_science.auxiliary_space import AUXILIARY_SPACE
from definit_db.data.field.computer_science.bag import BAG
from definit_db.data.field.computer_science.binary_fractions import BINARY_FRACTIONS
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.bit_field import BIT_FIELD
from definit_db.data.field.computer_science.bit_manipulation import BIT_MANIPULATION
from definit_db.data.field.computer_science.bitmask import BITMASK
from definit_db.data.field.computer_science.bitwise_operation import BITWISE_OPERATION
from definit_db.data.field.computer_science.boolean import BOOLEAN
from definit_db.data.field.computer_science.boyer_moore_majority_vote import BOYER_MOORE_MAJORITY_VOTE
from definit_db.data.field.computer_science.branch import BRANCH
from definit_db.data.field.computer_science.bug import BUG
from definit_db.data.field.computer_science.byte import BYTE
from definit_db.data.field.computer_science.cache import CACHE
from definit_db.data.field.computer_science.call_stack import CALL_STACK
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.character_encoding import CHARACTER_ENCODING
from definit_db.data.field.computer_science.circular_linked_list import CIRCULAR_LINKED_LIST
from definit_db.data.field.computer_science.clustering import CLUSTERING
from definit_db.data.field.computer_science.code import CODE
from definit_db.data.field.computer_science.collection import COLLECTION as COMPUTER_SCIENCE_COLLECTION
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.computing import COMPUTING
from definit_db.data.field.computer_science.conceptual_test import CONCEPTUAL_TEST
from definit_db.data.field.computer_science.concurrency import CONCURRENCY
from definit_db.data.field.computer_science.core import CORE
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.data_schema import DATA_SCHEMA
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.data_type import DATA_TYPE
from definit_db.data.field.computer_science.dataset import DATASET
from definit_db.data.field.computer_science.deallocation import DEALLOCATION
from definit_db.data.field.computer_science.deep_copy import DEEP_COPY
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.division_by_zero import DIVISION_BY_ZERO
from definit_db.data.field.computer_science.double import DOUBLE
from definit_db.data.field.computer_science.edge_case import EDGE_CASE
from definit_db.data.field.computer_science.extended_ascii import EXTENDED_ASCII
from definit_db.data.field.computer_science.file_storage import FILE_STORAGE
from definit_db.data.field.computer_science.float import FLOAT
from definit_db.data.field.computer_science.floating_point_precision import FLOATING_POINT_PRECISION
from definit_db.data.field.computer_science.floyds_tortoise_and_hare_algorithm import FLOYDS_TORTOISE_AND_HARE_ALGORITHM
from definit_db.data.field.computer_science.graph_coloring import GRAPH_COLORING
from definit_db.data.field.computer_science.graph_labeling import GRAPH_LABELING
from definit_db.data.field.computer_science.hamming_weight import HAMMING_WEIGHT
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.hash_collision import HASH_COLLISION
from definit_db.data.field.computer_science.hash_set import HASH_SET
from definit_db.data.field.computer_science.hash_table import HASH_TABLE
from definit_db.data.field.computer_science.head_insertion import HEAD_INSERTION
from definit_db.data.field.computer_science.heap_memory import HEAP_MEMORY
from definit_db.data.field.computer_science.heap_overflow import HEAP_OVERFLOW
from definit_db.data.field.computer_science.hexadecimal_code import HEXADECIMAL_CODE
from definit_db.data.field.computer_science.if_statement import IF_STATEMENT
from definit_db.data.field.computer_science.in_place_algorithm import IN_PLACE_ALGORITHM
from definit_db.data.field.computer_science.index import artificial_intelligence_index
from definit_db.data.field.computer_science.input_output import INPUT_OUTPUT
from definit_db.data.field.computer_science.integer import INTEGER as COMPUTER_SCIENCE_INTEGER
from definit_db.data.field.computer_science.isomorphic_string import ISOMORPHIC_STRING
from definit_db.data.field.computer_science.json import JSON
from definit_db.data.field.computer_science.kadanes_algorithm import KADANES_ALGORITHM
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.computer_science.knowledge import KNOWLEDGE
from definit_db.data.field.computer_science.levenshtein_distance import LEVENSHTEIN_DISTANCE
from definit_db.data.field.computer_science.linked_list import LINKED_LIST
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.logical_right_shift import LOGICAL_RIGHT_SHIFT
from definit_db.data.field.computer_science.lopsided import LOPSIDED
from definit_db.data.field.computer_science.lru_cache import LRU_CACHE
from definit_db.data.field.computer_science.machine import MACHINE
from definit_db.data.field.computer_science.mantissa import MANTISSA
from definit_db.data.field.computer_science.map import MAP
from definit_db.data.field.computer_science.mapreduce import MAPREDUCE
from definit_db.data.field.computer_science.memory_address import MEMORY_ADDRESS
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.memory_buffer import MEMORY_BUFFER
from definit_db.data.field.computer_science.memory_management import MEMORY_MANAGEMENT
from definit_db.data.field.computer_science.null import NULL
from definit_db.data.field.computer_science.object import OBJECT as COMPUTER_SCIENCE_OBJECT
from definit_db.data.field.computer_science.operating_system import OPERATING_SYSTEM
from definit_db.data.field.computer_science.operation import OPERATION as COMPUTER_SCIENCE_OPERATION
from definit_db.data.field.computer_science.over_optimization import OVER_OPTIMIZATION
from definit_db.data.field.computer_science.parallelism import PARALLELISM
from definit_db.data.field.computer_science.parsing import PARSING
from definit_db.data.field.computer_science.pixel import PIXEL
from definit_db.data.field.computer_science.pointer import POINTER
from definit_db.data.field.computer_science.primitive_data_type import PRIMITIVE_DATA_TYPE
from definit_db.data.field.computer_science.priority_queue import PRIORITY_QUEUE
from definit_db.data.field.computer_science.process import PROCESS
from definit_db.data.field.computer_science.processor import PROCESSOR
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.programming_language import PROGRAMMING_LANGUAGE
from definit_db.data.field.computer_science.programming_model import PROGRAMMING_MODEL
from definit_db.data.field.computer_science.pseudocode import PSEUDOCODE
from definit_db.data.field.computer_science.queue import QUEUE
from definit_db.data.field.computer_science.rabin_karp_algorithm import RABIN_KARP_ALGORITHM
from definit_db.data.field.computer_science.random_access_memory import RANDOM_ACCESS_MEMORY
from definit_db.data.field.computer_science.regular_expression import REGULAR_EXPRESSION
from definit_db.data.field.computer_science.reverse_engineering import REVERSE_ENGINEERING
from definit_db.data.field.computer_science.right_shift import RIGHT_SHIFT
from definit_db.data.field.computer_science.rolling_hash import ROLLING_HASH
from definit_db.data.field.computer_science.separate_chaining import SEPARATE_CHAINING
from definit_db.data.field.computer_science.set import SET as COMPUTER_SCIENCE_SET
from definit_db.data.field.computer_science.shallow_copy import SHALLOW_COPY
from definit_db.data.field.computer_science.signed_integer import SIGNED_INTEGER
from definit_db.data.field.computer_science.sliding_window_technique import SLIDING_WINDOW_TECHNIQUE
from definit_db.data.field.computer_science.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.computer_science.special_case import SPECIAL_CASE
from definit_db.data.field.computer_science.stack import STACK
from definit_db.data.field.computer_science.stack_memory import STACK_MEMORY
from definit_db.data.field.computer_science.stack_overflow import STACK_OVERFLOW
from definit_db.data.field.computer_science.state_transition import STATE_TRANSITION
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.computer_science.string_concatenation import STRING_CONCATENATION
from definit_db.data.field.computer_science.string_prefix import STRING_PREFIX
from definit_db.data.field.computer_science.subarray import SUBARRAY
from definit_db.data.field.computer_science.substring import SUBSTRING
from definit_db.data.field.computer_science.syntax import SYNTAX
from definit_db.data.field.computer_science.test import TEST
from definit_db.data.field.computer_science.test_case import TEST_CASE
from definit_db.data.field.computer_science.thread import THREAD
from definit_db.data.field.computer_science.trie import TRIE
from definit_db.data.field.computer_science.two_pointers_technique import TWO_POINTERS_TECHNIQUE
from definit_db.data.field.computer_science.twos_complement import TWOS_COMPLEMENT
from definit_db.data.field.computer_science.unicode import UNICODE
from definit_db.data.field.computer_science.unsigned_integer import UNSIGNED_INTEGER
from definit_db.data.field.computer_science.utf import UTF
from definit_db.data.field.computer_science.utf_8 import UTF_8
from definit_db.data.field.computer_science.variable import VARIABLE as COMPUTER_SCIENCE_VARIABLE
from definit_db.data.field.computer_science.vertex_coloring import VERTEX_COLORING
from definit_db.data.field.computer_science.volatile import VOLATILE
from definit_db.data.field.computer_science.whitespace import WHITESPACE
from definit_db.data.field.computer_science.worker import WORKER
from definit_db.data.field.computer_science.xor_swap_algorithm import XOR_SWAP_ALGORITHM
from definit_db.data.field.mathematics.a_star_algorithm import A_STAR_ALGORITHM
from definit_db.data.field.mathematics.acyclic import ACYCLIC
from definit_db.data.field.mathematics.acyclic_graph import ACYCLIC_GRAPH
from definit_db.data.field.mathematics.additive_inverse import ADDITIVE_INVERSE
from definit_db.data.field.mathematics.adjacency_list import ADJACENCY_LIST
from definit_db.data.field.mathematics.adjacency_matrix import ADJACENCY_MATRIX
from definit_db.data.field.mathematics.adjacent import ADJACENT
from definit_db.data.field.mathematics.admissible_heuristic import ADMISSIBLE_HEURISTIC
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.amortized_time import AMORTIZED_TIME
from definit_db.data.field.mathematics.ancestor import ANCESTOR
from definit_db.data.field.mathematics.and_operator import AND_OPERATOR
from definit_db.data.field.mathematics.angle import ANGLE
from definit_db.data.field.mathematics.asymptotic_behavior import ASYMPTOTIC_BEHAVIOR
from definit_db.data.field.mathematics.asymptotic_efficiency import ASYMPTOTIC_EFFICIENCY
from definit_db.data.field.mathematics.asymptotic_runtime import ASYMPTOTIC_RUNTIME
from definit_db.data.field.mathematics.avl_tree import AVL_TREE
from definit_db.data.field.mathematics.axis import AXIS
from definit_db.data.field.mathematics.b_tree import B_TREE
from definit_db.data.field.mathematics.backtracking import BACKTRACKING
from definit_db.data.field.mathematics.balanced_binary_tree import BALANCED_BINARY_TREE
from definit_db.data.field.mathematics.base_case import BASE_CASE
from definit_db.data.field.mathematics.bayes_theorem import BAYES_THEOREM
from definit_db.data.field.mathematics.bellman_ford_algorithm import BELLMAN_FORD_ALGORITHM
from definit_db.data.field.mathematics.best_case import BEST_CASE
from definit_db.data.field.mathematics.best_conceivable_runtime import BEST_CONCEIVABLE_RUNTIME
from definit_db.data.field.mathematics.bidirectional_bfs import BIDIRECTIONAL_BFS
from definit_db.data.field.mathematics.bidirectional_search import BIDIRECTIONAL_SEARCH
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.bijection import BIJECTION
from definit_db.data.field.mathematics.binary_heap import BINARY_HEAP
from definit_db.data.field.mathematics.binary_search import BINARY_SEARCH
from definit_db.data.field.mathematics.binary_search_tree import BINARY_SEARCH_TREE
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.binary_tree_traversal import BINARY_TREE_TRAVERSAL
from definit_db.data.field.mathematics.binomial import BINOMIAL
from definit_db.data.field.mathematics.binomial_coefficient import BINOMIAL_COEFFICIENT
from definit_db.data.field.mathematics.bipartite_graph import BIPARTITE_GRAPH
from definit_db.data.field.mathematics.bisect import BISECT
from definit_db.data.field.mathematics.boolean_expression import BOOLEAN_EXPRESSION
from definit_db.data.field.mathematics.bottleneck import BOTTLENECK
from definit_db.data.field.mathematics.bottom_up_approach import BOTTOM_UP_APPROACH
from definit_db.data.field.mathematics.bound import BOUND
from definit_db.data.field.mathematics.boundary import BOUNDARY
from definit_db.data.field.mathematics.breadth_first_search import BREADTH_FIRST_SEARCH
from definit_db.data.field.mathematics.brute_force import BRUTE_FORCE
from definit_db.data.field.mathematics.bubble_sort import BUBBLE_SORT
from definit_db.data.field.mathematics.bucket_sort import BUCKET_SORT
from definit_db.data.field.mathematics.bud import BUD
from definit_db.data.field.mathematics.call import CALL
from definit_db.data.field.mathematics.cartesian_plane import CARTESIAN_PLANE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.circumference import CIRCUMFERENCE
from definit_db.data.field.mathematics.co_np_class import CO_NP_CLASS
from definit_db.data.field.mathematics.coefficient import COEFFICIENT
from definit_db.data.field.mathematics.collection import COLLECTION as MATHEMATICS_COLLECTION
from definit_db.data.field.mathematics.combination import COMBINATION
from definit_db.data.field.mathematics.combinatorics import COMBINATORICS
from definit_db.data.field.mathematics.commutative_operation import COMMUTATIVE_OPERATION
from definit_db.data.field.mathematics.complement_problem import COMPLEMENT_PROBLEM
from definit_db.data.field.mathematics.complete_binary_tree import COMPLETE_BINARY_TREE
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.complexity_theory import COMPLEXITY_THEORY
from definit_db.data.field.mathematics.composite_number import COMPOSITE_NUMBER
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.conditional_probability import CONDITIONAL_PROBABILITY
from definit_db.data.field.mathematics.connected_graph import CONNECTED_GRAPH
from definit_db.data.field.mathematics.constant import CONSTANT
from definit_db.data.field.mathematics.constant_factor import CONSTANT_FACTOR
from definit_db.data.field.mathematics.constraint import CONSTRAINT
from definit_db.data.field.mathematics.control_structure import CONTROL_STRUCTURE
from definit_db.data.field.mathematics.cosine import COSINE
from definit_db.data.field.mathematics.criterion import CRITERION
from definit_db.data.field.mathematics.cycle import CYCLE
from definit_db.data.field.mathematics.cycle_detection import CYCLE_DETECTION
from definit_db.data.field.mathematics.decimal_expansion import DECIMAL_EXPANSION
from definit_db.data.field.mathematics.degree_of_a_polynomial import DEGREE_OF_A_POLYNOMIAL
from definit_db.data.field.mathematics.delivery_route_problem import DELIVERY_ROUTE_PROBLEM
from definit_db.data.field.mathematics.dense_graph import DENSE_GRAPH
from definit_db.data.field.mathematics.depth_first_search import DEPTH_FIRST_SEARCH
from definit_db.data.field.mathematics.descendant import DESCENDANT
from definit_db.data.field.mathematics.determinism import DETERMINISM
from definit_db.data.field.mathematics.deterministic_turing_machine import DETERMINISTIC_TURING_MACHINE
from definit_db.data.field.mathematics.diameter import DIAMETER
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.dijkstras_algorithm import DIJKSTRAS_ALGORITHM
from definit_db.data.field.mathematics.directed_acyclic_graph import DIRECTED_ACYCLIC_GRAPH
from definit_db.data.field.mathematics.directed_graph import DIRECTED_GRAPH
from definit_db.data.field.mathematics.disjoint_sets import DISJOINT_SETS
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.distribution import DISTRIBUTION
from definit_db.data.field.mathematics.divide_and_conquer import DIVIDE_AND_CONQUER
from definit_db.data.field.mathematics.divisor import DIVISOR
from definit_db.data.field.mathematics.domain import DOMAIN
from definit_db.data.field.mathematics.dynamic_programming import DYNAMIC_PROGRAMMING
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.edge_relaxation import EDGE_RELAXATION
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.expected_case import EXPECTED_CASE
from definit_db.data.field.mathematics.expected_value import EXPECTED_VALUE
from definit_db.data.field.mathematics.exponent import EXPONENT
from definit_db.data.field.mathematics.exponential import EXPONENTIAL
from definit_db.data.field.mathematics.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.factor import FACTOR
from definit_db.data.field.mathematics.factorial import FACTORIAL
from definit_db.data.field.mathematics.feasible_solution import FEASIBLE_SOLUTION
from definit_db.data.field.mathematics.fibonacci import FIBONACCI
from definit_db.data.field.mathematics.finite_sequence import FINITE_SEQUENCE
from definit_db.data.field.mathematics.finite_set import FINITE_SET
from definit_db.data.field.mathematics.first_in_first_out import FIRST_IN_FIRST_OUT
from definit_db.data.field.mathematics.floyd_warshall_algorithm import FLOYD_WARSHALL_ALGORITHM
from definit_db.data.field.mathematics.full_binary_tree import FULL_BINARY_TREE
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.graph_distance import GRAPH_DISTANCE
from definit_db.data.field.mathematics.greedy_algorithm import GREEDY_ALGORITHM
from definit_db.data.field.mathematics.half_and_half_approach import HALF_AND_HALF_APPROACH
from definit_db.data.field.mathematics.hash import HASH
from definit_db.data.field.mathematics.hash_function import HASH_FUNCTION
from definit_db.data.field.mathematics.heap_sort import HEAP_SORT
from definit_db.data.field.mathematics.heap_tree import HEAP_TREE
from definit_db.data.field.mathematics.height_balanced_binary_search_tree import HEIGHT_BALANCED_BINARY_SEARCH_TREE
from definit_db.data.field.mathematics.heuristic import HEURISTIC
from definit_db.data.field.mathematics.histogram import HISTOGRAM
from definit_db.data.field.mathematics.in_degree import IN_DEGREE
from definit_db.data.field.mathematics.in_order_traversal import IN_ORDER_TRAVERSAL
from definit_db.data.field.mathematics.independence import INDEPENDENCE
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.infinity import INFINITY
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.instruction import INSTRUCTION
from definit_db.data.field.mathematics.integer import INTEGER as MATHEMATICS_INTEGER
from definit_db.data.field.mathematics.intersection import INTERSECTION
from definit_db.data.field.mathematics.interval import INTERVAL
from definit_db.data.field.mathematics.interval_tree import INTERVAL_TREE
from definit_db.data.field.mathematics.invariant import INVARIANT
from definit_db.data.field.mathematics.irrational import IRRATIONAL
from definit_db.data.field.mathematics.isomorphism import ISOMORPHISM
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.kahns_algorithm import KAHNS_ALGORITHM
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.last_in_first_out import LAST_IN_FIRST_OUT
from definit_db.data.field.mathematics.leaf import LEAF
from definit_db.data.field.mathematics.limit import LIMIT
from definit_db.data.field.mathematics.linear_time_complexity import LINEAR_TIME_COMPLEXITY
from definit_db.data.field.mathematics.logarithm import LOGARITHM
from definit_db.data.field.mathematics.logarithmic_complexity import LOGARITHMIC_COMPLEXITY
from definit_db.data.field.mathematics.logical_operator import LOGICAL_OPERATOR
from definit_db.data.field.mathematics.lookup_table import LOOKUP_TABLE
from definit_db.data.field.mathematics.loop import LOOP
from definit_db.data.field.mathematics.lower_order_term import LOWER_ORDER_TERM
from definit_db.data.field.mathematics.lowest_common_ancestor import LOWEST_COMMON_ANCESTOR
from definit_db.data.field.mathematics.majority_element import MAJORITY_ELEMENT
from definit_db.data.field.mathematics.mathematical_constant import MATHEMATICAL_CONSTANT
from definit_db.data.field.mathematics.mathematical_induction import MATHEMATICAL_INDUCTION
from definit_db.data.field.mathematics.mathematical_programming import MATHEMATICAL_PROGRAMMING
from definit_db.data.field.mathematics.matrix import MATRIX
from definit_db.data.field.mathematics.max_heap import MAX_HEAP
from definit_db.data.field.mathematics.median import MEDIAN
from definit_db.data.field.mathematics.memoization import MEMOIZATION
from definit_db.data.field.mathematics.merge import MERGE
from definit_db.data.field.mathematics.merge_sort import MERGE_SORT
from definit_db.data.field.mathematics.metric import METRIC
from definit_db.data.field.mathematics.min_heap import MIN_HEAP
from definit_db.data.field.mathematics.minimum_spanning_tree import MINIMUM_SPANNING_TREE
from definit_db.data.field.mathematics.modulo_operation import MODULO_OPERATION
from definit_db.data.field.mathematics.multidimensional_dynamic_programming import MULTIDIMENSIONAL_DYNAMIC_PROGRAMMING
from definit_db.data.field.mathematics.multiplicity import MULTIPLICITY
from definit_db.data.field.mathematics.multiset import MULTISET
from definit_db.data.field.mathematics.mutual_exclusivity import MUTUAL_EXCLUSIVITY
from definit_db.data.field.mathematics.n_ary_tree import N_ARY_TREE
from definit_db.data.field.mathematics.natural_number import NATURAL_NUMBER
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.node_depth import NODE_DEPTH
from definit_db.data.field.mathematics.nondeterministic_turing_machine import NONDETERMINISTIC_TURING_MACHINE
from definit_db.data.field.mathematics.not_operator import NOT_OPERATOR
from definit_db.data.field.mathematics.np_class import NP_CLASS
from definit_db.data.field.mathematics.np_complete_class import NP_COMPLETE_CLASS
from definit_db.data.field.mathematics.np_hard_class import NP_HARD_CLASS
from definit_db.data.field.mathematics.nth_root import NTH_ROOT
from definit_db.data.field.mathematics.numeral_system import NUMERAL_SYSTEM
from definit_db.data.field.mathematics.object import OBJECT as MATHEMATICS_OBJECT
from definit_db.data.field.mathematics.objective_function import OBJECTIVE_FUNCTION
from definit_db.data.field.mathematics.observable import OBSERVABLE
from definit_db.data.field.mathematics.off_by_one import OFF_BY_ONE
from definit_db.data.field.mathematics.one_dimensional_dynamic_programming import ONE_DIMENSIONAL_DYNAMIC_PROGRAMMING
from definit_db.data.field.mathematics.operand import OPERAND
from definit_db.data.field.mathematics.operation import OPERATION as MATHEMATICS_OPERATION
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.optimal_substructure import OPTIMAL_SUBSTRUCTURE
from definit_db.data.field.mathematics.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.or_operator import OR_OPERATOR
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.outcome import OUTCOME
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.overlapping_subproblems import OVERLAPPING_SUBPROBLEMS
from definit_db.data.field.mathematics.p_class import P_CLASS
from definit_db.data.field.mathematics.palindrome import PALINDROME
from definit_db.data.field.mathematics.parent import PARENT
from definit_db.data.field.mathematics.partition_pivot import PARTITION_PIVOT
from definit_db.data.field.mathematics.partitioning import PARTITIONING
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.patience_sorting import PATIENCE_SORTING
from definit_db.data.field.mathematics.peak import PEAK
from definit_db.data.field.mathematics.perfect_binary_tree import PERFECT_BINARY_TREE
from definit_db.data.field.mathematics.perfect_square import PERFECT_SQUARE
from definit_db.data.field.mathematics.performance import PERFORMANCE
from definit_db.data.field.mathematics.permutation import PERMUTATION
from definit_db.data.field.mathematics.perpendicular import PERPENDICULAR
from definit_db.data.field.mathematics.pi import PI
from definit_db.data.field.mathematics.plane import PLANE
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.polynomial import POLYNOMIAL
from definit_db.data.field.mathematics.polynomial_reduction import POLYNOMIAL_REDUCTION
from definit_db.data.field.mathematics.post_order_traversal import POST_ORDER_TRAVERSAL
from definit_db.data.field.mathematics.pre_order_traversal import PRE_ORDER_TRAVERSAL
from definit_db.data.field.mathematics.precomputation import PRECOMPUTATION
from definit_db.data.field.mathematics.prime_factorization import PRIME_FACTORIZATION
from definit_db.data.field.mathematics.prime_number import PRIME_NUMBER
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.probability_event import PROBABILITY_EVENT
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.problem_space import PROBLEM_SPACE
from definit_db.data.field.mathematics.product import PRODUCT
from definit_db.data.field.mathematics.pure_function import PURE_FUNCTION
from definit_db.data.field.mathematics.quadrant import QUADRANT
from definit_db.data.field.mathematics.quadtree import QUADTREE
from definit_db.data.field.mathematics.quick_sort import QUICK_SORT
from definit_db.data.field.mathematics.radix import RADIX
from definit_db.data.field.mathematics.radix_sort import RADIX_SORT
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.real_life_efficiency import REAL_LIFE_EFFICIENCY
from definit_db.data.field.mathematics.real_number import REAL_NUMBER
from definit_db.data.field.mathematics.real_world_performance import REAL_WORLD_PERFORMANCE
from definit_db.data.field.mathematics.reciprocal import RECIPROCAL
from definit_db.data.field.mathematics.recurrence import RECURRENCE
from definit_db.data.field.mathematics.recursion import RECURSION
from definit_db.data.field.mathematics.red_black_tree import RED_BLACK_TREE
from definit_db.data.field.mathematics.reduction import REDUCTION
from definit_db.data.field.mathematics.reflection import REFLECTION
from definit_db.data.field.mathematics.relation import RELATION
from definit_db.data.field.mathematics.reordering import REORDERING
from definit_db.data.field.mathematics.resources import RESOURCES
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.reverse_polish_notation import REVERSE_POLISH_NOTATION
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.rotation import ROTATION
from definit_db.data.field.mathematics.scale import SCALE
from definit_db.data.field.mathematics.scientific_notation import SCIENTIFIC_NOTATION
from definit_db.data.field.mathematics.search_frontier import SEARCH_FRONTIER
from definit_db.data.field.mathematics.selection_sort import SELECTION_SORT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.set import SET as MATHEMATICS_SET
from definit_db.data.field.mathematics.sieve_of_eratosthenes import SIEVE_OF_ERATOSTHENES
from definit_db.data.field.mathematics.sine import SINE
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.solution_certificate import SOLUTION_CERTIFICATE
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.space import SPACE
from definit_db.data.field.mathematics.space_complexity import SPACE_COMPLEXITY
from definit_db.data.field.mathematics.square import SQUARE
from definit_db.data.field.mathematics.square_root import SQUARE_ROOT
from definit_db.data.field.mathematics.subgraph import SUBGRAPH
from definit_db.data.field.mathematics.subproblem import SUBPROBLEM
from definit_db.data.field.mathematics.subsequence import SUBSEQUENCE
from definit_db.data.field.mathematics.subset import SUBSET
from definit_db.data.field.mathematics.subset_sum import SUBSET_SUM
from definit_db.data.field.mathematics.subtree import SUBTREE
from definit_db.data.field.mathematics.symbol import SYMBOL
from definit_db.data.field.mathematics.symmetry import SYMMETRY
from definit_db.data.field.mathematics.table import TABLE
from definit_db.data.field.mathematics.term import TERM
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.time_vs_space_tradeoff import TIME_VS_SPACE_TRADE_OFF
from definit_db.data.field.mathematics.top_down_approach import TOP_DOWN_APPROACH
from definit_db.data.field.mathematics.topological_sort import TOPOLOGICAL_SORT
from definit_db.data.field.mathematics.trade_off import TRADE_OFF
from definit_db.data.field.mathematics.transformation import TRANSFORMATION
from definit_db.data.field.mathematics.translation import TRANSLATION
from definit_db.data.field.mathematics.transposing import TRANSPOSING
from definit_db.data.field.mathematics.tree import TREE
from definit_db.data.field.mathematics.tree_height import TREE_HEIGHT
from definit_db.data.field.mathematics.tree_rotation import TREE_ROTATION
from definit_db.data.field.mathematics.turing_machine import TURING_MACHINE
from definit_db.data.field.mathematics.unary_operation import UNARY_OPERATION
from definit_db.data.field.mathematics.unbalanced_binary_tree import UNBALANCED_BINARY_TREE
from definit_db.data.field.mathematics.uniform_distribution import UNIFORM_DISTRIBUTION
from definit_db.data.field.mathematics.union import UNION
from definit_db.data.field.mathematics.uniqueness import UNIQUENESS
from definit_db.data.field.mathematics.unit import UNIT
from definit_db.data.field.mathematics.upper_bound import UPPER_BOUND
from definit_db.data.field.mathematics.variable import VARIABLE as MATHEMATICS_VARIABLE
from definit_db.data.field.mathematics.variation import VARIATION
from definit_db.data.field.mathematics.vector import VECTOR
from definit_db.data.field.mathematics.venn_diagram import VENN_DIAGRAM
from definit_db.data.field.mathematics.weight import WEIGHT
from definit_db.data.field.mathematics.weighted_graph import WEIGHTED_GRAPH
from definit_db.data.field.mathematics.window import WINDOW
from definit_db.data.field.mathematics.worst_case import WORST_CASE
from definit_db.data.field.mathematics.xor import XOR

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
    KNOWLEDGE,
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
