# STAY OUT
## Formula 1 Tyre Strategy & Race Optimization

### 1. Project Overview

STAY OUT is a Formula 1 tyre strategy analysis and race optimization project designed to help determine the most effective tyre strategy for an upcoming Grand Prix.

In Formula 1, tyre strategy plays a crucial role in determining race outcomes. Teams must constantly make decisions about which tyre compounds to use, how long to keep each set of tyres, when to make pit stops, and how to react to changing race conditions.

A strategy that looks good before the race may not necessarily be the best one once the race begins. Tyre degradation, track conditions, weather, safety cars, and other unpredictable events can completely change the situation.

STAY OUT aims to explore this strategic decision-making process by analysing available information from the race weekend and using it to recommend effective tyre strategies for Sunday's Grand Prix.

The central idea is simple:

**Given everything we know before the race, what is the best tyre strategy a driver could follow to achieve the fastest possible race?**

The project should not simply display historical statistics or compare tyre compounds. It should analyse the available information, evaluate different possible strategies, simulate potential race scenarios, and recommend the strategy that offers the best overall outcome.

### 2. The Main Objective

The primary objective of STAY OUT is to recommend an optimal tyre strategy for a Formula 1 race using information gathered from the practice sessions and qualifying.

The system should help answer questions such as:

- Which tyre compound should a driver start the race with?
- Should the driver follow a one-stop, two-stop, or alternative strategy?
- Which compounds should be used for each stint?
- When should the driver make each pit stop?
- How many laps can a particular tyre compound realistically last?
- How quickly does tyre performance deteriorate over a stint?
- Is it better to make an early pit stop or extend the current stint?
- Which strategy is expected to produce the fastest overall race time?
- What alternative strategies could also be competitive?

Ultimately, STAY OUT should provide a clear race strategy recommendation rather than leaving the user to interpret a collection of statistics.

### 3. Understanding the Race Weekend

STAY OUT will primarily focus on analysing the information available before Sunday's race.

Formula 1 race weekends provide several opportunities to understand how the cars and tyres perform under different conditions.

The system should consider information from:

**Free Practice 1 (FP1)**

The first practice session provides an initial understanding of the circuit and car performance. It can help identify early differences between tyre compounds and provide some insight into the conditions of the track.

**Free Practice 2 (FP2)**

This session is particularly valuable for understanding longer runs and tyre behaviour. Drivers may complete several consecutive laps using the same tyre set, allowing the system to study how performance changes as the tyres become older.

**Free Practice 3 (FP3)**

The final practice session provides additional information about car performance and tyre behaviour. It can help refine earlier observations and account for changes in track and weather conditions.

**Qualifying**

Qualifying provides information about the relative performance of the drivers and teams under more competitive conditions. It also establishes the starting grid, which is important when evaluating possible race strategies.

STAY OUT should combine insights from these sessions instead of treating each session as an isolated source of information.

An important consideration is that practice sessions do not perfectly represent race conditions. Teams may use different fuel loads, engine settings, and testing programmes. Therefore, the system should be careful when interpreting practice performance and should avoid assuming that the fastest practice lap represents the fastest race pace.

### 4. Understanding Tyre Performance

Tyre performance is at the heart of STAY OUT.

Formula 1 uses different tyre compounds, each with its own characteristics. Generally, softer compounds offer greater grip and performance but tend to have shorter competitive lifespans. Harder compounds generally last longer but may offer less outright performance.

The system should analyse how each available compound performs at the particular circuit.

Some of the important things to understand include:

**Tyre degradation**

As tyres are used, their performance gradually deteriorates. The system should examine how lap times change over consecutive laps on the same tyre set.

It should try to understand:

- How quickly a tyre loses performance.
- Whether degradation is gradual or becomes more significant after a certain number of laps.
- How different compounds behave over longer runs.
- How many laps a tyre can remain competitive.
- Whether a particular compound is suitable for a short or long stint.

**Compound comparison**

The system should compare the available compounds and identify their relative advantages.

For example, a softer compound might be significantly faster initially but lose performance quickly. A harder compound might be slower at the beginning but maintain more consistent performance over a longer stint.

The important question is not simply which compound is fastest, but which compound provides the best overall performance for a particular stint.

**Tyre age and performance**

Tyre performance depends heavily on how many laps a tyre set has already completed.

STAY OUT should consider tyre age when evaluating performance and determining suitable stint lengths.

**Track and weather conditions**

Tyre performance can change depending on track temperature, air temperature, weather, and circuit characteristics.

The system should consider these conditions when analysing tyre behaviour and estimating how a particular compound might perform during Sunday's race.

### 5. Race Strategy Recommendation

This is the most important feature of STAY OUT.

After analysing the available information, the system should evaluate different possible race strategies and identify the most promising one.

A strategy should describe the complete tyre plan for the race, including:

- Starting tyre compound.
- Number of pit stops.
- Tyre compound used during each stint.
- Expected pit-stop laps.
- Expected stint lengths.
- Expected race completion time.

For example, consider a hypothetical strategy:

**Strategy A: Two-stop strategy**

| Race phase | Tyre compound | Stint length |
|---|---|---:|
| Start | Medium | 20 laps |
| First pit stop | Hard | 25 laps |
| Second pit stop | Soft | 10 laps |

This is only an illustrative example. The actual recommendation should depend on the circuit, available tyre data, race distance, and expected conditions.

The system should evaluate several possible combinations rather than recommending a strategy based on a single observation.

For example, it should compare:

- One-stop strategies against two-stop strategies.
- Different starting compounds.
- Different compound combinations.
- Earlier versus later pit stops.
- Shorter versus longer stints.

The recommended strategy should aim to minimize the expected total race time while respecting the relevant race conditions and regulations.

### 6. Comparing Alternative Strategies

STAY OUT should not provide only one recommendation.

Formula 1 strategy is rarely straightforward, and different approaches may offer competitive results.

The system should present a shortlist of promising strategies and compare their expected outcomes.

For example:

| Strategy | Pit stops | Expected race time |
|---|---:|---:|
| Strategy A | 1 | 90 min |
| Strategy B | 2 | 89 min |
| Strategy C | 2 | 89.5 min |

These figures are illustrative only.

The comparison should help users understand why one strategy is considered better than another.

It should also highlight the trade-offs involved. A strategy with fewer pit stops may save time in the pit lane but require longer stints and greater tyre management. A strategy with additional stops may provide better tyre performance but incur more pit-stop time losses.

The goal is to identify the strategy that offers the best overall race outcome, not simply the strategy with the fewest pit stops or the freshest tyres.

### 7. Race Scenario Analysis

A major part of Formula 1 strategy is dealing with unexpected events.

A strategy that is optimal under normal conditions might become ineffective when something unexpected happens.

STAY OUT should therefore explore how different race situations could affect the recommended strategy.

Some important scenarios include:

**Safety Car**

A Safety Car can create an opportunity to make a pit stop with a smaller time loss compared to normal racing conditions.

The system should examine how a Safety Car could change the optimal pit-stop window and whether an alternative strategy becomes more attractive.

**Virtual Safety Car (VSC)**

A Virtual Safety Car can also provide a strategic opportunity to pit.

The system should consider whether changing the pit-stop timing during a VSC could provide an advantage.

**Rain and changing weather**

Rain can significantly affect tyre choices and race strategy.

The system should consider how changing weather conditions could influence tyre selection, pit-stop timing, and the overall strategy.

**Unexpected tyre degradation**

If tyres degrade faster than expected, a driver may need to pit earlier than originally planned.

The system should examine how sensitive each strategy is to unexpected degradation.

**Other unexpected race conditions**

The project should eventually consider other situations that could influence tyre strategy, such as changing track conditions and unexpected strategic opportunities.

The purpose of this feature is to understand how robust a strategy is when the race does not unfold exactly as expected.

### 8. Explainable Recommendations

STAY OUT should not behave like a black box that simply announces a recommended strategy.

Every recommendation should come with a clear explanation.

For example, instead of simply displaying:

"Recommended strategy: Medium → Hard → Soft"

The system should explain:

- Why the Medium compound was selected for the opening stint.
- Why the Hard compound is suitable for the middle stint.
- Why the final stint uses the Soft compound.
- Why the proposed pit-stop laps were selected.
- How tyre degradation influenced the decision.
- How the strategy compares with other alternatives.
- What assumptions and uncertainties could affect the recommendation.

The user should be able to understand the reasoning behind the recommendation.

STAY OUT should also communicate uncertainty honestly. Its predictions are estimates based on available information, not guaranteed race outcomes.

For example, if the available practice data is insufficient to confidently estimate a tyre's performance over a long stint, the system should communicate that limitation rather than presenting an overly confident prediction.

### 9. Expected User Experience

The overall experience should revolve around selecting a Formula 1 Grand Prix and exploring its tyre strategy possibilities.

A user should be able to:

1. Select a Formula 1 season and Grand Prix.
2. Explore the available practice and qualifying information.
3. View tyre performance and degradation analysis.
4. Compare the performance of different compounds.
5. See the recommended race strategy.
6. Explore alternative strategies.
7. Understand the recommended pit-stop windows and stint lengths.
8. Explore how unexpected race conditions could change the strategy.
9. Read explanations behind the recommendations.

The experience should make complex race strategy analysis understandable and engaging, even for someone who is not a Formula 1 strategy expert.

### 10. Long-Term Vision

The initial focus of STAY OUT is tyre strategy optimization using information available before Sunday's race.

However, the project could eventually grow into a more comprehensive Formula 1 strategy analysis platform.

Possible future improvements include:

- More accurate tyre degradation predictions.
- Better estimates of how long each compound can remain competitive.
- Improved predictions under different weather conditions.
- More advanced race scenario simulations.
- Strategy comparisons across different drivers and teams.
- Historical strategy analysis.
- Evaluating pre-race recommendations against what actually happened during the race.
- Analysing how strategy decisions affected the final race outcome.

These are potential future directions, not requirements for the initial version.

### 11. Core Philosophy of STAY OUT

STAY OUT is not intended to predict the exact outcome of a Formula 1 race.

Its purpose is to make the best possible strategic recommendation using the information available before the race.

It should approach the problem from the perspective of a race strategy team: analyse the available evidence, understand tyre behaviour, evaluate possible decisions, consider uncertainties, and identify the strategy with the strongest expected outcome.

The project should prioritize meaningful analysis, realistic assumptions, explainable decisions, and useful comparisons over producing impressive-looking but unreliable predictions.

**The ultimate goal:**

Build a system that can analyse a Formula 1 race weekend and answer one central question:

**When should we pit, which tyres should we use, and when should we stay out?**