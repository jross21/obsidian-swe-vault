---
title: "Fine-tuning"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Fine-tuning

> [!abstract] In a nutshell
> Further training an already-trained model on your own data so it specializes for a specific task.

## What it is
Fine-tuning takes a model that has already learned a lot from a huge general dataset (a **pretrained** model) and trains it a bit more on a smaller, focused dataset of your own. The pretrained model already understands the broad strokes — grammar, common shapes, general patterns — and fine-tuning gently adjusts its existing weights to make it good at *your* particular job.

This is a form of **transfer learning**: you reuse knowledge the model already has rather than starting from a blank slate. Because you're not training from scratch, fine-tuning needs far less data, time, and computing power than building a model from nothing.

Think of hiring someone who already speaks fluent English and is a strong general writer, then giving them a week of training in your company's legal style and terminology. You're not teaching them English — they have that. You're specializing existing skill. Fine-tuning does the same to a model.

> [!tip] Why it matters
> - **Cheap and fast versus from-scratch.** You stand on the shoulders of a model that cost millions to pretrain.
> - **Works with little data.** A few hundred or thousand good examples can meaningfully specialize a model.
> - **Customization.** Adapt a general language model to your domain's jargon, tone, or a niche classification task.

## Example
Conceptually, fine-tuning continues training from saved weights instead of random ones:

```python
model = load_pretrained("base-language-model")   # already knows a lot

# keep training, but on YOUR small, task-specific dataset
model.train(
    data=company_support_tickets,
    learning_rate=1e-5,   # small, so existing knowledge isn't wiped out
    epochs=3,
)
# result: a model fluent in your support domain
```

The tiny learning rate is deliberate — big steps would erase what the model already knows.

## Diagram
```mermaid
flowchart LR
    A[Large general dataset] --> B[Pretrained model]
    B --> C[Continue training on small task data]
    C --> D[Fine-tuned specialized model]
```

> [!warning] Common pitfalls
> - **Catastrophic forgetting.** Train too aggressively and the model overwrites its general knowledge, getting worse at everything else.
> - **Too little or low-quality data.** Fine-tuning amplifies your dataset's flaws; messy examples teach messy behavior.
> - **Overfitting.** With a small dataset it's easy to memorize the examples instead of learning the pattern.
> - **Reaching for it too soon.** Often a good prompt or [[Retrieval-augmented generation]] solves the problem without any training at all.

## Review
What does fine-tuning start from?::A pretrained model that has already learned from a large general dataset. #flashcard
Why use a small learning rate when fine-tuning?::To adapt the model without erasing the general knowledge it already has. #flashcard
What is catastrophic forgetting?::When over-aggressive fine-tuning overwrites a model's existing general abilities. #flashcard

## Related concepts
- [[Transformer]] — the architecture most fine-tuned models use.
- Model training — fine-tuning is a continuation of this process.
- [[Retrieval-augmented generation]] — an alternative way to add knowledge without retraining.
- [[Gradient descent]] — the optimizer that adjusts weights during fine-tuning.
- [[Machine learning]] — the field this technique belongs to.

> [!info]- Learn more
> - [What is Fine-Tuning? — IBM](https://www.ibm.com/think/topics/fine-tuning)
> - [Transfer learning and fine-tuning — TensorFlow Core](https://www.tensorflow.org/tutorials/images/transfer_learning)
> - [Transfer Learning vs Fine Tuning: When to Use Each — Label Your Data](https://labelyourdata.com/articles/llm-fine-tuning/transfer-learning-vs-fine-tuning)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
