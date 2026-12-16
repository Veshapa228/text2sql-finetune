# Concepts: what you need to know (Day 2 reading)

Short versions. For more depth, the [Hugging Face LLM course](https://huggingface.co/learn/llm-course)
chapters 1–3 and 11 are excellent and free.

## The model
- **LLM (large language model):** predicts the next *token* given previous tokens. Everything (chatting, writing SQL) is repeated next-token prediction.
- **Token:** a chunk of text (~¾ of a word). `SELECT COUNT(*)` is a few tokens.
- **Parameters / weights:** the numbers inside the model. "1.5B" = 1.5 billion of them.
- **Instruct model:** a base model already trained to follow instructions in a chat format. We start from one.
- **Chat template:** the exact text format a model expects for conversations
  (Qwen uses `<|im_start|>user ... <|im_end|>`). `tokenizer.apply_chat_template` builds it for you.

## Fine-tuning
- **Fine-tuning:** continuing to train a pre-trained model on your own examples so it gets better at *your* task.
- **SFT (supervised fine-tuning):** training on input → desired-output pairs. That's what we do.
- **LoRA:** instead of changing all 1.5B weights, freeze them and train small extra matrices (~1% of the size).
  Much faster, much less memory, and the result is a small "adapter" file (~70 MB).
- **QLoRA:** LoRA on top of a model compressed to **4-bit** precision. Lets bigger models fit on small GPUs.
- **Rank (`r`):** the size of the LoRA matrices. 8–64 is typical; higher = more capacity.

## Training
- **Loss:** a number measuring how wrong the model's predictions are on training examples. Should go **down**.
- **Learning rate:** how big each update step is. Too high → unstable / loss spikes. Too low → learns slowly.
- **Batch size:** how many examples per update step.
- **Step:** one update. **Epoch:** one full pass through the training data.
- **Overfitting:** the model memorizes training examples instead of learning the pattern. Training loss keeps
  falling but test accuracy stops improving or gets worse. This is why we **always** evaluate on held-out data.
- **Checkpoint:** a saved snapshot of training progress, so you can resume after a crash.

## Evaluation
- **Baseline:** the score *before* fine-tuning. Without it, your after-score means nothing.
- **Held-out / test set:** examples the model never trained on. Never train on them, never change them.
- **Greedy decoding:** always pick the most likely next token, so outputs are reproducible.
- **valid SQL / exact match:** our two metrics. See `text2sql/eval.py`.

## Questions to be able to answer in an interview
1. Why LoRA instead of full fine-tuning?
2. Why does the loss only count the SQL answer, not the prompt?
3. How do you know the model didn't just memorize the test set?
4. What's a weakness of exact-match accuracy? (Two different queries can both be correct.)
5. What did fine-tuning fix, and what's still wrong? (from your error analysis)
