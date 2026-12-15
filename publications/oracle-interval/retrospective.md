# Revisiting oracle-interval: a sequential-decision model of waiting, verdicts and hand-off from an AI agent

## 2026-12-15

[Original record](https://doi.org/10.5281/zenodo.22967587) · [Table 4, saved decisions and payoffs](https://github.com/shijunzhe/oracle-interval/blob/V1.0.1/results/table4_agent_gamma.csv) · [Evidence and scope](evidence.yml)

### Original Motivation

An agent’s stopping rule determines the evidence available when responsibility passes to a person. The model asks how the person’s options at that point, the cost of waiting and the consequences of acting affect the final decision.

### Lessons Learned

When a person takes over a decision, I would first ask whether there is still time to collect evidence. In the [saved comparison](https://github.com/shijunzhe/oracle-interval/blob/V1.0.1/results/table4_agent_gamma.csv), a reviewer who wants to act under the mandatory rule must first obtain two more observations. Each observation has a cost in the model. A policy that prevents some actions in unfavorable conditions can therefore reduce the overall payoff as well.

### What I Would Do Differently Today

I would separate cases in which the extra observations change the reviewer’s decision from cases in which the decision stays the same. Reporting the time spent and opportunities missed in both groups would help a designer decide when to require more evidence.

[Return to the guide](README.md#authors-retrospective)
