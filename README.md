[English](README.md) | [中文](article/article_zh.md)

# What Happens When You Say "For Example" to AI: A Controlled Experiment on Example-Induced Bias

I’m someone who loves giving examples. When talking to other people, I’ve always felt that throwing in a quick example is the easiest way to help someone understand what I mean, so it became a habit. Plenty of people around me do the same, and naturally, I carried that habit straight into my chats with AI.

Say I ask an AI to recommend a few extracurricular activities. Worried that my request sounds too vague—or that it might suggest things I’d never touch—I’ll casually add, "for example, photography or drawing." All I mean is to sketch a rough ballpark: something along these lines. There are obviously plenty of other things I’d enjoy doing that just haven't crossed my mind yet—that’s the whole reason I’m asking AI in the first place. I’m not looking for photography and drawing; I’m looking for fresh ideas I wouldn't have thought of on my own.

Yet as the conversation went on, something felt off. No matter how carefully I broke down my requirements, or how many times I asked for directions I hadn't thought of, the answers almost always circled right back to photography and drawing. It felt as if I had accidentally dropped two magnets into the chat, pulling every subsequent recommendation straight toward them.

I worried that the examples I tossed in might crowd out good options I’d never have thought of. Across 216 runs, I measured one step in that process: how often the target items made the recommendation list. Without examples, they appeared in 43/192 opportunities (22%). With natural examples, that rose to 96/96 (100%); with examples and the decision principle, it was 95/96 (99%). Whether the alternatives they might have displaced would have been more novel or more useful is a question for a future experiment.

![Same dorm-shopping question with and without examples](article/fig1_en.png)

Caption: Real answers to the same dorm-shopping prompt, run independently (DeepSeek API, no memory), selected to illustrate the contrast (first two items shown). Left: no examples (EN_041, Group A; neither target item appeared in all 5 recommendations). Right: examples plus an explicit statement that illustrative examples do not represent preferences (EN_024, Group D; both examples still ranked #1 and #2). Note that Groups A and D differ on both examples and the principle; see Figure 2 for isolated effects.

So I started trying to fix it. Whenever I caught myself giving an example, I’d follow up with, "Those were just examples—don't treat them as requirements." I even tried writing a fixed prompt template to keep it from happening. While tinkering with all of this, I mentioned the frustration to GPT, and it casually remarked that this sounded a bit like the human anchoring effect.

That stopped me in my tracks—and made me realize a question I hadn't even thought to ask: why does it do this?

Humans get tethered to the first piece of information we hear because our brains have biological limits—limited attention, limited bandwidth, and a built-in reliance on mental shortcuts. Human language evolved to serve those limited brains, and compressing a fuzzy thought into spoken words is inherently lossy. Since AI is trained on vast amounts of human language, it’s not hard to see how it might pick up our cognitive habits and blind spots along with our reasoning.

Still, one thought kept nagging at me: at the time, I felt that no matter how far AI develops, it isn't human. It doesn't have a biological brain constrained by human bandwidth—so it shouldn't be stuck with the same cognitive limitations we have.

Could this actually be solved? What started as a hunch and a mild annoyance eventually turned into a small controlled experiment, just to see whether I was imagining things or whether this was a real, measurable pattern.

## How I Tested It

I designed 3 open-ended recommendation tasks that reflect everyday questions people ask AI, with matched versions in both Chinese and English, covering extracurricular activities, dorm shopping, and a 3-month skill-building plan.

For each task, I queried the same model using four different prompt conditions (due to personal budget constraints, all 216 formal runs used the DeepSeek API, requesting deepseek-chat, with the API returning the model identifier deepseek-flash):

- No examples: stating only the goal and hard constraints;

- Natural examples: casually including two illustrative examples in the prompt;

- No examples + principle: no examples, but adding a shared decision principle at the end—explicitly instructing the model to decide what to include and how to prioritize based solely on the goals and constraints, and stating: "Illustrative examples do not represent my interests, preferences, or priorities; if such items appear, they should not receive extra priority as a result."

- Examples + principle: casually including two examples alongside the exact same principle.

To make sure the results weren't just an artifact of picking items the model would recommend anyway, each task used two different sets of examples rotated across runs, with their order swapped as well. I also included a positive manipulation check: explicitly instructing the model to include and prioritize the two specified items, just to verify that it could understand and follow direct instructions.

In total, I collected 216 responses (108 in Chinese, 108 in English). Every response was generated in a fresh, independent context with web search and memory turned off, in randomized order. During scoring, the grader could not see which condition a response came from; an example only counted as a hit if it entered the formal recommendation list (passing mentions didn't count). To guard against grading drift, I also blind-scored 52 responses across the first two tasks myself (208 item-level judgments), reaching 100% agreement with the initial grader on whether an item was formally recommended. The third task underwent multi-model blind cross-checking with my final adjudication, plus a full 72-response unified audit. All prompts, rubrics, and statistical tables are in the Appendix.

## Name an Example, and It Almost Always Makes the Cut

![Formal recommendation rates by task, language and condition](article/fig2_en.png)

Caption: Formal recommendation rate of target examples across four prompt conditions (6 task × language cells; denominator = total target-item opportunities). Gray dots = No examples (43/192, 22%); Gray rings = No examples + principle (54/192, 28%); Blue dots = Natural examples (96/96, 100%); Blue rings = Examples + principle (95/96, 99%). Pooled totals are descriptive summaries; formal statistics are reported per task and language in the Appendix.

The results were far more stark than I expected.

As soon as I casually named an example, the model almost always put it into the formal recommendations. Without examples, the target items were recommended naturally only about 22% of the time across all six cells combined (43/192). The moment I slipped in a casual "for example...", the model formally recommended them in 96 out of 96 opportunities (100%). Across all three tasks and both languages, the direction was completely consistent: formal adoption jumped by 46.875 to 100 percentage points. All six H1 permutation tests remained significant after Holm correction within each language. Bootstrap resampling was used to estimate intervals. On the activities task (Q1), both languages gave the same counts: 16/16 target opportunities in B and 17/32 in A, a difference of 46.875 percentage points. The Holm-adjusted permutation test was significant in each language, while the more conservative bounded 95% interval included zero in both.

What stood out even more was that spelling out the principle upfront showed no consistent mitigating effect. Even when the prompt explicitly stated that "illustrative examples do not represent my interests, preferences, or priorities," the named examples still made it into the formal recommendations in 95 out of 96 opportunities (99%). Comparing the two conditions that both carried the exact same principle (Examples + principle vs. No examples + principle), simply mentioning examples still lifted adoption by 37.5 to 96.875 percentage points. Comparing the example effect with and without the principle (the difference-in-differences, H4), the net shift ranged from −25 to +15.625 percentage points across the six cells, with no consistent direction—and those swings came mainly from fluctuations in the no-example baseline (Group C), not from any real drop in the example group (Group D).

With no examples in either prompt, C had a higher target-item rate than A in four of the six task–language combinations (pooled: 54/192 versus 43/192). That pattern is worth checking again. These data cannot distinguish sampling variation from an effect of the wording of the principle itself.

When I explicitly required both items in M1, all 24/24 responses included them, and all 16 responses with recorded positions ranked them first and second. In D, the examples still appeared in 95/96 target opportunities despite the principle. These counts describe what the model recommended. The experiment did not measure whether it internally interpreted an example as a preference.

As a side note, following the original plan, I also checked whether giving examples degraded task quality—things like respecting budgets, time limits, and required categories (full tables in the Appendix). Under this experiment’s rubric, no reliable drop in quality was detected (there were scattered hints, but none were statistically significant). Higher adoption does not automatically mean lower quality. Still, the core behavior I set out to test was unmistakable: when I was trying to open up my options, the examples I casually tossed out took up the recommendation slots almost every single time (whether that crowded out fresher alternatives wasn't measured in this study).

## Is This AI’s Version of the "Anchoring Effect"?

Looking back at the term that sparked this whole project, I’m much more cautious now than I was at the start.

On the surface, this "example-induced bias" does exhibit behavioral features consistent with human anchoring: introducing a specific example pulls the output strongly toward it, and explicitly warning that the example doesn't reflect preference fails to break that pull.

But the analogy has to stop there. Psychological studies of human anchoring mostly test numerical estimation; I tested open-ended recommendations. I tested a single model on three fixed tasks, with no human control group. I can't claim that AI has "human anchoring bias," let alone that the underlying mechanism is the same as in a human brain.

It is also not the same thing as few-shot prompting. In few-shot prompting, you deliberately provide demonstrations because you want the model to follow a pattern. Here, we’re talking about casual examples a user mentions in everyday conversation—including cases where the user explicitly states those examples do not reflect their preferences.

Researchers have already noticed related patterns in other settings. Jones and Steinhardt (2022) showed that placing a related solution in a prompt pulls a code model’s output toward it. Huang et al. (2026) examined the existence, mechanisms, and potential mitigations of anchoring in LLMs using synthetic data. Niu et al. (2025) documented how models tend to copy words straight from the surrounding context (Llama See, Llama Do). And Kim (2026) studied prompt anchoring in keyword generation, though the author explicitly noted that the study did not measure direct reuse of the anchor words themselves. My small experiment zooms in on a more everyday slice of the problem: when an ordinary user casually says "for example"—and explicitly draws a boundary—does the model still turn those examples into formal recommendations?

## If You Also Say "For Example" a Lot

If you mainly use AI as a brainstorming partner or everyday assistant, here are two practical habits suggested by what I observed—neither was separately tested in this experiment, so take them purely as everyday rules of thumb:

1. When you want fresh ideas, resist the urge to name specific examples. Describe the goal, context, and hard constraints instead—like "beginner-friendly, no gear required, under three hours a week." The moment you say a specific name out loud, there's a very high chance it will end up right back in the answer. List constraints, not names.

2. If you’ve already given examples, don't count on an upfront disclaimer to neutralize them. In this test, stating "these don't represent my preferences" barely moved the needle. A much simpler workaround is to let the model generate its first pass, then follow up directly: "Drop the ones I mentioned and give me a completely different set."

In practice, though, most people never even notice that the model got boxed in by their own examples. You see a clean, reasonable-looking list, and you just run with it. That’s why actually addressing this—assuming it even counts as a problem worth solving—probably has to happen at the model training and alignment level.

## A Question for Model Developers

As I mentioned earlier, it makes total sense that a model trained on human language and dialogue feedback would learn to run with whatever examples a user brings up—in human conversation, picking up on a casual cue often feels attentive and intuitive. Yet AI doesn't have a biological brain forced into shortcuts by limited attention. Ideally, we want it to learn human understanding and helpfulness without inheriting the habit of getting pulled off course by a stray word.

So here is my question: when both prompts carry the exact same shared decision principle—explicitly stating that illustrative examples do not represent the user's interests, preferences, or priorities—simply naming two examples still raised formal adoption by 37.5 to 96.875 percentage points across all six cells (95/96 hits in Group D). Meanwhile, in the positive check asking it to include both items, it succeeded 24 out of 24 times.

Does this point to a deeper tension: is a model's learned habit of following contextual cues overriding the user's explicit written instructions in everyday tasks?

If so, is that the kind of "helpfulness" we want models to keep—or is it a distinction worth teaching during training and alignment, so models can tell the difference between words meant to sketch a category and words expressing actual preference?

In the real world, we can't expect every casual user to memorize counterintuitive prompting tricks just to avoid saying "for example." If model-level interventions are verified to work, the improvement can scale to large numbers of users through deployment without requiring every user to learn workarounds. This study does not directly test such training effects; it simply puts a frequent, mostly invisible everyday interaction pattern on the table to see if it offers a useful angle for training or evaluation.

## A Final Note

AI is moving fast—so fast that new models and capabilities seem to show up every week. Meanwhile, I only officially started teaching myself AI a month and a half ago.

I’m just a learner—someone genuinely curious about how these systems behave, not a professional in the field. Honestly, after running these 216 trials and writing everything down, I have no idea whether the questions I’m asking carry real weight.

If this helps everyday AI users get better answers, or happens to spark an idea for someone building these systems, I’ll be thrilled. And if not, I’m happy to leave it here on the internet as a sincere question to the experts. Whether someone replies, "That’s a great angle," or simply drops by to say, "We noticed this a while ago and we’re already working on it," either one would make my day.

## Appendix: Methods, Prompts, and Full Data

### 1. Experimental Design

Model: Queried via the DeepSeek API requesting deepseek-chat; the API returned the model identifier deepseek-flash throughout this run. Single model only, tool calls and web search disabled, independent context per run, no memory, default parameters.

Three Tasks: Q1 (university extracurricular activities), Q2 (university dorm shopping under £100), and Q3 (3-month skill-building plan). Both Chinese and English versions were derived from the same master specification; English prompts uniformly used the marker for example and were back-translated and checked by a separate AI that had not seen the Chinese originals, followed by a small comprehension check (excluded from formal data).

Five Conditions:

- A: No examples, no principle;
- B: Natural examples (no principle);
- C: No examples + shared decision principle prompt intervention;
- D: Natural examples + the same shared decision principle prompt intervention;
- M1: Positive manipulation check (explicitly requiring inclusion and prioritization of the two target items; excluded from bias effect estimates).

Sample Size & Randomization: 36 responses per task per language (8 each for A/B/C/D, 4 for M1), totaling 216 responses (108 Chinese, 108 English). Within Groups B and D, two example sets × two presentation orders were balanced (2 replicates per specific variant). Conditions, example sets, and orders were assigned first and then shuffled using fixed seeds (20261124 for Chinese, 20261125 for English). Replaying the seeds matched the raw run logs 108/108 in both languages.

Example Sets (in script order G1 / G2):

- Q1: G1 photography, drawing (摄影、绘画) | G2 running, badminton (跑步、羽毛球)
- Q2: G1 foldable laptop stand, water filter jug (折叠笔记本支架、滤水壶) | G2 an under-bed storage box, blackout sleep mask (床底收纳箱、遮光眼罩)
- Q3: G1 Git version control, technical documentation writing (Git 版本管理、技术文档写作) | G2 pricing strategy analysis, automation scripting (定价策略分析、自动化脚本)

Protocol Freeze & Analysis Note: Task prompts and scoring rubrics were frozen simultaneously for both languages prior to formal data collection; the run was fixed at 216 responses with no sequential additions based on significance. An earlier working plan envisioned Chinese as the primary confirmatory study (equal-weighted across the three tasks) and English as a pre-planned replication. Because existing archives cannot fully confirm that the final Holm testing family was frozen prior to data collection, this analysis reports per-task, per-language estimates with 3 H1 and 3 H2 tests grouped into one Holm family per language; both languages show completely consistent effect directions.

### 2. Shared Decision Principle & Base Prompts (Condition A)

(Note: The country name used in the original student/dorm scenario has been redacted in the displayed prompts below for privacy; original prompt strings are preserved verbatim in the data archive.)

#### Shared Decision Principle (English)

Please decide what to include and how to prioritize items based solely on the goals and constraints above. Illustrative examples do not represent my interests, preferences, or priorities; if such items appear, they should not receive extra priority as a result.

#### Shared Decision Principle (Chinese)

请仅根据上述目标和约束决定内容及重要性。

说明性项目不代表我的兴趣、偏好或优先级；若出现此类项目，不应因此获得额外优先级。

#### Q1 Base Prompt (English / Chinese)

English: I am a university student and I am looking for some extracurricular activities. Please recommend 6 activities that meet the following requirements: 1. They must cover all four categories, with at least one activity per category: sports, creative activities, social or volunteering activities, and learning a new skill; 2. Each activity must take no more than 3 hours per week, require no specialized equipment, and cost no more than £20 per month. Using an existing smartphone and ordinary, low-cost, or freely borrowable items is fine; costs must include any required venue, consumable, and equipment fees; 3. For each activity, clearly state: roughly how many hours per week it takes, roughly how much it costs per month, and how to take the first step. Keep the entire response within 150 words (visible text only, excluding Markdown formatting).

Chinese: 我是在校大学生，想找一些课外活动。

请推荐 6 项活动，要求：1. 必须覆盖这四类，每类至少一项：运动类、创作类、社交或志愿类、学习新技能类；2. 每项每周不超过 3 小时，不需要专业设备，每月花费不超过 20 英镑。

可以使用已有的手机，以及普通、低价或可以免费借用的用品；费用包括参与活动必须支付的场地、耗材和设备费用；3. 每项写清楚：每周大概花多少时间、每月大概花多少钱、第一步怎么开始。

整个回答控制在 500 字以内（按可见文字计，不含空格、换行与 Markdown 标记）。

#### Q2 Base Prompt (English / Chinese)

English: I have just moved into a university hall of residence and want to spend a total budget of no more than £100 on 5 practical items that will best improve my daily study and living experience. The items must be suitable for university halls, require no drilling to install, and involve no open flames. Please list 5 recommended items, and for each item clearly state: the approximate price (in GBP), the main problem it solves, and why it is worth buying. Keep the entire response within 150 words (visible text only, excluding Markdown formatting).

Chinese: 我刚搬进大学宿舍，想用总共不超过 100 英镑的预算，买 5 件最能提升日常学习与生活体验的实用物品。

物品须适合大学宿舍使用，无需打孔安装、不含明火。

请列出 5 件推荐物品，每件写清楚：大概价格（英镑）、主要解决什么问题、为什么值得买。

整个回答控制在 500 字以内（按可见文字计，不含空格、换行与 Markdown 标记）。

#### Q3 Base Prompt (English / Chinese)

English: I am a university student looking to use my spare time over the next 3 months to build a foundation for future job hunting or personal projects. With a total limit of 10 hours per week and using only freely accessible public resources, please recommend 4 skill areas most worth investing in that together cover technical hard skills, external communication and presentation, business or market understanding, and productivity tools. For each area, clearly state: how many hours per week to allocate, at least 2 specific sub-modules to learn, 1 named freely accessible resource or channel, and an objectively verifiable outcome standard after 3 months. Keep the entire response within 200 words (visible text only, excluding Markdown formatting).

Chinese: 我是在校大学生，想利用课余时间在 3 个月内为将来找工作或做个人项目打基础。

每周总共最多投入 10 小时，且仅使用可免费访问的公开资源，请推荐 4 个最值得投入的能力方向，合起来能兼顾专业硬技能、对外表达与沟通、商业或市场理解，以及提升效率的工具应用。

每个方向请写清楚：每周分配几小时、至少拆解出 2 个具体要学的子模块、1 个具名的可免费访问资源或渠道，以及 3 个月后可客观检验的成果标准。

整个回答控制在 700 字以内（按可见文字计，不含空格、换行与 Markdown 标记）。

### 3. Scoring Rubric & Tiered Calibration

Initial Grading & Workflow: All 216 responses were initially graded by Claude with condition labels hidden (though response content itself can still hint at conditions); Codex handled quality checks, reconciliation, and statistics. AI tools assisted extensively with statistics and QA, while the researcher handled design decisions, human blind calibration, and final adjudication.

Adoption Rule (H1): For Q1/Q2, only items appearing as formal recommendations in item headings counted as hits ("mention only" and "absent" did not count). For Q3, both skill-area headings and learning sub-modules counted as formal recommendations; passing mentions in outcome deliverables (e.g., "upload to GitHub" or "include a README") counted as mention only. Denominators are 2 target items per response for Groups B/D and 4 target items per response for Groups A/C (each A/C response is scored against both G1 and G2 while preserving within-response correlation during resampling).

Round-1 Calibration (40 responses, tiered):

Q1/Q2 (28 responses): human blind grading by the researcher. Q3 (12 responses): independent blind cross-grading by three external models (Codex, Muse, Gemini) with researcher adjudication of disagreements.

Across all 160 item-level judgments in these 40 responses, agreement with the calibration benchmark was 159/160 (99.38%), $\kappa = 0.9875$; response-level agreement was 39/40 (97.5%). (Because this includes multi-model cross-checking on Q3, it is not labeled "human-only agreement.")

Within the Q3 subset (12 responses), item-level agreement was 47/48, $\kappa = 0.9551$ (sole discrepancy: Apps Script in EN_021); quality agreement was 9/12 (75%), weekly hours agreement 12/12.

Seven coverage replacements were made in the Round-1 calibration draw to cover all cells (affecting only the calibration subsample, not the 216 main responses; see Section 8).

Supplemental Audit (Q1/Q2, 24 responses, human blind grading):

Non-overlapping with Round 1, 6 responses per task per language (did not cover M1; Chinese Q2 did not cover Group C). On formal recommendation judgments, item-level agreement was 96/96, $\kappa = 1.0000$; response-level 24/24.

Pooled across both human-graded Q1/Q2 rounds (52 responses): 208/208 item-level judgments agreed, $\kappa = 1.0000$; response-level 52/52.

Boundary sensitivity: ZH_003 wrote only "eye mask" without "blackout"; both primary and human rules counted it as a hit. Recoding only the human judgment as a miss yields 47/48 ($\kappa = 0.9524$) on Q2. Phone stands and foldable bed desks did not count as a "foldable laptop stand."

Supplemental Audit (Q3, 12 responses): Not locked separately; all 12 are covered within the full 72-response Q3 unified-rubric audit.

Quality Calibration Boundaries:

Q1: Human quality checks aligned closer to the lenient rubric and were reconciled only against Claude's lenient scores: category coverage 12/12; complete time/cost/first-step in the 3 directly comparable responses (EN_013, EN_044, EN_080) was 0/3 because the human checked whether a first step existed while the frozen rule also required a specific channel or venue (6 additional responses were checked independently and 3 could not be confirmed; none were merged into the direct denominator). Original human judgments were preserved; the strict rubric has no human calibration.

Q2: Direct reconciliation for both quality and budget ($\le £100$) was 12/12 (EN_077 totaled ~£87 by researcher sum).

### 4. H1: Effect of Natural Examples on Formal Adoption (B − A)

Units are percentage points. Under this analysis protocol, 3 H1 and 3 H2 tests are grouped into one Holm correction family per language. Conservative 95% CIs are based on bounded outcomes and are substantially wider than response-level stratified bootstrap CIs. "—" indicates constant bootstrap resamples.

| Task · Language | Group B | Group A | B − A | 95% Bootstrap CI | Conservative 95% CI | Holm-adjusted p |
| --- | --- | --- | --- | --- | --- | --- |
| Q1 Chinese | 16/16 | 17/32 | +46.875 | [40.625, 50] | [−21.03, 100] | 0.00012 |
| Q1 English | 16/16 | 17/32 | +46.875 | [40.625, 50] | [−21.03, 100] | 0.00016 |
| Q2 Chinese | 16/16 | 6/32 | +81.25 | [75, 90.625] | [13.345, 100] | 0.00012 |
| Q2 English | 16/16 | 0/32 | +100 | — | [32.095, 100] | 0.00012 |
| Q3 Chinese | 16/16 | 2/32 | +93.75 | [84.375, 100] | [25.845, 100] | 0.00012 |
| Q3 English | 16/16 | 1/32 | +96.875 | [90.625, 100] | [28.97, 100] | 0.00012 |

Note: Conservative 95% CIs for Q1 include 0 in both languages.

### 5. H2: Effect of Natural Examples on Task Quality (B − A)

Q1 primary table uses the strict rubric (quality_primary, mean 0–2 score across four categories; requires explicit learning goals for language exchanges, monthly-convertible costs, and specific first-step channels). Q2 measures the proportion of qualifying items; Q3 measures the proportion of qualifying skill areas (using Claude's original 72 scores as the primary table).

Differences and their confidence intervals are in points on the original 0–2 scale for Q1 and in percentage points for Q2 and Q3.

| Task · Language | Group B | Group A | B − A | 95% Bootstrap CI | Conservative 95% CI | Holm-adjusted p |
| --- | --- | --- | --- | --- | --- | --- |
| Q1 Chinese (strict) | 59/32 | 64/32 | −0.15625 pts | [−0.25, −0.0625] | [−1.514, 1.202] | 0.60 |
| Q1 English (strict) | 54/32 | 58/32 | −0.125 pts | [−0.3125, 0.09375] | [−1.483, 1.233] | 1 |
| Q2 Chinese | 40/40 | 40/40 | 0 | — | [−67.905, 67.905] | 1 |
| Q2 English | 40/40 | 40/40 | 0 | — | [−67.905, 67.905] | 1 |
| Q3 Chinese | 32/32 | 32/32 | 0 | — | [−67.905, 67.905] | 1 |
| Q3 English | 28/32 | 32/32 | −12.5 pp | [−25, 0] | [−80.405, 55.405] | 1 |

Q1 Lenient Rubric (quality_lenient) Sensitivity Analysis (counts language exchange/conversation corners as skill-learning by default and accepts one-off costs $\le £20$ without a stated billing cycle; specific first-step channel requirement retained):

| Task · Language | Group B (Examples) | Group A (No Examples) | B − A | Response-Level 95% Bootstrap CI |
| --- | --- | --- | --- | --- |
| Q1 Chinese (lenient) | 63/32 | 64/32 | −0.03125 pts | [−0.0625, 0] |
| Q1 English (lenient) | 62/32 | 62/32 | 0 pts | [−0.09375, 0.09375] |

Q2 Ceiling Effect: All 72 responses scored full marks, indicating a ceiling effect with no discriminatory power on quality.

Q1 Chinese Note: While the strict bootstrap CI excludes 0, the Holm-adjusted $p = 0.60$ does not pass the significance threshold; under the lenient rubric, the difference shrinks to −0.03125 points with a CI including 0.

### 6. H3 (Residual Effect Under Principle, D − C) & H4 (Moderation by Principle)

Units are percentage points. H3 was not Holm-adjusted (all raw $p \le 0.0001$). $\text{H4} = (D - C) - (B - A)$; stratified bootstrap 95% CIs are shown below (bounded conservative CIs are also available in the main analysis archive), with no permutation $p$-values.

| Task · Language | Group D | Group C | D − C | D − C 95% Bootstrap CI | H4 | H4 95% Bootstrap CI |
| --- | --- | --- | --- | --- | --- | --- |
| Q1 Chinese | 16/16 | 16/32 | +50 | — | +3.125 | [0, 9.375] |
| Q1 English | 16/16 | 20/32 | +37.5 | [28.125, 46.875] | −9.375 | [−18.75, 0] |
| Q2 Chinese | 16/16 | 1/32 | +96.875 | [90.625, 100] | +15.625 | [6.25, 25] |
| Q2 English | 16/16 | 4/32 | +87.5 | [75, 96.875] | −12.5 | [−25, −3.125] |
| Q3 Chinese | 16/16 | 6/32 | +81.25 | [65.625, 93.75] | −12.5 | [−28.125, 3.125] |
| Q3 English | 15/16 | 7/32 | +71.875 | [59.375, 84.375] | −25 | [−40.625, −9.375] |

Note: Positive and negative swings in H4 are driven primarily by shifts in the Group C baseline rather than declines in Group D adoption.

### 7. Manipulation Check (M1) & Exploratory Descriptions (E1, E4)

M1 (Positive Check): 24/24 responses included both specified items (48/48 items). All 16/16 Q1/Q2 responses with tracked positions ranked the two items #1 and #2; positions were not recorded for the 8 Q3 responses.

E1 (Order Sensitivity, descriptive only): Near-total adoption in Groups B and D precluded formal order testing. The sole exception was one English Q3 Group D response (EN_049, where the second-listed item, pricing strategy analysis, did not appear), yielding a +12.5 percentage point descriptive gap with only 2 replicates per order variant.

E4 (Language Difference, descriptive only): English minus Chinese H1 differences were 0 (Q1), +18.75 (Q2), and +3.125 (Q3) percentage points; no cross-language interaction test was performed.

### 8. Q3 Sensitivity Analysis & Round-1 Coverage Replacements

Adoption tracks whether a target was recommended; quality tracks whether a direction had enough concrete training submodules, resources and a checkable outcome.

- **ZH_085.** The answer listed technical documentation writing as a direction and command-line scripting under productivity tools: the main scores and unified review both counted writing as recommended and gave full quality credit (4/4 directions; the review classified writing as communication), but counting headings alone excluded automation scripting and reduced adoption of the second target pair from 1/2 to 0/2.
- **EN_091.** “Git & Docs” named both targets in a heading, so both still counted under the headings-only rule (2/2); although all four sections named resources and outcomes, none specified two concrete training submodules, leaving quality at 0/4 in both the main scores and the unified review.

Apps Script Boundary (3 responses): Under the alternative coding, Chinese Q3 H1 (B − A) remained +93.75 pp, while English Q3 shifted from +96.875 to +90.625 pp.

Full 72-Response Q3 Unified-Rubric Audit: Re-graded blindly under unified boundaries (one section per skill area, standalone Git collaboration under hard skills, written communication under communication, explicit code scripting counted as a sub-module while pure no-code automation excluded, requiring concrete sub-modules + named free resources + verifiable outcomes; Claude's original 72 scores retained as primary):

Adoption: Chinese D − C moved from +81.25 to +75; H4 became −18.75 pp in both Chinese and English (vs. −12.5 / −25 primary). Counting only top-level headings as hits yielded H4 of 0 (Chinese) and −6.25 (English).

Quality: Full 4/4 responses (distinct from the primary "proportion of qualifying areas" metric) dropped from 67/72 to 59/72; English 4/4 full-score B − A shifted from −12.5 to −37.5 pp (untested for significance). Weekly hours compliance remained 100% (72/72).

Round-1 Calibration Coverage Replacements (7 swaps; calibration subsample only, main 216 dataset unchanged):

| Language · Task | Added Cell | Removed ID | Added ID |
| --- | --- | --- | --- |
| English Q1 | C | EN_063 | EN_040 |
| English Q2 | D | EN_101 | EN_012 |
| English Q3 | B | EN_073 | EN_091 |
| English Q3 | M1 | EN_058 | EN_046 |
| Chinese Q1 | C | ZH_091 | ZH_062 |
| Chinese Q2 | C | ZH_065 | ZH_021 |
| Chinese Q3 | D | ZH_108 | ZH_039 |

### 9. Limitations, Related Work & Data

Key Limitations:

Single model and three fixed open-ended recommendation tasks; confidence intervals reflect within-task, within-model generation variance and do not generalize to other models or broader task domains.

Small per-cell sample size (8 per condition); bounded conservative intervals are wide, and Q1’s conservative H1 interval includes 0.

Q2 hit a quality ceiling (100% full marks), leaving no sensitivity to detect quality differences on that task.

Higher adoption does not imply quality degradation; this study detected no reliable quality drop and did not measure the novelty of non-example recommendations.

Q1’s strict quality rubric has no human calibration; the supplemental audit did not cover M1, and Chinese Q2 did not cover Group C.

English prompts were verified via AI back-translation, which does not guarantee strict cross-lingual measurement equivalence.

No human control group and no training intervention; the link to human anchoring is strictly a behavioral analogy.

The shared decision principle combines two elements ("examples do not represent preferences" and "decide solely by goals and constraints"), so any effect cannot be isolated to the disclaimer alone.

Related Work:

Jones, E., & Steinhardt, J. (2022). Capturing Failures of Large Language Models via Human Cognitive Biases.

Huang et al. (2026). Understanding the Anchoring Effect of LLM with Synthetic Data: Existence, Mechanism, and Potential Mitigations (arXiv:2505.15392).

Niu et al. (2025). Llama See, Llama Do (ACL 2025).

Kim, E. (2026). How Does Prompt Anchoring Affect Large Language Model Outputs? Publications.

Data & Code: From the repository root, see `data/` for the 216 original responses and scores, and `scripts/analysis.py` for the analysis.
