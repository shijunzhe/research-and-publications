# oracle-interval: a sequential-decision model of waiting, verdicts and hand-off from an AI agent

## Overview

**What can a person still change after an automated agent hands over a decision?**

Junzhe Shi

Supplementary record · Companion software · Zenodo · 2026

[Source record](https://doi.org/10.5281/zenodo.22967587) · [Related article on Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:L8Ckcad2t8MC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [archive](https://doi.org/10.5281/zenodo.22967587) describes software accompanying *Waiting, judgment, and responsibility: lessons from divination for human oversight of irreversible decisions*. The [article listing](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:L8Ckcad2t8MC) supplies the byline. The [project description](https://github.com/shijunzhe/oracle-interval) is the source for this guide. The numerical example below comes from the saved software output for Table 4.

### Author Summary

A person reviewing an artificial intelligence (AI) agent’s decision may still be able to collect evidence after the agent stops. This software models the reviewer’s choice to act, abandon the action or keep checking. In a [saved simulation](https://github.com/shijunzhe/oracle-interval/blob/V1.0.1/results/table4_agent_gamma.csv), the agent weighed the evidence correctly and each of four types of decision maker had equal weight. Requiring extra checks reduced avoidable actions and lowered the average payoff compared with letting the reviewer choose whether to check.

### Research Questions

Can waiting improve a decision when it is costly? What changes when the person can collect more evidence after handoff?

### Keywords

The software models how a person uses additional evidence after an automated agent hands over a decision.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Reinforcement Learning and Sequential Decision Making](../../research/reinforcement-learning.md) |
| Methods | Sequential decision modeling · Simulation |
| Research problems | Human oversight · Stopping decisions · Evidence collection |
| Applications | Human oversight of automated decisions |
| Related terms | sequential decisions · handoff · irreversible choices |

## Historical Context

### State of the Field

Sequential decision theory studies the choice between acting on current evidence and paying for another observation. A human review also depends on who chose the stopping time.

### Prior Work

[Wald (1945)](https://doi.org/10.1214/aoms/1177731118) treated the decision to stop collecting evidence as part of a statistical test. [Parasuraman and colleagues (2000)](https://doi.org/10.1109/3468.844354) distinguished the stages at which automation can assist a person. In the handoff model, stopping and assigning responsibility can be separate choices. An agent can stop searching before a person decides whether to check again.

### Research Gap

Two interfaces can display the same approval button while giving the reviewer very different opportunities to reconsider.

### What Was New at the Time

The model varies the timing of handoff and the reviewer’s remaining choices separately from any signal carried by a verdict.

## Scientific Contributions

![After the agent stops, the simulation compares optional and required checks by the actions reviewers take and the payoff they receive.](figures/decision.svg)

*After an agent stops gathering evidence, the reviewer can still check the proposed action before it takes effect.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Represent the agent’s stopping rule and the reviewer’s remaining choices separately. A verdict can alter perceived pressure even when it conveys no information about the state of the world.

### Methodology

The model compares a calibrated decision maker with people who overweight observations, experience a higher cost of waiting or attach a higher cost to failure. Each can act, give up or wait for a noisy observation. A simulated agent can hand over at its own stopping point. The reviewer may continue checking voluntarily or face a requirement for additional evidence before acting.

### Key Findings

For an equally weighted mix of the four modeled decision makers and an agent that weights evidence correctly, the saved results for Table 4 report an avoidable-action rate of 0.0019725 with optional checks and 0.0010125 with required checks. The corresponding average payoffs are 4.68231875 and 4.313405 in the model’s payoff units.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://github.com/shijunzhe/oracle-interval/blob/V1.0.1/README.md) · README, The model in one paragraph
- [E2](https://github.com/shijunzhe/oracle-interval/blob/V1.0.1/results/table4_agent_gamma.csv) · results/table4_agent_gamma.csv, rows A and C at agent_gamma 1.0

## Understanding the Results

### Intuitive Explanation

Permission to review a decision matters differently when a person has time to obtain another observation and when the only immediate choice is to sign.

### Examples and Counterexamples

An agent reaches a tentative decision and passes the evidence to a reviewer. In arrangement A the reviewer may keep checking. In arrangement C acting requires two new observations, while giving up remains possible. A purely random verdict carries no evidence about the underlying state.

### Assumptions

The state starts with equal prior probabilities. The published model assigns costs to observations, rewards to success and losses to failure. The person’s perceived costs can differ from the material payoff.

### Limitations

The model represents pressure through the costs a reviewer assigns to waiting and failure. Changing those costs can change when the reviewer stops looking for evidence and chooses to act.

### Common Misinterpretations

An avoidable action means acting in the bad state. A failure describes the outcome of an action, and the model allows failure in either state.

## Research Evolution

### Publication Timeline

The date and identifier belong to the archived software. The associated article has a separate scholarly listing.

- [2026-09-25](https://github.com/shijunzhe/oracle-interval) · The software citation names release V1.0.1.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

The archive records software releases separately from the article. The [project citation file](https://github.com/shijunzhe/oracle-interval/blob/V1.0.1/CITATION.cff) identifies the release used here.

### Independent Validation

The archived simulation in Table 4 shows how the modeled reviewers act under optional and required checks. A study with human reviewers could offer the same evidence, waiting costs and choices. Comparing how often participants act in the unfavorable state would test whether the simulated pattern also appears in human decisions.

[Sources reviewed on 13 December 2026](evidence.yml)

## Relevance Today

### Enduring Contributions

A reviewer’s opportunity to change a decision is a property of the procedure.

### What Has Changed

The [archived software release](https://doi.org/10.5281/zenodo.22967587) makes the consequences of a handoff inspectable by decision rule. The saved table lets a reader distinguish giving someone extra time from giving that person another opportunity to acquire evidence.

### Practical Applications

A designer can use the model to ask which action a reviewer can still take, what new evidence is accessible and who absorbs the cost of waiting.

### When to Use This Method

Use the model to reason about incentives and information before designing a study with human participants.

### When Not to Use This Method

A decision about the effectiveness of a real review process calls for observations of that process and its participants.

## Broader Connections

### Connections to Other Fields

Quality inspection also involves the choice to accept, reject or request another measurement. The price of delay determines whether another check is worth obtaining.

### Connections to My Other Research

Visual reporting separates available candidates from the final selection. Human oversight raises a related question about which alternatives are still available when responsibility changes hands. Read the companion guide to [From Seeing to Reporting: A Theory of Reliable Visual Set Generation in Vision-Language Models](../visual-set-reporting/README.md).

### Modern Interpretations

A review process can distinguish the right to refuse, the right to wait and the ability to retrieve more evidence. Each changes a different part of the decision.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Table 4, saved decisions and payoffs](https://github.com/shijunzhe/oracle-interval/blob/V1.0.1/results/table4_agent_gamma.csv)

### Original Motivation

An agent’s stopping rule determines the evidence available when responsibility passes to a person. The model asks how the person’s options at that point, the cost of waiting and the consequences of acting affect the final decision.

### Lessons Learned

When a person takes over a decision, I would first ask whether there is still time to collect evidence. In the [saved comparison](https://github.com/shijunzhe/oracle-interval/blob/V1.0.1/results/table4_agent_gamma.csv), a reviewer who wants to act under the mandatory rule must first obtain two more observations. Each observation has a cost in the model. A policy that prevents some actions in unfavorable conditions can therefore reduce the overall payoff as well.

### What I Would Do Differently Today

I would separate cases in which the extra observations change the reviewer’s decision from cases in which the decision stays the same. Reporting the time spent and opportunities missed in both groups would help a designer decide when to require more evidence.

## Future Directions

### Unresolved Questions

When does an extra check improve the final decision enough to justify its delay?

### Testable Hypotheses

Compare optional and required checks at the same agent stopping rule. The prediction is a larger payoff benefit from required checks as observations become less costly. A flat or declining benefit would challenge it.

### Potential Research Opportunities

A human study could vary access to new evidence independently of the pressure to endorse a recommendation.

## Resources

### Code

The [archived software release](https://github.com/shijunzhe/oracle-interval/tree/V1.0.1) contains the procedure that produced Table 4. The data file below records each decision rule and its outcomes.

### Data

The archived tables record the choices and payoffs of the simulated reviewers. The project links each table and figure to its results file.

### Reproduction Instructions

Open [results/table4_agent_gamma.csv](https://github.com/shijunzhe/oracle-interval/blob/V1.0.1/results/table4_agent_gamma.csv) in the archived project. Select the rows with agent weight 1.0 and the equal mix of people. Compare arrangements A and C in the avoidable and payoff columns. The repository links that file to Table 4.

## Citation

### When to Cite

Cite the [archived software](https://doi.org/10.5281/zenodo.22967587) for the saved results. The associated article is *Waiting, judgment, and responsibility: lessons from divination for human oversight of irreversible decisions*. The archive documents the simulated outcomes for the optional and required checks in Table 4. Select the equal mixture and the agent weight of 1.0 when tracing these values.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2026oracleinterval`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Sequential Tests of Statistical Hypotheses](https://doi.org/10.1214/aoms/1177731118) (1945).
- [A model for types and levels of human interaction with automation](https://doi.org/10.1109/3468.844354) (2000).
- [From Seeing to Reporting: A Theory of Reliable Visual Set Generation in Vision-Language Models](https://arxiv.org/abs/2610.25503) (2026).

## Revision History

On December 15, 2026, the guide clarified how the archived simulation could inform a study with human reviewers.

This guide was revised on December 14, 2026, using [Project description and saved records for V1.0.1](https://github.com/shijunzhe/oracle-interval/blob/V1.0.1/README.md). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
