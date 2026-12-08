# Try it out: Visualizing 1024D Space — how multidimensional "nearness" works
Source: Anthropic Academy — AI Capabilities and Limitations (Coursera), Module 3 "Knowledge", interactive "Try it out", https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/MJfsF/try-it-out
License: Copyright 2026 Anthropic. Released under CC BY-NC-SA 4.0.
Note: interactive demo; this file holds its explanatory text (the clickable parts are described in brackets).

## The Problem with Strings
Search "car" and you'll find every document containing the word "car." You won't find "automobile." Or "vehicle." Or "my Civic needs new brakes."

For decades, that was search, returning results based on string similarity rather than meaning. Google continuously made incremental improvements with engineering: synonym dictionaries mapped "car" to "automobile," stemming rules connected "running" to "run," and click-pattern mining surfaced that people who search "NYC apartments" want the same results as "Manhattan rentals." The connections between non-matching strings had to be mapped more or less by hand.

Embeddings challenged all of this with the idea that meaning could be a place. By converting text into coordinates, similar concepts end up near each other. This mapping of semantic space isn't manual, but rather emergent from training data.

## Encoding
Let's start with a simplified example. Imagine you were to score every document in a corpus of knowledge on two dimensions: how much it relates to dinosaurs, and how much it relates to roller coasters. Documents about similar topics would end up near each other.

[Demo: place three sources on a 2D graph (dinosaurs × roller coasters): a children's book about dinosaurs, the Velocicoaster web page, an entire encyclopedia.]

You've just mapped meaning in 2D space, plotting our collection of items based on what they're about.

## Retrieval
Now let's search this space. Plot a question on the same graph with the same axes. By mapping your question with the same logic you used to map sources, you can be sure that the nearest items will be the most relevant. A slider controls how many get retrieved (k).

[Demo question: "What's the best dinosaur-themed roller coaster?"]

That's similarity search in a nutshell. We plot the question and find the nearest k items. Instead of keyword matching or synonym tables, we use multi-dimensional proximity.

Two axes is a start. But two dimensions can only capture two concepts. The real world has more than two topics, so we need more dimensions.

## More Dimensions
What if we added a third axis? Let's use biology. The children's book scores high (species, habitats, diets). The encyclopedia covers some. The Velocicoaster page barely mentions it. Three dimensions, three coordinates per document. The Velocicoaster page is now (0.50, 0.90, 0.05) instead of (0.50, 0.90).

Now try to picture a fourth axis. We can't, but that doesn't matter. Each new dimension just adds another coordinate to each point and another squared term to the distance formula. The spatial representation stops working at 4D, but the math keeps working.

Real embedding models use around a thousand dimensions. Each document and each query becomes a point in that thousand-dimensional space. "Find the nearest documents" still means the same thing it meant on the 2D graph. It's just a longer distance calculation.

## Unlabeled Axes
We chose the axes: dinosaurs, roller coasters, biology. But who determines which 1,024 topics make it into a real embedding model? No one decides. The meaning of each axis is emergent (it just shows up in training), and more of a black box. You can't look at dimension 847 and say "that's the dinosaur axis." The dimensions don't correspond to anything a human could name.

This makes the space harder to reason about. We can't interrogate dimension 847 to understand why two texts landed near each other, or why something we expected to be close ended up far away.

## Text as Coordinates
So who assigns the coordinates? An embedding model. Any string in, a fixed-length list of numbers out.
- "work from home" → [0.23, -0.87, 0.41, ...] (1,024 values)
- "Employees may work remotely up to two days per week with manager approval." → [0.71, 0.09, -0.33, ...] (1,024 values)

The output is always the same length (1,024 values in this example, using VoyageAI's embeddings model), whether the input is three words or three paragraphs. One chunk of text corresponds to one point in space. The embedding model reads the text and outputs a single vector. Think of the vector as the address where this text lives relative to everything else.

## Similarity
"Nearest" on the 2D graph meant straight-line distance. In practice, similarity search uses cosine similarity instead. Cosine similarity is another measure of how similar two pieces of text are, based on the direction their vectors point rather than how far apart they sit. Scale: -1 = opposite, 0 = unrelated, 1 = identical.

[Demo: the question "Best dinosaur roller coaster?" vs. the children's dinosaur book has cosine similarity 0.2894.]

Comparing the Velocicoaster page to the dinosaur book, their vectors point in very different directions. The encyclopedia lands somewhere in between everything, which fits, since it's a jack of all trades but a master of none.
