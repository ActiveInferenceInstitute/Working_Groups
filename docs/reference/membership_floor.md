# What changes if a Working Group starts with three, four or five people?

**Discussion note for [issue 3](https://github.com/ActiveInferenceInstitute/Working_Groups/issues/3).**
The adopted [Charter, version 1.0.0](../governance/working_group_charter.md#article-iii-membership)
sets the formation floor (§3.4) at three and the continuation floor (§3.3)
at five active members. The four- and five-person formation options, and a
lower continuation floor, remain proposals.

## Which people count?

A group's formation and its continuing operation have separate tests.

- **Formation under [§3.4](../governance/working_group_charter.md#article-iii-membership)**
  counts distinct people committing in writing to the year-one product.
  A field group needs a maintainer or active user of an implementation
  in the initial comparison. A domain group needs both active-inference
  expertise and an active practitioner in its domain. One person can meet
  both domain requirements and still counts once. If three people commit
  in writing but none has active-inference expertise, §3.4(b) allows a
  Scientific Advisory Board member or another active-inference expert
  to volunteer as a regular member to supply that role.
- **Continuing operation under [§3.3](../governance/working_group_charter.md#article-iii-membership)**
  counts active members. Each must have attended a meeting and
  contributed to a deliverable activity in the preceding six months.
  A written commitment alone cannot establish both.
- **Leadership under [§§4.1 and 4.1(a)](../governance/working_group_charter.md#article-iv-officers)**
  requires a Chair and Vice Chair. Without elected officers the group
  remains constituted but inactive at its first regular meeting. Vacancies
  that persist for ninety days after constitution pause the group.

Consider three written commitments to a domain product. One person meets both
role requirements, so the commitments meet the role test and today's formation
floor of three. Because the continuation floor stays at five, even three active
founders would need two more active members to satisfy §3.3. Any proposal that
changes only one of the two floors should address that gap explicitly.

## How many people can make a decision?

The calculations below use [§§6.1–6.3 and 6.8](../governance/working_group_charter.md#article-vi-quorum-and-decision-making).
Assume the active roster equals the proposed floor, all are eligible and
all those present vote. Each row describes a possible meeting under that
scenario. The first two rows are hypothetical.

| Active members | Quorum | Absences possible with quorum | Routine yes votes at quorum | Final deliverable yes votes at quorum | Final deliverable yes votes at full attendance |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 2 | 1 | 2 | 2 | 2 |
| 4 | 3 | 1 | 2 | 2 | 3 |
| 5 | 3 | 2 | 2 | 2 | 4 |

For `N` eligible active members, quorum is `floor(N / 2) + 1`.
For `P` present, routine approval takes `floor(P / 2) + 1` yes votes.
Final deliverable adoption takes `ceil(2 × V / 3)` yes votes for `V` active
members present and voting. The table uses `P = V`. It illustrates the
vote threshold only. The consensus, objection, review and publication
steps still apply.

**Why eligibility matters.** With four active members, one recusal leaves
three eligible members and a quorum of two on that matter. An absence
alone leaves the quorum at three. An abstention also differs from a recusal.
With all four present and one abstaining, the three votes cast require two
yes votes to reach two thirds on a final deliverable. Nobody leaves the
active roster through a recusal or abstention alone.

## What would a proposal have to specify?

1. State the formation and operating floors separately. If they differ,
   explain how the group would move from one to the other. Specify
   whether the same numbers apply to the field and domain groups.
2. Check §§3.3, 3.4, 3.4(a) and 3.4(b), including the dual-role and
   volunteer cases. Recheck the suggestion-list rule in §3.4(c), the
   activity test, officer availability and the explanatory notes [11] and
   [12]. A smaller membership floor gives no evidence by itself that a
   group can complete the year-one programme.
3. Describe what evidence would distinguish faster formation from
   sustainable operation. Useful observations include days to the last
   qualifying commitment, meetings with quorum, active members at six
   months and delivery of the agreed year-one work.
4. Follow the [contribution process](../../CONTRIBUTING.md#propose-a-text-change).
   Under [§10.1](../governance/working_group_charter.md#article-x-amendment),
   circulation to all Working Group members at least thirty days before a
   vote, Board review and concurrence, and two-thirds approval of the
   combined active membership of all constituted groups are required.
   The final-deliverable vote counts above do not give the amendment
   threshold. The [document status](../README.md#status) lists Phase 2
   ratification and its deadline as undetermined.
