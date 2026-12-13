"""Index of the definitions in the `artificial_intelligence` category.

The definitions are listed from the most basic to the most advanced, so that every definition only references
definitions that appear before it. This index is the content of the "LLM-based systems" definition group.
"""

from definit.definition.definition import Definition

from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.artificial_intelligence import (
    ARTIFICIAL_INTELLIGENCE,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.deep_learning import (
    DEEP_LEARNING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.inference import INFERENCE
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning import (
    MACHINE_LEARNING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.machine_learning_model import (
    MACHINE_LEARNING_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.model_parameter import (
    MODEL_PARAMETER,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.neural_network import (
    NEURAL_NETWORK,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.fundamental.training import TRAINING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.decoding import DECODING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.greedy_decoding import (
    GREEDY_DECODING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.hallucination import (
    HALLUCINATION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.logit import LOGIT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.next_token_prediction import (
    NEXT_TOKEN_PREDICTION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.sampling import SAMPLING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.softmax import SOFTMAX
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.stop_sequence import (
    STOP_SEQUENCE,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.streaming import STREAMING
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.temperature import (
    TEMPERATURE,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.text_generation import (
    TEXT_GENERATION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.top_k_sampling import (
    TOP_K_SAMPLING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.generation.top_p_sampling import (
    TOP_P_SAMPLING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.attention import (
    ATTENTION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context import CONTEXT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.context_window import (
    CONTEXT_WINDOW,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.embedding import (
    EMBEDDING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.language_model import (
    LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.large_language_model import (
    LARGE_LANGUAGE_MODEL,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.token import TOKEN
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.tokenization import (
    TOKENIZATION,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.tokenizer import (
    TOKENIZER,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.transformer import (
    TRANSFORMER,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.language_model.vocabulary import (
    VOCABULARY,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.completion import COMPLETION
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.conversation_history import (
    CONVERSATION_HISTORY,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.few_shot_prompting import (
    FEW_SHOT_PROMPTING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.message import MESSAGE
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt import PROMPT
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt_engineering import (
    PROMPT_ENGINEERING,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.prompt_template import (
    PROMPT_TEMPLATE,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.role import ROLE
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.system_prompt import (
    SYSTEM_PROMPT,
)
from definit_db.data.field.computer_science.definitions.artificial_intelligence.prompting.zero_shot_prompting import (
    ZERO_SHOT_PROMPTING,
)

artificial_intelligence_index: list[Definition] = [
    ARTIFICIAL_INTELLIGENCE,
    MACHINE_LEARNING,
    MACHINE_LEARNING_MODEL,
    MODEL_PARAMETER,
    TRAINING,
    INFERENCE,
    NEURAL_NETWORK,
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
]
