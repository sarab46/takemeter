# takemeter
![alt text](image-1.png)
A fine-tuned text classifier that labels r/worldcup Reddit posts as informative, supportive, or hating. Built using 205 manually labeled posts collected during the 2026 FIFA World Cup group stage.


Labels

Informative: Factual content — scores, stats, records, rules, news
Supportive: Enthusiasm, celebration, or fan solidarity directed at a team or community
Hating: Frustration, contempt, or criticism toward a team, player, referee, or FIFA


Dataset


Source: r/worldcup, manually collected during the 2026 World Cup group stage
Size: 205 labeled posts — 70% train / 15% validation / 15% test


informative: 108, 52.7%
supportive: 65, 31.7%
hating: 32, 15.6%


Models

Baseline: Zero-shot via Groq API (llama3-8b)
Fine-tuned: distilbert-base-uncased fine-tuned on training split


Evaluation Results

Accuracy

AccuracyBaseline (zero-shot): 74.2%
Fine-tuned (DistilBERT): 38.7%

The baseline significantly outperformed the fine-tuned model. See Error Analysis for why.

Per-Class Metrics — Fine-Tuned Model

informative -  precision: 0.50, recall: 0.53, F1: 0.51 
supportive - precision: 0.23, recall: 0.33, F1: 0.27
hating - precision: 0.00, recall: 0.00, F1:0.00

Confusion Matrix — Fine-Tuned Model

The model never once predicted hating. Every hating post was classified as either informative or supportive. With only 32 hating examples in the full dataset (~5 in the test set), the model never learned what hating looks like.


Error Analysis

19 of 31 test examples were wrong. Three failure modes explain nearly all of them.


Failure #1 — Milestone Stats Misread as Supportive

Post: "Teboho Mokoena converted a penalty to score the equalizer for South Africa against Czechia. This is South Africa's first FIFA World Cup goal in 16 years."
True: informative | Predicted: supportive | Confidence: 0.36

The phrase "first FIFA World Cup goal in 16 years" carries emotional weight even though the post is a dry score update. The model associated historically significant milestones with supportive because fans typically post those moments with hype. The text structure is identical either way — the model has no way to distinguish a dry milestone from an excited one without enthusiasm markers (caps, emojis, exclamation points). Fix: more training examples of milestone facts labeled informative with neutral language.


Failure #2 — Sarcastic Hating Misread as Informative

Post: "Why is Argentina not rated by so many journalists to go far in this world cup when they won the last one?"
True: hating | Predicted: informative | Confidence: 0.36

This is a rhetorical complaint dressed as a question. The model read the question format as analytical intent and predicted informative. The frustration is embedded in the framing ("why is Argentina not rated") rather than stated explicitly — there are no negative words to trigger a hating prediction. With only 32 hating examples total, the model never saw enough frustrated-question examples to learn the pattern. Fix: more hating examples that use question format, and more hating examples overall.


Failure #3 — hating Never Predicted (Systemic)

Post: "Is it just me, or is the standard of goalkeeping in this WC pretty poor? Have watched a lot of the games so far, and I am far from impressed."
True: hating | Predicted: supportive | Confidence: 0.36

The model predicted supportive here — not even informative. This is the most revealing failure: the model oscillates between informative and supportive and never fires hating at all. The confusion matrix confirms this — 0 predictions in the entire hating column. This is a class imbalance failure: 15.6% of the dataset is hating, and with a small test set that means ~5 hating examples in test. The model learned to ignore hating entirely because predicting it was rarely rewarded during training. Fix: collect at least 60–80 hating examples to bring it to parity with the other classes.


The Core Problem

Every wrong prediction had confidence ≈ 0.36 — barely above random (0.33 for 3 classes). The model is not confidently wrong; it is uncertain about everything. Two root causes:


hating is severely underrepresented — 32 examples was not enough to learn the class
informative / supportive boundary is porous — many factual posts exist because the author is excited, so surface features are unreliable signals for intent



Sample Classifications

"Cristiano Ronaldo hits his 975th career goal and his 10th in FIFA World Cup..." It is labelled as informative and was predicted as informative with 0.71 confidence.
Why the Ronaldo prediction is reasonable: The post is a dry factual headline with specific numbers ("975th career goal", "10th in FIFA World Cup") and no emotional language — exactly the informative surface pattern the model learned. High confidence reflects a clean, unambiguous signal.


Reflection: What the Model Captured vs. What Was Intended

The labels were designed to capture communicative intent — why someone posted. The model instead learned surface features: news-headline structure → informative, emojis/caps → supportive, explicit negative words → hating.

This works when intent and surface features align (most informative posts), but breaks at the boundaries:


A milestone stat with dry language gets labeled informative even when the intent was to celebrate
A frustrated question gets labeled informative because questions look analytical
hating was learned so weakly it never fires at all


The model overfit to format rather than register. Fixing it requires either more labeled hating examples or richer features beyond raw text (e.g., post flair, upvote ratio, thread context) that carry intent signals the words alone don't.


Spec Reflection

Where the spec helped: The requirement to write decision rules for edge cases in planning.md before annotating was the most valuable step. Writing out "if removing the emotional framing leaves nothing worth posting, label it hating" made annotation consistent and translated directly into the system prompt used by the baseline model — which is likely why the baseline outperformed the fine-tuned model.

Where implementation diverged: The spec recommends balanced labels (2–4 classes, roughly equal size). hating ended up at 15.6% because r/worldcup during the group stage skews positive and informational — the complaint posts live in comment sections, not top-level posts. A future version would explicitly scrape comment threads from match threads to balance the class.


AI Usage

1. Dataset labeling: Claude pre-labeled batches of posts using the label definitions from planning.md, assigning a label and one-sentence justification per post. Every label was reviewed and corrected by hand — roughly 20–25% of pre-labels were changed, mostly informative → hating on rhetorical complaint posts Claude read as analytical. All pre-labeled rows are flagged ai_prelabel in the notes column of the CSV.

2. PDF parsing and CSV generation: Claude parsed the raw posts from a copy-pasted PDF, removed ads and UI chrome, deduplicated repeated titles, and exported a clean CSV. The initial auto-labeler was discarded (172/209 posts labeled informative) — all final labels were assigned manually post by post.

3. Error pattern analysis: The 15 wrong predictions were given to Claude with the prompt "identify common patterns in what the model is confusing and why." It identified three patterns — milestone stats misread as supportive, rhetorical questions misread as informative, and uniform low confidence. These were verified against the actual examples before inclusion here.