# What does a reader carry away?

The two supervised visits below belong to **Study tools → Study visits**. They use a separate investigator kit. A visitor trying the Workbench for the first time can use the [SignalBarn demo](https://github.com/hbanks87/signalbarn#install-on-windows) without those materials.

## Correct and Competing Relationship Recognition 1.0

In this twelve-story study the reader considers two ways to explain what happened. A reader may find the intended relationship convincing, favor its competitor or be unsure. We want to know which relationship they use when the situation changes.

On the first visit, collect the assigned judgments and comprehension checks. On return, ask for a consequence in a new situation before reminding the reader of the original alternatives. Score a competing answer separately from uncertainty.

The primary comparison asks whether the *direction* of the difference in fit between the two relationships adds predictive information. Both models already have the size of that difference and the other specified controls. The score is the reduction in half the three-choice squared probability loss. A gain of 0.010 is the prespecified useful margin. If the upper interval bound falls below that margin, the data count against that size of benefit. Check the number of competing cases and how widely they occur across readers and stories before interpreting the rare pattern.

[The MRED result behind this design](../publications/README.md#mred) · [Scoring and required coverage](../algorithms/public-alpha-12-1.md)

## Identical Ending

Readers see one of two contexts for each of twelve stories. The ending itself stays fixed. Check the materials with independent readers first. Then test immediate understanding and whether the next-day answer follows the assigned context.

The physiological prediction is narrower. Does adding the early-to-late change in 30–45 Hz activity improve predictions of next-day answers over the behavioral and signal controls? The comparison uses the reduction in held-out log loss. A 95% interval wholly above 0.010 supports the frozen useful gain. One wholly below it counts against that gain. An interval that crosses or touches it leaves the question open. A failed materials, timing or coverage check can leave the estimate unavailable.

## Returning for visit two

Keep the original study folder, pseudonymous code and materials edition. Reopen the corresponding operator panel and resume the existing allocation. Check the recorded due time. The primary window is 20 to 28 hours. Identical Ending checks elapsed time for each trial. Record interruptions and rehearsal. Keep late observations identifiable in the record. Run the instrument’s own checks before interpreting its score.

[Operator guide](../../workbench/docs/study-tools.md) · [Methods and source map](../algorithms/public-alpha-12-1.md)

## Related designs

- [Context and Persistence](context-and-persistence/README.md) varies excerpt order before a shared ending. It has its own materials and delayed questions.
- [Decoder Gate](decoder-gate-pilot/README.md) tests access to a relationship during reading.
- **Cue-specific reactivation** asks whether the appropriate reminder reinstates more of an independently defined pattern than a matched reminder for another story. Comparable recovery across reminders would weaken the specificity prediction.
- **The Other Person** asks whether a reader predicts someone else’s answer better than simply using their own. Trials where the two people disagree are especially informative.
- **Same Reply, Different Backstory** keeps the reply fixed and varies what the reader knows about the speaker. If comprehension changes while interpretation of the reply stays stable, the proposed context effect needs revision.

Cue-specific reactivation has a separate presenter and synthetic workflow. The Other Person is a fictional behavioral pilot. Same Reply is a design proposal. The two Workbench visits above have separate scoring rules. Stimuli, allocations and answer keys are separate from this guide.
