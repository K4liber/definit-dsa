# LLM-based Systems Definitions Index

Tracks the definitions of the "LLM-based systems" definition group. Each line is
`- [ ] <definition_name>`, where the checkbox indicates whether the definition has already
been created. The list is grouped by topic, roughly from the most basic to the most
advanced, and sorted alphabetically inside each group.

The definitions live in the `artificial_intelligence` category of the `computer_science`
field (`src/definit_db/data/field/computer_science/definitions/artificial_intelligence/`).
Each new definition has to be added to the `index.py` of that category, which is also the
content of the group (`src/definit_db/data/group.py`), and the definition counts in
`test/test_index.py` and `test/test_group.py` have to be updated.

Progress: 42 of 109 definitions created.

## Machine learning foundations

- [x] artificial intelligence
- [x] deep learning
- [x] inference
- [x] machine learning
- [x] machine learning model
- [x] model parameter
- [x] neural network
- [x] training
- [ ] overfitting
- [ ] reinforcement learning
- [ ] supervised learning
- [ ] training data
- [ ] unsupervised learning

## Language models and tokens

- [x] attention
- [x] context
- [x] context window
- [x] embedding
- [ ] foundation model
- [ ] generative AI
- [x] large language model
- [x] language model
- [ ] multimodal model
- [ ] open-weight model
- [ ] special token
- [ ] subword tokenization
- [x] token
- [x] tokenization
- [x] tokenizer
- [x] transformer
- [x] vocabulary

## Text generation

- [ ] chain-of-thought
- [x] completion
- [x] decoding
- [x] greedy decoding
- [x] hallucination
- [x] logit
- [ ] max tokens
- [x] next-token prediction
- [ ] reasoning model
- [x] sampling
- [x] softmax
- [x] stop sequence
- [x] streaming
- [x] temperature
- [x] text generation
- [x] top-k sampling
- [x] top-p sampling

## Prompting

- [ ] context engineering
- [x] conversation history
- [x] few-shot prompting
- [ ] in-context learning
- [x] message
- [x] prompt
- [ ] prompt chaining
- [x] prompt engineering
- [x] prompt template
- [x] role
- [ ] structured output
- [x] system prompt
- [x] zero-shot prompting

## Adapting models

- [ ] fine-tuning
- [ ] instruction tuning
- [ ] knowledge distillation
- [ ] LoRA
- [ ] pretraining
- [ ] pretrained model
- [ ] quantization
- [ ] reinforcement learning from human feedback

## Retrieval and RAG

- [ ] chunking
- [ ] cosine similarity
- [ ] grounding
- [ ] hybrid search
- [ ] knowledge base
- [ ] nearest neighbor search
- [ ] reranking
- [ ] retrieval
- [ ] retrieval-augmented generation
- [ ] semantic search
- [ ] text embedding
- [ ] vector database

## Agents and tool use

- [ ] agent
- [ ] agent loop
- [ ] agent memory
- [ ] human-in-the-loop
- [ ] Model Context Protocol
- [ ] multi-agent system
- [ ] orchestration
- [ ] planning
- [ ] tool
- [ ] tool calling

## Running in production

- [ ] KV cache
- [ ] latency
- [ ] model provider
- [ ] prompt caching
- [ ] rate limit
- [ ] throughput
- [ ] time to first token
- [ ] token budget

## Safety and reliability

- [ ] guardrails
- [ ] jailbreak
- [ ] prompt injection
- [ ] red teaming

## Evaluation

- [ ] benchmark
- [ ] eval dataset
- [ ] evaluation
- [ ] human evaluation
- [ ] LLM-as-a-judge
- [ ] tracing
