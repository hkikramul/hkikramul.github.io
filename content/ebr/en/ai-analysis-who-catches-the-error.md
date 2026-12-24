---
title: "AI Did the Analysis. Who Will Catch the Mistake?"
date: 2026-12-25
published_at: "2026-12-25T03:37:19+06:00"
written_at: "2026-12-25T03:37:19+06:00"
writing_timezone: America/Los_Angeles
category: science
summary: "AI can now produce a regression, a chart and a recommendation in seconds. If that analysis hides a serious error, will the person using it notice? Two cases from Bangladesh test the question, with a proposed exercise for classrooms and newsrooms."
---

**Analysis and opinion**

Suppose a worker on a health project asks an AI tool to compare outcomes for two groups of patients. Within seconds there is a regression, a colourful chart, a tidy explanation and a recommendation. At the meeting everyone sees that the work looks neat. Nobody asks whether the people in the two groups were comparable in the first place.

The example is imaginary, but the question is real. In the December issue of *Amstat News*, the magazine of the American Statistical Association, the behavioural scientist Gleb Tsipursky puts it this way: if a serious flaw were hiding beneath a polished presentation, could the analyst identify it? His advice is to test the analyst's judgment before trusting the AI's answer.[^1]

In Bangladesh the question is more urgent still. Our numbers went wrong before AI arrived. AI can now spread the same errors faster, and in more confident language.

## Correct arithmetic, wrong conclusion

Take a news story from this month. News of a study in three Dhaka schools reported prediabetes in 61.8 percent of overweight or obese adolescents. In a social media post this became prediabetes in about 62 percent of the three schools' students. But the rate does not describe all the students. The initial screening covered 1,560. Of these, 454 were overweight or obese, and 272 of those 454 were taken into the next stage of the study. The 61.8 percent refers to these 272.[^2]

Of 272 students, 61.8 percent is about 168. Whether the other 1,288 have prediabetes cannot be known from these numbers. If none of them did, the rate for the whole group would be about 11 percent. If all of them did, it would be about 93 percent. Both extremes are implausible in practice, but they show that without further data or assumptions there is no basis for calling 62 percent the rate among all students.

There is no error in the arithmetic here. The error is in the denominator, in the question of whose percentage it is. Given only the data on the 272, an AI tool could draw a flawless chart. Unless it was told about the other 1,288, it would have no reason to notice their absence. Asking is the job of whoever uses the result.

## Errors that live inside the data

The second case concerns exports. In July 2024 it emerged that exports for the first ten months of fiscal year 2023-24, shown by the Export Promotion Bureau as 47.47 billion dollars, had fallen to 33.67 billion after correction. The gap was 13.8 billion dollars. Salman F Rahman, then an adviser to the prime minister, explained that sales by factories in export processing zones had been counted twice: once when goods went to local firms, and again when they left through the ports.[^3]

Had anyone built an export forecast on those data, it would have started from the wrong place however advanced the model. Catching the error took a different kind of knowledge: how goods move from factory to port, who counts them at which stage, and whether the figure agrees with the central bank's accounts.

We have no evidence that AI was to blame in either case. That is the point. Often the hard part of an analysis is not doing the calculation but knowing how the data came to be.

## Does AI teach, or take the place of learning?

There is a strong case for AI. People with no training in code can now explore their own data. For a district hospital or a small organisation that cannot afford a statistician, that is a real opportunity. Humans make mistakes too, and AI sometimes catches them.

Still, having an answer in hand is not the same as understanding it. In a mathematics field experiment with nearly 1,000 high school students in Turkey, those given an ordinary ChatGPT-style assistant did 48 percent better in practice. Once the assistant was taken away, they did 17 percent worse in the exam than students who never had AI. A version that gave hints instead of direct answers largely avoided this harm.[^4] So the question is not only whether AI is used, but how. This is a result from school mathematics, and we cannot assume the same holds for professional analysts.

For learning statistics the evidence is thinner. Amos Jeng and V. N. Vimal Rao watched five undergraduates use an AI-supported tool to make and interpret a graph. Those with a solid foundation could check whether the output made sense. The tool could not make up for a weak one.[^5] No general rule can be drawn from a descriptive study of five people, as Tsipursky also acknowledges.

## What the proposal is

The exercise Tsipursky describes has three steps.

1. **Write first, look later.** Before seeing the AI's result, the analyst writes down which quantity the decision needs, which assumptions must hold, and what finding would make them accept that their explanation is wrong.
2. **Take the AI's answer away.** Have them think through the same problem again with the raw data and ordinary statistical tools. Whether they have memorised the code is not the point. The point is whether they understand how much the data can support.
3. **Change one thing.** A subgroup shows the opposite result, data are missing for some period, or the confidence interval is very wide. The analyst now explains whether the recommendation changes, and why.

The story of the three schools would serve for this. First give students only the 61.8 percent and a report written by AI. Then reveal the three numbers: 1,560, 454 and 272. Who had already asked, unprompted, "Whose percentage is this?" No gleaming chart would have revealed that person's skill.

## The proposal needs testing too

We do not yet know whether this exercise works. Tsipursky himself says it is a proposal, not a validated assessment. Readers may also want to know that he heads a consulting firm and is the author of a book on AI adoption at work.

He suggests giving the same learner comparable but different questions over time to see whether explanations improve. On its own, that leaves a gap. Students learn over a semester anyway, and they also get used to a type of question. Improvement alone would not show that the exercise deserves the credit.

A statistics department in Bangladesh could therefore run a small trial. Half the students, chosen by lottery, would do the exercise first, while the rest had ordinary lessons for the same time and got their turn later. At the end everyone would receive a new problem with one serious error hidden in it. Whoever marked the scripts would not know who had been in which group. The marking rules would be fixed in advance, and the result would be published even if it showed no effect. This is our proposal. We have not run such a trial.

## When there is no room to admit error

The exercise can fail in another way. If an institution turns it into a tool for monitoring or punishing staff, people will learn to hide uncertainty. Tsipursky warns of this as well.

In our circumstances the warning carries extra weight. In a classroom where saying "I don't know" costs marks, or an office where it is hard to question the number a superior prefers, a confident answer from AI suits everyone. The junior submits it and the senior signs it. Others bear the cost of a wrong decision: the patient who gets the wrong treatment, the area left out of an allocation, the family frightened for no reason.

So the burden cannot rest on the analyst alone. Institutions have a duty to disclose how data were collected. They also have a duty to give people the time and the safety to ask questions. Not every task needs the same scrutiny. Where a decision carries a greater risk of harm to people, more time must go into checking it.

When the next AI-made report arrives, there are at least three questions to ask. Whose number is this? Who has been left out? What would I need to learn to change this decision? If the answers are not known, holding back the recommendation for now is also a mark of skill.

*AI assistance was used in drafting this article.*

[^1]: Gleb Tsipursky, [Before You Trust an AI Analysis, Test the Analyst](https://magazine.amstat.org/blog/2026/12/01/ai-analysis/), *Amstat News*, 1 December 2026.
[^2]: Joyshree Bhadury, [Obese adolescents at risk of diabetes (in Bangla)](https://www.news24bd.tv/details/309352), News24, 5 December 2026. The sampling steps and the description of the social media post come from our earlier analysis: [Manufacturing Public Health Panic through Statistics (in Bangla)](health-news-sampling-bias-child-health.html). The original research paper could not be found. The 11 and 93 percent figures are our calculations: 168/1,560 and (168 + 1,288)/1,560.
[^3]: [Export data mismatch a result of double counting by EPB](https://images.thedailystar.net/node/3651501), *The Daily Star*, July 2024. The same report describes a separate problem: the price of fabric and accessories was included in cutting, making and trimming orders.
[^4]: Hamsa Bastani and colleagues, [Generative AI Without Guardrails Can Harm Learning: Evidence from High School Mathematics](https://doi.org/10.1073/pnas.2422633122), *PNAS* 122(26), 2025. The 48 percent practice figure: [Knowledge at Wharton](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education).
[^5]: Amos Jeng and V. N. Vimal Rao, [Students' Statistical Thinking When Using Generative AI](https://magazine.amstat.org/blog/2026/09/01/studentsusingai/), *Amstat News*, 1 September 2026.
