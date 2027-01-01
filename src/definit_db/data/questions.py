"""ABCD review questions asked instead of "Mark as learned".

Every definition gets one question with four options (A-D), keyed by the
definition's own DefinitionKey (CONSTANT.key, imported from its module). A question
may reference only definitions that are predecessors (transitive
prerequisites) of the definition it belongs to, so the learner has already
learned everything the question mentions. References use the same markdown
link syntax as definition contents: [label](field/name). Full coverage, the
acyclic principle and the ABCD shape are enforced by test/test_questions.py.
"""

from dataclasses import dataclass

from definit.definition.definition_key import DefinitionKey

from definit_db.data.field.computer_science.abstract_data_type import ABSTRACT_DATA_TYPE
from definit_db.data.field.computer_science.agent import AGENT
from definit_db.data.field.computer_science.agent_loop import AGENT_LOOP
from definit_db.data.field.computer_science.agent_memory import AGENT_MEMORY
from definit_db.data.field.computer_science.anagram import ANAGRAM
from definit_db.data.field.computer_science.application import APPLICATION
from definit_db.data.field.computer_science.application_programming_interface import APPLICATION_PROGRAMMING_INTERFACE
from definit_db.data.field.computer_science.arithmetic_right_shift import ARITHMETIC_RIGHT_SHIFT
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.computer_science.artificial_intelligence import ARTIFICIAL_INTELLIGENCE
from definit_db.data.field.computer_science.ascii import ASCII
from definit_db.data.field.computer_science.assertion import ASSERTION
from definit_db.data.field.computer_science.associative_array import ASSOCIATIVE_ARRAY
from definit_db.data.field.computer_science.attention import ATTENTION
from definit_db.data.field.computer_science.authentication import AUTHENTICATION
from definit_db.data.field.computer_science.auxiliary_space import AUXILIARY_SPACE
from definit_db.data.field.computer_science.bag import BAG
from definit_db.data.field.computer_science.benchmark import BENCHMARK
from definit_db.data.field.computer_science.bias import BIAS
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
from definit_db.data.field.computer_science.chain_of_thought import CHAIN_OF_THOUGHT
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.character_encoding import CHARACTER_ENCODING
from definit_db.data.field.computer_science.chunking import CHUNKING
from definit_db.data.field.computer_science.circular_linked_list import CIRCULAR_LINKED_LIST
from definit_db.data.field.computer_science.clustering import CLUSTERING
from definit_db.data.field.computer_science.code import CODE
from definit_db.data.field.computer_science.collection import COLLECTION as COMPUTER_SCIENCE_COLLECTION
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.computational_state import COMPUTATIONAL_STATE
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.computing import COMPUTING
from definit_db.data.field.computer_science.conceptual_test import CONCEPTUAL_TEST
from definit_db.data.field.computer_science.concurrency import CONCURRENCY
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.context_engineering import CONTEXT_ENGINEERING
from definit_db.data.field.computer_science.context_retrieval import CONTEXT_RETRIEVAL
from definit_db.data.field.computer_science.context_window import CONTEXT_WINDOW
from definit_db.data.field.computer_science.conversation_history import CONVERSATION_HISTORY
from definit_db.data.field.computer_science.core import CORE
from definit_db.data.field.computer_science.cosine_similarity import COSINE_SIMILARITY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.data_schema import DATA_SCHEMA
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.data_type import DATA_TYPE
from definit_db.data.field.computer_science.dataset import DATASET
from definit_db.data.field.computer_science.deallocation import DEALLOCATION
from definit_db.data.field.computer_science.decoding import DECODING
from definit_db.data.field.computer_science.deep_copy import DEEP_COPY
from definit_db.data.field.computer_science.deep_learning import DEEP_LEARNING
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.division_by_zero import DIVISION_BY_ZERO
from definit_db.data.field.computer_science.double import DOUBLE
from definit_db.data.field.computer_science.edge_case import EDGE_CASE
from definit_db.data.field.computer_science.embedding import EMBEDDING
from definit_db.data.field.computer_science.eval_dataset import EVAL_DATASET
from definit_db.data.field.computer_science.evaluation import EVALUATION
from definit_db.data.field.computer_science.extended_ascii import EXTENDED_ASCII
from definit_db.data.field.computer_science.few_shot_prompting import FEW_SHOT_PROMPTING
from definit_db.data.field.computer_science.file_storage import FILE_STORAGE
from definit_db.data.field.computer_science.fine_tuning import FINE_TUNING
from definit_db.data.field.computer_science.float import FLOAT
from definit_db.data.field.computer_science.floating_point_precision import FLOATING_POINT_PRECISION
from definit_db.data.field.computer_science.floyds_tortoise_and_hare_algorithm import FLOYDS_TORTOISE_AND_HARE_ALGORITHM
from definit_db.data.field.computer_science.foundation_model import FOUNDATION_MODEL
from definit_db.data.field.computer_science.generative_ai import GENERATIVE_AI
from definit_db.data.field.computer_science.graph_coloring import GRAPH_COLORING
from definit_db.data.field.computer_science.graph_labeling import GRAPH_LABELING
from definit_db.data.field.computer_science.greedy_decoding import GREEDY_DECODING
from definit_db.data.field.computer_science.grounding import GROUNDING
from definit_db.data.field.computer_science.guardrails import GUARDRAILS
from definit_db.data.field.computer_science.hallucination import HALLUCINATION
from definit_db.data.field.computer_science.hamming_weight import HAMMING_WEIGHT
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.hash_collision import HASH_COLLISION
from definit_db.data.field.computer_science.hash_set import HASH_SET
from definit_db.data.field.computer_science.hash_table import HASH_TABLE
from definit_db.data.field.computer_science.head_insertion import HEAD_INSERTION
from definit_db.data.field.computer_science.heap_memory import HEAP_MEMORY
from definit_db.data.field.computer_science.heap_overflow import HEAP_OVERFLOW
from definit_db.data.field.computer_science.hexadecimal_code import HEXADECIMAL_CODE
from definit_db.data.field.computer_science.human_evaluation import HUMAN_EVALUATION
from definit_db.data.field.computer_science.human_in_the_loop import HUMAN_IN_THE_LOOP
from definit_db.data.field.computer_science.hybrid_search import HYBRID_SEARCH
from definit_db.data.field.computer_science.if_statement import IF_STATEMENT
from definit_db.data.field.computer_science.in_context_learning import IN_CONTEXT_LEARNING
from definit_db.data.field.computer_science.in_place_algorithm import IN_PLACE_ALGORITHM
from definit_db.data.field.computer_science.inference import INFERENCE
from definit_db.data.field.computer_science.input_output import INPUT_OUTPUT
from definit_db.data.field.computer_science.instruction_tuning import INSTRUCTION_TUNING
from definit_db.data.field.computer_science.integer import INTEGER as COMPUTER_SCIENCE_INTEGER
from definit_db.data.field.computer_science.isomorphic_string import ISOMORPHIC_STRING
from definit_db.data.field.computer_science.jailbreak import JAILBREAK
from definit_db.data.field.computer_science.json import JSON
from definit_db.data.field.computer_science.kadanes_algorithm import KADANES_ALGORITHM
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.computer_science.knowledge_base import KNOWLEDGE_BASE
from definit_db.data.field.computer_science.knowledge_distillation import KNOWLEDGE_DISTILLATION
from definit_db.data.field.computer_science.kv_cache import KV_CACHE
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.large_language_model import LARGE_LANGUAGE_MODEL
from definit_db.data.field.computer_science.latency import LATENCY
from definit_db.data.field.computer_science.levenshtein_distance import LEVENSHTEIN_DISTANCE
from definit_db.data.field.computer_science.linked_list import LINKED_LIST
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.llm_as_a_judge import LLM_AS_A_JUDGE
from definit_db.data.field.computer_science.logical_right_shift import LOGICAL_RIGHT_SHIFT
from definit_db.data.field.computer_science.logit import LOGIT
from definit_db.data.field.computer_science.lopsided import LOPSIDED
from definit_db.data.field.computer_science.lora import LORA
from definit_db.data.field.computer_science.loss_function import LOSS_FUNCTION
from definit_db.data.field.computer_science.lru_cache import LRU_CACHE
from definit_db.data.field.computer_science.machine import MACHINE
from definit_db.data.field.computer_science.machine_learning import MACHINE_LEARNING
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.mantissa import MANTISSA
from definit_db.data.field.computer_science.map import MAP
from definit_db.data.field.computer_science.mapreduce import MAPREDUCE
from definit_db.data.field.computer_science.max_tokens import MAX_TOKENS
from definit_db.data.field.computer_science.memory_address import MEMORY_ADDRESS
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.memory_buffer import MEMORY_BUFFER
from definit_db.data.field.computer_science.memory_management import MEMORY_MANAGEMENT
from definit_db.data.field.computer_science.message import MESSAGE
from definit_db.data.field.computer_science.modality import MODALITY
from definit_db.data.field.computer_science.model_context_protocol import MODEL_CONTEXT_PROTOCOL
from definit_db.data.field.computer_science.model_parameter import MODEL_PARAMETER
from definit_db.data.field.computer_science.model_provider import MODEL_PROVIDER
from definit_db.data.field.computer_science.multi_agent_system import MULTI_AGENT_SYSTEM
from definit_db.data.field.computer_science.multimodal_model import MULTIMODAL_MODEL
from definit_db.data.field.computer_science.nearest_neighbor_search import NEAREST_NEIGHBOR_SEARCH
from definit_db.data.field.computer_science.neural_network import NEURAL_NETWORK
from definit_db.data.field.computer_science.neural_network_architecture import NEURAL_NETWORK_ARCHITECTURE
from definit_db.data.field.computer_science.neural_network_layer import NEURAL_NETWORK_LAYER
from definit_db.data.field.computer_science.next_token_prediction import NEXT_TOKEN_PREDICTION
from definit_db.data.field.computer_science.noise_in_data import NOISE_IN_DATA
from definit_db.data.field.computer_science.null import NULL
from definit_db.data.field.computer_science.object import OBJECT as COMPUTER_SCIENCE_OBJECT
from definit_db.data.field.computer_science.open_weight_model import OPEN_WEIGHT_MODEL
from definit_db.data.field.computer_science.operating_system import OPERATING_SYSTEM
from definit_db.data.field.computer_science.operation import OPERATION as COMPUTER_SCIENCE_OPERATION
from definit_db.data.field.computer_science.orchestration import ORCHESTRATION
from definit_db.data.field.computer_science.over_optimization import OVER_OPTIMIZATION
from definit_db.data.field.computer_science.overfitting import OVERFITTING
from definit_db.data.field.computer_science.parallelism import PARALLELISM
from definit_db.data.field.computer_science.parsing import PARSING
from definit_db.data.field.computer_science.pixel import PIXEL
from definit_db.data.field.computer_science.planning import PLANNING
from definit_db.data.field.computer_science.pointer import POINTER
from definit_db.data.field.computer_science.pretrained_model import PRETRAINED_MODEL
from definit_db.data.field.computer_science.pretraining import PRETRAINING
from definit_db.data.field.computer_science.primitive_data_type import PRIMITIVE_DATA_TYPE
from definit_db.data.field.computer_science.priority_queue import PRIORITY_QUEUE
from definit_db.data.field.computer_science.process import PROCESS
from definit_db.data.field.computer_science.processor import PROCESSOR
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.programming_language import PROGRAMMING_LANGUAGE
from definit_db.data.field.computer_science.programming_model import PROGRAMMING_MODEL
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.prompt_caching import PROMPT_CACHING
from definit_db.data.field.computer_science.prompt_chaining import PROMPT_CHAINING
from definit_db.data.field.computer_science.prompt_engineering import PROMPT_ENGINEERING
from definit_db.data.field.computer_science.prompt_injection import PROMPT_INJECTION
from definit_db.data.field.computer_science.prompt_template import PROMPT_TEMPLATE
from definit_db.data.field.computer_science.pseudocode import PSEUDOCODE
from definit_db.data.field.computer_science.quantization import QUANTIZATION
from definit_db.data.field.computer_science.queue import QUEUE
from definit_db.data.field.computer_science.rabin_karp_algorithm import RABIN_KARP_ALGORITHM
from definit_db.data.field.computer_science.random_access_memory import RANDOM_ACCESS_MEMORY
from definit_db.data.field.computer_science.rate_limit import RATE_LIMIT
from definit_db.data.field.computer_science.reasoning_model import REASONING_MODEL
from definit_db.data.field.computer_science.red_teaming import RED_TEAMING
from definit_db.data.field.computer_science.regular_expression import REGULAR_EXPRESSION
from definit_db.data.field.computer_science.reinforcement_learning import REINFORCEMENT_LEARNING
from definit_db.data.field.computer_science.reinforcement_learning_from_human_feedback import (
    REINFORCEMENT_LEARNING_FROM_HUMAN_FEEDBACK,
)
from definit_db.data.field.computer_science.reranking import RERANKING
from definit_db.data.field.computer_science.retrieval_augmented_generation import RETRIEVAL_AUGMENTED_GENERATION
from definit_db.data.field.computer_science.reverse_engineering import REVERSE_ENGINEERING
from definit_db.data.field.computer_science.reward import REWARD
from definit_db.data.field.computer_science.right_shift import RIGHT_SHIFT
from definit_db.data.field.computer_science.role import ROLE
from definit_db.data.field.computer_science.rolling_hash import ROLLING_HASH
from definit_db.data.field.computer_science.sampling import SAMPLING
from definit_db.data.field.computer_science.semantic_search import SEMANTIC_SEARCH
from definit_db.data.field.computer_science.separate_chaining import SEPARATE_CHAINING
from definit_db.data.field.computer_science.set import SET as COMPUTER_SCIENCE_SET
from definit_db.data.field.computer_science.shallow_copy import SHALLOW_COPY
from definit_db.data.field.computer_science.signed_integer import SIGNED_INTEGER
from definit_db.data.field.computer_science.sliding_window_technique import SLIDING_WINDOW_TECHNIQUE
from definit_db.data.field.computer_science.softmax import SOFTMAX
from definit_db.data.field.computer_science.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.computer_science.special_case import SPECIAL_CASE
from definit_db.data.field.computer_science.special_token import SPECIAL_TOKEN
from definit_db.data.field.computer_science.stack import STACK
from definit_db.data.field.computer_science.stack_memory import STACK_MEMORY
from definit_db.data.field.computer_science.stack_overflow import STACK_OVERFLOW
from definit_db.data.field.computer_science.state_transition import STATE_TRANSITION
from definit_db.data.field.computer_science.stop_sequence import STOP_SEQUENCE
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.streaming import STREAMING
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.computer_science.string_concatenation import STRING_CONCATENATION
from definit_db.data.field.computer_science.string_prefix import STRING_PREFIX
from definit_db.data.field.computer_science.structured_output import STRUCTURED_OUTPUT
from definit_db.data.field.computer_science.subarray import SUBARRAY
from definit_db.data.field.computer_science.substring import SUBSTRING
from definit_db.data.field.computer_science.subword_tokenization import SUBWORD_TOKENIZATION
from definit_db.data.field.computer_science.supervised_learning import SUPERVISED_LEARNING
from definit_db.data.field.computer_science.syntax import SYNTAX
from definit_db.data.field.computer_science.system_prompt import SYSTEM_PROMPT
from definit_db.data.field.computer_science.temperature import TEMPERATURE
from definit_db.data.field.computer_science.test import TEST
from definit_db.data.field.computer_science.test_case import TEST_CASE
from definit_db.data.field.computer_science.text_embedding import TEXT_EMBEDDING
from definit_db.data.field.computer_science.text_generation import TEXT_GENERATION
from definit_db.data.field.computer_science.thread import THREAD
from definit_db.data.field.computer_science.throughput import THROUGHPUT
from definit_db.data.field.computer_science.time_to_first_token import TIME_TO_FIRST_TOKEN
from definit_db.data.field.computer_science.token import TOKEN
from definit_db.data.field.computer_science.token_budget import TOKEN_BUDGET
from definit_db.data.field.computer_science.tokenization import TOKENIZATION
from definit_db.data.field.computer_science.tokenizer import TOKENIZER
from definit_db.data.field.computer_science.tool import TOOL
from definit_db.data.field.computer_science.tool_calling import TOOL_CALLING
from definit_db.data.field.computer_science.top_k_sampling import TOP_K_SAMPLING
from definit_db.data.field.computer_science.top_p_sampling import TOP_P_SAMPLING
from definit_db.data.field.computer_science.tracing import TRACING
from definit_db.data.field.computer_science.training import TRAINING
from definit_db.data.field.computer_science.training_data import TRAINING_DATA
from definit_db.data.field.computer_science.transformer import TRANSFORMER
from definit_db.data.field.computer_science.trie import TRIE
from definit_db.data.field.computer_science.two_pointers_technique import TWO_POINTERS_TECHNIQUE
from definit_db.data.field.computer_science.twos_complement import TWOS_COMPLEMENT
from definit_db.data.field.computer_science.underfitting import UNDERFITTING
from definit_db.data.field.computer_science.unicode import UNICODE
from definit_db.data.field.computer_science.unsigned_integer import UNSIGNED_INTEGER
from definit_db.data.field.computer_science.unsupervised_learning import UNSUPERVISED_LEARNING
from definit_db.data.field.computer_science.utf import UTF
from definit_db.data.field.computer_science.utf_8 import UTF_8
from definit_db.data.field.computer_science.variable import VARIABLE as COMPUTER_SCIENCE_VARIABLE
from definit_db.data.field.computer_science.vector_database import VECTOR_DATABASE
from definit_db.data.field.computer_science.vertex_coloring import VERTEX_COLORING
from definit_db.data.field.computer_science.vocabulary import VOCABULARY
from definit_db.data.field.computer_science.volatile import VOLATILE
from definit_db.data.field.computer_science.whitespace import WHITESPACE
from definit_db.data.field.computer_science.worker import WORKER
from definit_db.data.field.computer_science.xor_swap_algorithm import XOR_SWAP_ALGORITHM
from definit_db.data.field.computer_science.zero_shot_prompting import ZERO_SHOT_PROMPTING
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


@dataclass(frozen=True)
class Question:
    """One ABCD question attached to a definition."""

    text: str
    options: tuple[str, str, str, str]
    correct: int  # Index of the correct option: 0 (A) to 3 (D).


QUESTIONS: dict[DefinitionKey, Question] = {
    ADDITIVE_INVERSE.key: Question(
        text='Which number is the additive inverse of 7: the number that gives a sum of zero when added to 7?',
        options=('7', '0', '-7', '1/7'),
        correct=2,
    ),
    COMPUTATIONAL_STATE.key: Question(
        text='A light can only be on or off. What does its current state show?',
        options=('The color of the light', 'What will happen when we press the switch', 'How many lights there are', 'How old the light is'),
        correct=1,
    ),
    STATE_TRANSITION.key: Question(
        text='Pressing a switch takes a light from off to on. What is this change from one [state](computer_science/computational_state) to another called?',
        options=('A rule that never changes', 'The [state](computer_science/computational_state) itself', 'An unchanged state', 'A transition'),
        correct=3,
    ),
    MATHEMATICS_OBJECT.key: Question(
        text='What makes something an object in a mathematical context?',
        options=('It can be considered, named, or manipulated', 'It has a physical shape', 'It is written in Roman numerals', 'It changes over time'),
        correct=0,
    ),
    RESULT.key: Question(
        text='Adding 2 and 3 by hand is a process that gives 5. When is 5 the result of this process?',
        options=('Before the process starts', 'Whenever the process is carried out differently', 'At the end of the process, when what was being worked on is finished', 'Only when the process gives a different [object](mathematics/object) each time'),
        correct=2,
    ),
    ORDER.key: Question(
        text='The letters "b", "a", "c" and "a", "c", "b" are the same three [objects](mathematics/object). When do the two groups have a different order?',
        options=('Only when they contain different objects', 'When at least two of the [objects](mathematics/object) have exchanged places', 'When one group has more objects than the other', 'Never: the same objects always have the same order'),
        correct=1,
    ),
    SYMBOL.key: Question(
        text='The mark "7", the Roman "VII" and the word "seven" are three different symbols for one number. Where does what a symbol stands for come from?',
        options=('From its shape', 'From the number of letters it has', 'From its size', 'From convention, not from its shape'),
        correct=3,
    ),
    OUTPUT.key: Question(
        text='For f(x) = x + 1, the value 4 comes out at the end when x is 3. What is 4?',
        options=('The [result](mathematics/result) that f produces for x = 3', 'The input that f works on', 'A fixed value that never changes', 'An [object](mathematics/object) that f manipulates'),
        correct=0,
    ),
    OUTCOME.key: Question(
        text='You need a 4 to win a game. You roll a die and it shows 4. Which statement is correct?',
        options=('The outcome of the roll is a win and the outcome of the game is 4', 'Both the roll and the game have outcome 4', 'The outcome of the roll is 4, and the outcome of the game is a win', 'Neither the roll nor the game has an outcome'),
        correct=2,
    ),
    VARIATION.key: Question(
        text='Which situation shows variation?',
        options=('The number of days in a week, because it is always 7', 'The daily temperature: 15 degrees on one day and 20 degrees on the next', 'A fixed quantity used as a standard for measuring', 'Two groups of [objects](mathematics/object) with the same arrangement'),
        correct=1,
    ),
    OBSERVABLE.key: Question(
        text='Which of the following is observable?',
        options=('Whether a light is on or off: anyone in the room can see it', 'A quantity that cannot in principle be determined', 'A phenomenon that no one can perceive or detect', 'A value whose presence stays hidden forever'),
        correct=0,
    ),
    POINT.key: Question(
        text='What is a point?',
        options=('A flat surface that extends indefinitely', 'A line with a length', 'A circle with a radius', 'An exact position: it has no size or shape'),
        correct=3,
    ),
    UNIT.key: Question(
        text='A wait of 5 seconds is five times as long as a wait of one second. What is the second in this comparison?',
        options=('A quantity that changes from one wait to the next', 'A fixed quantity used as a standard for measuring other quantities of the same kind', 'The result of measuring the wait', 'A standard used only for measuring distances'),
        correct=1,
    ),
    WEIGHT.key: Question(
        text="In a student's final grade, the exam counts with weight 3 and the homework with weight 1. What does this mean?",
        options=('The homework counts three times as much as the exam', 'Both count equally', 'The exam counts three times as much as the homework', 'The exam does not count at all'),
        correct=2,
    ),
    MATHEMATICS_OPERATION.key: Question(
        text='Addition applied to the [objects](mathematics/object) 2 and 3 produces the [result](mathematics/result) 5. What is addition in this example?',
        options=('An action performed on [objects](mathematics/object) to produce a [result](mathematics/result): an operation', 'One of the objects it is applied to', 'The result it produces', 'A group of objects considered together'),
        correct=0,
    ),
    EXPRESSION.key: Question(
        text='What is "2 + 3"?',
        options=('An [operation](mathematics/operation) with no objects', 'A [result](mathematics/result) that needs no evaluation', 'A combination of [objects](mathematics/object) and [operations](mathematics/operation) that represents a value and produces the [result](mathematics/result) 5 when evaluated', 'A single [object](mathematics/object)'),
        correct=2,
    ),
    SYNTAX.key: Question(
        text='A language requires matching parentheses. Which text follows the rules for arranging [symbols](mathematics/symbol) into valid [expressions](mathematics/expression)?',
        options=('2 * (3 + 4', '2 * (3 + 4)', '(2 * 3 + 4', '2 * )3 + 4('),
        correct=1,
    ),
    PARSING.key: Question(
        text='According to the [syntax](computer_science/syntax) of arithmetic, "3 * 4" is grouped together in "2 + 3 * 4" before addition. What is it called when we identify how the parts of a text fit together in this way?',
        options=('Evaluating the [expression](mathematics/expression)', 'Hashing the text', 'Sorting the [symbols](mathematics/symbol)', 'Parsing'),
        correct=3,
    ),
    BOOLEAN_EXPRESSION.key: Question(
        text='Which of the following is a boolean [expression](mathematics/expression)?',
        options=('3 < 5, which evaluates to true', '2 + 3, which evaluates to 5', 'x + 2, which represents a value', 'The letter "a"'),
        correct=0,
    ),
    CONDITION.key: Question(
        text='A counter that stops at 5 checks "count <= 5" at each step: the action continues while it is true and stops when it is false. What is "count <= 5" here?',
        options=('A fixed [object](mathematics/object) that never changes', 'An [operation](mathematics/operation) on two numbers', 'A [boolean expression](mathematics/boolean_expression) that is checked at a given moment and used to decide what happens next', 'The [result](mathematics/result) of counting'),
        correct=2,
    ),
    OPERAND.key: Question(
        text='In the [expression](mathematics/expression) 2 + 3, the [operation](mathematics/operation) of addition is applied to 2 and 3. What are 2 and 3 called?',
        options=('The results of the addition', 'The operands: the [objects](mathematics/object) that the [operation](mathematics/operation) is applied to', 'The operators of the addition', 'The values the addition produces'),
        correct=1,
    ),
    COMMUTATIVE_OPERATION.key: Question(
        text='Why is addition a commutative [operation](mathematics/operation)?',
        options=('Because 2 + 3 and 3 + 2 both give the [result](mathematics/result) 5: the [result](mathematics/result) does not depend on the [order](mathematics/order) of the [operands](mathematics/operand)', 'Because it always produces the [result](mathematics/result) 5', 'Because its [operands](mathematics/operand) are always equal', 'Because it has only one [operand](mathematics/operand)'),
        correct=0,
    ),
    MATHEMATICS_COLLECTION.key: Question(
        text='The books placed on a single shelf are considered together as a group of [objects](mathematics/object). What is such a group called?',
        options=('A single [object](mathematics/object)', 'An action performed on objects', 'The result of placing books', 'A collection'),
        correct=3,
    ),
    ITEM.key: Question(
        text='In the [collection](mathematics/collection) (1, 2, 3), what is the number 2?',
        options=('The whole [collection](mathematics/collection)', 'An item: a single [object](mathematics/object) considered as one of the members of the [collection](mathematics/collection)', 'A group of [objects](mathematics/object) considered together', 'Something outside the [collection](mathematics/collection)'),
        correct=1,
    ),
    MULTIPLICITY.key: Question(
        text='In the [collection](mathematics/collection) A, B, A, A, what is the multiplicity of the [item](mathematics/item) A: the number of times it occurs there?',
        options=('1', '2', '3', '0'),
        correct=2,
    ),
    SEQUENCE.key: Question(
        text='(3, 3, 5) and (5, 3, 3) contain the same [objects](mathematics/object), yet they are different sequences. Why?',
        options=('Because a sequence is a [collection](mathematics/collection) in which repetitions are allowed and [order](mathematics/order) matters', 'Because sequences never allow repetitions', 'Because they contain different objects', 'Because one of them is not a [collection](mathematics/collection)'),
        correct=0,
    ),
    ADJACENT.key: Question(
        text='In the [sequence](mathematics/sequence) [a, b, c, d], which [elements](mathematics/item) are adjacent to "b": next to it according to the [order](mathematics/order)?',
        options=('"a" and "d"', '"a" and "c"', '"c" and "d"', 'Only "d"'),
        correct=1,
    ),
    FINITE_SEQUENCE.key: Question(
        text='What makes (2, 4, 6, 8, 10) a finite [sequence](mathematics/sequence)?',
        options=('Its [elements](mathematics/item) are even numbers', 'It has no [order](mathematics/order)', 'It contains repetitions', 'It has a finite number of [objects](mathematics/object): one could in principle count them and finish counting'),
        correct=3,
    ),
    FIRST_IN_FIRST_OUT.key: Question(
        text='A line of customers waiting at a counter follows a principle of [order](mathematics/order): the person who joined the line earliest is the first one served. Which principle is this?',
        options=('Last in first out', 'First in first out', 'Random order', 'Priority order'),
        correct=1,
    ),
    RELATION.key: Question(
        text='"Is less than" applied to the [collection](mathematics/collection) (1, 2, 3) connects 1 to 2, 1 to 3, and 2 to 3. What is "is less than"?',
        options=('An [object](mathematics/object) of the [collection](mathematics/collection)', 'A single [item](mathematics/item) of the [collection](mathematics/collection)', 'A relation: a connection or association between [elements](mathematics/item) of a [collection](mathematics/collection)', 'A group of objects considered together'),
        correct=2,
    ),
    TRADE_OFF.key: Question(
        text='Choosing a shorter but more expensive route instead of a longer but cheaper route involves a trade-off. Why?',
        options=('Because a better [outcome](mathematics/outcome) in one respect (travel time) requires accepting a worse [outcome](mathematics/outcome) in another (cost)', 'Because both routes give the same [outcome](mathematics/outcome) in every respect', 'Because the shorter route is also cheaper', 'Because no choice between [outcomes](mathematics/outcome) is involved'),
        correct=0,
    ),
    HASH.key: Question(
        text='Why can two different documents share the same hash?',
        options=('Because a hash is always unique to one document', 'Because documents of arbitrary size never differ', 'Because the hash is a fixed-size value, much smaller than the [object](mathematics/object) it represents', 'Because a hash has arbitrary size'),
        correct=2,
    ),
    TERM.key: Question(
        text='In the [expression](mathematics/expression) 4x - 2y + 9, what are the terms: the parts joined by addition or subtraction?',
        options=('4, 2, and 9', '4x, -2y, and 9', 'x and y only', '4x and 2y only'),
        correct=1,
    ),
    EXPONENTIAL.key: Question(
        text='Why is the [sequence](mathematics/sequence) 1, 2, 4, 8, 16 exponential?',
        options=('Because each [term](mathematics/term) is obtained by multiplying the previous one by the same number: 2', 'Because each [term](mathematics/term) is obtained by adding the same number', 'Because all its terms are even', 'Because it has five terms'),
        correct=0,
    ),
    LABEL.key: Question(
        text='The [object](mathematics/object) "3" can be given the name "x", so we can refer to it by name instead of by its value. What is "x"?',
        options=('The value of the [object](mathematics/object)', 'A group of [objects](mathematics/object) considered together', 'An action performed on the [object](mathematics/object)', 'A label: a [symbol](mathematics/symbol) attached to an [object](mathematics/object) to identify it'),
        correct=3,
    ),
    REVERSE_POLISH_NOTATION.key: Question(
        text='Reverse Polish notation writes a [sequence](mathematics/sequence) of [operands](mathematics/operand) and [operations](mathematics/operation) so that each [operation](mathematics/operation) appears after the [operands](mathematics/operand) it applies to. How is the [expression](mathematics/expression) "3 + 4" written in Reverse Polish notation?',
        options=('+ 3 4', '3 4 +', '3 + 4', '(3 + 4)'),
        correct=1,
    ),
    PROBLEM.key: Question(
        text='Which of the following is a problem: a question or a challenge defined in a formal way?',
        options=('"Find a number that, when multiplied by itself, equals 9"', 'The number 3', 'A recipe for baking a cake', 'The answer 5'),
        correct=0,
    ),
    SOLUTION.key: Question(
        text='The [problem](mathematics/problem) "find a number that, when multiplied by itself, equals 9" can be answered with "3". What is "3"?',
        options=('The [problem](mathematics/problem) itself', 'The method used to arrive at the answer', 'A solution: a value that satisfies the [problem](mathematics/problem), independent of the method used to arrive at it', 'A [sequence](mathematics/sequence) of values that does not satisfy the [problem](mathematics/problem)'),
        correct=2,
    ),
    RESOURCES.key: Question(
        text='Baking a cake uses 30 minutes of time, one oven, and the ingredients. A second recipe reaches the same [result](mathematics/result) in 20 minutes. What does the second recipe save?',
        options=('The [result](mathematics/result)', 'Resources: the things needed and used up to carry something out, such as time', 'The number of cakes produced', 'Nothing: both recipes are equally good'),
        correct=1,
    ),
    EFFICIENCY.key: Question(
        text='Two ways of finding a name in a phone book reach the same [result](mathematics/result): reading every page from the first, or opening the book near the letter the name starts with. Why is the second way more efficient?',
        options=('Because it reaches the [result](mathematics/result) with little waste of [resources](mathematics/resources): it reads a few pages instead of all two hundred', 'Because it gives a different [result](mathematics/result)', 'Because it needs more [resources](mathematics/resources) for the same [result](mathematics/result)', 'Because phone books have no order'),
        correct=0,
    ),
    NODE.key: Question(
        text='Consider three cities [labeled](mathematics/label) "A", "B", and "C", placed in a structure. What is each city in the structure?',
        options=('A connection between two cities', 'A [label](mathematics/label) of the structure', 'A [symbol](mathematics/symbol) for a road', 'A node: an abstract entity that can represent an [object](mathematics/object) or position in a structure'),
        correct=3,
    ),
    EDGE.key: Question(
        text='Two cities "A" and "B" are each a [node](mathematics/node), and a road runs directly between them. What is the road?',
        options=('Another [node](mathematics/node)', 'An edge: a connection between two [nodes](mathematics/node) that defines a [relationship](mathematics/relation) between them', 'A [label](mathematics/label) of a city', 'A [collection](mathematics/collection) of cities'),
        correct=1,
    ),
    EDGE_RELAXATION.key: Question(
        text='The estimate for u is 4 and the [edge](mathematics/edge) from u to v has [weight](mathematics/weight) 3. The current estimate for v is 9. What does relaxing the [edge](mathematics/edge) do?',
        options=('It lowers the estimate for v to 4 + 3 = 7, because reaching u and then following the [edge](mathematics/edge) gives a lower cost', 'It raises the estimate for v to 12', 'It leaves the estimate for v at 9', 'It sets the estimate for v to 3'),
        correct=0,
    ),
    GRAPH.key: Question(
        text='Three cities "A", "B", and "C" are [nodes](mathematics/node), and the roads "A-B" and "B-C" are [edges](mathematics/edge). What do these [nodes](mathematics/node) and [edges](mathematics/edge) together form?',
        options=('A single [node](mathematics/node)', 'A [collection](mathematics/collection) of roads without cities', 'A graph that captures the [relation](mathematics/relation) "is connected by road to" across all three cities', 'An [object](mathematics/object) without any connections'),
        correct=2,
    ),
    DENSE_GRAPH.key: Question(
        text='When is a [graph](mathematics/graph) dense?',
        options=('When it contains no [edges](mathematics/edge)', 'When it contains a large fraction of the possible [edges](mathematics/edge) between its [nodes](mathematics/node)', 'When every [node](mathematics/node) has exactly one [edge](mathematics/edge)', 'When its [nodes](mathematics/node) are cities'),
        correct=1,
    ),
    DIRECTED_GRAPH.key: Question(
        text='What makes a [graph](mathematics/graph) a directed graph?',
        options=('Its [edges](mathematics/edge) have a direction: each [edge](mathematics/edge) connects an [ordered](mathematics/order) pair of [nodes](mathematics/node), as a one-way street from "A" to "B"', 'It has no [edges](mathematics/edge)', 'All its [edges](mathematics/edge) can be traveled in both directions', 'Its [nodes](mathematics/node) have no labels'),
        correct=0,
    ),
    IN_DEGREE.key: Question(
        text='Take a [directed graph](mathematics/directed_graph) with the [edges](mathematics/edge) "A→C" and "B→C". What is the in-degree of the [node](mathematics/node) "C": the number of [edges](mathematics/edge) that point into it?',
        options=('0', '1', '2', '3'),
        correct=2,
    ),
    SQUARE.key: Question(
        text='What is the square of 5?',
        options=('5 + 5 = 10', '25: the [result](mathematics/result) of multiplying 5 by itself', '1/5', '5 × 2 = 10'),
        correct=1,
    ),
    MATHEMATICS_VARIABLE.key: Question(
        text='In the equation x + 2 = 5, what is x?',
        options=('A [symbol](mathematics/symbol) that stands for a value that is not fixed: here an unknown value, 3', 'A quantity that keeps the same value in every equation', 'The [result](mathematics/result) 5', 'The [square](mathematics/square) of 2'),
        correct=0,
    ),
    CONSTANT.key: Question(
        text='In the [expression](mathematics/expression) 3x + 5, which values are constants?',
        options=('x, because it can take different values', '3, x, and 5', 'None of them', '3 and 5, because they keep the same value no matter what the [variable](mathematics/variable) x is'),
        correct=3,
    ),
    PRODUCT.key: Question(
        text='3 × 4 = 12. What is 12?',
        options=('A number being multiplied', 'The [result](mathematics/result) of applying the multiplication [operation](mathematics/operation) to 3 and 4: their product', 'The sum of 3 and 4', 'An [object](mathematics/object) that is multiplied by itself'),
        correct=1,
    ),
    RECIPROCAL.key: Question(
        text='What is the [product](mathematics/product) of a number and its reciprocal?',
        options=('0', 'The number itself', '1', 'It is always undefined'),
        correct=2,
    ),
    FACTOR.key: Question(
        text='In 2 × (x + 1), what are the factors: the numbers or [expressions](mathematics/expression) multiplied together to form a [product](mathematics/product)?',
        options=('2 and the entire [expression](mathematics/expression) (x + 1)', 'Only 2', 'x and 1', 'The [product](mathematics/product) only'),
        correct=0,
    ),
    EXPONENT.key: Question(
        text='In 2^5, what does the exponent 5 say?',
        options=('That the [result](mathematics/result) is 5', 'That the base 2 is used as a [factor](mathematics/factor) five times in the [product](mathematics/product): 2 × 2 × 2 × 2 × 2 = 32', 'That 2 is divided by 5', 'That the base is 5'),
        correct=1,
    ),
    LOGARITHM.key: Question(
        text='The logarithm of a positive number x to a positive base b other than 1 is the [exponent](mathematics/exponent) y that makes b^y = x. What is the logarithm of 8 to base 2?',
        options=('2', '8', '3, because 2^3 = 8', '4'),
        correct=2,
    ),
    REORDERING.key: Question(
        text='The [sequence](mathematics/sequence) [1, 2, 3] can be reordered to [3, 1, 2]. What has changed?',
        options=('Only the [order](mathematics/order) of the [items](mathematics/item): which [items](mathematics/item) are present stays the same', 'The [items](mathematics/item) themselves', 'The number of [items](mathematics/item)', 'Nothing at all'),
        correct=0,
    ),
    UNIQUENESS.key: Question(
        text='The equation x + 5 = 8 has exactly one [solution](mathematics/solution): x = 3, and no other value works. What does this illustrate?',
        options=('A [problem](mathematics/problem) with no answer', 'Uniqueness: there is exactly one [object](mathematics/object) satisfying a given description', 'A [sequence](mathematics/sequence) of solutions', 'That every [object](mathematics/object) occurs at most once in a [collection](mathematics/collection)'),
        correct=1,
    ),
    PARENT.key: Question(
        text='In a [graph](mathematics/graph) where "A" branches to "B" and "C", and "B" branches to "D", which [node](mathematics/node) is the parent of "D": the unique [node](mathematics/node) from which "D" can be reached by following exactly one [edge](mathematics/edge) upward?',
        options=('"A"', '"C"', '"B"', '"D" has no parent'),
        correct=2,
    ),
    CHILD.key: Question(
        text='Where "A" branches to "B" and "C", and "B" branches to "D", what are the children of "A": the [nodes](mathematics/node) whose [parent](mathematics/parent) is "A"?',
        options=('"B" only', '"B" and "C"', '"B", "C", and "D"', '"D" only'),
        correct=1,
    ),
    DISTINCTNESS.key: Question(
        text='Why does the [collection](mathematics/collection) {"a", "a", "b"} not have distinct [elements](mathematics/item)?',
        options=('Because the two copies of "a" are equal, and distinctness means that no two [objects](mathematics/object) in a [collection](mathematics/collection) are equal to one another', 'Because it has three [elements](mathematics/item)', 'Because "a" and "b" differ', 'Because it has no [order](mathematics/order)'),
        correct=0,
    ),
    PLANE.key: Question(
        text='What is a plane?',
        options=('An exact position with no size or shape', 'A [point](mathematics/point) where two lines meet', 'A flat, two-dimensional surface that extends indefinitely, on which [points](mathematics/point), lines, and figures are studied', 'A finite sheet of paper and nothing more'),
        correct=2,
    ),
    ANGLE.key: Question(
        text="At 3 o'clock, the hands of a clock form an angle of 90°. What is an angle?",
        options=('The amount of turn between two lines in a [plane](mathematics/plane) that meet at a common [point](mathematics/point)', 'The length of the longer hand', 'Only a full turn of 360°', 'The [point](mathematics/point) where the hands meet'),
        correct=1,
    ),
    PERPENDICULAR.key: Question(
        text='When are two lines perpendicular?',
        options=('When they meet at an [angle](mathematics/angle) of 90°: a right [angle](mathematics/angle)', 'When they never meet', 'When they meet at an [angle](mathematics/angle) of 180°', 'When turning one of them by 90° makes it parallel to the other'),
        correct=0,
    ),
    MATHEMATICS_SET.key: Question(
        text='Why is (1, 1, 2, 3) not a valid set?',
        options=('Because a set must contain exactly four things', 'Because the [order](mathematics/order) of things matters in a set', 'Because numbers cannot be members of a set', 'Because a set is an [unordered](mathematics/order) [collection](mathematics/collection) of [distinct](mathematics/distinctness) things, and "1" appears twice'),
        correct=3,
    ),
    PROBABILITY_EVENT.key: Question(
        text='When rolling a die, the event of rolling an even number consists of the [outcomes](mathematics/outcome) 2, 4, and 6. When does this event occur?',
        options=('Only when the roll is 1', 'When the actual [outcome](mathematics/outcome) belongs to that [set](mathematics/set), for example a roll of 4', 'On every roll', 'When the [set](mathematics/set) of [outcomes](mathematics/outcome) is empty'),
        correct=1,
    ),
    SEARCH_FRONTIER.key: Question(
        text='A [graph](mathematics/graph) search starts at A and finds B and C while exploring A. What does the frontier contain now?',
        options=('The [set](mathematics/set) of [nodes](mathematics/node) B and C: already discovered but still waiting to have their [neighbors](mathematics/adjacent) explored', 'Only A', 'All [nodes](mathematics/node) of the [graph](mathematics/graph)', 'Nothing: the search is finished'),
        correct=0,
    ),
    SPACE.key: Question(
        text='What is a space?',
        options=('A single [point](mathematics/point) with no rules', 'A flat surface with no [points](mathematics/point)', 'A [set](mathematics/set) of [points](mathematics/point) with rules that describe how those [points](mathematics/point) relate to one another', 'An [ordered](mathematics/order) [set](mathematics/set) of reference values'),
        correct=2,
    ),
    SCALE.key: Question(
        text='Why can 20 °C and 30 °C be compared directly: 30 is warmer?',
        options=('Because Celsius is the only possible [unit](mathematics/unit)', 'Because they are numbers on the same scale, which fixes the zero point and the [unit](mathematics/unit)', 'Because they are [ordered](mathematics/order) differently', 'Because temperature has no zero point'),
        correct=1,
    ),
    METRIC.key: Question(
        text='For a fleet of vehicles, fuel consumption in liters per 100 km gives each vehicle a number, such as 6.5 or 8.2, so that a vehicle rated 6.5 uses less fuel than one rated 8.2. What is this number?',
        options=('A metric: a quantifiable measure, expressed as a number, that assigns a numerical value to each [object](mathematics/object) being studied so they can be compared on a common [scale](mathematics/scale)', 'A [unit](mathematics/unit) of time', 'The zero point of a scale', 'A [set](mathematics/set) of vehicles'),
        correct=0,
    ),
    INTERSECTION.key: Question(
        text='What is the intersection of the [sets](mathematics/set) A = (1, 2, 3) and B = (2, 3, 4)?',
        options=('(1, 4)', '(1, 2, 3, 4)', '(2, 3): the [set](mathematics/set) of [elements](mathematics/item) that are in both A and B', 'The empty [set](mathematics/set)'),
        correct=2,
    ),
    DISJOINT_SETS.key: Question(
        text='Why are the [sets](mathematics/set) {1, 2} and {3, 4} disjoint?',
        options=('Because they have no [elements](mathematics/item) in common: their [intersection](mathematics/intersection) is empty', 'Because they share the [element](mathematics/item) 2', 'Because their [intersection](mathematics/intersection) is {1, 2}', 'Because they are equal'),
        correct=1,
    ),
    UNION.key: Question(
        text='What is the union of the [sets](mathematics/set) A = (1, 2, 3) and B = (2, 3, 4)?',
        options=('(2, 3)', '(1, 4)', 'The empty [set](mathematics/set)', '(1, 2, 3, 4): the [set](mathematics/set) of [elements](mathematics/item) that are in A or in B (or in both), without repetition'),
        correct=3,
    ),
    FINITE_SET.key: Question(
        text='What makes (2, 4, 6, 8, 10) a finite [set](mathematics/set)?',
        options=('It has a finite number of [elements](mathematics/item): one could in principle count them and finish counting', 'Its [elements](mathematics/item) are even numbers', 'It has no [elements](mathematics/item)', 'It contains repetitions'),
        correct=0,
    ),
    SUBSET.key: Question(
        text='Is the [set](mathematics/set) (1, 3) a subset of (1, 2, 3, 4)?',
        options=('No, because 3 is not in (1, 2, 3, 4)', 'Yes, because every [element](mathematics/item) of (1, 3) is also an [element](mathematics/item) of (1, 2, 3, 4)', 'No, because a subset must be empty', 'Yes, but only because both [sets](mathematics/set) have the same size'),
        correct=1,
    ),
    FUNCTION.key: Question(
        text='Take X = (1, 2, 3), Y = (2, 3, 4) and the rule f(x) = x + 1. Why is f a function from X to Y?',
        options=('Because every [element](mathematics/item) of X is assigned two [elements](mathematics/item) of Y', 'Because X and Y are equal', 'Because f is a [relation](mathematics/relation) that assigns to each [element](mathematics/item) of X exactly one [element](mathematics/item) of Y: 1 maps to 2, 2 maps to 3, and 3 maps to 4', 'Because f assigns no [element](mathematics/item) of Y to 3'),
        correct=2,
    ),
    MULTISET.key: Question(
        text='How does a multiset differ from a [set](mathematics/set)?',
        options=('A multiset is a [collection](mathematics/collection) that allows the same [element](mathematics/item) to occur more than once and records how many times each appears, while a [set](mathematics/set) contains only [distinct](mathematics/distinctness) [elements](mathematics/item)', 'A multiset can never contain repeated [elements](mathematics/item)', 'A multiset is always [ordered](mathematics/order), while a [set](mathematics/set) is not', 'There is no difference'),
        correct=0,
    ),
    CONSTANT_FACTOR.key: Question(
        text='In f(n) = 5n², what is the constant factor?',
        options=('n²', '5: the [constant](mathematics/constant) that multiplies the [term](mathematics/term) n², changing only the size of the [result](mathematics/result), not how fast it grows', '2', 'f(n)'),
        correct=1,
    ),
    INPUT_DATA.key: Question(
        text='For the [function](mathematics/function) f(x) = x + 1, the number 3 is processed to produce the [output](mathematics/output) 4. What is 3?',
        options=('The [output](mathematics/output) of the [function](mathematics/function)', 'An [operation](mathematics/operation) of the [function](mathematics/function)', 'The input data: the value that the [function](mathematics/function) operates on to produce an [output](mathematics/output)', 'The [result](mathematics/result) of f(4)'),
        correct=2,
    ),
    CALL.key: Question(
        text='For f(x) = x + 1, one use of the [function](mathematics/function) with [input](mathematics/input_data) 3 returns 4, and using the [function](mathematics/function) again with [input](mathematics/input_data) 5 returns 6. How many calls were made?',
        options=('One', 'Two: each call is a single use of the [function](mathematics/function) with its own [input](mathematics/input_data) and its own [result](mathematics/result)', 'Four', 'None'),
        correct=1,
    ),
    BIPARTITE_GRAPH.key: Question(
        text='Students "S1", "S2" and clubs "C1", "C2" are [nodes](mathematics/node), and every [edge](mathematics/edge) links a student to a club, never one student to another. Why is this [graph](mathematics/graph) bipartite?',
        options=('Because its [nodes](mathematics/node) can be divided into two [disjoint sets](mathematics/disjoint_sets), students and clubs, such that every [edge](mathematics/edge) connects a [node](mathematics/node) in one [set](mathematics/set) to a [node](mathematics/node) in the other [set](mathematics/set)', 'Because it has exactly two [nodes](mathematics/node)', 'Because every [edge](mathematics/edge) connects two students', 'Because it contains a cycle'),
        correct=0,
    ),
    PATH.key: Question(
        text='In a [graph](mathematics/graph) of cities "A", "B", "C", and "D" with the [edges](mathematics/edge) "A-B", "B-C", and "C-D", why is the [sequence](mathematics/sequence) A-B, B-C, C-D a path?',
        options=('Because it starts and ends at the same [node](mathematics/node)', 'Because it uses the [edge](mathematics/edge) "A-B" twice', 'Because it is a [sequence](mathematics/sequence) of [edges](mathematics/edge) which joins a [sequence](mathematics/sequence) of [distinct](mathematics/distinctness) [nodes](mathematics/node): A, B, C, D, without repeating any of them', 'Because it contains a cycle'),
        correct=2,
    ),
    CYCLE.key: Question(
        text='In a [graph](mathematics/graph) of cities "A", "B", and "C" connected as A-B, B-C, and C-A, why is the [path](mathematics/path) A-B-C-A a cycle?',
        options=('Because all its [nodes](mathematics/node) are [distinct](mathematics/distinctness)', 'Because it is a non-empty [path](mathematics/path) in which only the first and last [nodes](mathematics/node) are equal: it starts and ends at "A" while visiting the others once', 'Because it has no [edges](mathematics/edge)', 'Because it visits "A" twice in the middle'),
        correct=1,
    ),
    ACYCLIC.key: Question(
        text='A → B → C contains no cycles. What happens when C → A is added?',
        options=('It creates the [cycle](mathematics/cycle) A → B → C → A, so it is no longer acyclic', 'It stays acyclic', 'It removes every [cycle](mathematics/cycle)', 'It becomes a [path](mathematics/path) whose [nodes](mathematics/node) are all [distinct](mathematics/distinctness)'),
        correct=0,
    ),
    ACYCLIC_GRAPH.key: Question(
        text='Cities "A", "B", and "C" are connected as A-B and B-C, with no link back from "C" to "A". Why is this [graph](mathematics/graph) acyclic?',
        options=('Because it has exactly three [nodes](mathematics/node)', 'Because every pair of [nodes](mathematics/node) is connected', 'Because it contains no [cycles](mathematics/cycle): to return to the starting [node](mathematics/node) you would have to use at least one [edge](mathematics/edge) twice', 'Because it has a link from "C" back to "A"'),
        correct=2,
    ),
    DIRECTED_ACYCLIC_GRAPH.key: Question(
        text='Three tasks "A", "B", and "C" are [nodes](mathematics/node), where the [edges](mathematics/edge) "A→B" and "B→C" mean "must finish before". Why is this [directed graph](mathematics/directed_graph) acyclic?',
        options=('Because it has no [edges](mathematics/edge)', 'Because following the arrows you can never return to a task you already completed, so it contains no [cycle](mathematics/cycle)', 'Because every task depends on itself', 'Because the arrows form a loop'),
        correct=1,
    ),
    GRAPH_DISTANCE.key: Question(
        text='Take a [graph](mathematics/graph) of cities "A", "B", and "C" with the [edges](mathematics/edge) "A-B", "B-C", and "A-C". The [path](mathematics/path) A-B-C uses two [edges](mathematics/edge), but the direct [edge](mathematics/edge) "A-C" uses one. What is the graph distance between "A" and "C"?',
        options=('2', '3', '0', '1: the length of the shortest [path](mathematics/path) between the two [nodes](mathematics/node)'),
        correct=3,
    ),
    SUBGRAPH.key: Question(
        text='Start with a [graph](mathematics/graph) of cities "A", "B", "C", and "D" with the [edges](mathematics/edge) "A-B", "B-C", and "C-D". Keeping only the [nodes](mathematics/node) "A", "B", "C" together with the [edges](mathematics/edge) "A-B" and "B-C" gives what?',
        options=('A subgraph: a [graph](mathematics/graph) formed from a [subset](mathematics/subset) of the [nodes](mathematics/node) and [edges](mathematics/edge) of another [graph](mathematics/graph)', 'The same [graph](mathematics/graph)', 'A cycle', 'A single [node](mathematics/node) without [edges](mathematics/edge)'),
        correct=0,
    ),
    CONNECTED_GRAPH.key: Question(
        text='Consider a [graph](mathematics/graph) of cities "A", "B", and "C" with the [edges](mathematics/edge) "A-B" and "B-C". Why is it a connected graph?',
        options=('Because some pair of [nodes](mathematics/node) has no [path](mathematics/path) between them', 'Because every [node](mathematics/node) is isolated', 'Because every pair of [nodes](mathematics/node) is connected by a [path](mathematics/path): "A" reaches "C" through the [path](mathematics/path) A-B-C', 'Because it contains a cycle'),
        correct=2,
    ),
    WEIGHTED_GRAPH.key: Question(
        text='In a [graph](mathematics/graph) of cities "A", "B", and "C", the [edges](mathematics/edge) "A-B" and "B-C" are [labeled](mathematics/label) with the numbers 5 and 3, representing the kilometers between the [nodes](mathematics/node). What makes this a weighted graph?',
        options=('Its [nodes](mathematics/node) have numerical names', 'Each [edge](mathematics/edge) has an associated numerical value called a [weight](mathematics/weight), here representing a distance', 'It has no [edges](mathematics/edge)', 'Traveling A-B-C costs 5 × 3 kilometers'),
        correct=1,
    ),
    TREE.key: Question(
        text='What restriction turns a [directed acyclic graph](mathematics/directed_acyclic_graph) into a tree?',
        options=('A [child](mathematics/child) can only have one [parent](mathematics/parent), while each [node](mathematics/node) can have zero or more [child nodes](mathematics/child)', 'Every [node](mathematics/node) must have at least two [children](mathematics/child)', 'The [graph](mathematics/graph) must contain a cycle', 'Every [node](mathematics/node) must have no [parent](mathematics/parent)'),
        correct=0,
    ),
    N_ARY_TREE.key: Question(
        text='In an n-ary [tree](mathematics/tree) with n = 3, what is the maximum number of [children](mathematics/child) that a [node](mathematics/node) can have?',
        options=('2', 'Any number of [children](mathematics/child)', '3', '1'),
        correct=2,
    ),
    BINARY_TREE.key: Question(
        text='A binary [tree](mathematics/tree) is a special case of an [n-ary tree](mathematics/n_ary_tree) with which n?',
        options=('n = 1', 'n = 2: each [node](mathematics/node) has at most two [children](mathematics/child), referred to as the left [child](mathematics/child) and the right [child](mathematics/child)', 'n = 3', 'Any n'),
        correct=1,
    ),
    BINARY_TREE_TRAVERSAL.key: Question(
        text='A procedure visits each [node](mathematics/node) of a [binary tree](mathematics/binary_tree) in a specified [order](mathematics/order): a [node](mathematics/node) is visited before its [children](mathematics/child). For the [binary tree](mathematics/binary_tree) where "A" has [children](mathematics/child) "B" and "C", in which [order](mathematics/order) are the [nodes](mathematics/node) reported?',
        options=('"B", "C", "A"', '"C", "B", "A"', '"B", "A", "C"', '"A", "B", "C"'),
        correct=3,
    ),
    COMPLETE_BINARY_TREE.key: Question(
        text='What makes a [binary tree](mathematics/binary_tree) a complete binary tree?',
        options=('Every level, except possibly the last, is completely filled, and all [nodes](mathematics/node) are as far left as possible: at the last level the [nodes](mathematics/node) are filled from left to right', 'Every [node](mathematics/node) has exactly two [children](mathematics/child)', 'All [nodes](mathematics/node) sit at the last level', 'It has no [nodes](mathematics/node)'),
        correct=0,
    ),
    ROOT.key: Question(
        text='In a [tree](mathematics/tree) where [node](mathematics/node) "A" is the [parent](mathematics/parent) of "B" and "C", and "B" is the [parent](mathematics/parent) of "D", which [node](mathematics/node) is the root?',
        options=('"D"', '"B" and "C"', '"A": the [unique](mathematics/uniqueness) [node](mathematics/node) with no [parent](mathematics/parent)', 'Every [node](mathematics/node) is a root'),
        correct=2,
    ),
    NODE_DEPTH.key: Question(
        text='On the [path](mathematics/path) A → B → C starting at the [root](mathematics/root) A, what is the depth of the [node](mathematics/node) C?',
        options=('0', '2: the number of [edges](mathematics/edge) on the [path](mathematics/path) from the [root](mathematics/root) to C', '1', '3'),
        correct=1,
    ),
    ANCESTOR.key: Question(
        text='In a [tree](mathematics/tree) where [root](mathematics/root) "A" is the [parent](mathematics/parent) of "B", and "B" is the [parent](mathematics/parent) of "D", which [nodes](mathematics/node) are ancestors of "D"?',
        options=('"B" and "A": any [node](mathematics/node) on the [path](mathematics/path) from the [root](mathematics/root) to "D"', 'Only "D" itself', '"A" only', 'No [node](mathematics/node) is an ancestor of "D"'),
        correct=0,
    ),
    DESCENDANT.key: Question(
        text='In a [tree](mathematics/tree) where "A" is the [parent](mathematics/parent) of "B" and "C", and "B" is the [parent](mathematics/parent) of "D" and "E", what are the descendants of "B"?',
        options=('"A"', '"B", "D", and "E"', '"D" and "E": the [nodes](mathematics/node) that can be reached by repeatedly moving from "B" to one of its [children](mathematics/child)', '"C"'),
        correct=2,
    ),
    LEAF.key: Question(
        text='Picture a small [tree](mathematics/tree) where [node](mathematics/node) "A" branches to "B" and "C". Which [nodes](mathematics/node) are leaves?',
        options=('"A" only', '"B" and "C": the [nodes](mathematics/node) that do not have any [children](mathematics/child)', 'All three [nodes](mathematics/node)', 'No [node](mathematics/node)'),
        correct=1,
    ),
    TREE_HEIGHT.key: Question(
        text='A [tree](mathematics/tree) with just a [root](mathematics/root) has height 0. If its longest [path](mathematics/path) from the [root](mathematics/root) to a [leaf](mathematics/leaf) is A → B → C, what is its height?',
        options=('1', '3', '0', '2: the largest number of [edges](mathematics/edge) on a [path](mathematics/path) from the [root](mathematics/root) to a [leaf](mathematics/leaf)'),
        correct=3,
    ),
    FULL_BINARY_TREE.key: Question(
        text='When is a [binary tree](mathematics/binary_tree) a full binary tree?',
        options=(
            'When every [node](mathematics/node) has exactly two [children](mathematics/child)',
            'When all leaves are at the same depth',
            'When every [node](mathematics/node) has either 0 or 2 [children](mathematics/child)',
            'When every node has at most two children',
        ),
        correct=2,
    ),
    PERFECT_BINARY_TREE.key: Question(
        text='A [full binary tree](mathematics/full_binary_tree) is perfect when which additional condition holds?',
        options=(
            'When every internal node has one child',
            'When all [leaves](mathematics/leaf) are at the same [depth](mathematics/node_depth)',
            'When the tree has no leaves',
            'When every node has at most two [children](mathematics/child)',
        ),
        correct=1,
    ),
    LOWEST_COMMON_ANCESTOR.key: Question(
        text='In a [tree](mathematics/tree) where "A" is the [parent](mathematics/parent) of "B" and "C", and "B" is the parent of "D" and "E", what is the lowest common [ancestor](mathematics/ancestor) of "D" and "C"?',
        options=('"B"', '"D"', '"E"', '"A"'),
        correct=3,
    ),
    MINIMUM_SPANNING_TREE.key: Question(
        text='In a [weighted graph](mathematics/weighted_graph) of cities A, B, C with road A-B of [weight](mathematics/weight) 1, B-C of weight 2, and A-C of weight 4, which roads form the minimum spanning [tree](mathematics/tree)?',
        options=(
            'A-B and B-C, with total weight 3',
            'A-B and A-C, with total weight 5',
            'B-C and A-C, with total weight 6',
            'All three roads',
        ),
        correct=0,
    ),
    SUBTREE.key: Question(
        text='In a [tree](mathematics/tree) where "A" is the [parent](mathematics/parent) of "B" and "C", and "B" is the parent of "D" and "E", which [nodes](mathematics/node) form the tree rooted at "B" together with all its [descendants](mathematics/descendant)?',
        options=('"A, B, and C"', '"B and C"', '"B, D, and E"', '"D and E only"'),
        correct=2,
    ),
    BALANCED_BINARY_TREE.key: Question(
        text='When is a [binary tree](mathematics/binary_tree) balanced?',
        options=(
            'When every node has exactly two children',
            'When the [height](mathematics/tree_height) of the two [subtrees](mathematics/subtree) of every [node](mathematics/node) never differs by more than one',
            'When all leaves are at the same depth',
            'When every node has 0 or 2 children',
        ),
        correct=1,
    ),
    IN_ORDER_TRAVERSAL.key: Question(
        text='A [binary tree](mathematics/binary_tree) has [node](mathematics/node) "A" with left [child](mathematics/child) "B" and right child "C". In which [order](mathematics/order) does an in-order [binary tree traversal](mathematics/binary_tree_traversal) report the nodes?',
        options=('"A, B, C"', '"B, C, A"', '"C, B, A"', '"B, A, C"'),
        correct=3,
    ),
    PRE_ORDER_TRAVERSAL.key: Question(
        text='A [binary tree](mathematics/binary_tree) has [node](mathematics/node) "A" with left [child](mathematics/child) "B" and right child "C". In which [order](mathematics/order) does a pre-order [binary tree traversal](mathematics/binary_tree_traversal) report the nodes?',
        options=('"A, B, C"', '"B, A, C"', '"B, C, A"', '"A, C, B"'),
        correct=0,
    ),
    POST_ORDER_TRAVERSAL.key: Question(
        text='A [binary tree](mathematics/binary_tree) has [node](mathematics/node) "A" with left [child](mathematics/child) "B" and right child "C". In which [order](mathematics/order) does a post-order [binary tree traversal](mathematics/binary_tree_traversal) report the nodes?',
        options=('"A, B, C"', '"B, A, C"', '"B, C, A"', '"C, B, A"'),
        correct=2,
    ),
    TREE_ROTATION.key: Question(
        text='A left rotation at [node](mathematics/node) "A", which has a right [child](mathematics/child) "B", makes "B" the new [parent](mathematics/parent) and "A" the left child of "B". What stays unchanged by this [operation](mathematics/operation) on the [binary tree](mathematics/binary_tree)?',
        options=(
            'The position of every node',
            'The in-[order](mathematics/order) [sequence](mathematics/sequence) of [elements](mathematics/item)',
            'The number of nodes',
            'The [parent](mathematics/parent) of every node',
        ),
        correct=1,
    ),
    PROBABILITY.key: Question(
        text='A bag contains 3 red balls and 2 blue balls, and one ball is drawn. Which value is correct?',
        options=(
            'P(red) = 2/5',
            'P(red) = 1',
            'P(red) = 3/5 = 0.6',
            'P(red) = 0',
        ),
        correct=2,
    ),
    DOMAIN.key: Question(
        text='For a six-sided die, which [set](mathematics/set) is the domain: the [inputs](mathematics/input_data) over which the roll operates?',
        options=('(1, 6)', 'All real numbers', '(0, 1)', '(1, 2, 3, 4, 5, 6)'),
        correct=3,
    ),
    DISTRIBUTION.key: Question(
        text='A fair die assigns [probability](mathematics/probability) 1/6 to each [outcome](mathematics/outcome); a loaded die assigns 0.5 to 6 and 0.1 to the rest. What differs between the two dice?',
        options=(
            'The probabilities assigned to the outcomes: how values are spread over the [domain](mathematics/domain)',
            'Their [domain](mathematics/domain)',
            'The number of sides',
            'Nothing',
        ),
        correct=0,
    ),
    RANDOMNESS.key: Question(
        text='Why is a fair coin flip random even though its [distribution](mathematics/distribution) is fully known?',
        options=(
            'Because the [probabilities](mathematics/probability) sum to more than 1',
            'Because the coin has two sides',
            'Because individual [outcomes](mathematics/outcome) cannot be predicted with certainty, while the long-run behavior is precise',
            'Because the distribution is unknown',
        ),
        correct=2,
    ),
    INFORMATION.key: Question(
        text='When does a place convey information about itself?',
        options=(
            'Only when nothing is there',
            'When an [object](mathematics/object) is present or absent there, or a non-[random](mathematics/randomness) [observable](mathematics/observable) pattern appears',
            'Never',
            'Only when the pattern is completely random',
        ),
        correct=1,
    ),
    SOLUTION_CERTIFICATE.key: Question(
        text='To show that some numbers in 2, 4, 5, 8 add up to 9, you give 4, 5 as a witness. What does this witness provide for the [problem](mathematics/problem)?',
        options=(
            'A new problem',
            'The method to find all answers',
            'A random guess',
            'Extra [information](mathematics/information) that lets someone verify the answer without finding it from scratch',
        ),
        correct=3,
    ),
    INSTRUCTION.key: Question(
        text='"Turn the key to the right" is an example of what?',
        options=(
            'A piece of [information](mathematics/information) that describes how something should be done',
            'A random outcome',
            'A mathematical proof',
            'A question without an answer',
        ),
        correct=0,
    ),
    ITERATION.key: Question(
        text='Counting from 1 to 3 takes three of what: single executions of a [sequence](mathematics/sequence) of [instructions](mathematics/instruction), one per repetition?',
        options=('Algorithms', 'Problems', 'Iterations', 'Domains'),
        correct=2,
    ),
    CONTROL_STRUCTURE.key: Question(
        text='A rule that says "repeat the next [instruction](mathematics/instruction) while the door is open" is what kind of construct?',
        options=(
            'A single instruction',
            'A construct that determines the [order](mathematics/order) in which a [sequence](mathematics/sequence) of instructions is executed',
            'A data value',
            'A finished program',
        ),
        correct=1,
    ),
    LOOP.key: Question(
        text='Which [control structure](mathematics/control_structure) repeats a [sequence](mathematics/sequence) of [instructions](mathematics/instruction) until a [condition](mathematics/condition) is met or for a predetermined number of [iterations](mathematics/iteration)?',
        options=('A single instruction', 'A domain', 'A certificate', 'A loop'),
        correct=3,
    ),
    ALGORITHM.key: Question(
        text='What is an algorithm?',
        options=(
            'An infinite list of values',
            'A [finite sequence](mathematics/finite_sequence) of rigorous [instructions](mathematics/instruction), typically used to solve a [problem](mathematics/problem)',
            'A single instruction',
            'A random process',
        ),
        correct=1,
    ),
    SUBPROBLEM.key: Question(
        text='The [problem](mathematics/problem) "add 2, 3, and 4" is broken into "add 2 and 3", whose [result](mathematics/result) 5 is then combined with 4. What is "add 2 and 3"?',
        options=(
            'The original problem',
            'A solution certificate',
            'A subproblem: a smaller problem derived from a larger one',
            'An algorithm',
        ),
        correct=2,
    ),
    HEURISTIC.key: Question(
        text='In the [sequence](mathematics/sequence) 3, 7, 9, the strategy "return the first number greater than 5" yields 7 without examining every number. What is such a strategy, which guides an [algorithm](mathematics/algorithm) with an estimate instead of guaranteeing the best [solution](mathematics/solution)?',
        options=('A heuristic', 'A proof', 'A certificate', 'A loop'),
        correct=0,
    ),
    ADMISSIBLE_HEURISTIC.key: Question(
        text='A [heuristic](mathematics/heuristic) is admissible when it never estimates above the minimum possible remaining cost. If the shortest [path](mathematics/path) to the goal has length 8, which estimate of the remaining cost is allowed?',
        options=('9', '6', '8.5', 'Any value above 8'),
        correct=1,
    ),
    COMPLEXITY.key: Question(
        text='An [algorithm](mathematics/algorithm) inspects every number in a [sequence](mathematics/sequence): 3 numbers need 3 steps and 6 numbers need 6 steps. Which [measure](mathematics/metric) quantifies how the [resources](mathematics/resources) required grow with the [input](mathematics/input_data) size?',
        options=('Probability', 'Randomness', 'Information', 'Complexity'),
        correct=3,
    ),
    TIME_COMPLEXITY.key: Question(
        text='Summing 4 numbers takes 4 additions and 8 numbers takes 8. Which [measure](mathematics/metric) of [complexity](mathematics/complexity) does this describe?',
        options=('Space complexity', 'Time complexity', 'Probability', 'Randomness'),
        correct=1,
    ),
    LINEAR_TIME_COMPLEXITY.key: Question(
        text='When is the [time complexity](mathematics/time_complexity) of an [algorithm](mathematics/algorithm) linear?',
        options=(
            'When it always takes exactly one step',
            'When the time doubles with each additional item',
            'When its running time grows in proportion to the [input](mathematics/input_data) size: twice the size needs roughly twice the work',
            'When the input size does not matter',
        ),
        correct=2,
    ),
    SORTING.key: Question(
        text='What does sorting do to the [elements](mathematics/item) of a [sequence](mathematics/sequence)?',
        options=(
            'Arranges them in a certain [order](mathematics/order) according to a specified [relation](mathematics/relation), such as ascending',
            'Removes duplicates',
            'Reverses them',
            'Shuffles them randomly',
        ),
        correct=0,
    ),
    SELECTION_SORT.key: Question(
        text='How does selection sort [sort](mathematics/sorting) a [sequence](mathematics/sequence)?',
        options=(
            'By swapping adjacent elements',
            'By dividing the sequence in half',
            'By inserting each element into a tree',
            'By repeatedly finding the minimum [element](mathematics/item) of the unsorted part and moving it to the next sorted position',
        ),
        correct=3,
    ),
    UNIFORM_DISTRIBUTION.key: Question(
        text='When is a [distribution](mathematics/distribution) uniform?',
        options=(
            'When one [outcome](mathematics/outcome) has [probability](mathematics/probability) 0.5',
            'When all [elements](mathematics/item) of a [set](mathematics/set) get equal probability, so each outcome is equally likely',
            'When probabilities sum to more than 1',
            'When some outcomes are impossible',
        ),
        correct=1,
    ),
    MERGE.key: Question(
        text='Merging the [sequences](mathematics/sequence) (1, 3) and (2, 4) gives (1, 2, 3, 4). What does this [operation](mathematics/operation) preserve?',
        options=(
            'Nothing',
            'Only the first elements',
            'The internal [order](mathematics/order) of each [input](mathematics/input_data) sequence: 1 still precedes 3 and 2 still precedes 4',
            'Only the lengths',
        ),
        correct=2,
    ),
    COMBINATION.key: Question(
        text='Choosing 2 fruits from the [set](mathematics/set) {apple, banana, cherry}: why is picking banana then apple the same selection as picking apple then banana?',
        options=(
            'Because the [order](mathematics/order) of selection does not matter for a combination',
            'Because the fruits are equal',
            'Because the set is empty',
            'Because order always matters',
        ),
        correct=0,
    ),
    DETERMINISM.key: Question(
        text='Why is f(x) = x + 1 deterministic while a [function](mathematics/function) g(x) that returns x plus a [random](mathematics/randomness) number is not?',
        options=(
            'Because f is faster',
            'Because every [call](mathematics/call) of f with the same [input](mathematics/input_data) returns the same [result](mathematics/result), while the output of g depends on more than its input',
            'Because g has no input',
            'Because f uses loops',
        ),
        correct=1,
    ),
    PURE_FUNCTION.key: Question(
        text='Why is a [function](mathematics/function) that returns the current time not a pure function?',
        options=(
            'Because it has no [input](mathematics/input_data)',
            'Because it is too slow',
            'Because its [output](mathematics/output) changes between [calls](mathematics/call) with the same input',
            'Because it returns a number',
        ),
        correct=2,
    ),
    BUBBLE_SORT.key: Question(
        text='How does bubble sort [sort](mathematics/sorting) a [sequence](mathematics/sequence)?',
        options=(
            'By repeatedly comparing [adjacent](mathematics/adjacent) [elements](mathematics/item) and swapping them when they are in the wrong [order](mathematics/order)',
            'By finding the minimum of the unsorted part',
            'By dividing the sequence in half recursively',
            'By building a search tree',
        ),
        correct=0,
    ),
    TOPOLOGICAL_SORT.key: Question(
        text='In a [directed acyclic graph](mathematics/directed_acyclic_graph) with [edges](mathematics/edge) A→B, A→C, B→D, C→D, which [ordering](mathematics/sorting) of the [nodes](mathematics/node) is a valid topological ordering?',
        options=('A, B, C, D', 'D, C, B, A', 'B, A, D, C', 'C, D, A, B'),
        correct=0,
    ),
    KAHNS_ALGORITHM.key: Question(
        text='How does Kahn\'s [algorithm](mathematics/algorithm) perform [topological sorting](mathematics/topological_sort) of a [directed acyclic graph](mathematics/directed_acyclic_graph)?',
        options=(
            'It repeatedly chooses the [node](mathematics/node) with the highest [in-degree](mathematics/in_degree)',
            'It sorts nodes alphabetically',
            'It repeatedly chooses a node with in-degree zero, appends it to the [ordering](mathematics/order), and removes its outgoing [edges](mathematics/edge)',
            'It removes all edges first',
        ),
        correct=2,
    ),
    BREADTH_FIRST_SEARCH.key: Question(
        text='How does breadth-first search explore a [graph](mathematics/graph) from a starting [node](mathematics/node)?',
        options=(
            'It goes as deep as possible along one path first',
            'It visits all nodes at the current [depth](mathematics/node_depth) before moving to the next level, [neighboring](mathematics/adjacent) nodes first',
            'It visits nodes in alphabetical order',
            'It visits only the leaves',
        ),
        correct=1,
    ),
    WORST_CASE.key: Question(
        text='For an [algorithm](mathematics/algorithm) that searches a [sequence](mathematics/sequence) of 100 [items](mathematics/item) one by one, when does the worst case occur?',
        options=(
            'When the target is the first item',
            'When the sequence is empty',
            'When the target is in the middle',
            'When the target is the last item checked or absent, giving 100 comparisons',
        ),
        correct=3,
    ),
    PERMUTATION.key: Question(
        text='The [sequence](mathematics/sequence) 1, 2, 3 has six reorderings such as 1, 3, 2 and 3, 1, 2. What is each such [reordering](mathematics/reordering) of the same [elements](mathematics/item) called?',
        options=('A combination', 'A permutation', 'A subset', 'A distribution'),
        correct=1,
    ),
    UNARY_OPERATION.key: Question(
        text='Negating 7 to get -7 takes exactly one [input](mathematics/input_data). What kind of [operation](mathematics/operation) is this?',
        options=(
            'An operation with no inputs',
            'A binary operation: it takes two operands',
            'A unary operation: it takes exactly one [operand](mathematics/operand)',
            'An operation that takes three inputs',
        ),
        correct=2,
    ),
    VENN_DIAGRAM.key: Question(
        text='In a Venn diagram for [sets](mathematics/set) A = (1, 2, 3) and B = (2, 3, 4), what does the overlapping region of the two circles represent?',
        options=(
            'Their [union](mathematics/union)',
            'Their [intersection](mathematics/intersection): (2, 3)',
            'Their difference',
            'The empty set',
        ),
        correct=1,
    ),
    CONDITIONAL_PROBABILITY.key: Question(
        text='Rolling a fair die, let A be "the roll is 4" and B be "the roll is even" (2, 4, or 6). Once B is known, only 3 [outcomes](mathematics/outcome) remain possible. What is P(A | B), the [probability](mathematics/probability) of A given B?',
        options=('1/6', '1/2', '1/3', '1'),
        correct=2,
    ),
    INDEPENDENCE.key: Question(
        text='When are two [events](mathematics/probability_event) A and B independent?',
        options=(
            'When P(A and B) = 0',
            'When A and B cannot occur at the same time',
            'When P(A) = P(B)',
            'When P(A and B) = P(A) × P(B): the occurrence of one does not change the [probability](mathematics/probability) of the other',
        ),
        correct=3,
    ),
    MUTUAL_EXCLUSIVITY.key: Question(
        text='Rolling a single die, let A be "the roll is 1" and B be "the roll is 2". Why are these two [events](mathematics/probability_event) mutually exclusive?',
        options=(
            'Because P(A) = P(B)',
            'Because their [intersection](mathematics/intersection) is empty: a single roll cannot be both 1 and 2',
            'Because they are independent',
            'Because their union is everything',
        ),
        correct=1,
    ),
    PARTITIONING.key: Question(
        text='A partition divides a [set](mathematics/set) into non-empty, pairwise-[disjoint](mathematics/disjoint_sets) [subsets](mathematics/subset) whose [union](mathematics/union) is the original set. Which division of (1, 2, 3, 4, 5, 6) is a valid partition?',
        options=(
            '(1, 2, 3) and (3, 4, 5, 6)',
            '(1, 3, 5) and (2, 4, 6)',
            '(1, 2) and (2, 3, 4, 5, 6)',
            '(1, 2, 3, 4, 5, 6) and (1)',
        ),
        correct=1,
    ),
    PARTITION_PIVOT.key: Question(
        text='A pivot is a value used in [partitioning](mathematics/partitioning) to group [items](mathematics/item) by how they compare with it. With pivot 4, how is the [sequence](mathematics/sequence) 7, 2, 4, 1, 6 grouped?',
        options=(
            '7, 2 below 4; 4, 1, 6 above',
            '1, 2, 4 below 4; 6, 7 above',
            '2, 1 below 4; 4 equal to it; 7, 6 above',
            'All values below 4',
        ),
        correct=2,
    ),
    MEDIAN.key: Question(
        text='The median is the middle value when the values are [ordered](mathematics/order); with an even number of values it is the average of the two middle values. What is the median of the [sequence](mathematics/sequence) (3, 1, 4, 2)?',
        options=('2', '2.5', '3', '1.5'),
        correct=1,
    ),
    MAJORITY_ELEMENT.key: Question(
        text='In the [sequence](mathematics/sequence) (2, 2, 1, 1, 1, 2, 1) of 7 [elements](mathematics/item), which item is the majority element: the one occurring more than 7/2 = 3.5 times?',
        options=('2', '1', 'Both', 'Neither'),
        correct=1,
    ),
    CIRCUMFERENCE.key: Question(
        text='If walking half the way around a circle covers 10 [units](mathematics/unit), what is the circumference: the distance once around it?',
        options=('5 units', '10 units', '20 units', '40 units'),
        correct=2,
    ),
    DECIMAL_EXPANSION.key: Question(
        text='In the decimal expansion 0.75, each place right of the decimal point is worth 1/10 as much as the place before it. What does the 5 stand for?',
        options=('5/10', '5/100', '5', '5/1000'),
        correct=1,
    ),
    DIAMETER.key: Question(
        text='If the center of a circle is 5 [units](mathematics/unit) from the circle, what is the diameter: the distance straight across it through its center?',
        options=('5 units', '10 units', '2.5 units', '25 units'),
        correct=1,
    ),
    SINE.key: Question(
        text='The sine of an [angle](mathematics/angle) is the vertical coordinate of the [point](mathematics/point) reached by turning through that angle on a circle with [diameter](mathematics/diameter) 2. A quarter turn takes (1, 0) to (0, 1). What is sin(90°)?',
        options=('0', '1', '0.5', '-1'),
        correct=1,
    ),
    PI.key: Question(
        text='What is π: the ratio of a circle\'s [circumference](mathematics/circumference) to its [diameter](mathematics/diameter)?',
        options=(
            'Exactly 3.14',
            'Exactly 22/7',
            'A ratio that depends on the size of the circle',
            'Approximately 3.14159, with a [decimal expansion](mathematics/decimal_expansion) that never terminates and never repeats',
        ),
        correct=3,
    ),
    NATURAL_NUMBER.key: Question(
        text='Which of the following is a natural number: a number used for counting, with no fractional part?',
        options=('-1', '1.5', '3', '[π](mathematics/pi)'),
        correct=2,
    ),
    MATHEMATICS_INTEGER.key: Question(
        text='Which of the following is zero, a positive [natural number](mathematics/natural_number), or a negation of one?',
        options=('0.5', '-3', '3/4', '[π](mathematics/pi)'),
        correct=1,
    ),
    EXPONENTIATION.key: Question(
        text='Exponentiation raises a base to an [exponent](mathematics/exponent). For a positive [integer](mathematics/integer) exponent n, what is b^n?',
        options=(
            'b multiplied by n',
            'The n-th root of b',
            'The [product](mathematics/product) of n copies of b',
            'b divided by n',
        ),
        correct=2,
    ),
    MODULO_OPERATION.key: Question(
        text='For an [integer](mathematics/integer) a and a positive integer m, the modulo operation gives the remainder when a is divided by m. What is 17 mod 5?',
        options=('3', '5', '1', '2'),
        correct=3,
    ),
    COEFFICIENT.key: Question(
        text='In the [expression](mathematics/expression) 4y - 7, what is the coefficient of y: the [constant](mathematics/constant) that multiplies the [variable](mathematics/variable)?',
        options=('y', '7', '4', '-7'),
        correct=2,
    ),
    FIBONACCI.key: Question(
        text='The Fibonacci [sequence](mathematics/sequence) starts F0 = 0, F1 = 1, and each later [term](mathematics/term) is the sum of the two preceding ones. What is F5?',
        options=('3', '8', '5', '13'),
        correct=2,
    ),
    RECURRENCE.key: Question(
        text='How does a recurrence define a [sequence](mathematics/sequence)?',
        options=(
            'By a closed formula for every [term](mathematics/term)',
            'By defining each term as a [function](mathematics/function) of one or more earlier terms, together with starting values',
            'By listing all terms explicitly',
            'By sorting the terms',
        ),
        correct=1,
    ),
    INDEX.key: Question(
        text='An [integer](mathematics/integer) value can identify the position of an [element](mathematics/item) within a [sequence](mathematics/sequence). Using zero-based indexing (starting at 0) on [\'a\', \'b\', \'c\', \'d\'], which element is at position 2?',
        options=("'a'", "'b'", "'c'", "'d'"),
        correct=2,
    ),
    LIMIT.key: Question(
        text='What is the name for the value that a [function](mathematics/function) or [sequence](mathematics/sequence) approaches as the [input](mathematics/input_data) gets arbitrarily close to a [point](mathematics/point), whether or not it is ever reached?',
        options=('A maximum', 'A root', 'A limit', 'An asymptote'),
        correct=2,
    ),
    HASH_FUNCTION.key: Question(
        text='A [function](mathematics/function) returns the remainder of an [integer](mathematics/integer) divided by 10, mapping any [input](mathematics/input_data) to a fixed-size [digest](mathematics/hash) between 0 and 9. Why can different inputs such as 7 and 17 produce the same digest?',
        options=(
            'Because the function is not deterministic',
            'Because only ten digests exist for infinitely many inputs',
            'Because 7 and 17 are equal',
            'Because the digest has arbitrary size',
        ),
        correct=1,
    ),
    POLYNOMIAL.key: Question(
        text='A polynomial is an [expression](mathematics/expression) involving only addition, subtraction, [multiplication](mathematics/product), and non-negative [integer](mathematics/integer) [exponentiation](mathematics/exponentiation) of [variables](mathematics/variable). Why is 3/x not a polynomial?',
        options=(
            'Because it has a [coefficient](mathematics/coefficient) of 3',
            'Because it contains a variable',
            'Because the [exponent](mathematics/exponent) of x is -1, not a non-negative integer',
            'Because it uses a constant',
        ),
        correct=2,
    ),
    DEGREE_OF_A_POLYNOMIAL.key: Question(
        text='The degree of a [polynomial](mathematics/polynomial) is the largest [exponent](mathematics/exponent) with a nonzero [coefficient](mathematics/coefficient) after like [terms](mathematics/term) are combined. What is the degree of 4x^3 + 2x - 8?',
        options=('1', '2', '3', '8'),
        correct=2,
    ),
    SUBSET_SUM.key: Question(
        text='Given the [set](mathematics/set) S = {3, 1, 4, 1, 5} of [integers](mathematics/integer) and target T = 9, what is the answer to the subset sum [problem](mathematics/problem): does a [subset](mathematics/subset) sum exactly to T?',
        options=(
            'No subset sums to 9',
            'Yes: the subset {3, 1, 5} sums to 9',
            'Yes: the whole set sums to 9',
            'Only for T = 14',
        ),
        correct=1,
    ),
    NTH_ROOT.key: Question(
        text='For a positive [integer](mathematics/integer) n, an nth root of x is a number y that gives x when raised to the [exponent](mathematics/exponent) n. For n = 3, which number is an nth root of 8?',
        options=('3', '4', '8', '2'),
        correct=3,
    ),
    SQUARE_ROOT.key: Question(
        text='The square root of a non-negative number x is its non-negative [nth root](mathematics/nth_root) for n = 2. What is the square root of 9: the non-negative number whose [square](mathematics/square) is 9?',
        options=('9', '3', '81', '4.5'),
        correct=1,
    ),
    PERFECT_SQUARE.key: Question(
        text='Which of the following is a perfect square: a non-negative [integer](mathematics/integer) whose [square root](mathematics/square_root) is an integer?',
        options=('8', '9', '2', '10'),
        correct=1,
    ),
    DIVISOR.key: Question(
        text='A divisor of a non-zero [integer](mathematics/integer) n is an integer d with n = d × k for some integer k. Which of the following divides 12 with no remainder?',
        options=('5', '4', '7', '8'),
        correct=1,
    ),
    CRITERION.key: Question(
        text='To decide whether a number is even, one checks whether it is [divisible](mathematics/divisor) by 2. What is such a standard or principle by which something is judged called?',
        options=(
            'A number that divides another',
            'A proof of a statement',
            'A criterion',
            'A random guess',
        ),
        correct=2,
    ),
    COMPLEMENT_PROBLEM.key: Question(
        text='The complement of a decision [problem](mathematics/problem) swaps its yes and no answers for every [input](mathematics/input_data). What is the complement problem of "Is this number even?"?',
        options=(
            '"Is this number even?"',
            '"Is this number prime?"',
            '"Is this number positive?"',
            '"Is this number odd?"',
        ),
        correct=3,
    ),
    OPTIMAL_SOLUTION.key: Question(
        text='For the [problem](mathematics/problem) "choose an even number from 2, 4, 5, 7", both 2 and 4 are valid [solutions](mathematics/solution). Under the [criterion](mathematics/criterion) of picking the largest, which is the optimal solution?',
        options=('2', '5', '7', '4'),
        correct=3,
    ),
    PROBLEM_SPACE.key: Question(
        text='For the [problem](mathematics/problem) "choose an even number from 2, 4, 5, 7", what is the problem space: the [set](mathematics/set) of all candidates that must be examined?',
        options=('{2, 4}', '{2, 4, 5, 7}', '{4}', 'The empty set'),
        correct=1,
    ),
    OPTIMAL_SUBSTRUCTURE.key: Question(
        text='When does a [problem](mathematics/problem) have optimal substructure?',
        options=(
            'When it has no [subproblems](mathematics/subproblem)',
            'When every solution is optimal',
            'When an [optimal solution](mathematics/optimal_solution) can be constructed from optimal solutions of its subproblems',
            'When it cannot be solved',
        ),
        correct=2,
    ),
    GREEDY_ALGORITHM.key: Question(
        text='How does a greedy [algorithm](mathematics/algorithm) build a [solution](mathematics/solution)?',
        options=(
            'By trying every possibility',
            'Piece by piece, always choosing the next piece with the most immediate benefit',
            'By working backwards from the goal',
            'By random choices',
        ),
        correct=1,
    ),
    DIJKSTRAS_ALGORITHM.key: Question(
        text='What does Dijkstra\'s greedy [algorithm](mathematics/greedy_algorithm) find in a [weighted graph](mathematics/weighted_graph) with non-negative [edge](mathematics/edge) [weights](mathematics/weight)?',
        options=(
            'The longest path between two [nodes](mathematics/node)',
            'A minimum spanning tree',
            'The shortest [paths](mathematics/path) from a single source node to all other nodes',
            'All cycles in the graph',
        ),
        correct=2,
    ),
    BUCKET_SORT.key: Question(
        text='How does bucket sort [sort](mathematics/sorting) a [sequence](mathematics/sequence)?',
        options=(
            'By swapping adjacent elements',
            'By finding the minimum repeatedly',
            'By dividing the sequence in half',
            'By distributing the [elements](mathematics/item) into buckets, sorting each bucket, and concatenating the sorted buckets',
        ),
        correct=3,
    ),
    PRIME_NUMBER.key: Question(
        text='A prime number is a positive [integer](mathematics/integer) greater than 1 with exactly two positive [divisors](mathematics/divisor). Why is 4 not prime?',
        options=(
            'Because it is even',
            'Because it has three divisors: 1, 2, and 4',
            'Because it is greater than 1',
            'Because it has no divisors',
        ),
        correct=1,
    ),
    COMPOSITE_NUMBER.key: Question(
        text='Which of the following is a composite number: a positive [integer](mathematics/integer) greater than 1 that is not [prime](mathematics/prime_number)?',
        options=('2', '9', '7', '1'),
        correct=1,
    ),
    PRIME_FACTORIZATION.key: Question(
        text='What is the prime factorization of 12: its representation as a [product](mathematics/product) of [prime numbers](mathematics/prime_number)?',
        options=('4 × 3', '2 × 6', '2 × 2 × 3', '1 × 12'),
        correct=2,
    ),
    FACTORIAL.key: Question(
        text='What is 5!: the [product](mathematics/product) of all positive [integers](mathematics/integer) up to 5?',
        options=('25', '15', '120', '60'),
        correct=2,
    ),
    COMBINATORICS.key: Question(
        text='Counting how many [orderings](mathematics/permutation) of 3 books exist, or how many [combinations](mathematics/combination) of 2 people can be chosen from 5, are problems studied in which branch of mathematics?',
        options=('Geometry', 'Calculus', 'Algebra', 'Combinatorics'),
        correct=3,
    ),
    BINOMIAL.key: Question(
        text='A binomial is a [polynomial](mathematics/polynomial) with exactly two nonzero [terms](mathematics/term). Why is x + 2x not a binomial?',
        options=(
            'Because it has degree 2',
            'Because it equals 3x, which has only one term',
            'Because it has no variables',
            'Because its terms are equal',
        ),
        correct=1,
    ),
    BIJECTION.key: Question(
        text='What makes a [function](mathematics/function) between two [sets](mathematics/set) a bijection?',
        options=(
            'It maps every element to the same value',
            'It only works on [integers](mathematics/integer)',
            'It pairs every [element](mathematics/item) of each set with exactly one element of the other, preserving [uniqueness](mathematics/uniqueness) in both directions',
            'It maps some elements to nothing',
        ),
        correct=2,
    ),
    ISOMORPHISM.key: Question(
        text='Why are addition on [integers](mathematics/integer) and addition on even integers isomorphic via the [bijection](mathematics/bijection) f(n) = 2n?',
        options=(
            'Because both sets are infinite',
            'Because f is structure-preserving: f(a + b) = f(a) + f(b), so the [operation](mathematics/operation) is preserved',
            'Because f is not a function',
            'Because the operations differ',
        ),
        correct=1,
    ),
    BIDIRECTIONAL_SEARCH.key: Question(
        text='How does bidirectional search find a [path](mathematics/path) between two [nodes](mathematics/node) in a [graph](mathematics/graph)?',
        options=(
            'It searches only from the start',
            'It searches only from the goal',
            'It tries every path exhaustively',
            'It runs a search forward from the start and backward from the goal, stopping when the two [frontiers](mathematics/search_frontier) meet',
        ),
        correct=3,
    ),
    BIDIRECTIONAL_BFS.key: Question(
        text='Bidirectional BFS is a [bidirectional search](mathematics/bidirectional_search) technique that stops when the two [frontiers](mathematics/search_frontier) meet. Which search does it run from both the start and the target [node](mathematics/node)?',
        options=(
            'Depth-first search',
            'Dijkstra\'s algorithm',
            '[Breadth-first search](mathematics/breadth_first_search)',
            'A random walk',
        ),
        correct=2,
    ),
    CONSTRAINT.key: Question(
        text='In the [subset sum](mathematics/subset_sum) [problem](mathematics/problem) with target 9, which [subset](mathematics/subset) satisfies the [constraint](mathematics/condition) that a valid [solution](mathematics/solution) must sum to exactly 9?',
        options=('{3, 1, 4}', '{1, 4}', '{3, 1, 5}', '{3, 4}'),
        correct=2,
    ),
    OPTIMIZATION.key: Question(
        text='What is optimization: the process of improving an [algorithm](mathematics/algorithm) or [solution](mathematics/solution) to make it more [efficient](mathematics/efficiency)?',
        options=(
            'Increasing [resource](mathematics/resources) usage',
            'Reducing resource consumption while solving a [problem](mathematics/problem) within given [constraints](mathematics/constraint)',
            'Ignoring constraints',
            'Making the solution worse',
        ),
        correct=1,
    ),
    FEASIBLE_SOLUTION.key: Question(
        text='For a packing [problem](mathematics/problem) with a [weight](mathematics/weight) [constraint](mathematics/constraint) of 10kg, what makes a selection of [items](mathematics/item) a feasible [solution](mathematics/solution)?',
        options=(
            'It packs the most value possible',
            'It exceeds 10kg',
            'It ignores the constraint',
            'Its combined weight does not exceed 10kg, even if another selection packs more value',
        ),
        correct=3,
    ),
    REAL_NUMBER.key: Question(
        text='Which of the following is a real number but not an [integer](mathematics/integer)?',
        options=('3', '-7', '0.5', '0'),
        correct=2,
    ),
    IRRATIONAL.key: Question(
        text='Why is √2 irrational: a [real number](mathematics/real_number) that cannot be written as a ratio of two [integers](mathematics/integer)?',
        options=(
            'Because it is negative',
            'Because its [decimal expansion](mathematics/decimal_expansion) never terminates and never repeats',
            'Because it is an integer',
            'Because its decimal expansion terminates',
        ),
        correct=1,
    ),
    INTERVAL.key: Question(
        text='The intervals [2, 5] and (2, 5) are both [sets](mathematics/set) of [real numbers](mathematics/real_number) from 2 to 5. What differs between them?',
        options=(
            'Nothing',
            '(2, 5) includes 2 but not 5',
            '[2, 5] includes both endpoints; (2, 5) excludes them',
            '[2, 5] excludes both endpoints',
        ),
        correct=2,
    ),
    BOUND.key: Question(
        text='The [function](mathematics/function) f(x) = [sin](mathematics/sine)(x) only produces values between -1 and 1. What is the number 1 here?',
        options=(
            'A root of the function',
            'The [input](mathematics/input_data) of the function',
            'A variable',
            'A bound: the function never exceeds it',
        ),
        correct=3,
    ),
    BOUNDARY.key: Question(
        text='For the [integer](mathematics/integer) [range](mathematics/interval) 0 through 4, what are the boundaries: the [bounds](mathematics/bound) that mark where the range begins and ends?',
        options=('1 and 3', '0 only', '0 and 4', '4 only'),
        correct=2,
    ),
    UPPER_BOUND.key: Question(
        text='For the [function](mathematics/function) f(x) = [sin](mathematics/sine)(x), why is 1 an upper [bound](mathematics/bound)?',
        options=(
            'Because the function equals 1 everywhere',
            'Because the function\'s values never rise above it',
            'Because 1 is the input',
            'Because the function is negative',
        ),
        correct=1,
    ),
    INFINITY.key: Question(
        text='Why is the [set](mathematics/set) of [natural numbers](mathematics/natural_number) {0, 1, 2, 3, ...} infinite?',
        options=(
            'Because it contains negative numbers',
            'Because it is [finite](mathematics/finite_set)',
            'Because for any number n you name, n+1 is also in the set: it is not limited by any finite [bound](mathematics/bound)',
            'Because it has a largest element',
        ),
        correct=2,
    ),
    LOWER_ORDER_TERM.key: Question(
        text='In f(n) = 3n² + 5n + 7, which [terms](mathematics/term) are lower-order terms next to the leading term 3n²: terms that grow more slowly and can be ignored for large [inputs](mathematics/input_data)?',
        options=('3n² only', 'All three terms', 'No terms', '5n and 7'),
        correct=3,
    ),
    ASYMPTOTIC_BEHAVIOR.key: Question(
        text='What dominates the asymptotic behavior of the [function](mathematics/function) f(n) = 3n² + 5n + 7 as n approaches [infinity](mathematics/infinity)?',
        options=(
            'The [constant](mathematics/constant) 7',
            'The n² [term](mathematics/term): [lower-order terms](mathematics/lower_order_term) and [constant factors](mathematics/constant_factor) are ignored',
            'The 5n term',
            'All terms equally',
        ),
        correct=1,
    ),
    PERFORMANCE.key: Question(
        text='Two [algorithms](mathematics/algorithm) solve the same [problem](mathematics/problem), but one inspects every [element](mathematics/item) while the other skips ahead by halves. Why does the second have better performance?',
        options=(
            'Because it is older',
            'Because it uses more memory',
            'Because it uses [resources](mathematics/resources) better, as its [complexity](mathematics/complexity) grows more slowly',
            'Because it solves a different problem',
        ),
        correct=2,
    ),
    OFF_BY_ONE.key: Question(
        text='A [loop](mathematics/loop) meant to visit every [element](mathematics/item) of a 5-element [sequence](mathematics/sequence) stops after 4 elements. What kind of error is this?',
        options=(
            'A syntax error',
            'An off-by-one error: the loop [iterates](mathematics/iteration) one time too few',
            'A type error',
            'No error',
        ),
        correct=1,
    ),
    SIEVE_OF_ERATOSTHENES.key: Question(
        text='How does the sieve of Eratosthenes find all [prime numbers](mathematics/prime_number) up to a [bound](mathematics/bound) n?',
        options=(
            'By testing every number for divisibility by all smaller numbers',
            'By listing numbers randomly',
            'By computing factorials',
            'By [iteratively](mathematics/iteration) marking multiples of each prime starting from 2; any unmarked number remaining is prime',
        ),
        correct=3,
    ),
    PEAK.key: Question(
        text='In the [sequence](mathematics/sequence) (1, 3, 2, 4, 4, 1), which [element](mathematics/item) is a peak: greater than or equal to its [adjacent](mathematics/adjacent) elements?',
        options=(
            'The element at [index](mathematics/index) 0 (value 1)',
            'The element at index 1 (value 3)',
            'The element at index 2 (value 2)',
            'The element at index 5 (value 1)',
        ),
        correct=1,
    ),
    HISTOGRAM.key: Question(
        text='What does a histogram show?',
        options=(
            'The exact value of every data point',
            'Only the maximum value',
            'How values are [distributed](mathematics/distribution) by grouping them into [ranges](mathematics/interval) (bins) and showing the frequency in each bin',
            'A single average',
        ),
        correct=2,
    ),
    PALINDROME.key: Question(
        text='Why is the [sequence](mathematics/sequence) (1, 2, 3, 2, 1) a palindrome?',
        options=(
            'Because it is sorted',
            'Because it reads the same forwards and backwards: the [item](mathematics/item) at each [index](mathematics/index) i equals the item at position n-1-i',
            'Because all items are equal',
            'Because it has odd length',
        ),
        correct=1,
    ),
    MATHEMATICAL_CONSTANT.key: Question(
        text='Why is the ratio of a circle\'s [circumference](mathematics/circumference) to its [diameter](mathematics/diameter) a mathematical constant?',
        options=(
            'Because it changes with the circle\'s size',
            'Because it is approximate',
            'Because it equals [π](mathematics/pi) for every circle, independent of the situation',
            'Because circles are round',
        ),
        correct=2,
    ),
    SUBSEQUENCE.key: Question(
        text='Is (1, 3, 5) a subsequence of the [sequence](mathematics/sequence) (1, 2, 3, 4, 5)?',
        options=(
            'No: the [items](mathematics/item) are not contiguous',
            'No: 5 is too large',
            'Only if the sequence is sorted',
            'Yes: it is derived by deleting items without changing the relative [order](mathematics/order) of the remaining ones',
        ),
        correct=3,
    ),
    TRANSFORMATION.key: Question(
        text='Applying a transformation moves the [point](mathematics/point) (2, 3) to (7, 3). What kind of [operation](mathematics/operation) is this?',
        options=(
            'One that destroys the [object](mathematics/object)',
            'One that changes the position of an object, producing a new configuration of the same object',
            'One that creates a new kind of object',
            'One that leaves everything unchanged',
        ),
        correct=1,
    ),
    REDUCTION.key: Question(
        text='In the [problem](mathematics/problem) of finding the oldest person in a group, what is the reduction?',
        options=(
            'Listing every person',
            'Sorting by height',
            'Comparing the ages of two people: [transforming](mathematics/transformation) the problem into a smaller instance',
            'Asking each person\'s name',
        ),
        correct=2,
    ),
    BASE_CASE.key: Question(
        text='What is the base case of a [problem](mathematics/problem)?',
        options=(
            'The largest instance',
            'The simplest instance, which can be solved directly without further [reduction](mathematics/reduction)',
            'The final solution',
            'An unsolvable instance',
        ),
        correct=1,
    ),
    MATHEMATICAL_INDUCTION.key: Question(
        text='To prove a statement for all [natural numbers](mathematics/natural_number) by induction, which two things are proved?',
        options=(
            'Two random cases',
            'Only the largest value',
            'The statement for negative numbers',
            'A [base case](mathematics/base_case) and that if the statement holds for one value, it also holds for the next',
        ),
        correct=3,
    ),
    REFLECTION.key: Question(
        text='A [transformation](mathematics/transformation) produces a mirror image of an [object](mathematics/object) across a line. What does reflecting the [point](mathematics/point) (2, 3) across the vertical line x = 0 produce?',
        options=('(2, -3)', '(-2, -3)', '(-2, 3)', '(3, 2)'),
        correct=2,
    ),
    AXIS.key: Question(
        text='In the two-dimensional [plane](mathematics/plane), what are the x-axis and y-axis?',
        options=(
            'Two parallel lines',
            'Two points',
            'Two [perpendicular](mathematics/perpendicular) reference lines used to measure positions',
            'Two circles',
        ),
        correct=2,
    ),
    VECTOR.key: Question(
        text='What is a vector?',
        options=(
            'A single number',
            'An [ordered](mathematics/order) [sequence](mathematics/sequence) of numbers, often representing a [point](mathematics/point) or a direction in space',
            'An unordered set of numbers',
            'A circle',
        ),
        correct=1,
    ),
    MATRIX.key: Question(
        text='A matrix is a rectangular arrangement of numbers in rows and columns. Its rows can be read as what?',
        options=('Circles', 'Functions', 'Angles', '[Vectors](mathematics/vector)'),
        correct=3,
    ),
    TRANSPOSING.key: Question(
        text='Transposing is an [operation](mathematics/operation) on a [matrix](mathematics/matrix). What does it do?',
        options=(
            'Reverses the order of its rows',
            'Multiplies all entries by 2',
            'Exchanges its rows and columns',
            'Removes the last row',
        ),
        correct=2,
    ),
    COSINE.key: Question(
        text='The cosine is a [function](mathematics/function) of an [angle](mathematics/angle) between -1 and 1. When is the cosine 0?',
        options=(
            'When the two sides point in the same direction',
            'When they are [perpendicular](mathematics/perpendicular)',
            'When they point in opposite directions',
            'When the angle is 0',
        ),
        correct=1,
    ),
    ADJACENCY_MATRIX.key: Question(
        text='A [matrix](mathematics/matrix) shows which [nodes](mathematics/node) of a [graph](mathematics/graph) are [adjacent](mathematics/adjacent): the entry in row i, column j indicates whether there is an [edge](mathematics/edge) from node i to node j. If the only edges go from 1 to 2 and from 2 to 3, where does the matrix contain 1?',
        options=(
            'At positions (1,3) and (3,1)',
            'Everywhere',
            'Nowhere',
            'At positions (1,2) and (2,3)',
        ),
        correct=3,
    ),
    CARTESIAN_PLANE.key: Question(
        text='In the Cartesian plane, how is the [point](mathematics/point) (3, 5) located?',
        options=(
            'Five [units](mathematics/unit) along the x-[axis](mathematics/axis) and three along the y-axis',
            'Three units along the x-axis and five along the y-axis',
            'At the origin',
            'Three units along both axes',
        ),
        correct=1,
    ),
    ROTATION.key: Question(
        text='A [transformation](mathematics/transformation) turns an [object](mathematics/object) around a fixed [point](mathematics/point) by a given [angle](mathematics/angle), keeping distances to the center unchanged. Rotating the point (1, 0) by 90 degrees counterclockwise around the origin produces which point?',
        options=('(1, 0)', '(-1, 0)', '(0, 1)', '(0, -1)'),
        correct=2,
    ),
    TRANSLATION.key: Question(
        text='A [transformation](mathematics/transformation) moves every [point](mathematics/point) of an [object](mathematics/object) by the same [vector](mathematics/vector). Translating the point (2, 3) by the vector (5, 0) produces which point?',
        options=('(2, 8)', '(-3, 3)', '(5, 0)', '(7, 3)'),
        correct=3,
    ),
    WINDOW.key: Question(
        text='A window is a contiguous [subsequence](mathematics/subsequence) defined by two [boundaries](mathematics/boundary). On the [sequence](mathematics/sequence) [4, 2, 7, 1, 9], which [items](mathematics/item) does a window of size 3 starting at the left cover?',
        options=('[2, 7, 1]', '[4, 2, 7]', '[7, 1, 9]', '[4, 2, 7, 1]'),
        correct=1,
    ),
    DELIVERY_ROUTE_PROBLEM.key: Question(
        text='What is the goal of a delivery route [optimization](mathematics/optimization) [problem](mathematics/problem)?',
        options=(
            'To maximize the total distance',
            'To visit each location as many times as possible',
            'To choose routes that satisfy the [constraints](mathematics/constraint), such as vehicle capacity, while keeping a cost such as total distance as low as possible',
            'To ignore vehicle capacity',
        ),
        correct=2,
    ),
    OBJECTIVE_FUNCTION.key: Question(
        text='For a [delivery route problem](mathematics/delivery_route_problem), the total distance traveled is the objective function. What does optimizing the route mean?',
        options=(
            'Maximizing the distance',
            'Minimizing this [function](mathematics/function)\'s value to find the shortest route',
            'Ignoring the distance',
            'Choosing routes randomly',
        ),
        correct=1,
    ),
    MATHEMATICAL_PROGRAMMING.key: Question(
        text='What does mathematical programming do?',
        options=(
            'Writes computer programs',
            'Proves theorems',
            'Sorts data',
            'Finds the [optimal solution](mathematics/optimal_solution) to a [problem](mathematics/problem) by [optimizing](mathematics/optimization) an [objective function](mathematics/objective_function) subject to [constraints](mathematics/constraint)',
        ),
        correct=3,
    ),
    SYMMETRY.key: Question(
        text='Why does the [palindrome](mathematics/palindrome) (1, 2, 3, 2, 1) exhibit symmetry?',
        options=(
            'Because it is sorted',
            'Because reversing the [sequence](mathematics/sequence) — an [operation](mathematics/operation) — leaves it unchanged',
            'Because it has five elements',
            'Because it contains 3',
        ),
        correct=1,
    ),
    DATA.key: Question(
        text='When do the numbers (72, 85, 90) convey [information](mathematics/information)?',
        options=(
            'Always, on their own',
            'Never',
            'When interpreted as "scores out of 100": the values describe quantities that can be interpreted formally',
            'Only when sorted',
        ),
        correct=2,
    ),
    DATA_SCHEMA.key: Question(
        text='A schema for a customer record requires a name as text and an age as a non-negative [integer](mathematics/integer). Which value fails this structural check of the [data](computer_science/data)?',
        options=('An age of 25', 'A name as text', 'An age of 0', 'An age of "unknown"'),
        correct=3,
    ),
    DATASET.key: Question(
        text='What is a dataset?',
        options=(
            'A single value',
            'A [set](mathematics/set) of [data](computer_science/data), typically organized into rows and columns or grouped as examples',
            'A computer program',
            'A data schema',
        ),
        correct=1,
    ),
    STORAGE.key: Question(
        text='Writing the numbers 72, 85, and 90 into a document so they can be read back later is an act of what?',
        options=(
            'Computation',
            'Deletion',
            'Storage: keeping [data](computer_science/data) in a medium so it can be accessed later',
            'Transmission',
        ),
        correct=2,
    ),
    TABLE.key: Question(
        text='A table is a structured [collection](mathematics/collection) of [items](mathematics/item). How can each entry of a one-dimensional table of city populations storing (3, 1, 8) for cities A, B, C be retrieved?',
        options=(
            'Only by recomputing it',
            'By its color',
            'It cannot be retrieved',
            'By its [index](mathematics/index)',
        ),
        correct=3,
    ),
    SPACE_COMPLEXITY.key: Question(
        text='Next to [time complexity](mathematics/time_complexity), which [measure](mathematics/metric) of [complexity](mathematics/complexity) quantifies the space an [algorithm](mathematics/algorithm) requires as a function of [input](mathematics/input_data) size?',
        options=('Probability', 'Randomness', 'Space complexity', 'Information'),
        correct=2,
    ),
    COMPUTER.key: Question(
        text='Why is a pocket calculator a simple computer?',
        options=(
            'Because it has a screen',
            'Because it executes [instructions](mathematics/instruction): it takes [input data](mathematics/input_data) 7 and 5, follows the instruction "multiply", and outputs 35',
            'Because it is small',
            'Because it uses batteries',
        ),
        correct=1,
    ),
    COMPUTING.key: Question(
        text='Finding a faster way to arrange names, proving that some questions have no step-by-step answer, and designing better ways to keep values are all part of which field concerned with [computers](computer_science/computer) and what they can do?',
        options=('Geometry', 'Biology', 'History', 'Computing'),
        correct=3,
    ),
    BIT.key: Question(
        text='What does a bit represent?',
        options=(
            'A decimal digit',
            'A letter',
            'A binary [state](computer_science/computational_state) of either 0 or 1: the smallest [unit](mathematics/unit) of [data](computer_science/data)',
            'A color',
        ),
        correct=2,
    ),
    SIGNED_INTEGER.key: Question(
        text='A common signed representation using eight [bits](computer_science/bit) covers -128 through 127. Which value can it NOT represent?',
        options=('-1', '200', '0', '127'),
        correct=1,
    ),
    UNSIGNED_INTEGER.key: Question(
        text='With eight [bits](computer_science/bit), an unsigned integer can represent 0 through 255. Which value can it NOT represent?',
        options=('200', '0', '-1', '255'),
        correct=2,
    ),
    DATA_TYPE.key: Question(
        text='The 8-bit [unsigned integer](computer_science/unsigned_integer) is defined by its [set](mathematics/set) of possible values (0 through 255), allowed [operations](mathematics/operation), and a representation as a [sequence](mathematics/sequence) of 8 [bits](computer_science/bit). What is a data type in general?',
        options=(
            'A single number',
            'A grouping of [data](computer_science/data) values, specified by possible values, allowed operations, and/or a representation',
            'A computer',
            'A loop',
        ),
        correct=1,
    ),
    BINARY_REPRESENTATION.key: Question(
        text='Why does the binary representation 1101 equal 13?',
        options=(
            'Because 1101 is prime',
            'Because it has four [bits](computer_science/bit)',
            'Because 13 is odd',
            'Reading the bits as [powers](mathematics/exponentiation) of two gives 1×8 + 1×4 + 0×2 + 1×1 = 13',
        ),
        correct=3,
    ),
    DIGIT.key: Question(
        text='Why does 305 differ from 35?',
        options=(
            'Because 0 is not a digit',
            'Because the digit 0 still occupies a position in the [sequence](mathematics/sequence) of digits',
            'Because 305 is odd',
            'Because 35 is larger',
        ),
        correct=1,
    ),
    SCIENTIFIC_NOTATION.key: Question(
        text='Scientific notation writes a [real number](mathematics/real_number) as the [product](mathematics/product) of a [coefficient](mathematics/coefficient) and a power of ten, with 1 ≤ |a| < 10. How is 602200000000000000000000 written?',
        options=('6.022 × 10^22', '60.22 × 10^23', '6.022 × 10^23', '6.022 × 23'),
        correct=2,
    ),
    COMPUTATION.key: Question(
        text='What is computation?',
        options=(
            'A random process',
            'The process of [transforming](mathematics/transformation) [input](mathematics/input_data) into [output](mathematics/output) by carrying out a [sequence](mathematics/sequence) of well-defined [instructions](mathematics/instruction)',
            'A single instruction',
            'A storage medium',
        ),
        correct=1,
    ),
    LOOKUP_TABLE.key: Question(
        text='Why use a lookup [table](mathematics/table) for [squares](mathematics/square) storing 0→0, 1→1, 2→4, 3→9?',
        options=(
            'Because it makes computation slower',
            'Because it stores no results',
            'Given 3, reading its entry returns 9 directly instead of repeating the [computation](mathematics/computation) 3 × 3',
            'Because squares cannot be computed',
        ),
        correct=2,
    ),
    TURING_MACHINE.key: Question(
        text='What does a Turing machine, a mathematical model of [computation](mathematics/computation), consist of?',
        options=(
            'A single instruction only',
            'An [infinite](mathematics/infinity) tape divided into cells, a head that reads and writes [symbols](mathematics/symbol), a [state](computer_science/computational_state) register, and a finite [table](mathematics/table) of [instructions](mathematics/instruction)',
            'A finite tape and no head',
            'A random number generator',
        ),
        correct=1,
    ),
    DETERMINISTIC_TURING_MACHINE.key: Question(
        text='What makes a [Turing machine](mathematics/turing_machine) deterministic?',
        options=(
            'It has no [instructions](mathematics/instruction)',
            'It behaves randomly',
            'Each instruction uniquely determines the next [state](computer_science/computational_state) and action: given the current state and [symbol](mathematics/symbol), there is exactly one possible [transition](computer_science/state_transition)',
            'It has an infinite table',
        ),
        correct=2,
    ),
    AMORTIZED_TIME.key: Question(
        text='What does amortized analysis of [time complexity](mathematics/time_complexity) calculate?',
        options=(
            'The worst-case cost of a single [operation](mathematics/operation)',
            'The cost of the first operation only',
            'The space usage',
            'The average cost per operation over an entire [sequence](mathematics/sequence), rather than individual operations in isolation',
        ),
        correct=3,
    ),
    BRUTE_FORCE.key: Question(
        text='How does a brute-force [algorithm](mathematics/algorithm) solve a [problem](mathematics/problem)?',
        options=(
            'By using heuristics to skip candidates',
            'By systematically checking all possible candidates for a [solution](mathematics/solution) until the correct one is found',
            'By guessing randomly',
            'By solving only the base case',
        ),
        correct=1,
    ),
    A_STAR_ALGORITHM.key: Question(
        text='How does A* extend [Dijkstra\'s algorithm](mathematics/dijkstras_algorithm)?',
        options=(
            'By ignoring [edge](mathematics/edge) weights',
            'By searching only from the goal',
            'By using a [heuristic](mathematics/heuristic) function to estimate the [distance](mathematics/graph_distance) from the current [node](mathematics/node) to the goal, prioritizing more promising [paths](mathematics/path)',
            'By removing the graph',
        ),
        correct=2,
    ),
    BINOMIAL_COEFFICIENT.key: Question(
        text='The binomial coefficient counts how many ways to choose k [items](mathematics/item) from n, computed with [factorials](mathematics/factorial) as n! / (k! × (n-k)!). How many ways are there to choose 2 items from 5, ignoring [order](mathematics/order)?',
        options=('5', '20', '25', '10'),
        correct=3,
    ),
    EXPECTED_VALUE.key: Question(
        text='The expected value weights each possible [outcome](mathematics/outcome) by its [probability](mathematics/probability) and sums the results. What is the expected value of rolling a fair six-sided die?',
        options=('6', '3.5', '1', '21'),
        correct=1,
    ),
    BAYES_THEOREM.key: Question(
        text='What does Bayes\' theorem allow?',
        options=(
            'Computing P(A) without any information',
            'Proving independence',
            'Computing P(A | B) from the reverse [conditional probability](mathematics/conditional_probability) P(B | A) together with the individual [probabilities](mathematics/probability) of A and B',
            'Ignoring conditional probabilities',
        ),
        correct=2,
    ),
    HEXADECIMAL_CODE.key: Question(
        text='Why does FF in hexadecimal equal 255?',
        options=(
            'Because F is 16',
            'Because F is 15: 15×16 + 15 = 255',
            'Because FF means 15 + 15',
            'Because hexadecimal has ten [symbols](mathematics/symbol)',
        ),
        correct=1,
    ),
    RADIX.key: Question(
        text='What is the radix of a positional notation?',
        options=(
            'The largest number representable',
            'The number of positions',
            'The count of [distinct](mathematics/distinctness) [digits](mathematics/digit), including zero, used to represent numbers in that notation',
            'The value of the leftmost digit',
        ),
        correct=2,
    ),
    NUMERAL_SYSTEM.key: Question(
        text='Decimal is a numeral system with [radix](mathematics/radix) 10. What characterizes positional numeral systems?',
        options=(
            'Their color',
            'Their radix: the count of distinct [symbols](mathematics/symbol) available, with each position representing a [power](mathematics/exponentiation) of it',
            'Their length',
            'Their author',
        ),
        correct=1,
    ),
    BINARY_FRACTIONS.key: Question(
        text='In binary fractions, [bits](computer_science/bit) right of the binary point represent negative powers of 2 (1/2, 1/4, 1/8). What does the binary fraction 0.101 represent?',
        options=('1/2 + 1/4 + 1/8', '5/10', '101/100', '1/2 + 0/4 + 1/8 = 5/8'),
        correct=3,
    ),
    HAMMING_WEIGHT.key: Question(
        text='The Hamming weight of a [binary representation](computer_science/binary_representation) counts the [bits](computer_science/bit) whose value is 1. What is the Hamming weight of 1011?',
        options=('4', '1', '3', '0'),
        correct=2,
    ),
    PIXEL.key: Question(
        text='What is a pixel?',
        options=(
            'A whole image',
            'The smallest addressable unit in a digital image, typically [storing](computer_science/storage) [data](computer_science/data) such as color and intensity values',
            'A unit of sound',
            'A text character',
        ),
        correct=1,
    ),
    AUTHENTICATION.key: Question(
        text='What does authentication check?',
        options=(
            'Whether a program runs fast',
            'Whether data is stored',
            'Whether a user, device or service is who or what it claims to be',
            'Whether a network is available',
        ),
        correct=2,
    ),
    TEST.key: Question(
        text='To test a [function](mathematics/function) that performs [sorting](mathematics/sorting), you give it the [input](mathematics/input_data) [3, 1, 2]. When does the test pass?',
        options=(
            'When the output is [3, 1, 2]',
            'When the function runs slowly',
            'When no input is given',
            'When the actual [output](mathematics/output) matches the expected output [1, 2, 3]',
        ),
        correct=3,
    ),
    VOLATILE.key: Question(
        text='Unsaved changes in a document editor disappear when power is cut. What property of [data](computer_science/data) does this illustrate?',
        options=(
            'Persistence',
            'Volatility: contents are not retained when power is removed',
            'Immutability',
            'Compactness',
        ),
        correct=1,
    ),
    COMPUTER_SCIENCE_COLLECTION.key: Question(
        text='A collection represents a mathematical [collection](mathematics/collection) of [items](mathematics/item). You add 3, 1, and 3 to an empty one. If it keeps the [order](mathematics/order) of addition and allows duplicates, what does it hold?',
        options=('3, 1', '1, 3', '3, 1, 3', 'Empty'),
        correct=2,
    ),
    LIST.key: Question(
        text='A list holding [72, 85, 90] has 91 added to the end and 85 removed. What does popping the last [element](mathematics/item) return?',
        options=('72', '90', '85', '91'),
        correct=3,
    ),
    INVARIANT.key: Question(
        text='A [list](computer_science/list) must be in increasing [order](mathematics/order) after each insertion. Inserting 3 into 1, 4 gives 1, 3, 4. What is this requirement an example of?',
        options=(
            'A bug',
            'A loop',
            'An invariant: a [condition](mathematics/condition) that must hold at specified points, such as after each [operation](mathematics/operation)',
            'A data type',
        ),
        correct=2,
    ),
    BELLMAN_FORD_ALGORITHM.key: Question(
        text='How does the Bellman-Ford [algorithm](mathematics/algorithm) compute shortest [paths](mathematics/path) in a [weighted graph](mathematics/weighted_graph)?',
        options=(
            'By using a heuristic',
            'By [iteratively](mathematics/iteration) applying [edge relaxation](mathematics/edge_relaxation), updating [distances](mathematics/graph_distance) when a shorter path is found',
            'By marking multiples of primes',
            'By sorting edges',
        ),
        correct=1,
    ),
    ADJACENCY_LIST.key: Question(
        text='How does an adjacency list represent a [graph](mathematics/graph)?',
        options=(
            'As a matrix of 0s and 1s',
            'As a single list of edges',
            'As a [collection](mathematics/collection) of [lists](computer_science/list): each list corresponds to a [node](mathematics/node) and contains its [adjacent](mathematics/adjacent) nodes',
            'As a tree',
        ),
        correct=2,
    ),
    RECURSION.key: Question(
        text='To compute a sum of a [list](computer_science/list) of numbers from 1 to n, a [function](mathematics/function) adds n to the sum of the numbers from 1 to n-1, until reaching a [base case](mathematics/base_case). What is this method of solving a [problem](mathematics/problem) called?',
        options=(
            'Iteration',
            'Sorting',
            'Hashing',
            'Recursion: the [solution](mathematics/solution) depends on solutions to smaller instances of the same problem',
        ),
        correct=3,
    ),
    PATIENCE_SORTING.key: Question(
        text='How does patience sorting [sort](mathematics/sorting) a [sequence](mathematics/sequence)?',
        options=(
            'By swapping adjacent elements',
            'By dealing [elements](mathematics/item) into piles — each on the leftmost pile whose top is greater than or equal to it — then [merging](mathematics/merge) the piles',
            'By finding the minimum repeatedly',
            'By dividing into buckets',
        ),
        correct=1,
    ),
    BOTTOM_UP_APPROACH.key: Question(
        text='How does the bottom-up approach construct [solutions](mathematics/solution) to a [problem](mathematics/problem)?',
        options=(
            'By solving the largest subproblem first',
            'By using [recursion](mathematics/recursion) only',
            'By first solving smaller [subproblems](mathematics/subproblem) and then combining those solutions, often [iteratively](mathematics/iteration) from the [base cases](mathematics/base_case)',
            'By guessing',
        ),
        correct=2,
    ),
    BEST_CASE.key: Question(
        text='For an [algorithm](mathematics/algorithm) that searches a [list](computer_science/list) of 100 [items](mathematics/item) one by one, when does the best case occur?',
        options=(
            'When the target is last',
            'When the target is absent',
            'When the list is sorted',
            'When the target is the first item checked, giving a [time complexity](mathematics/time_complexity) of a single comparison',
        ),
        correct=3,
    ),
    DATA_STRUCTURE.key: Question(
        text='A [list](computer_science/list) of exam scores (72, 85, 90) together with [operations](mathematics/operation) such as "add a score" or "find the highest score" forms what?',
        options=(
            'A program',
            'A data structure: values organized in a [sequence](mathematics/sequence) and paired with the [functions](mathematics/function) that act on them, [stored](computer_science/storage) for efficient access',
            'A dataset',
            'A schema',
        ),
        correct=1,
    ),
    QUADTREE.key: Question(
        text='How does a quadtree organize a two-dimensional [space](mathematics/space)?',
        options=(
            'By sorting points',
            'By hashing regions',
            'By a single list',
            'By recursive [partitioning](mathematics/partitioning): each internal [node](mathematics/node) represents a region and has four [children](mathematics/child) for four subregions',
        ),
        correct=3,
    ),
    QUADRANT.key: Question(
        text='Into how many quadrants do the x-[axis](mathematics/axis) and y-axis divide the [Cartesian plane](mathematics/cartesian_plane)?',
        options=('Two', 'Four', 'Eight', 'One'),
        correct=1,
    ),
    HEAP_TREE.key: Question(
        text='In a heap [tree](mathematics/tree) data structure, what must hold for every [node](mathematics/node)?',
        options=(
            'It has exactly two children',
            'It is a leaf',
            'Its value is greater than or equal to (or less than or equal to) the values of its [children](mathematics/child)',
            'Its value is 0',
        ),
        correct=2,
    ),
    BINARY_HEAP.key: Question(
        text='What makes a binary heap a [heap](mathematics/heap_tree) structured as a [complete binary tree](mathematics/complete_binary_tree)?',
        options=(
            'Every node has one child',
            'Every level is filled from left to right and each [parent](mathematics/parent) is at least as large as its [children](mathematics/child)',
            'The [root](mathematics/root) is the smallest value',
            'All leaves are at different depths',
        ),
        correct=1,
    ),
    COMPUTER_SCIENCE_OBJECT.key: Question(
        text='What is an object in computer science?',
        options=(
            'A mathematical abstraction only',
            'A program',
            'A concrete realization of a [data structure](computer_science/data_structure), such as one holding the particular numbers 72, 85, and 90',
            'A hardware component',
        ),
        correct=2,
    ),
    SHALLOW_COPY.key: Question(
        text='After a shallow copy of a [list](computer_science/list) containing a nested list, what happens when an [item](mathematics/item) is added to the nested list?',
        options=(
            'Only the copy changes',
            'Only the original changes',
            'Nothing changes',
            'The change is visible through both copies, because a shallow copy creates a new top-level [collection](mathematics/collection) but keeps the same [objects](computer_science/object) inside',
        ),
        correct=3,
    ),
    COMPUTER_SCIENCE_OPERATION.key: Question(
        text='Appending a new score to the [object](computer_science/object) (72, 85, 90), producing (72, 85, 90, 91), is an example of what?',
        options=(
            'A data type',
            'A program',
            'An operation: an action carried out on an object to accomplish a task',
            'A bug',
        ),
        correct=2,
    ),
    PROGRAM.key: Question(
        text='What is a program?',
        options=(
            'A hardware component',
            'A [sequence](mathematics/sequence) of [instructions](mathematics/instruction) that a [computer](computer_science/computer) can execute to perform a specific task',
            'A data value',
            'A user',
        ),
        correct=1,
    ),
    APPLICATION_PROGRAMMING_INTERFACE.key: Question(
        text='An API provides larger(a, b), which accepts two numbers as [inputs](mathematics/input_data) and returns the larger as [output](mathematics/output). What does the API specify?',
        options=(
            'The hardware of a computer',
            'The syntax of a language',
            'The storage of data',
            'How one [program](computer_science/program) can interact with another: what it can request, which inputs each request accepts, and what output it returns',
        ),
        correct=3,
    ),
    HARDWARE.key: Question(
        text='Why is a keyboard hardware rather than software?',
        options=(
            'Because it runs programs',
            'Because it is a physical, tangible component of a [computer](computer_science/computer), unlike the intangible [instructions](mathematics/instruction) it helps enter',
            'Because it stores [data](computer_science/data) permanently',
            'Because it is intangible',
        ),
        correct=1,
    ),
    DISK.key: Question(
        text='Why is a disk non-[volatile](computer_science/volatile) [storage](computer_science/storage)?',
        options=(
            'Because it loses [data](computer_science/data) on shutdown',
            'Because it is software',
            'Because it retains data even when power is turned off',
            'Because it is temporary',
        ),
        correct=2,
    ),
    FILE_STORAGE.key: Question(
        text='What does file storage let [programs](computer_science/program) do?',
        options=(
            'Only write [data](computer_science/data) once',
            'Locate, read, and update data by name rather than by physical location on the [disk](computer_science/disk)',
            'Access data only by physical location',
            'Delete all data on shutdown',
        ),
        correct=1,
    ),
    COMPUTER_MEMORY.key: Question(
        text='When you open a photo, where is the [information](mathematics/information) describing its [pixels](computer_science/pixel) loaded into for immediate use by the [computer](computer_science/computer)?',
        options=('The disk', 'A file', 'Computer memory', 'The processor'),
        correct=2,
    ),
    MEMORY_BUFFER.key: Question(
        text='An area of [computer memory](computer_science/computer_memory) temporarily holds several seconds of video as [data](computer_science/data) moves from one place to another, so a video player can keep playing through a short delay. What is this area called?',
        options=('A disk', 'A file', 'A processor', 'A buffer'),
        correct=3,
    ),
    PROCESSOR.key: Question(
        text='When a [program](computer_science/program) instructs the processor to add two numbers, it fetches the [instruction](mathematics/instruction), reads the [input](mathematics/input_data) values from [memory](computer_science/computer_memory), and executes the addition. What kind of [hardware](computer_science/hardware) component performs this?',
        options=('The disk', 'The processor', 'The keyboard', 'The monitor'),
        correct=1,
    ),
    SOFTWARE_SYSTEM.key: Question(
        text='An online store has one [program](computer_science/program) handling user [authentication](computer_science/authentication), another processing payments, and a third managing the catalogue. What do they form together?',
        options=(
            'A single program',
            'A hardware component',
            'A software system: a [set](mathematics/set) of programs designed to work together as a unified whole',
            'A data type',
        ),
        correct=2,
    ),
    BUG.key: Question(
        text='A [program](computer_science/program) meant to [compute](mathematics/computation) the average of exam scores divides by the count minus one instead of the count. What is this?',
        options=(
            'A feature',
            'A bug: a defect that makes the program produce incorrect [results](mathematics/result)',
            'An optimization',
            'A data type',
        ),
        correct=1,
    ),
    APPLICATION.key: Question(
        text='What is an application?',
        options=(
            'A hardware device',
            'A programming language',
            'A data structure',
            'A [program](computer_science/program) or [software system](computer_science/software_system) designed to help a user perform a specific task, such as a calendar app',
        ),
        correct=3,
    ),
    INPUT_OUTPUT.key: Question(
        text='How does a keyboard provide [input](mathematics/input_data)?',
        options=(
            'It reads [data](computer_science/data) from the [computer](computer_science/computer)',
            'It stores data permanently',
            'Each key press sends data into the computer',
            'It processes instructions',
        ),
        correct=2,
    ),
    CONCURRENCY.key: Question(
        text='What does concurrency allow a [program](computer_science/program) to do?',
        options=(
            'Execute only one task at a time',
            'Execute multiple tasks or [operations](computer_science/operation) simultaneously or in overlapping time periods',
            'Store more data',
            'Run without [instructions](mathematics/instruction)',
        ),
        correct=1,
    ),
    PARALLELISM.key: Question(
        text='How does parallelism differ from [concurrency](computer_science/concurrency)?',
        options=(
            'They are identical',
            'Parallelism is slower',
            'Parallelism requires physical simultaneous execution of tasks, typically on multiple [processors](computer_science/processor), while concurrency is about managing overlapping tasks',
            'Concurrency requires multiple processors',
        ),
        correct=2,
    ),
    CORE.key: Question(
        text='What is a core?',
        options=(
            'A whole computer',
            'A program',
            'A memory buffer',
            'An independent processing unit within a [processor](computer_science/processor) that can execute [instructions](mathematics/instruction) independently of other cores',
        ),
        correct=3,
    ),
    PROGRAMMING_LANGUAGE.key: Question(
        text='What does a programming language define?',
        options=(
            'The hardware of a computer',
            'A formal system of [syntax](computer_science/syntax) and vocabulary used to write [programs](computer_science/program) as text: which [sequences](mathematics/sequence) of [instructions](mathematics/instruction) are valid and what each means',
            'A data storage format',
            'A network protocol',
        ),
        correct=1,
    ),
    CODE.key: Question(
        text='What is code?',
        options=(
            'A hardware component',
            'A data value',
            'The textual form of a [program](computer_science/program) written in a [programming language](computer_science/programming_language): a [sequence](mathematics/sequence) of [instructions](mathematics/instruction) a computer can parse and execute',
            'A user interface',
        ),
        correct=2,
    ),
    PSEUDOCODE.key: Question(
        text='What is pseudocode?',
        options=(
            'Executable machine code',
            'An informal, human-readable description of the steps of an [algorithm](mathematics/algorithm) or [program](computer_science/program), resembling [code](computer_science/code) but not tied to any specific language',
            'A programming language',
            'A data structure',
        ),
        correct=1,
    ),
    IF_STATEMENT.key: Question(
        text='When does an if-statement execute its block of [instructions](mathematics/instruction)?',
        options=(
            'Always',
            'Never',
            'Only when the [condition](mathematics/condition) is false',
            'Only when a given condition evaluates to true',
        ),
        correct=3,
    ),
    BRANCH.key: Question(
        text='How many branches does an [if-statement](computer_science/if_statement) create, and how many run on a given execution?',
        options=(
            'One branch; it always runs',
            'Two branches; both always run',
            'Two branches; exactly one of the two [sequences](mathematics/sequence) of [instructions](mathematics/instruction) runs',
            'Four branches; one runs',
        ),
        correct=2,
    ),
    OVERLAPPING_SUBPROBLEMS.key: Question(
        text='When does a [problem](mathematics/problem) have overlapping [subproblems](mathematics/subproblem)?',
        options=(
            'When each subproblem is solved once',
            'When it can be broken down into smaller subproblems that are reused several times',
            'When it has no subproblems',
            'When it cannot be broken down',
        ),
        correct=1,
    ),
    DYNAMIC_PROGRAMMING.key: Question(
        text='How does dynamic programming solve a [problem](mathematics/problem)?',
        options=(
            'By checking every candidate',
            'By guessing',
            'By breaking it into simpler [subproblems](mathematics/subproblem) and [storing](computer_science/storage) their [solutions](mathematics/solution) to avoid redundant [computations](mathematics/computation)',
            'By sorting',
        ),
        correct=2,
    ),
    MEMOIZATION.key: Question(
        text='What does memoization store?',
        options=(
            'The inputs only',
            'Nothing',
            'Random values',
            'The [results](mathematics/result) of expensive [function](mathematics/function) [calls](mathematics/call), returning the stored result when the same [inputs](mathematics/input_data) occur again',
        ),
        correct=3,
    ),
    FLOYD_WARSHALL_ALGORITHM.key: Question(
        text='What does the Floyd-Warshall [algorithm](mathematics/algorithm) find?',
        options=(
            'A minimum spanning tree',
            'The shortest [paths](mathematics/path) between all pairs of [nodes](mathematics/node) in a [weighted graph](mathematics/weighted_graph)',
            'A single shortest path',
            'All cycles',
        ),
        correct=1,
    ),
    BACKTRACKING.key: Question(
        text='How does backtracking explore a [problem space](mathematics/problem_space)?',
        options=(
            'By trying every candidate exhaustively',
            'By building a partial [solution](mathematics/solution) step by step and abandoning a [branch](computer_science/branch) when it violates a [constraint](mathematics/constraint) or cannot lead to a valid solution',
            'By guessing randomly',
            'By sorting',
        ),
        correct=1,
    ),
    DEPTH_FIRST_SEARCH.key: Question(
        text='How does depth-first search explore a [graph](mathematics/graph)?',
        options=(
            'It visits all nodes at the current depth first',
            'It visits nodes alphabetically',
            'It explores as far as possible along each [path](mathematics/path) before [backtracking](mathematics/backtracking)',
            'It searches from both ends',
        ),
        correct=2,
    ),
    CYCLE_DETECTION.key: Question(
        text='How does cycle detection typically find a [cycle](mathematics/cycle) in a [graph](mathematics/graph)?',
        options=(
            'By sorting the nodes',
            'By using [depth-first search](mathematics/depth_first_search) and detecting a [node](mathematics/node) already in the current [path](mathematics/path)',
            'By counting edges',
            'By removing all nodes',
        ),
        correct=1,
    ),
    TOP_DOWN_APPROACH.key: Question(
        text='How does the top-down approach solve a [problem](mathematics/problem)?',
        options=(
            'By solving iteratively from base cases',
            'By guessing',
            'By sorting',
            'By breaking it into smaller [subproblems](mathematics/subproblem) and solving them using [recursion](mathematics/recursion), often [storing](computer_science/storage) results to avoid redundant work',
        ),
        correct=3,
    ),
    KEY.key: Question(
        text='In a phone book, each person\'s name acts as a key: entries are [sorted](mathematics/sorting) alphabetically by name. What does a key enable?',
        options=(
            'Slower searches',
            'Random access only',
            'Efficient search, insertion, and deletion by determining where [data](computer_science/data) is stored or how it is ordered',
            'Data deletion only',
        ),
        correct=2,
    ),
    B_TREE.key: Question(
        text='In a B-tree, what do the [keys](computer_science/key) of a [node](mathematics/node) do?',
        options=(
            'They are always single values',
            'They [partition](mathematics/partitioning) the values stored in its [child](mathematics/child) [subtrees](mathematics/subtree), kept in [sorted](mathematics/sorting) order',
            'They are unsorted',
            'They have no children',
        ),
        correct=1,
    ),
    BINARY_SEARCH_TREE.key: Question(
        text='In a binary tree kept in [sorted](mathematics/sorting) order, where does every [key](computer_science/key) in a [node](mathematics/node)\'s left [subtree](mathematics/subtree) fall relative to the node\'s key?',
        options=(
            'Larger than the node\'s key',
            'Equal to the node\'s key',
            'Smaller than the node\'s key',
            'Unrelated',
        ),
        correct=2,
    ),
    HEIGHT_BALANCED_BINARY_SEARCH_TREE.key: Question(
        text='What makes a height-balanced binary search tree balanced?',
        options=(
            'Every node has two children',
            'All leaves are at the same depth',
            'The [root](mathematics/root) is the largest key',
            'For every [node](mathematics/node), the [heights](mathematics/tree_height) of the left and right [subtrees](mathematics/subtree) differ by at most one',
        ),
        correct=3,
    ),
    AVL_TREE.key: Question(
        text='How does an AVL tree restore balance after an insertion violates the [invariant](mathematics/invariant)?',
        options=(
            'By deleting the node',
            'By rebuilding the whole [tree](mathematics/tree)',
            'By performing a [rotation](mathematics/tree_rotation)',
            'By doing nothing',
        ),
        correct=2,
    ),
    MIN_HEAP.key: Question(
        text='A min heap is a [binary heap](mathematics/binary_heap) in which the [key](computer_science/key) at each node is less than or equal to the keys of its children. Where is the minimum [element](mathematics/item) stored?',
        options=('At a leaf', 'At the [root](mathematics/root)', 'In the middle', 'At the last position'),
        correct=1,
    ),
    MAX_HEAP.key: Question(
        text='In a max heap, how does each [parent](mathematics/parent)\'s [key](computer_science/key) compare to its [children](mathematics/child)\'s keys?',
        options=(
            'Less than or equal to them',
            'Equal to their sum',
            'Unrelated',
            'Greater than or equal to them',
        ),
        correct=3,
    ),
    INTERVAL_TREE.key: Question(
        text='What does an interval tree store as its [keys](computer_science/key)?',
        options=(
            'Single numbers only',
            'Strings',
            '[Intervals](mathematics/interval), ordered by each interval\'s start [point](mathematics/point)',
            'Edges',
        ),
        correct=2,
    ),
    RED_BLACK_TREE.key: Question(
        text='In a red-black tree, what color is the [root](mathematics/root) [node](mathematics/node) always?',
        options=('Red', 'Black', 'Either', 'Colorless'),
        correct=1,
    ),
    HEAP_SORT.key: Question(
        text='How does heap sort [sort](mathematics/sorting) a [sequence](mathematics/sequence)?',
        options=(
            'By swapping adjacent elements',
            'By finding the minimum repeatedly',
            'By dividing into buckets',
            'By building a [heap](mathematics/heap_tree) from the [elements](mathematics/item) and repeatedly extracting the [root](mathematics/root), restoring the heap',
        ),
        correct=3,
    ),
    REVERSE_ENGINEERING.key: Question(
        text='What is reverse engineering?',
        options=(
            'Writing new code',
            'Analyzing a [program](computer_science/program) or system to discover its components, structure, and operation, often without access to its source [code](computer_science/code)',
            'Deleting programs',
            'Compiling code',
        ),
        correct=1,
    ),
    CACHE.key: Question(
        text='What happens on a cache hit?',
        options=(
            'The [data](computer_science/data) must be fetched from the original source',
            'The cache is cleared',
            'The data is found in the cache and retrieved quickly without accessing slower [storage](computer_science/storage)',
            'The program stops',
        ),
        correct=2,
    ),
    ASSERTION.key: Question(
        text='What does an assertion in [code](computer_science/code) do?',
        options=(
            'Stores data',
            'Checks whether a [condition](mathematics/condition) holds, failing immediately and stopping the [program](computer_science/program) if it does not',
            'Sorts values',
            'Allocates memory',
        ),
        correct=1,
    ),
    COMPUTER_SCIENCE_VARIABLE.key: Question(
        text='A variable named count initially holds 0 and is updated to 1, then 2. What stays the same throughout?',
        options=(
            'The value',
            'The memory location\'s contents',
            'Nothing',
            'The name count, while the [data](computer_science/data) at that [memory](computer_science/computer_memory) location changes',
        ),
        correct=3,
    ),
    DIVISION_BY_ZERO.key: Question(
        text='Why does dividing 100 by a [variable](computer_science/variable) count trigger a division-by-zero error when count is 0?',
        options=(
            'Because 100 is too large',
            'Because division by zero is undefined: the [result](mathematics/result) cannot be [computed](mathematics/computation)',
            'Because count is negative',
            'Because the program is too long',
        ),
        correct=1,
    ),
    MEMORY_ALLOCATION.key: Question(
        text='What is memory allocation?',
        options=(
            'Releasing memory',
            'Deleting files',
            'The [operation](computer_science/operation) of assigning a block of [computer memory](computer_science/computer_memory) to store [data](computer_science/data) for use by a [program](computer_science/program)',
            'Sorting data',
        ),
        correct=2,
    ),
    DEALLOCATION.key: Question(
        text='What is deallocation?',
        options=(
            'Reserving new memory',
            'Deleting a program',
            'Writing to disk',
            'Releasing a block of [computer memory](computer_science/computer_memory) previously reserved through [memory allocation](computer_science/memory_allocation), returning it for future use',
        ),
        correct=3,
    ),
    TWOS_COMPLEMENT.key: Question(
        text='How does two\'s complement represent a negative number?',
        options=(
            'By prefixing a minus sign',
            'By inverting all [bits](computer_science/bit) of its positive counterpart and adding 1',
            'By inverting only the last bit',
            'By doubling the value',
        ),
        correct=1,
    ),
    BIT_FIELD.key: Question(
        text='How can a 3-bit field store three independent permission flags?',
        options=(
            'One flag for all bits together',
            'Flags cannot be stored in bits',
            'One flag per [bit](computer_science/bit): setting the read bit to 1 grants read access, clearing it to 0 revokes it',
            'Only two flags fit',
        ),
        correct=2,
    ),
    MAP.key: Question(
        text='A map is a [data structure](computer_science/data_structure) that associates each [key](computer_science/key) with at most one value. A map from student names to exam scores contains (Alice, 92). What does looking up the key Alice return?',
        options=('Alice', '92', '85', 'Nothing'),
        correct=1,
    ),
    ARRAY.key: Question(
        text='Why does reading the value at a given [index](mathematics/index) in an array take the same time no matter where it sits?',
        options=(
            'Because arrays are sorted',
            'Because arrays are small',
            'Because reading is random',
            'Because [elements](mathematics/item) are [stored](computer_science/storage) contiguously and the index directly determines the element\'s location',
        ),
        correct=3,
    ),
    BIG_O_NOTATION.key: Question(
        text='What does Big O notation describe?',
        options=(
            'The exact runtime in seconds',
            'The [asymptotic behavior](mathematics/asymptotic_behavior) of a [function](mathematics/function), particularly the [upper bound](mathematics/upper_bound) of [time complexity](mathematics/time_complexity) or space complexity as [input](mathematics/input_data) size grows',
            'The memory address of data',
            'The number of lines of code',
        ),
        correct=1,
    ),
    BOTTLENECK.key: Question(
        text='An [algorithm](mathematics/algorithm) sorts n [elements](mathematics/item) in O(n log n) time, then scans once in O(n) time. Which step is the bottleneck?',
        options=(
            'The scan step',
            'Both equally',
            'The [sorting](mathematics/sorting) step, since its [complexity](mathematics/complexity) dominates',
            'Neither',
        ),
        correct=2,
    ),
    LOGARITHMIC_COMPLEXITY.key: Question(
        text='What does O(log n) [time complexity](mathematics/time_complexity) mean?',
        options=(
            'The runtime grows linearly',
            'The runtime is constant',
            'The runtime grows exponentially',
            'The number of [operations](mathematics/operation) grows logarithmically with [input](mathematics/input_data) size: each operation reduces the [problem space](mathematics/problem_space) by a [constant factor](mathematics/constant_factor), typically half',
        ),
        correct=3,
    ),
    ASYMPTOTIC_EFFICIENCY.key: Question(
        text='How is asymptotic efficiency commonly expressed?',
        options=(
            'In seconds',
            'Using [Big O notation](mathematics/big_o_notation), focusing on the [asymptotic behavior](mathematics/asymptotic_behavior) of [resource](mathematics/resources) usage as [input](mathematics/input_data) size grows',
            'In megabytes',
            'In lines of code',
        ),
        correct=1,
    ),
    ASYMPTOTIC_RUNTIME.key: Question(
        text='Asymptotic runtime ignores [constant factors](mathematics/constant_factor) and [lower-order terms](mathematics/lower_order_term). An [algorithm](mathematics/algorithm) performs exactly 5n² + 3n + 100 [operations](mathematics/operation) for input size n. What is its asymptotic runtime?',
        options=('O(n)', 'O(1)', 'O(n²)', 'O(5n² + 3n + 100)'),
        correct=2,
    ),
    REAL_WORLD_PERFORMANCE.key: Question(
        text='How does real-world performance differ from theoretical [complexity](mathematics/complexity) analysis?',
        options=(
            'It ignores actual runtimes',
            'They are identical',
            'It only measures memory',
            'It considers actual runtime behavior with typical [input data](mathematics/input_data) and implementation-specific factors, not just [asymptotic](mathematics/asymptotic_behavior) [bounds](mathematics/bound)',
        ),
        correct=3,
    ),
    BEST_CONCEIVABLE_RUNTIME.key: Question(
        text='What is the best conceivable runtime (BCR) for a [problem](mathematics/problem)?',
        options=(
            'The runtime of the fastest existing [algorithm](mathematics/algorithm)',
            'The theoretical best [time complexity](mathematics/time_complexity) any algorithm could achieve: a lower [bound](mathematics/bound) based on the fundamental [constraints](mathematics/constraint) of the problem',
            'The worst-case runtime',
            'The average runtime',
        ),
        correct=1,
    ),
    BUD.key: Question(
        text='What do the letters B, U, and D in the BUD [optimization](mathematics/optimization) framework stand for?',
        options=(
            'Base, Update, Delete',
            'Binary, Unary, Decimal',
            'Bottlenecks, Unnecessary work, Duplicated work',
            'Build, Use, Deploy',
        ),
        correct=2,
    ),
    ONE_DIMENSIONAL_DYNAMIC_PROGRAMMING.key: Question(
        text='In 1D dynamic programming, how is each [subproblem](mathematics/subproblem) [state](computer_science/computational_state) represented?',
        options=(
            'By multiple indices',
            'By a single [index](mathematics/index) over a [sequence](mathematics/sequence)',
            'By a matrix',
            'By a tree',
        ),
        correct=1,
    ),
    MULTIDIMENSIONAL_DYNAMIC_PROGRAMMING.key: Question(
        text='How does multidimensional dynamic programming differ from [1D dynamic programming](mathematics/1d_dynamic_programming)?',
        options=(
            'It uses a single index',
            'It does not store states',
            'Each [subproblem](mathematics/subproblem) state is identified by multiple [indices](mathematics/index), [stored](computer_science/storage) across a multi-[axis](mathematics/axis) structure such as a [matrix](mathematics/matrix)',
            'It avoids subproblems',
        ),
        correct=2,
    ),
    DIVIDE_AND_CONQUER.key: Question(
        text='How does divide and conquer solve a [problem](mathematics/problem)?',
        options=(
            'By solving it in one step',
            'By [recursively](mathematics/recursion) breaking it into smaller [subproblems](mathematics/subproblem), solving each independently, and combining their [solutions](mathematics/solution)',
            'By checking all candidates',
            'By guessing',
        ),
        correct=1,
    ),
    QUICK_SORT.key: Question(
        text='How does quicksort [sort](mathematics/sorting) [elements](mathematics/item)?',
        options=(
            'By swapping adjacent elements',
            'By building a heap',
            'By dealing into piles',
            'By selecting a [pivot](mathematics/partition_pivot) element, [partitioning](mathematics/partitioning) the others into those less than and greater than it, and recursively sorting the sub-sequences',
        ),
        correct=3,
    ),
    MERGE_SORT.key: Question(
        text='How does merge sort work?',
        options=(
            'It selects a pivot and partitions',
            'It divides the [input](mathematics/input_data) [sequence](mathematics/sequence) into two halves, recursively sorts each half, and [merges](mathematics/merge) the sorted halves',
            'It builds a heap',
            'It processes digits one at a time',
        ),
        correct=1,
    ),
    RADIX_SORT.key: Question(
        text='How does radix sort [sort](mathematics/sorting) a [sequence](mathematics/sequence) of [integers](mathematics/integer)?',
        options=(
            'By comparing elements directly',
            'By building a heap',
            'By processing individual [digits](mathematics/digit) one position at a time, distributing elements into buckets according to the current digit',
            'By selecting a pivot',
        ),
        correct=2,
    ),
    BINARY_SEARCH.key: Question(
        text='Binary search finds a target by repeatedly dividing the search [interval](mathematics/interval) in half. What must be true of the [sequence](mathematics/sequence)?',
        options=(
            'It must be reversed',
            'It must be [sorted](mathematics/sorting)',
            'It must contain duplicates',
            'It must be empty',
        ),
        correct=1,
    ),
    BISECT.key: Question(
        text='On the [sorted](mathematics/sorting) [sequence](mathematics/sequence) [1, 3, 5, 7, 9], what does bisect(4) return?',
        options=(
            'Index 0',
            'Index 4',
            'The value 4',
            '[Index](mathematics/index) 2, the position between 3 and 5 where 4 should be inserted',
        ),
        correct=3,
    ),
    HALF_AND_HALF_APPROACH.key: Question(
        text='How does the half-and-half approach solve a [problem](mathematics/problem)?',
        options=(
            'By dividing it into four parts',
            'By dividing it into two equal or nearly equal halves, solving each half independently, and combining the [solutions](mathematics/solution)',
            'By solving it whole',
            'By guessing',
        ),
        correct=1,
    ),
    EXPECTED_CASE.key: Question(
        text='What is the expected case of an [algorithm](mathematics/algorithm)?',
        options=(
            'Its worst-case runtime',
            'Its best-case runtime',
            'The [expected value](mathematics/expected_value) of its [time complexity](mathematics/time_complexity) over a probability [distribution](mathematics/distribution) of inputs: its typical runtime',
            'Its space usage',
        ),
        correct=2,
    ),
    RANDOM_ACCESS_MEMORY.key: Question(
        text='What makes random access memory suitable for [data](computer_science/data) that needs quick access during [program](computer_science/program) execution?',
        options=(
            'It is the slowest memory',
            'Data can be read or written in almost the same time regardless of its physical location within the [memory](computer_science/computer_memory)',
            'It retains data without power',
            'It stores only instructions',
        ),
        correct=1,
    ),
    SUBARRAY.key: Question(
        text='Why is [1, 3, 5] not a subarray of [1, 2, 3, 4, 5]?',
        options=(
            'Because it is too short',
            'Because 5 is too large',
            'Because its [elements](mathematics/item) are not [adjacent](mathematics/adjacent) in the original [array](computer_science/array): a subarray is a contiguous [subsequence](mathematics/subsequence)',
            'Because it is sorted',
        ),
        correct=2,
    ),
    QUEUE.key: Question(
        text='A queue is a [data structure](computer_science/data_structure) providing [first in first out](mathematics/first_in_first_out) semantics, with enqueue, dequeue, and peek operations. Which operation adds an [element](mathematics/item) to the rear of the queue?',
        options=('Dequeue', 'Peek', 'Pop', 'Enqueue'),
        correct=3,
    ),
    CONCEPTUAL_TEST.key: Question(
        text='A conceptual [test](computer_science/test) differs from an executable test in that it checks what?',
        options=('The correctness of running code', 'The speed of a program', 'The understanding of an idea, model, or design, rather than the execution of code', 'The size of the codebase'),
        correct=2,
    ),
    STACK.key: Question(
        text='A stack supports push and pop. Which element does pop remove first?',
        options=('The element added first', 'The element added last', 'The smallest element', 'A random element'),
        correct=1,
    ),
    LAST_IN_FIRST_OUT.key: Question(
        text='A stack of plates follows which principle: the most recently added item is the first one removed?',
        options=('First in first out', 'Last in first out', 'Random order', 'Priority order'),
        correct=1,
    ),
    STACK_MEMORY.key: Question(
        text='How does stack memory allocate and deallocate memory as functions are called and return?',
        options=('In random order', 'Manually, in any order', 'In last in first out order, automatically', 'Never'),
        correct=2,
    ),
    CALL_STACK.key: Question(
        text='What does the call stack store?',
        options=('Only global variables', 'Information about each active function call, including where to return after it completes', 'The source code of the program', 'Files on disk'),
        correct=1,
    ),
    STACK_OVERFLOW.key: Question(
        text='What typically causes a stack overflow?',
        options=('Too little disk space', 'A slow processor', 'Too many open files', 'The call stack growing too large, often due to excessive function recursion'),
        correct=3,
    ),
    ABSTRACT_DATA_TYPE.key: Question(
        text='What defines an abstract data type?',
        options=('Its implementation in code', 'Its memory layout', 'A mathematical model of a data type, defined by its behavior from the user perspective: possible values, possible operations, and their behavior', 'Its hardware'),
        correct=2,
    ),
    ASSOCIATIVE_ARRAY.key: Question(
        text='What is an associative array?',
        options=('An array of numbers', 'An abstract data type that maps keys to values: a collection of key-value pairs where each key is distinct', 'A sorted list', 'A hash function'),
        correct=1,
    ),
    HASH_TABLE.key: Question(
        text='How does a hash table implement an associative array?',
        options=('By sorting all keys', 'By scanning every entry on each lookup', 'By using only a linked list', 'Using a hash function to compute an index into an array of buckets where the value is stored'),
        correct=3,
    ),
    SEPARATE_CHAINING.key: Question(
        text='In separate chaining, the keys cat and dog both map to slot 3 of a hash table. What does slot 3 hold?',
        options=('Only cat', 'Only dog', 'A list of both entries', 'Nothing'),
        correct=2,
    ),
    BAG.key: Question(
        text='How does a bag differ from a set?',
        options=('A bag stores only distinct items', 'A bag allows the same item to be stored multiple times, and removing items is not supported', 'A bag supports removal while a set does not', 'They are identical'),
        correct=1,
    ),
    COMPUTER_SCIENCE_SET.key: Question(
        text="You add 'alice' again to a set that already stores {'alice', 'bob', 'carol'}. What happens?",
        options=('The set now holds alice twice', 'The set is cleared', 'Nothing: a set stores only distinct values', 'An error always occurs'),
        correct=2,
    ),
    TEST_CASE.key: Question(
        text='What defines a single test case?',
        options=('A whole test suite', 'A specific set of inputs, evaluation criteria, and expected results', 'A bug report', 'A program'),
        correct=1,
    ),
    EDGE_CASE.key: Question(
        text='For a function that finds the smallest item in a list, which input is an edge case?',
        options=('A list of 100 sorted numbers', 'A list of random numbers', 'A list of 10 numbers', 'The empty list'),
        correct=3,
    ),
    HASH_SET.key: Question(
        text='How does a hash set store distinct elements efficiently?',
        options=('In a sorted list', 'Using a hash table, mapping each element through a hash-based structure for efficient membership tests', 'In an array without hashing', 'In a tree only'),
        correct=1,
    ),
    PRIORITY_QUEUE.key: Question(
        text='In a priority queue, how are two elements with the same priority served?',
        options=('Randomly', 'By value', 'According to their first in first out order', 'They are never served'),
        correct=2,
    ),
    CHARACTER.key: Question(
        text='A character is a single textual symbol, the atomic unit of text. How many characters is the text `Hello` built from?',
        options=('One', 'Five', 'Ten', 'Two'),
        correct=1,
    ),
    WHITESPACE.key: Question(
        text='Which of the following is whitespace?',
        options=("The letter 'r'", "The digit '7'", "The space between 'red' and 'blue'", "The word 'red'"),
        correct=2,
    ),
    BYTE.key: Question(
        text='How many bits make up a byte?',
        options=('Two', 'Sixteen', 'Four', 'Eight'),
        correct=3,
    ),
    MEMORY_ADDRESS.key: Question(
        text='What does a memory address identify?',
        options=('A file on disk', 'A location in computer memory', 'A program', 'A user'),
        correct=1,
    ),
    POINTER.key: Question(
        text='A temperature reading is stored at memory address 100. What does a pointer whose value is 100 let a program do?',
        options=('Delete the reading', 'Move the reading to disk', 'Read or update that reading without copying it', 'Nothing'),
        correct=2,
    ),
    HEAP_MEMORY.key: Question(
        text='How does heap memory differ from stack memory in allocation order?',
        options=('It uses last in first out order', 'Memory blocks can be allocated and freed in any order, unlike the strict last-in-first-out discipline of the stack', 'It cannot be deallocated', 'It is not computer memory'),
        correct=1,
    ),
    HEAP_OVERFLOW.key: Question(
        text='What typically causes a heap overflow?',
        options=('Too much free disk space', 'A fast processor', 'Too few open files', 'Too much dynamic memory allocation without proper deallocation'),
        correct=3,
    ),
    MEMORY_MANAGEMENT.key: Question(
        text='What does memory management control?',
        options=('How data is sorted', 'How a program uses computer memory: when and how memory is allocated and freed', 'How programs are written', 'How disks spin'),
        correct=1,
    ),
    DEEP_COPY.key: Question(
        text='How does a deep copy differ from a shallow copy?',
        options=('It keeps the same nested objects', 'It copies only the top level', 'It creates independent copies of nested data structures with separate memory allocations, so changing nested data through one object does not affect the other', 'They are identical'),
        correct=2,
    ),
    PRIMITIVE_DATA_TYPE.key: Question(
        text='What is a primitive data type?',
        options=('A data type built from other types', 'A class', 'A program', 'A basic data type whose values are atomic and cannot be decomposed into simpler parts'),
        correct=3,
    ),
    LINKED_LIST.key: Question(
        text='How does a singly linked list store its elements?',
        options=('In one contiguous block of memory', 'Each element is stored in a node that contains a reference to the next node', 'In a hash table', 'In a tree'),
        correct=1,
    ),
    LRU_CACHE.key: Question(
        text='When an LRU cache needs space for a new entry, which entry does it remove?',
        options=('The most recently used entry', 'A random entry', 'The least recently used entry', 'The largest entry'),
        correct=2,
    ),
    CIRCULAR_LINKED_LIST.key: Question(
        text='What makes a linked list circular?',
        options=('It has no nodes', 'The last node points back to the first node, forming a cycle', 'It is sorted', 'It has two heads'),
        correct=1,
    ),
    BOOLEAN.key: Question(
        text='Why does a single bit suffice to store a boolean?',
        options=('Because booleans are large', 'Because bits store text', 'Because a boolean has only two possible values, true and false', 'Because booleans have three values'),
        correct=2,
    ),
    COMPLEXITY_THEORY.key: Question(
        text='What does complexity theory study?',
        options=('The syntax of programming languages', 'The resources required to solve problems, grouping them by intrinsic difficulty into complexity classes', 'Computer hardware', 'Data storage'),
        correct=1,
    ),
    NONDETERMINISTIC_TURING_MACHINE.key: Question(
        text='How does a nondeterministic Turing machine differ from a deterministic one?',
        options=('It has no instructions', 'It recognizes fewer languages', 'Each instruction can have multiple possible next states and actions, effectively exploring multiple computational paths simultaneously', 'It has no tape'),
        correct=2,
    ),
    NP_CLASS.key: Question(
        text='A decision problem is in NP if what holds?',
        options=('It can be solved in constant time', 'Given a proposed solution, a deterministic Turing machine can verify its correctness in polynomial time', 'It has no solution', 'It is unsolvable'),
        correct=1,
    ),
    CO_NP_CLASS.key: Question(
        text="A decision problem is in Co-NP if what holds?",
        options=('It is in P', 'It is NP-hard', "Its complement is in NP: the 'no' instances can be verified in polynomial time", 'It has no complement'),
        correct=2,
    ),
    P_CLASS.key: Question(
        text='A decision problem is in P if what holds?',
        options=('It can only be verified in polynomial time', 'It is NP-hard', 'It has no algorithm', 'There exists an algorithm that solves any instance in polynomial time on a deterministic Turing machine'),
        correct=3,
    ),
    POLYNOMIAL_REDUCTION.key: Question(
        text='When is problem A polynomially reducible to problem B?',
        options=('When A is harder than B', 'When a polynomial-time computable function transforms any instance of A into an equivalent instance of B', 'When A and B are equal', 'When B reduces to A'),
        correct=1,
    ),
    NP_HARD_CLASS.key: Question(
        text='What makes a problem NP-Hard?',
        options=('It is in P', 'It can be solved in polynomial time', 'Every problem in NP can be reduced to it in polynomial time', 'It has no solution'),
        correct=2,
    ),
    NP_COMPLETE_CLASS.key: Question(
        text='What makes a problem NP-Complete?',
        options=('It is in P only', 'It is both in NP and NP-Hard', 'It is solvable in polynomial time', 'It is not in NP'),
        correct=1,
    ),
    LOGICAL_OPERATOR.key: Question(
        text="Combining the boolean expressions 'true' and 'false' with 'and' produces which boolean output?",
        options=('true', 'Both', 'false', 'Neither'),
        correct=2,
    ),
    NOT_OPERATOR.key: Question(
        text="Given the boolean expression 'it is raining' is true, what does NOT invert it to?",
        options=('true', 'Both', 'Undefined', 'false'),
        correct=3,
    ),
    OR_OPERATOR.key: Question(
        text='When is A OR B false?',
        options=('When at least one is true', 'Only when both A and B are false', 'Always', 'Never'),
        correct=1,
    ),
    XOR.key: Question(
        text='When is A XOR B true?',
        options=('When both are true', 'When both are false', 'Exactly when A and B have different truth values', 'Always'),
        correct=2,
    ),
    AND_OPERATOR.key: Question(
        text='When is A AND B true?',
        options=('When at least one is true', 'When both are false', 'Always', 'Exactly when both A and B are true'),
        correct=3,
    ),
    BITWISE_OPERATION.key: Question(
        text='A bitwise operation acts on individual bits; each output bit of AND is 1 only where both input bits are 1. What does applying bitwise AND to 1010 and 1100 produce?',
        options=('1110', '1000', '0010', '1010'),
        correct=1,
    ),
    BITMASK.key: Question(
        text='What does the bitmask 0010 AND 0110 equal, and what does it tell you?',
        options=('0000, so bit 1 is not set', '0110', '0010, nonzero, so bit 1 of 0110 is set', '1010'),
        correct=2,
    ),
    OVER_OPTIMIZATION.key: Question(
        text='A program processes 100 records per day. A developer rewrites its simple loop into obfuscated bitwise tricks purely to improve time complexity from O(n) to O(n/2). What is this an example of?',
        options=('Justified optimization', 'Over-optimization', 'Under-optimization', 'Refactoring'),
        correct=1,
    ),
    RIGHT_SHIFT.key: Question(
        text='Shifting the 8-bit value 11001100 (204) right by two positions yields what?',
        options=('01100110', '11001100', '00110011', '00001100'),
        correct=2,
    ),
    ARITHMETIC_RIGHT_SHIFT.key: Question(
        text='How does arithmetic right shift differ from logical right shift?',
        options=('It always fills the leftmost bits with zeros', 'It preserves the sign bit by replicating it into the leftmost positions', 'It shifts bits to the left', 'It discards the sign bit'),
        correct=1,
    ),
    LOGICAL_RIGHT_SHIFT.key: Question(
        text='What fills the vacated leftmost positions in a logical right shift?',
        options=('Copies of the sign bit', 'Ones', 'Zeros, regardless of the sign', 'Random bits'),
        correct=2,
    ),
    SPECIAL_CASE.key: Question(
        text="Within the broad category 'integer', what makes 'even integer' a special case?",
        options=("It adds the condition 'divisible by 2', making it a more specific situation", 'It is a boundary condition', 'It is an edge case', 'It is a broader category'),
        correct=0,
    ),
    COMPUTER_SCIENCE_INTEGER.key: Question(
        text='A signed 8-bit integer can store values from -128 to 127. Which value does NOT fit?',
        options=('42', '0', '200', '-128'),
        correct=2,
    ),
    CHARACTER_ENCODING.key: Question(
        text='Under a character encoding where A is 65 and B is 66, what does storing the text `AB` mean?',
        options=('Storing the two numbers 65 and 66', 'Storing one number 131', 'Storing the letters as images', 'Storing only A'),
        correct=0,
    ),
    ASCII.key: Question(
        text='How many characters can ASCII represent, and why?',
        options=('256, because it uses 8 bits', '128, because it uses 7 bits', '64, because it uses 6 bits', 'Unlimited'),
        correct=1,
    ),
    EXTENDED_ASCII.key: Question(
        text='What does extended ASCII add compared to ASCII?',
        options=('Nothing', 'It replaces ASCII entirely', '16 bits instead of 7', 'A second set of 128 code points (values 128-255) for additional symbols, while the first 128 match ASCII'),
        correct=3,
    ),
    STRING.key: Question(
        text='The text `Hello` is stored as a sequence of numerical character values. What kind of structure is a string?',
        options=('A set of characters', 'A sequence of characters', 'A single character', 'A number'),
        correct=1,
    ),
    STRING_PREFIX.key: Question(
        text='Which of the following is NOT a prefix of `cat`?',
        options=('The empty string', '`c`', '`ca`', '`at`'),
        correct=3,
    ),
    ISOMORPHIC_STRING.key: Question(
        text='What makes two strings isomorphic?',
        options=('They have the same length', 'A consistent one-to-one mapping between their characters transforms one into the other', 'They are anagrams', 'They are equal'),
        correct=1,
    ),
    ANAGRAM.key: Question(
        text='Why are `listen` and `silent` anagrams?',
        options=('They have the same length', 'One is a prefix of the other', 'One is a rearrangement of the characters of the other; both share the same multiset of characters', 'They rhyme'),
        correct=2,
    ),
    LEVENSHTEIN_DISTANCE.key: Question(
        text='What is the Levenshtein distance between `kitten` and `sitting`?',
        options=('2', '3', '4', '6'),
        correct=1,
    ),
    STRING_CONCATENATION.key: Question(
        text='What does concatenating `foo` and `bar` yield?',
        options=('`foobar`', '`barfoo`', '`foo bar`', '`fbaro`'),
        correct=0,
    ),
    HEAD_INSERTION.key: Question(
        text='Given a linked list `B -> C`, what does head insertion of `A` produce?',
        options=('`B -> C -> A`', '`B -> A -> C`', '`A -> B -> C`', '`C -> B -> A`'),
        correct=2,
    ),
    SUBSTRING.key: Question(
        text='In the string `It was the best of times`, why is `I was times` NOT a substring?',
        options=('It is too long', 'Its characters are not contiguous in the original string', 'It contains spaces', 'It is a prefix'),
        correct=1,
    ),
    REGULAR_EXPRESSION.key: Question(
        text='What does the regular expression `[0-9]+` match?',
        options=('Exactly one digit', 'One or more digits', 'Zero or more digits', 'Any letter'),
        correct=1,
    ),
    TRIE.key: Question(
        text='In a trie, what does the path from the root to a node represent?',
        options=('A single character', 'A hash value', 'A prefix shared by every string passing through that node', 'A suffix'),
        correct=2,
    ),
    GRAPH_LABELING.key: Question(
        text='What is graph labeling?',
        options=('Assigning labels, traditionally integers, to edges and/or nodes of a graph', 'Coloring a graph', 'Sorting a graph', 'Drawing a graph'),
        correct=0,
    ),
    GRAPH_COLORING.key: Question(
        text='What distinguishes graph coloring from general graph labeling?',
        options=('It uses numbers', 'The labels are colors and must satisfy a specific rule, such as connected elements differing', 'It applies only to trees', 'It has no rule'),
        correct=1,
    ),
    VERTEX_COLORING.key: Question(
        text='In a path A-B-C, why can A and C share a color in a valid vertex coloring?',
        options=('Because they are not joined by an edge', 'Because they have the same label', 'Because the path has three nodes', 'They cannot'),
        correct=0,
    ),
    HASH_COLLISION.key: Question(
        text='Under a hash function that returns the last digit of a number, why do 17 and 27 collide?',
        options=('They are equal', 'Both produce the hash value 7', 'They are both prime', 'They have the same length'),
        correct=1,
    ),
    ROLLING_HASH.key: Question(
        text='What is the main benefit of a rolling hash?',
        options=('It never collides', 'It uses no memory', 'It sorts the input', 'It enables efficient hash computation when input is modified incrementally, such as a window sliding over a sequence'),
        correct=3,
    ),
    RABIN_KARP_ALGORITHM.key: Question(
        text='Why does the Rabin-Karp algorithm check characters directly whenever a hash match occurs?',
        options=('Because hashing is slow', 'Because two different substrings may share the same hash value', 'Because the pattern is empty', 'Because the text is sorted'),
        correct=1,
    ),
    BIT_MANIPULATION.key: Question(
        text='To check whether the third bit of `1010` is set, a mask `0100` is applied with a bitwise operation. Which one?',
        options=('AND', 'OR', 'XOR', 'NOT'),
        correct=0,
    ),
    KADANES_ALGORITHM.key: Question(
        text="What problem does Kadane's algorithm solve?",
        options=('Sorting a sequence', 'Finding a contiguous subarray with maximum sum in linear time', 'Finding the shortest path', 'Searching a string'),
        correct=1,
    ),
    FLOAT.key: Question(
        text='What does a float use to represent a real number?',
        options=('An exact fraction', 'An approximation encoded as a sign bit, an exponent, and significant digits', 'A string', 'An integer'),
        correct=1,
    ),
    FLOATING_POINT_PRECISION.key: Question(
        text='Why can 0.1 not be stored exactly as a float?',
        options=('It is too large', 'Floats cannot store decimals', 'It is a repeating fraction in binary, so only the nearest representable approximation is stored', 'It is negative'),
        correct=2,
    ),
    MANTISSA.key: Question(
        text='In the scientific notation value 6.022 x 10^23, what is the mantissa?',
        options=('23', '10', '6.022', '6.022 x 10^23'),
        correct=2,
    ),
    DOUBLE.key: Question(
        text='Why does a double typically provide about twice the precision of a float?',
        options=('It uses no exponent', 'It allocates more bits to its mantissa and exponent', 'It stores exact values', 'It uses decimal arithmetic'),
        correct=1,
    ),
    AUXILIARY_SPACE.key: Question(
        text='An algorithm processes its input using only a fixed number of temporary values regardless of input size. What is its auxiliary space?',
        options=('O(n)', 'O(log n)', 'O(1)', 'O(n^2)'),
        correct=2,
    ),
    TIME_VS_SPACE_TRADE_OFF.key: Question(
        text='Answering many membership queries by precomputing and storing results instead of rescanning on every query illustrates what?',
        options=('A time vs space trade-off', 'Over-optimization', 'A hash collision', 'In-place sorting'),
        correct=0,
    ),
    PRECOMPUTATION.key: Question(
        text='What is precomputation?',
        options=('Computing results twice', 'Sorting input', 'Compressing data', 'Computing results in advance and storing them for later reuse'),
        correct=3,
    ),
    IN_PLACE_ALGORITHM.key: Question(
        text='What characterizes an in-place algorithm?',
        options=('It uses O(n) extra space', 'It transforms the data structure using only a constant amount of auxiliary space, operating directly on the input', 'It creates a full copy of the input', 'It cannot modify the input'),
        correct=1,
    ),
    REAL_LIFE_EFFICIENCY.key: Question(
        text='Two implementations of the same O(n) algorithm can differ significantly in practice. What explains this?',
        options=('Big-O notation is wrong', 'Real-life efficiency also depends on implementation, constant factors, and typical inputs', 'One must be incorrect', 'O(n) guarantees equal runtime'),
        correct=1,
    ),
    XOR_SWAP_ALGORITHM.key: Question(
        text='How does the XOR swap algorithm exchange two variables?',
        options=('Using a temporary variable', 'By applying three XOR bitwise operations without a temporary variable', 'By sorting them', 'By using extra memory'),
        correct=1,
    ),
    BOYER_MOORE_MAJORITY_VOTE.key: Question(
        text='What does the Boyer-Moore majority vote algorithm maintain while scanning a sequence?',
        options=('A hash table', 'Two pointers', 'A candidate element and a counter', 'A stack'),
        correct=2,
    ),
    TWO_POINTERS_TECHNIQUE.key: Question(
        text='In the two pointers technique on an array, where do the pointers commonly start?',
        options=('Both at the middle', 'At opposite ends moving toward each other, or at different speeds in the same direction', 'Both at the end', 'At random positions'),
        correct=1,
    ),
    FLOYDS_TORTOISE_AND_HARE_ALGORITHM.key: Question(
        text="In Floyd's cycle detection algorithm, what does it mean when the tortoise and hare pointers meet?",
        options=('The list is empty', 'A cycle exists', 'No cycle exists', 'The list is sorted'),
        correct=1,
    ),
    SLIDING_WINDOW_TECHNIQUE.key: Question(
        text='What does the sliding window technique maintain while processing a sequence?',
        options=('A fixed hash table', 'A sorted copy', 'A stack of all elements', 'A contiguous window whose boundaries move as the computation proceeds'),
        correct=3,
    ),
    CLUSTERING.key: Question(
        text='What is the goal of clustering?',
        options=('Sorting a dataset', 'Partitioning a dataset into groups such that items in the same cluster are more similar to each other than to items in other clusters', 'Labeling every item by hand', 'Removing duplicates'),
        correct=1,
    ),
    LOPSIDED.key: Question(
        text='A bookshelf with every book pushed to one end is lopsided. In computer science, what does lopsided often describe?',
        options=('A sorted array', 'A data structure or workload whose shape or distribution is highly uneven', 'A balanced tree', 'A hash function'),
        correct=1,
    ),
    UNBALANCED_BINARY_TREE.key: Question(
        text='When is a binary tree unbalanced?',
        options=('When it has no nodes', 'When it is full', 'When the heights of the two subtrees of at least one node differ by more than one', 'When all leaves are at the same depth'),
        correct=2,
    ),
    NULL.key: Question(
        text="In a linked list, why is the last node's pointer set to null?",
        options=('To mark the end of the list, since it has no successor', 'To delete the node', 'To start a cycle', 'To sort the list'),
        correct=0,
    ),
    JSON.key: Question(
        text='`{"name": "Ada", "age": 30}` is a JSON value. Which values does it contain?',
        options=('A string and a number', 'Two numbers', 'Two strings', 'A list and null'),
        correct=0,
    ),
    MACHINE.key: Question(
        text='What distinguishes a virtual machine from a physical machine?',
        options=('It cannot run programs', 'It has no processor', 'It is implemented in software that emulates physical hardware', 'It is always faster'),
        correct=2,
    ),
    PROGRAMMING_MODEL.key: Question(
        text='What does a programming model define?',
        options=('The hardware of a computer', 'A character encoding', 'A consistent way to express computation, describing how programs are structured and operations organized', 'An operating system'),
        correct=2,
    ),
    OPERATING_SYSTEM.key: Question(
        text='When several programs run at once on a laptop, what does the operating system decide?',
        options=('Which program may use the hardware and when', 'Which program is the largest', 'How data is sorted', 'Which language to use'),
        correct=0,
    ),
    UNICODE.key: Question(
        text='What is the goal of Unicode?',
        options=('To compress text', 'To replace all languages with English', 'To store images', 'To provide a unique number for every character, regardless of the system'),
        correct=3,
    ),
    UTF.key: Question(
        text='In UTF, how is the character `A` (U+0041) represented compared to `€` (U+20AC)?',
        options=('`A` uses a single byte while `€` requires three bytes', 'Both use one byte', '`A` uses three bytes while `€` uses one', 'Both use four bytes'),
        correct=0,
    ),
    UTF_8.key: Question(
        text='Why is UTF-8 backward compatible with ASCII?',
        options=('Because it uses 16-bit units', 'Because it only supports English', 'Because characters like `A` are encoded as a single 8-bit unit matching their ASCII representation', 'Because it stores text as images'),
        correct=2,
    ),
    PROCESS.key: Question(
        text='Running the same program twice creates what?',
        options=('One process shared by both runs', 'Two programs', 'No process', 'Two processes, each with its own memory and state'),
        correct=3,
    ),
    THREAD.key: Question(
        text='What do threads within the same process typically share?',
        options=('Memory and resources, while being able to run different operations', 'Nothing', 'Only code', 'Separate memory regions'),
        correct=0,
    ),
    WORKER.key: Question(
        text='A program must process one thousand images, split across four threads handling 250 images each. What is each thread acting as?',
        options=('A coordinator', 'An operating system', 'A compiler', 'A worker'),
        correct=3,
    ),
    MAPREDUCE.key: Question(
        text='In MapReduce, what does the reduce phase do?',
        options=('Transforms input records into key/value pairs', 'Sorts the dataset', 'Aggregates the intermediate values for each key', 'Stores the dataset'),
        correct=2,
    ),
    ARTIFICIAL_INTELLIGENCE.key: Question(
        text='What makes a spam filter an example of AI rather than a fixed rule list?',
        options=('It acts based on the data it receives instead of an explicit rule for every situation', 'It is written in Python', 'It runs on a laptop', 'It uses the internet'),
        correct=0,
    ),
    MACHINE_LEARNING_MODEL.key: Question(
        text='Where do the numbers inside a machine learning model come from?',
        options=('They are written by a programmer', 'They are random and never change', 'They come from the operating system', 'They are learned from examples, storing the patterns found in them'),
        correct=3,
    ),
    MACHINE_LEARNING.key: Question(
        text='How does machine learning differ from traditional programming?',
        options=('It uses no data', 'It does not produce models', 'Programs improve at a task by learning patterns from data instead of following only hand-written rules', 'It only runs on supercomputers'),
        correct=2,
    ),
    LOSS_FUNCTION.key: Question(
        text='A loss function uses the square of the difference. For a target of 5, which prediction gives the lower loss: 3 or 6?',
        options=('3, with loss 4', '6, with loss 1', 'Both equal', 'Neither'),
        correct=1,
    ),
    TRAINING.key: Question(
        text='What happens during training of a machine learning model?',
        options=('The model is shown many examples and changed step by step to reduce the error measured by a loss function', "The model's parameters are frozen", 'The model is deleted', 'The dataset is sorted'),
        correct=0,
    ),
    MODEL_PARAMETER.key: Question(
        text='When are model parameters adjusted, and when do they stay fixed?',
        options=('Adjusted during inference, fixed during training', 'Always changing', 'Adjusted during training, fixed when the trained model is used', 'Never changing'),
        correct=2,
    ),
    INFERENCE.key: Question(
        text='How does inference differ from training?',
        options=("Inference changes the model's parameters", 'Inference requires a dataset', 'They are identical', 'Inference runs the trained model on new input without changing it; parameters stay fixed'),
        correct=3,
    ),
    NEURAL_NETWORK_LAYER.key: Question(
        text='In an image task, what might an early layer and a later layer detect?',
        options=('Early: lines; later: combinations of lines into shapes', 'Early: shapes; later: lines', 'Both detect the same thing', 'Neither detects anything'),
        correct=0,
    ),
    NEURAL_NETWORK.key: Question(
        text='In a neural network, what does each connection between two units have?',
        options=('A parameter (weight) that scales the value passing through it', 'A fixed value of 1', 'No effect on the value', 'A character'),
        correct=0,
    ),
    NEURAL_NETWORK_ARCHITECTURE.key: Question(
        text='Two neural networks have the same architecture but different weights. What does adding another layer change?',
        options=('Only the weights', 'Nothing', 'The architecture', 'The dataset'),
        correct=2,
    ),
    DEEP_LEARNING.key: Question(
        text='What distinguishes deep learning within machine learning?',
        options=('It uses no data', 'It only works on images', 'It requires no training', 'It uses neural networks with many layers that build increasingly abstract representations of the input'),
        correct=3,
    ),
    LANGUAGE_MODEL.key: Question(
        text='Given the text `The capital of France is`, what does a language model assign a high probability to?',
        options=('` pizza`', '` Paris`', '` banana`', '` running`'),
        correct=1,
    ),
    TOKEN.key: Question(
        text='How can the text `I like apples` be split into tokens?',
        options=('`I`, ` like`, ` apples`', '`Ilikeapples`', '`I`, `l`, `i`, `k`, `e`', 'One token per letter'),
        correct=0,
    ),
    VOCABULARY.key: Question(
        text='Why can a text only be represented by a language model if all of its tokens are in the vocabulary?',
        options=("Because the vocabulary stores the model's weights", 'Because texts are too long', 'Because the vocabulary is the fixed set of tokens the model can read or produce, each with its own token id', 'Because tokens are random'),
        correct=2,
    ),
    TOKENIZER.key: Question(
        text='Given the text `cat nap`, what may a tokenizer return?',
        options=('The token ids `6849` and `5528`, the numbers of `cat` and ` nap` in its vocabulary', 'The letters `c`, `a`, `t`', 'A single number', 'The translated text'),
        correct=0,
    ),
    TOKENIZATION.key: Question(
        text='Why is tokenization deterministic for a given tokenizer?',
        options=('It uses randomness', 'It follows fixed rules, so the same text is always split into the same tokens', 'It depends on the weather', 'It changes every run'),
        correct=1,
    ),
    EMBEDDING.key: Question(
        text='The words `cat` and `kitten` have close embedding vectors while `car` is far away. What does this reflect?',
        options=('Alphabetical order', 'Word length', 'Similarity of meaning, measured by comparing numbers', 'Token ids'),
        correct=2,
    ),
    LOGIT.key: Question(
        text='What is a logit?',
        options=('A probability between 0 and 1', 'A token id', 'An embedding', 'A raw score a model gives to one possible output before scores are turned into probabilities'),
        correct=3,
    ),
    SOFTMAX.key: Question(
        text='What does the softmax function produce from a vector of scores?',
        options=('Positive values between 0 and 1 that add up to 1, in the same order as the scores', 'Negative values', 'Integers', 'A sorted list'),
        correct=0,
    ),
    COMPLETION.key: Question(
        text='For the input `The capital of France is`, the model outputs ` Paris, a city known for the Eiffel Tower`. What is the completion?',
        options=('`The capital of France is`', 'The whole text', 'Everything after the input: ` Paris, a city known for the Eiffel Tower`', 'The prompt'),
        correct=2,
    ),
    PROMPT.key: Question(
        text='What is a prompt?',
        options=('The output text of a model', 'A token id', 'A loss function', 'The input text given to a language model to get a completion'),
        correct=3,
    ),
    CONTEXT.key: Question(
        text="What can influence a language model's output?",
        options=('Every token in the context; nothing outside the context can', 'Only the prompt', 'Only the last token', 'Tokens outside the context'),
        correct=0,
    ),
    CONTEXT_WINDOW.key: Question(
        text='A model has a context window of 8,000 tokens. What happens to content that does not fit?',
        options=('It is compressed', 'It is stored for later', 'It is not seen by the model at all', 'It replaces the prompt'),
        correct=2,
    ),
    ATTENTION.key: Question(
        text='What does the attention mechanism compute for each token?',
        options=('A hash value', 'A new vocabulary', 'A loss value', 'Which other tokens in the context are relevant, producing a weighted average of their embeddings'),
        correct=3,
    ),
    TRANSFORMER.key: Question(
        text='What is the main mechanism of a transformer architecture?',
        options=('Attention, relating every token directly to every other token in each layer', 'Convolution', 'Recurrence only', 'Sorting'),
        correct=0,
    ),
    LARGE_LANGUAGE_MODEL.key: Question(
        text='What typically underlies a large language model?',
        options=('A small decision tree', 'A hash table', 'A deep learning model based on the transformer architecture, trained on a massive dataset of text', 'A sorting algorithm'),
        correct=2,
    ),
    NEXT_TOKEN_PREDICTION.key: Question(
        text='What does a language model calculate for next-token prediction?',
        options=('A probability for every token in the vocabulary, using only the tokens that come before', 'A single random token', 'The loss function', 'A new vocabulary'),
        correct=0,
    ),
    DECODING.key: Question(
        text='What happens after a decoding rule selects a token?',
        options=('The process stops', 'The model is retrained', 'The selected token is added to the context and the step is repeated', 'The vocabulary changes'),
        correct=2,
    ),
    GREEDY_DECODING.key: Question(
        text='Why is greedy decoding deterministic?',
        options=('It uses randomness', 'It samples from a distribution', 'It changes the temperature', 'It always selects the token with the highest probability, so the same prompt always leads to the same output'),
        correct=3,
    ),
    SAMPLING.key: Question(
        text='A token has probability 0.3 under sampling. How often is it selected?',
        options=('Never', 'Always', 'In about 3 runs out of 10', 'Once per day'),
        correct=2,
    ),
    TEMPERATURE.key: Question(
        text='What does a low temperature do to the distribution over tokens?',
        options=('Sharpens it: almost all probability goes to the tokens with the highest logits', 'Flattens it', 'Makes it uniform', 'Reverses it'),
        correct=0,
    ),
    TOP_K_SAMPLING.key: Question(
        text='With probabilities ` Paris` = 0.6, ` a` = 0.1, ` not` = 0.05 and ` banana` = 0.001, what does top-k sampling with k=2 allow?',
        options=('Only ` Paris` and ` a`', 'All four tokens', 'Only ` banana`', 'No tokens'),
        correct=0,
    ),
    TOP_P_SAMPLING.key: Question(
        text='How does top-p sampling differ from top-k sampling?',
        options=('The number of kept tokens is fixed', 'It uses no probabilities', 'The number of kept tokens changes from step to step: the smallest group of most probable tokens whose probabilities add up to at least p', 'It always keeps one token'),
        correct=2,
    ),
    TEXT_GENERATION.key: Question(
        text='How does a language model produce new text?',
        options=('All at once', 'By sorting tokens', 'By retrieving text from a database', 'One token at a time: next-token prediction, selection, adding the token to the context, repeated until a stopping condition is met'),
        correct=3,
    ),
    STOP_SEQUENCE.key: Question(
        text='What happens when a model produces a stop sequence during text generation?',
        options=('Generation continues', 'The model restarts', 'Generation stops at that point and the stop sequence itself is not part of the output', 'The stop sequence is repeated'),
        correct=2,
    ),
    STREAMING.key: Question(
        text="What does streaming change about a language model's completion?",
        options=('The content of the completion', "The model's parameters", 'Only when its parts become available; the application receives text piece by piece as it is generated', 'The vocabulary'),
        correct=2,
    ),
    HALLUCINATION.key: Question(
        text='Why do language models hallucinate?',
        options=('They check facts carefully', 'They have no vocabulary', 'They run out of memory', 'They choose tokens based on probability, not on a check of facts'),
        correct=3,
    ),
    ROLE.key: Question(
        text='In a conversation with a language model, what does the role `system` label?',
        options=("The user's requests", "The model's answers", 'Instructions that define how the model should behave', 'A stop sequence'),
        correct=2,
    ),
    MESSAGE.key: Question(
        text='What does a message in a conversation with a language model consist of?',
        options=('A piece of content together with the role of its author', 'Only text', 'Only a role', 'A token id'),
        correct=0,
    ),
    SYSTEM_PROMPT.key: Question(
        text='What is a system prompt?',
        options=("A message from the user", "The model's answer", 'A stop sequence', "A message that gives the model instructions for a whole conversation, placed before the user's messages and meant to take precedence over them"),
        correct=3,
    ),
    CONVERSATION_HISTORY.key: Question(
        text='Why must the conversation history be sent with every new message?',
        options=('To save bandwidth', 'To increase the context window', 'Because the model keeps no state between requests; only through the history does it know what was said before', 'Because messages are encrypted'),
        correct=2,
    ),
    ZERO_SHOT_PROMPTING.key: Question(
        text='What distinguishes zero-shot prompting?',
        options= ('It includes many examples', 'It requires training', 'The prompt contains only the instruction, with no example of the task', 'It changes the model'),
        correct=2,
    ),
    FEW_SHOT_PROMPTING.key: Question(
        text='What does few-shot prompting include in the prompt?',
        options=('A small number of examples of the task, each with its correct completion', 'No instruction', "The model's weights", 'A new dataset'),
        correct=0,
    ),
    PROMPT_ENGINEERING.key: Question(
        text='Does prompt engineering change the model?',
        options=('Yes, it retrains the model', 'Yes, it changes the weights', 'Only for large models', 'No, improvements come from designing and improving prompts, tried on real inputs'),
        correct=3,
    ),
    PROMPT_TEMPLATE.key: Question(
        text='In the template `Classify this review as positive or negative: {review}`, what is `{review}`?',
        options=('A placeholder filled with a concrete value each time the template is used', 'A stop sequence', 'A role', 'A token id'),
        correct=0,
    ),
    SUPERVISED_LEARNING.key: Question(
        text='What characterizes supervised learning?',
        options=('The dataset has no labels', 'The model learns by trial and error', 'The model is trained on a dataset whose examples are labeled with the expected output', 'No training occurs'),
        correct=2,
    ),
    UNSUPERVISED_LEARNING.key: Question(
        text='What does an unsupervised learning model look for?',
        options=('Labels in the data', 'Rewards', 'Structure in the data on its own, for example groups of similar examples as in clustering', 'A teacher'),
        correct=2,
    ),
    REWARD.key: Question(
        text='A game gives a reward of 1 for a win, 0 for a draw and -1 for a loss. What is a reward?',
        options=('A dataset', 'A loss function', 'A token', 'A number a learning system receives as feedback after an action, guiding it toward choices with higher total rewards'),
        correct=3,
    ),
    BIAS.key: Question(
        text='A reviewer repeatedly gives higher scores to longer answers even when shorter answers are equally correct. What is this an example of?',
        options= ('Noise', 'Overfitting', 'Bias toward length', 'Underfitting'),
        correct=2,
    ),
    TRAINING_DATA.key: Question(
        text='Why can a model not learn something that is not in its training data?',
        options=('Because the training data determines what the model can learn; patterns, errors, and biases present in it are learned as well', 'Because training data is encrypted', 'Because models are too small', 'Because of quantization'),
        correct=0,
    ),
    NOISE_IN_DATA.key: Question(
        text='A device reports slightly different values each time even when the actual temperature stays the same. What are these small differences?',
        options=('Patterns', 'Labels', 'Noise: variation in data that does not come from the pattern we want to learn', 'Rewards'),
        correct=2,
    ),
    UNDERFITTING.key: Question(
        text='A model predicts the same price for every house even though prices in the training data grow with size. What is this?',
        options=('Overfitting', 'A hallucination', 'Bias', 'Underfitting: the model fails to learn important patterns even in its training data'),
        correct=3,
    ),
    OVERFITTING.key: Question(
        text='How can you recognize an overfit model?',
        options=('It gives good results on training data and poor results on new data', 'It gives poor results everywhere', 'It refuses to answer', 'It has no parameters'),
        correct=0,
    ),
    SPECIAL_TOKEN.key: Question(
        text='What is special about a special token like `[END]`?',
        options=('It comes from the text itself', 'It is not in the vocabulary', 'It has a fixed meaning for the model, marks things such as the end of a text, and the tokenizer never splits it into smaller pieces', 'It is a number'),
        correct=2,
    ),
    SUBWORD_TOKENIZATION.key: Question(
        text='With subword tokenization, the frequent word `playing` stays one token while the rare word `unplayable` is split into `un`, `play`, and `able`. What is the benefit?',
        options=('A vocabulary of a fixed size covers every text, also words never seen before', 'It uses no vocabulary', 'It makes texts shorter', 'It removes rare words'),
        correct=0,
    ),
    GENERATIVE_AI.key: Question(
        text='How does a generative model produce an answer?',
        options=('It looks the answer up in a database', 'It retrieves a stored document', 'It creates the content step by step, based on patterns learned from its training data', 'It sorts existing texts'),
        correct=2,
    ),
    PRETRAINED_MODEL.key: Question(
        text='What is the main benefit of using a pretrained model?',
        options=('It needs no inference', 'It has no parameters', 'It saves the cost of training, which is very high for large language models', 'It cannot be adapted'),
        correct=2,
    ),
    PRETRAINING.key: Question(
        text='What task is a language model trained on during pretraining?',
        options=('Classification', 'Playing games', 'Sorting', 'Next token prediction on a massive dataset of text'),
        correct=3,
    ),
    FINE_TUNING.key: Question(
        text='How does fine-tuning differ from pretraining?',
        options=('It continues pretraining on a smaller dataset of one specific task, changing the parameters only a little', 'It uses more data', 'It does not change parameters', 'It starts from scratch'),
        correct=0,
    ),
    INSTRUCTION_TUNING.key: Question(
        text='What dataset is used in instruction tuning?',
        options=('Unlabeled text', 'Images only', 'Game replays', 'Pairs of an instruction and a good answer to it'),
        correct=3,
    ),
    LORA.key: Question(
        text='How does LoRA fine-tune a pretrained model?',
        options=('It retrains all parameters', 'It quantizes the model', 'It leaves the pretrained parameters unchanged and trains only a small number of new parameters organized as pairs of small matrices', 'It distills the model'),
        correct=2,
    ),
    KNOWLEDGE_DISTILLATION.key: Question(
        text='In knowledge distillation, what is the student trained to do?',
        options=('Behave like a larger model, the teacher, often reproducing its whole distribution of probabilities', 'Ignore the teacher', 'Train the teacher', 'Use more memory'),
        correct=0,
    ),
    QUANTIZATION.key: Question(
        text='What does quantization do to a model?',
        options=('Increases precision', 'Adds parameters', 'Removes layers', 'Reduces the precision of the numbers in which parameters are stored, so the model needs less memory and runs faster with a small loss of quality'),
        correct=3,
    ),
    FOUNDATION_MODEL.key: Question(
        text='What characterizes a foundation model?',
        options=('It is built for one task', 'It cannot be fine-tuned', 'It is a large model trained on a massive and general set of training data that can be adapted to many different tasks', 'It has no parameters'),
        correct=2,
    ),
    MODALITY.key: Question(
        text='A photo and a written description of the photo give information about the same subject in two what?',
        options=('Modalities', 'Languages', 'Models', 'Tokens'),
        correct=0,
    ),
    MULTIMODAL_MODEL.key: Question(
        text='What can a multimodal language model do that a text-only model cannot?',
        options=('Run faster', 'Process more than one kind of input or output, such as describing an image in words', 'Use less memory', 'Skip training'),
        correct=1,
    ),
    OPEN_WEIGHT_MODEL.key: Question(
        text='What is published for an open-weight model, and what usually is not?',
        options=('Training data is published, weights are not', 'Everything is published', 'The parameters (weights) are published; the training data and training details usually are not', 'Nothing is published'),
        correct=2,
    ),
    MAX_TOKENS.key: Question(
        text='Max tokens is set to 20 and the story is not finished. What happens?',
        options=('Generation continues', 'The model restarts', 'The limit is ignored', 'Generation stops when the limit is reached, even mid-sentence'),
        correct=3,
    ),
    CHAIN_OF_THOUGHT.key: Question(
        text='Why does chain-of-thought often lead to more correct answers?',
        options=('The intermediate steps let the model use additional tokens on the problem before stating the final answer', 'It uses fewer tokens', 'It changes the weights', 'It removes the prompt'),
        correct=0,
    ),
    REASONING_MODEL.key: Question(
        text='What is the trade-off of a reasoning model?',
        options=('Better results but slower and more expensive requests, because it produces a long chain-of-thought before the final answer', 'Faster but worse', 'Cheaper but no answers', 'No trade-off'),
        correct=0,
    ),
    IN_CONTEXT_LEARNING.key: Question(
        text='What distinguishes in-context learning from training?',
        options=("It changes the model's parameters", 'It requires a new dataset', 'The model learns a new task from examples in its prompt without any change of its parameters', 'It uses rewards'),
        correct=2,
    ),
    PROMPT_CHAINING.key: Question(
        text='In prompt chaining, what becomes part of the prompt of the next step?',
        options=("The model's weights", 'A new dataset', 'The completion of one step', 'The system prompt only'),
        correct=2,
    ),
    STRUCTURED_OUTPUT.key: Question(
        text='Why is structured output needed?',
        options=('To make text prettier', 'To shorten the prompt', 'To avoid tokens', 'So a program can read the completion directly, for example JSON or a table with fixed columns, and parse the data out of it'),
        correct=3,
    ),
    TOOL.key: Question(
        text='Who executes a tool in tool-based systems?',
        options=('The program that runs the model; the model only decides that the tool should be used and with which values', 'The language model itself', 'The user manually', 'No one'),
        correct=0,
    ),
    TOOL_CALLING.key: Question(
        text='What does the model do after a tool result is given back to it?',
        options=('It stops forever', 'It deletes the context', 'It retrains', 'It continues with the result'),
        correct=3,
    ),
    CONTEXT_ENGINEERING.key: Question(
        text='Why must content be selected and shortened in context engineering?',
        options= ('Because the context window is limited, so the model should get exactly the information it needs and nothing more', 'Because tokens are free', 'Because models dislike text', 'Because prompts are encrypted'),
        correct=0,
    ),
    AGENT.key: Question(
        text='How does an agent differ from a single completion?',
        options=('It works in a loop: the model decides step by step what to do next through tool calling, and the sequence of actions is not fixed by the programmer', 'It uses no tools', 'It has no goal', 'It is faster'),
        correct=0,
    ),
    REINFORCEMENT_LEARNING.key: Question(
        text='How does a reinforcement learning agent learn?',
        options=('From labeled examples', 'From a teacher model', 'By trial and error: it takes an action, observes the new situation, and receives a reward, learning to choose actions with the highest total reward', 'By memorizing data'),
        correct=2,
    ),
    REINFORCEMENT_LEARNING_FROM_HUMAN_FEEDBACK.key: Question(
        text='Where does the reward come from in RLHF?',
        options=('A game engine', 'The model itself', 'Random numbers', 'Human judgments: people compare pairs of completions and say which is better, training a reward model'),
        correct=3,
    ),
    AGENT_LOOP.key: Question(
        text='In the agent loop, what happens after the program executes an action?',
        options=('The loop ends', 'The model is retrained', 'The result is added to the context and the model is called again with the longer context', 'The tools are deleted'),
        correct=2,
    ),
    PLANNING.key: Question(
        text="When can an agent's plan be changed?",
        options=('Never', 'Only by the user', 'After every action, when the agent sees the result of the previous step', 'Only during training'),
        correct=2,
    ),
    AGENT_MEMORY.key: Question(
        text='Why is agent memory kept outside the model, in a file or database?',
        options=('Because the context window is limited and the model keeps no state between requests', 'Because files are faster', 'Because models cannot read', 'Because databases are cheaper'),
        correct=0,
    ),
    MULTI_AGENT_SYSTEM.key: Question(
        text='What is a benefit of splitting a task between several agents?',
        options=('It uses more memory', 'It removes the need for tools', 'It avoids results', 'It keeps the context window of each agent small and separates responsibilities'),
        correct=3,
    ),
    ORCHESTRATION.key: Question(
        text='What does orchestration decide?',
        options=("The model's weights", 'The vocabulary', 'The hardware', 'Which agent or tool is called, with which input, in which order, and what happens with the result'),
        correct=3,
    ),
    HUMAN_IN_THE_LOOP.key: Question(
        text='When does an agent stop for human approval in a human-in-the-loop design?',
        options=('Before an action that is risky or hard to undo, such as a payment or sending an email', 'After every token', 'Never', 'Only at the start'),
        correct=0,
    ),
    MODEL_CONTEXT_PROTOCOL.key: Question(
        text="What is the benefit of MCP's standard format?",
        options=('It makes models smaller', 'It removes latency', 'A program that provides a tool has to be written only once, and every application supporting MCP can use it', 'It trains models'),
        correct=2,
    ),
    MODEL_PROVIDER.key: Question(
        text='Who runs the inference when an application uses a model provider?',
        options=('The application itself', 'The user', 'The provider, on its own hardware; the application sends a prompt to the API and receives the completion', 'No one'),
        correct=2,
    ),
    LATENCY.key: Question(
        text='What is latency for a language model request?',
        options=('The number of tokens', 'The cost in dollars', 'The time from sending the prompt to receiving the complete completion', 'The model size'),
        correct=2,
    ),
    TIME_TO_FIRST_TOKEN.key: Question(
        text='How is time to first token measured?',
        options=('With streaming, which delivers tokens one by one', 'With a stopwatch only', 'By counting tokens', 'By weighing the server'),
        correct=0,
    ),
    THROUGHPUT.key: Question(
        text='A server handling one request at a time produces 500 tokens per second; handling 20 requests at once it produces 2,000. What trade-off does this illustrate?',
        options=('Higher throughput comes with higher latency for each single request', 'Higher throughput reduces latency', 'There is no trade-off', 'Latency is unrelated'),
        correct=0,
    ),
    TOKEN_BUDGET.key: Question(
        text='What is a token budget?',
        options=('A price list', 'A limit on the number of tokens a request, conversation, or agent may use, divided between parts of the context', 'A model size', 'A time limit'),
        correct=1,
    ),
    PROMPT_CACHING.key: Question(
        text='When does prompt caching work?',
        options=('Always', 'Only for short prompts', 'Only for images', 'Only when the beginning of the prompt is exactly the same in every request'),
        correct=3,
    ),
    KV_CACHE.key: Question(
        text='What does the KV cache store?',
        options=("The model's weights", 'The vocabulary', 'The key and value intermediate results of attention for every token of the context, so they are not recomputed for each new token', 'The prompts'),
        correct=2,
    ),
    RATE_LIMIT.key: Question(
        text='What happens when an application goes over a rate limit?',
        options=('It receives an error for the requests above the limit and has to wait and repeat them later', 'Nothing', 'The provider adds capacity instantly', 'The account is deleted'),
        correct=0,
    ),
    TEXT_EMBEDDING.key: Question(
        text='The sentences `How do I reset my password?` and `I forgot my login credentials` share only the word `I`, yet their text embeddings are close. Why?',
        options=('They have the same length', 'They rhyme', 'They have a similar meaning, and the model was trained so that texts with similar meaning get close vectors', 'It is a coincidence'),
        correct=2,
    ),
    COSINE_SIMILARITY.key: Question(
        text='What is the cosine similarity of two vectors that point in opposite directions?',
        options=('1', '0', '-1', '2'),
        correct=2,
    ),
    NEAREST_NEIGHBOR_SEARCH.key: Question(
        text='Why are approximate variants of nearest neighbor search used?',
        options=('Exact search is slow for large collections because it compares the query with every vector', 'Exact search is impossible', 'Approximate search is always exact', 'Vectors cannot be compared'),
        correct=0,
    ),
    SEMANTIC_SEARCH.key: Question(
        text='What does semantic search find that exact-word search would miss?',
        options=('Nothing', 'Only exact matches', 'Only images', 'Content written with other words than the query but with similar meaning'),
        correct=3,
    ),
    HYBRID_SEARCH.key: Question(
        text='What does hybrid search combine?',
        options=('Two semantic searches', 'Two databases', 'A search by exact words with a semantic search, merging the results into one list', 'Search and sorting only'),
        correct=2,
    ),
    VECTOR_DATABASE.key: Question(
        text='What is a vector database built for?',
        options=('Nearest neighbor search: finding the closest vectors without comparing the query with every stored vector', 'Sorting numbers', 'Storing text only', 'Training models'),
        correct=0,
    ),
    CHUNKING.key: Question(
        text='Why is chunking needed before storing text embeddings?',
        options=('Because a text embedding represents a short text better than a long one, and a text has to fit in the context window', 'Because long texts are illegal', 'Because embeddings are free', 'Because models dislike documents'),
        correct=0,
    ),
    KNOWLEDGE_BASE.key: Question(
        text='How is a knowledge base for a language model system usually prepared?',
        options=('By hand only', 'By training a new model', 'With chunking: chunks are turned into text embeddings and stored in a vector database', 'By deleting documents'),
        correct=2,
    ),
    CONTEXT_RETRIEVAL.key: Question(
        text='What is the result of context retrieval?',
        options=('A new model', 'A longer context window', 'A list of pieces relevant to the query, usually ranked by relevance, of which only the first few are used', 'A trained judge'),
        correct=2,
    ),
    RERANKING.key: Question(
        text='What does the reranker do?',
        options=('It retrieves more candidates', 'It deletes results', 'It trains the model', 'It reads each candidate together with the query and reorders the results so the most relevant come first'),
        correct=3,
    ),
    RETRIEVAL_AUGMENTED_GENERATION.key: Question(
        text='How does RAG change what a model answers based on?',
        options=('It answers only from training data', 'It removes the prompt', 'It uses no context', 'Relevant information is first found with context retrieval and given to the model in the prompt, so it answers based on retrieved information and not only on what it learned during training'),
        correct=3,
    ),
    GROUNDING.key: Question(
        text='When is a completion grounded?',
        options=('When every statement in it can be found in the information given to the model in its context', 'When it is long', 'When it is creative', 'When it uses many tokens'),
        correct=0,
    ),
    PROMPT_INJECTION.key: Question(
        text='Why can an instruction hidden in a document override the system prompt?',
        options=('Because documents are trusted', 'Because system prompts are short', 'Because the model sees instructions and data as one context', 'Because models cannot read'),
        correct=2,
    ),
    JAILBREAK.key: Question(
        text='How does a jailbreak differ from prompt injection?',
        options=('There is no difference', 'A jailbreak uses tools', 'A jailbreak is usually used by the user of the model directly, while prompt injection hides instructions in data', 'Prompt injection is legal'),
        correct=2,
    ),
    GUARDRAILS.key: Question(
        text='What are guardrails?',
        options=('Model weights', 'New tools', 'Datasets', 'Rules and checks an application puts around a language model to keep its input and output within what is allowed'),
        correct=3,
    ),
    RED_TEAMING.key: Question(
        text='What is red teaming?',
        options=('Testing a system by trying to break it on purpose, in the way an attacker would', 'Painting servers red', 'Hiring new developers', 'Writing documentation'),
        correct=0,
    ),
    EVALUATION.key: Question(
        text='How is the result of an evaluation expressed?',
        options=('With tokens', 'With metrics, such as the percentage of correct answers', 'With latency', 'With weights'),
        correct=1,
    ),
    EVAL_DATASET.key: Question(
        text='Why is each input of an eval dataset fixed?',
        options=('To save memory', 'To make it shorter', 'So that every run of the evaluation uses the same cases and results of different runs can be compared', 'To hide it'),
        correct=2,
    ),
    BENCHMARK.key: Question(
        text='What does a high benchmark score guarantee?',
        options=('Everything', 'General intelligence', 'Nothing beyond performance on its own tasks', 'Perfect accuracy'),
        correct=2,
    ),
    HUMAN_EVALUATION.key: Question(
        text='What is a disadvantage of human evaluation?',
        options=('It is fast and cheap', 'It cannot judge style', 'It uses no criteria', 'It is slow and expensive, and judgments of different people do not always agree'),
        correct=3,
    ),
    LLM_AS_A_JUDGE.key: Question(
        text='What is an advantage of LLM-as-a-judge over human evaluation?',
        options=('It is slower', 'It needs more people', 'It is faster and cheaper, and it can run after every change', 'It cannot return scores'),
        correct=2,
    ),
    TRACING.key: Question(
        text='What does a trace show?',
        options=("The full path of a request through all of its steps and model calls: each prompt, completion, tool call, token count, latency, and cost", 'Only the final answer', 'Only the cost', "The model's weights"),
        correct=0,
    ),
}
