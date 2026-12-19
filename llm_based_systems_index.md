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

Progress: 108 of 108 definitions created.

## Machine learning foundations

- [x] artificial intelligence
- [x] deep learning
- [x] inference
- [x] machine learning
- [x] machine learning model
- [x] model parameter
- [x] neural network
- [x] training
- [x] overfitting
- [x] reinforcement learning
- [x] supervised learning
- [x] training data
- [x] unsupervised learning

## Language models and tokens

- [x] attention
- [x] context
- [x] context window
- [x] embedding
- [x] foundation model
- [x] generative AI
- [x] large language model
- [x] language model
- [x] multimodal model
- [x] open-weight model
- [x] special token
- [x] subword tokenization
- [x] token
- [x] tokenization
- [x] tokenizer
- [x] transformer
- [x] vocabulary

## Text generation

- [x] chain-of-thought
- [x] completion
- [x] decoding
- [x] greedy decoding
- [x] hallucination
- [x] logit
- [x] max tokens
- [x] next-token prediction
- [x] reasoning model
- [x] sampling
- [x] softmax
- [x] stop sequence
- [x] streaming
- [x] temperature
- [x] text generation
- [x] top-k sampling
- [x] top-p sampling

## Prompting

- [x] context engineering
- [x] conversation history
- [x] few-shot prompting
- [x] in-context learning
- [x] message
- [x] prompt
- [x] prompt chaining
- [x] prompt engineering
- [x] prompt template
- [x] role
- [x] structured output
- [x] system prompt
- [x] zero-shot prompting

## Adapting models

- [x] fine-tuning
- [x] instruction tuning
- [x] knowledge distillation
- [x] LoRA
- [x] pretraining
- [x] pretrained model
- [x] quantization
- [x] reinforcement learning from human feedback

## Retrieval and RAG

- [x] chunking
- [x] cosine similarity
- [x] grounding
- [x] hybrid search
- [x] knowledge base
- [x] nearest neighbor search
- [x] reranking
- [x] retrieval
- [x] retrieval-augmented generation
- [x] semantic search
- [x] text embedding
- [x] vector database

## Agents and tool use

- [x] agent
- [x] agent loop
- [x] agent memory
- [x] human-in-the-loop
- [x] Model Context Protocol
- [x] multi-agent system
- [x] orchestration
- [x] planning
- [x] tool
- [x] tool calling

## Running in production

- [x] KV cache
- [x] latency
- [x] model provider
- [x] prompt caching
- [x] rate limit
- [x] throughput
- [x] time to first token
- [x] token budget

## Safety and reliability

- [x] guardrails
- [x] jailbreak
- [x] prompt injection
- [x] red teaming

## Evaluation

- [x] benchmark
- [x] eval dataset
- [x] evaluation
- [x] human evaluation
- [x] LLM-as-a-judge
- [x] tracing
