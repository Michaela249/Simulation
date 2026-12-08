# Try it out: Text Your Friend Markov — the 100% interpretable next-token generator
Source: Anthropic Academy — AI Capabilities and Limitations (Coursera), Module 2 "Next Token Prediction", interactive "Try it out", https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/IYbol/try-it-out
License: Copyright 2026 Anthropic. Released under CC BY-NC-SA 4.0.
Note: interactive demo; this file holds its explanatory text (the clickable parts are described in brackets).

## Send a Text
Long ago, my friends and I would play this game where you'd grab your phone and craft a message to a friend using only the recommended next words. Maybe you did this too. Here's a simulator that was "trained" on a bit of content. Have a play!

[Demo: a phone keyboard suggests next words, e.g. after "i think" it offers "we", "the", "that".]

We talked about this as if it were a "Me-bot". We knew it was recommending words based on our individual usage patterns, and we could see our voices in our personalized recommendations. At the time, we were happy to dismiss it as tech magic. I don't think we realized how simple the algorithm might be.

## "Training" Your Model
Let's train on a handful of messages. All we need to do is tally the connections between words. Let's do this one message at a time.
1. "i think we should probably ship it"
2. "i think that sounds good"
3. "i think we should probably wait"
4. "we should check with the team"
5. "that sounds good to me"

## The Transition Matrix
This finished map of connections between words is called a frequency table. Normalize each row and you get a probability distribution of what comes next.

The act of picking a next word based on what you have so far is called sampling. We use that same term for this process with modern language models like Claude.

## Do Some Sampling
Using the same matrix based on 5 texts, have a more informed play at the game; the probabilities are shown. The highlighted row is your current context (for example, after "i" the next word is "think" 100% of the time). Pick a word from the available choices to continue.

## Scale it up
Five messages gave us a tiny matrix and a handful of predictions. What happens with more data? [Demo: add 1, 10, 50 or all 222 messages. With 5 messages: 17 unique words, 13 contexts, 24 transitions, max 2 options. After "probably": ship 50%, wait 50%.]

## The knobs
When you were sampling, you could see probabilities, but you also used your instincts about which words "felt right." If you had to write code to make those choices instead of using your gut, what encoded rule do you think would create the best result?
- Always pick the highest-probability word
- Pick semi-randomly, according to probabilities
- Pick according to probabilities, but also boost the most likely choices
- Ignore anything below a certain probability threshold
- Only consider the top N options
- "Goblin mode" — ignore the probabilities and pick something random

## The bridge
The sampling strategies you just used are more or less the same sampling constraints that developers pass to Claude. For LLMs, a few things differ:

| Step | Markov chain | LLM |
|---|---|---|
| 1. Read context | last word only (e.g. "think") | the entire conversation so far |
| 2. Compute distribution | look up one row in a table | forward pass through billions of parameters — attention, embeddings, feedforward layers, residual connections, layer norms |
| 3. Sample next token | e.g. we 32%, the 16%, i 11% | same process |

The Markov table lookup is a really simple and explainable operation. A forward pass through a neural network is quite a bit more complex. But in either case, the output is the same: a probability distribution of likely next words or tokens.

While sampling is the same, training is radically different. The exponential wall from before (vocabulary^N rows) doesn't apply. LLMs trade the explainability of simply tallying words for far more context and far greater capabilities.

## 100-year-old Tech
Markov published this idea in 1906. A century later in 2010, n-gram models like this were powering next-word prediction on your phone (SwiftKey, then Apple's QuickType). Around 2015, neural networks — first RNNs, then transformers in 2017 — began to replace the table lookup approach with a learned function, and the rest is what we're working on now.
