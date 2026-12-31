"""Index of the definitions in the "LLM-based systems" group.

The definitions are listed from the most basic to the most advanced, so that every definition only references
definitions that appear before it. This index defines the group and its order.
"""

from definit.definition.definition import Definition

from definit_db.data.field.computer_science.agent import AGENT
from definit_db.data.field.computer_science.agent_loop import AGENT_LOOP
from definit_db.data.field.computer_science.agent_memory import AGENT_MEMORY
from definit_db.data.field.computer_science.artificial_intelligence import ARTIFICIAL_INTELLIGENCE
from definit_db.data.field.computer_science.attention import ATTENTION
from definit_db.data.field.computer_science.benchmark import BENCHMARK
from definit_db.data.field.computer_science.bias import BIAS
from definit_db.data.field.computer_science.chain_of_thought import CHAIN_OF_THOUGHT
from definit_db.data.field.computer_science.chunking import CHUNKING
from definit_db.data.field.computer_science.completion import COMPLETION
from definit_db.data.field.computer_science.context import CONTEXT
from definit_db.data.field.computer_science.context_engineering import CONTEXT_ENGINEERING
from definit_db.data.field.computer_science.context_retrieval import CONTEXT_RETRIEVAL
from definit_db.data.field.computer_science.context_window import CONTEXT_WINDOW
from definit_db.data.field.computer_science.conversation_history import CONVERSATION_HISTORY
from definit_db.data.field.computer_science.cosine_similarity import COSINE_SIMILARITY
from definit_db.data.field.computer_science.decoding import DECODING
from definit_db.data.field.computer_science.deep_learning import DEEP_LEARNING
from definit_db.data.field.computer_science.embedding import EMBEDDING
from definit_db.data.field.computer_science.eval_dataset import EVAL_DATASET
from definit_db.data.field.computer_science.evaluation import EVALUATION
from definit_db.data.field.computer_science.few_shot_prompting import FEW_SHOT_PROMPTING
from definit_db.data.field.computer_science.fine_tuning import FINE_TUNING
from definit_db.data.field.computer_science.foundation_model import FOUNDATION_MODEL
from definit_db.data.field.computer_science.generative_ai import GENERATIVE_AI
from definit_db.data.field.computer_science.greedy_decoding import GREEDY_DECODING
from definit_db.data.field.computer_science.grounding import GROUNDING
from definit_db.data.field.computer_science.guardrails import GUARDRAILS
from definit_db.data.field.computer_science.hallucination import HALLUCINATION
from definit_db.data.field.computer_science.human_evaluation import HUMAN_EVALUATION
from definit_db.data.field.computer_science.human_in_the_loop import HUMAN_IN_THE_LOOP
from definit_db.data.field.computer_science.hybrid_search import HYBRID_SEARCH
from definit_db.data.field.computer_science.in_context_learning import IN_CONTEXT_LEARNING
from definit_db.data.field.computer_science.inference import INFERENCE
from definit_db.data.field.computer_science.instruction_tuning import INSTRUCTION_TUNING
from definit_db.data.field.computer_science.jailbreak import JAILBREAK
from definit_db.data.field.computer_science.knowledge_base import KNOWLEDGE_BASE
from definit_db.data.field.computer_science.knowledge_distillation import KNOWLEDGE_DISTILLATION
from definit_db.data.field.computer_science.kv_cache import KV_CACHE
from definit_db.data.field.computer_science.language_model import LANGUAGE_MODEL
from definit_db.data.field.computer_science.large_language_model import LARGE_LANGUAGE_MODEL
from definit_db.data.field.computer_science.latency import LATENCY
from definit_db.data.field.computer_science.llm_as_a_judge import LLM_AS_A_JUDGE
from definit_db.data.field.computer_science.logit import LOGIT
from definit_db.data.field.computer_science.lora import LORA
from definit_db.data.field.computer_science.loss_function import LOSS_FUNCTION
from definit_db.data.field.computer_science.machine_learning import MACHINE_LEARNING
from definit_db.data.field.computer_science.machine_learning_model import MACHINE_LEARNING_MODEL
from definit_db.data.field.computer_science.max_tokens import MAX_TOKENS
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
from definit_db.data.field.computer_science.open_weight_model import OPEN_WEIGHT_MODEL
from definit_db.data.field.computer_science.orchestration import ORCHESTRATION
from definit_db.data.field.computer_science.overfitting import OVERFITTING
from definit_db.data.field.computer_science.planning import PLANNING
from definit_db.data.field.computer_science.pretrained_model import PRETRAINED_MODEL
from definit_db.data.field.computer_science.pretraining import PRETRAINING
from definit_db.data.field.computer_science.prompt import PROMPT
from definit_db.data.field.computer_science.prompt_caching import PROMPT_CACHING
from definit_db.data.field.computer_science.prompt_chaining import PROMPT_CHAINING
from definit_db.data.field.computer_science.prompt_engineering import PROMPT_ENGINEERING
from definit_db.data.field.computer_science.prompt_injection import PROMPT_INJECTION
from definit_db.data.field.computer_science.prompt_template import PROMPT_TEMPLATE
from definit_db.data.field.computer_science.quantization import QUANTIZATION
from definit_db.data.field.computer_science.rate_limit import RATE_LIMIT
from definit_db.data.field.computer_science.reasoning_model import REASONING_MODEL
from definit_db.data.field.computer_science.red_teaming import RED_TEAMING
from definit_db.data.field.computer_science.reinforcement_learning import REINFORCEMENT_LEARNING
from definit_db.data.field.computer_science.reinforcement_learning_from_human_feedback import (
    REINFORCEMENT_LEARNING_FROM_HUMAN_FEEDBACK,
)
from definit_db.data.field.computer_science.reranking import RERANKING
from definit_db.data.field.computer_science.retrieval_augmented_generation import RETRIEVAL_AUGMENTED_GENERATION
from definit_db.data.field.computer_science.reward import REWARD
from definit_db.data.field.computer_science.role import ROLE
from definit_db.data.field.computer_science.sampling import SAMPLING
from definit_db.data.field.computer_science.semantic_search import SEMANTIC_SEARCH
from definit_db.data.field.computer_science.softmax import SOFTMAX
from definit_db.data.field.computer_science.special_token import SPECIAL_TOKEN
from definit_db.data.field.computer_science.stop_sequence import STOP_SEQUENCE
from definit_db.data.field.computer_science.streaming import STREAMING
from definit_db.data.field.computer_science.structured_output import STRUCTURED_OUTPUT
from definit_db.data.field.computer_science.subword_tokenization import SUBWORD_TOKENIZATION
from definit_db.data.field.computer_science.supervised_learning import SUPERVISED_LEARNING
from definit_db.data.field.computer_science.system_prompt import SYSTEM_PROMPT
from definit_db.data.field.computer_science.temperature import TEMPERATURE
from definit_db.data.field.computer_science.text_embedding import TEXT_EMBEDDING
from definit_db.data.field.computer_science.text_generation import TEXT_GENERATION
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
from definit_db.data.field.computer_science.underfitting import UNDERFITTING
from definit_db.data.field.computer_science.unsupervised_learning import UNSUPERVISED_LEARNING
from definit_db.data.field.computer_science.vector_database import VECTOR_DATABASE
from definit_db.data.field.computer_science.vocabulary import VOCABULARY
from definit_db.data.field.computer_science.zero_shot_prompting import ZERO_SHOT_PROMPTING

artificial_intelligence_index: list[Definition] = [
    ARTIFICIAL_INTELLIGENCE,
    MACHINE_LEARNING,
    MACHINE_LEARNING_MODEL,
    LOSS_FUNCTION,
    TRAINING,
    MODEL_PARAMETER,
    INFERENCE,
    NEURAL_NETWORK_LAYER,
    NEURAL_NETWORK,
    NEURAL_NETWORK_ARCHITECTURE,
    DEEP_LEARNING,
    TOKEN,
    TOKENIZATION,
    VOCABULARY,
    TOKENIZER,
    EMBEDDING,
    CONTEXT,
    CONTEXT_WINDOW,
    ATTENTION,
    TRANSFORMER,
    LANGUAGE_MODEL,
    LARGE_LANGUAGE_MODEL,
    LOGIT,
    SOFTMAX,
    NEXT_TOKEN_PREDICTION,
    DECODING,
    GREEDY_DECODING,
    SAMPLING,
    TEMPERATURE,
    TOP_K_SAMPLING,
    TOP_P_SAMPLING,
    TEXT_GENERATION,
    PROMPT,
    COMPLETION,
    STOP_SEQUENCE,
    STREAMING,
    HALLUCINATION,
    MESSAGE,
    ROLE,
    SYSTEM_PROMPT,
    CONVERSATION_HISTORY,
    PROMPT_TEMPLATE,
    ZERO_SHOT_PROMPTING,
    FEW_SHOT_PROMPTING,
    PROMPT_ENGINEERING,
    SUPERVISED_LEARNING,
    UNSUPERVISED_LEARNING,
    REWARD,
    REINFORCEMENT_LEARNING,
    BIAS,
    TRAINING_DATA,
    NOISE_IN_DATA,
    UNDERFITTING,
    OVERFITTING,
    SPECIAL_TOKEN,
    SUBWORD_TOKENIZATION,
    GENERATIVE_AI,
    PRETRAINING,
    FINE_TUNING,
    PRETRAINED_MODEL,
    INSTRUCTION_TUNING,
    REINFORCEMENT_LEARNING_FROM_HUMAN_FEEDBACK,
    LORA,
    KNOWLEDGE_DISTILLATION,
    QUANTIZATION,
    FOUNDATION_MODEL,
    MODALITY,
    MULTIMODAL_MODEL,
    OPEN_WEIGHT_MODEL,
    MAX_TOKENS,
    CHAIN_OF_THOUGHT,
    REASONING_MODEL,
    IN_CONTEXT_LEARNING,
    PROMPT_CHAINING,
    STRUCTURED_OUTPUT,
    TOOL,
    TOOL_CALLING,
    CONTEXT_ENGINEERING,
    AGENT,
    AGENT_LOOP,
    PLANNING,
    AGENT_MEMORY,
    MULTI_AGENT_SYSTEM,
    ORCHESTRATION,
    HUMAN_IN_THE_LOOP,
    MODEL_CONTEXT_PROTOCOL,
    MODEL_PROVIDER,
    LATENCY,
    TIME_TO_FIRST_TOKEN,
    THROUGHPUT,
    TOKEN_BUDGET,
    PROMPT_CACHING,
    KV_CACHE,
    RATE_LIMIT,
    TEXT_EMBEDDING,
    COSINE_SIMILARITY,
    NEAREST_NEIGHBOR_SEARCH,
    SEMANTIC_SEARCH,
    HYBRID_SEARCH,
    VECTOR_DATABASE,
    CHUNKING,
    KNOWLEDGE_BASE,
    CONTEXT_RETRIEVAL,
    RERANKING,
    RETRIEVAL_AUGMENTED_GENERATION,
    GROUNDING,
    PROMPT_INJECTION,
    JAILBREAK,
    GUARDRAILS,
    RED_TEAMING,
    EVALUATION,
    EVAL_DATASET,
    BENCHMARK,
    HUMAN_EVALUATION,
    LLM_AS_A_JUDGE,
    TRACING,
]
