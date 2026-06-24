r/worldcup

notes & examples for each category:

1. informative
Definition: The post delivers factual content — scores, statistics, schedules, rosters, or data-backed predictions — with the primary goal of informing rather than persuading or emoting.
Clear example A:

"Cristiano Ronaldo hits his 975th career goal and his 10th in FIFA World Cup to become the leading goal scorer for Portugal in World Cup history."

Clear example B:

"Heads up for the new fans who started watching from this World Cup. Unlike all the matches played until now, the Match Day 3 of every group is played simultaneously to prevent match fixing... The rule was implemented by FIFA in direct response to the infamous 1982 World Cup match between West Germany and Austria."

Educational, historical context, no emotional framing.

Uncertain Case:

"Every World Cup Goal so far, colored by the goal situation"

It's data presented visually — informative in intent, but the framing ("colored by goal situation") has a light analytical/editorial angle. → Label it informative. Decision rule: if the post's primary content is factual data, even with light editorial framing, it's informative.

2. supportive
Definition: The post expresses enthusiasm, encouragement, or hope for a team or player — chanting, celebrating, wishing success, or rallying other fans.
Clear example A:

"🚨🚨 IT'S ON: THE AZTECA STADIUM 🇲🇽 HAS OPENED ITS GATES FOR THE 2026 WORLD CUP OPENING MATCH !!!! 🏟️🤩 More than 80,000 spectators are expected tonight"

Clear example B:

"The entire Egypt NT decided to take their celebrations to the streets of Vancouver, Canada. A city that will remain in their hearts forever."

Uncertain Case:

"Rafael Leão with the 5th goal! Portugal is absolutely cooking"

Short, hype-driven — but is it cheering for Portugal or just reacting to a cool moment? → Label it supportive. Decision rule: if the post expresses positive emotion directed at a team or player, even briefly, it's supportive — not every supportive post needs to be a long chant.

3. hating
Definition: The post expresses criticism, frustration, or contempt toward a team, player, coach, or situation — with a negative, dismissive, or condescending tone that goes beyond neutral analysis.
Clear example A:

"Can we all agree that both England and Argentina have been very lucky... I'm just gonna throw it out there that I wouldn't put it past FIFA to have some sort of fix in to keep the big teams/players safe"

Clear example B:

"In your opinion, which team was the worst so far in the tournament, based on expectations? In my opinion, the worst performer compared to expectations was Turkey."

Explicitly framed around calling out underperformance. The post invites negative judgment of teams.

Uncertain Case:

"Honest question: Do fans not get frustrated at offside taking away goals like that Colombia goal in the first half? You couldn't even tell he was offside without the computerized magnifier. Why should that goal not count?"

This criticizes the offside rule and VAR — is it hating or just a frustrated fan raising a legitimate debate? → Label it hating. Decision rule: if the post's primary emotional register is frustration or grievance — even when framed as a "legitimate question" — and the target is a system, rule, or team, label it hating. The framing ("honest question") doesn't neutralize the negative intent.

/worldcup is a 1M-member subreddit serving as the central hub for global FIFA World Cup discussion, drawing fans from every nation with wildly different emotional stakes in the tournament. Posts are labeled across three categories — informative (stats, records, rules, news), supportive (celebration, hype, fan solidarity), and hating (criticism of teams, players, referees, or FIFA) — because these represent fundamentally different modes of engagement that coexist in every match thread. These distinctions matter to the community because r/worldcup spans casual new fans, lifelong ultras, and neutral observers all in the same space, and the difference between someone sharing a record-breaking stat, someone cheering their nation, and someone venting about a bad call reflects not just tone but intent — and misreading that intent is exactly what causes the subreddit's most heated arguments.

1. Community
I chose the r/worldcup since I'm currently keeping up with it and the community is a strong fit for classification because its posts span a wide spectrum.

2. Labels
informative, supportive, hating --> I've described them & given exampels above.

3. Hard edge cases

informative vs. hating — The hardest boundary in this dataset. Many posts lead with a factual claim but use it as ammunition for criticism. Example: "You couldn't even tell he was offside without the computerized magnifier — why should that goal not count?" The stat is real, but the post is fundamentally a grievance about VAR. Decision rule: ask what the post would lose if you removed the emotional framing. If the core purpose is complaint or frustration and the fact is decorative, label it hating. If the fact is the point and the opinion is incidental, label it informative.

supportive vs. informative — Milestone posts about records (e.g. "Messi scores his 18th World Cup goal") often sit at this boundary. The post reports a fact but exists because the author is excited. Decision rule: if the post adds no opinion or celebration beyond the headline, label it informative. If the post includes explicit enthusiasm markers — caps, emojis, exclamation points, phrases like "absolutely cooking" — label it supportive.

News links with charged topics — Posts like "Donald Trump to present World Cup trophy" or "Somali referee barred from entering the US" are factual news links with zero editorial content in the post body, but they reliably attract hating responses. Decision rule: label the post itself, not the reaction it implies. A neutral news headline with no added opinion = informative, regardless of subject matter.

4. data collection
Examples will be collected manually from r/worldcup by browsing the Hot, Top (past month), and New feeds, plus individual match and post-match threads — targeting ~67 examples per label for a balanced 200-example dataset. If supportive is underrepresented (the most likely gap, since fan reactions often blur with hating in the same thread), the shortfall will be addressed by targeting locker room celebration posts, fan moment videos, and opening ceremony threads, which tend to be unambiguously positive.

5. Evaluation
The primary metric is macro-averaged F1, reported alongside per-class F1 and a confusion matrix. Accuracy alone is insufficient because a class imbalance toward hating (which dominates match threads) would let a majority-class predictor score high accuracy while failing the other labels entirely; macro F1 weights all three classes equally and the confusion matrix will reveal whether the model is specifically failing the hard informative/hating boundary.

6. success
The classifier is considered minimally deployable at macro F1 ≥ 0.75 with no individual class below 0.65, and genuinely useful at macro F1 ≥ 0.82 — at that level it can reliably serve as a first-pass triage tool for surfacing the sentiment ratio across a live match thread without requiring human review of every post.

AI Tool Plan


🔴 Boundary: informative vs. hating
(fact-forward but the emotional intent is clearly frustration)
1.

"Argentina have now benefitted from 3 overturned opposition goals via VAR this tournament. No other team has more than 1."

Reads like a stat post. But the stat is cherry-picked to indict Argentina specifically — the framing is prosecutorial, not informational. Which is it? Apply the decision rule: would this post exist without the grievance behind it? Probably not. → hating
2.

"England have played 4 World Cup knockout games since 2018. They've won exactly 1 of them in 90 minutes."

Technically accurate, zero explicit opinion stated. But the stat is selected to embarrass, not inform. The absence of context (who they beat, the penalty shootout wins) is itself an editorial choice. Genuinely hard — a neutral fan might post this to spark discussion; an England-hater posts it to dunk. → lean hating if no additional context is provided, informative if it's part of a longer analytical post.
3.

"Germany 7–1 Curaçao. Curaçao had 14 players banned from the squad going into this tournament due to a doping investigation."

The score is factual. The second sentence is also factual. But together they function as a dismissal of Germany's performance — implying the win means nothing. → hating under the decision rule: the facts are being used to undermine rather than inform.

🔴 Boundary: supportive vs. hating
(posts where positive energy for one team bleeds into contempt for another)
4.

"Morocco are the real deal. Everyone sleeping on them is going to look very stupid very soon."

The first sentence is supportive. The second is contemptuous toward skeptics. This construction — praise + dismissal of doubters — is extremely common in r/worldcup. → supportive because the primary target of emotion is a team being championed, not a team being attacked.
5.

"USMNT winning 2–0 and the English still want to tell us soccer isn't a real sport here 😂😂"

Celebrating a US win while taking a shot at England/English attitudes. The celebration is real but it exists to needle. Genuinely hard — both emotions are equally present. → Apply the decision rule: who is the primary target? If it's USMNT pride, supportive. If the English dig is the point and the win is just the setup, hating. In this case the emojis and caps suggest the win is the emotional center. → supportive
6.

"Senegal are out and honestly good. Tired of their fanbase acting like they're world beaters every single tournament."

Zero supportive content — this is a targeted dismissal of a team AND its fanbase. No decision rule conflict here. → hating, and a clean one. Included because it shows where the supportive/hating boundary stops being blurry.

🔴 Boundary: supportive vs. informative
(milestone or record posts that are factually structured but emotionally driven)
7.

"Ronaldo's actually the goat I need to actually get this jersey anyone got any alternatives or is this the best I can find?"

The "goat" claim sounds like hating/supportive territory, but the post is really a shopping question. The fandom is incidental. → informative (or arguably off-label noise — worth flagging during annotation as a low-signal post).
8.

"Egypt secure their first-ever FIFA World Cup victory in 92 years."

Structured like a news headline — no emojis, no caps, no exclamation points. But the post exists because the author is moved by the historical weight of it. The framing is deliberately restrained. → informative under the decision rule: no explicit enthusiasm markers, the fact is the point. If the post had said "EGYPT FINALLY DO IT AFTER 92 YEARS 🔥🔥🔥" it flips to supportive.

✅ What This Tells You About Your Definitions
Two things to tighten before you annotate:

Add "cherry-picked stat" to the hating definition. Several of the hardest informative/hating cases involve real statistics used selectively to prosecute a team. Your current decision rule handles it, but making it explicit in the definition saves time during annotation.
The supportive + contempt-for-doubters construction (post #4, #5) is very common in sports Reddit. Consider adding: "if the post praises a team even while dismissing doubters, label it supportive unless the dismissal of another team is the primary content." That single rule resolves most of that boundary.

Failure analysis: After evaluation, all misclassified examples will be collected into a single list and given to Claude with the prompt: "Here are posts my classifier got wrong — identify any patterns in what the model is confusing and why." The output will be used to generate hypotheses (e.g. "short hating posts are being misclassified as supportive because both use exclamation points"), which will then be verified manually by checking whether the pattern holds across at least 3 confirmed misclassifications before being reported as a real failure mode.

in the data:
108 informative
65 supportive
32 hating

for the uncertain cases mentioned previously:

Edge Case 1 (informative vs. hating): The Ronaldo/referee sarcasm post — fact used as vehicle for contempt → hating
Edge Case 2 (supportive vs. informative): Egypt's 92-year first win — emotionally loaded but no enthusiasm markers in text → informative
Edge Case 3 (hating vs. informative): Saudi Arabia "why are they so bad" rhetorical question — factual premise, grievance intent → hating

milestone 4 output:

🎯 Baseline accuracy: 0.742  (evaluated on 31/31 parseable responses)

Per-class metrics (baseline):
              precision    recall  f1-score   support

 informative       0.71      0.88      0.79        17
  supportive       0.80      0.44      0.57         9
      hating       0.80      0.80      0.80         5

    accuracy                           0.74        31
   macro avg       0.77      0.71      0.72        31
weighted avg       0.75      0.74      0.73        31

![alt text](image-2.png)


