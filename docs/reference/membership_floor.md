# What changes if a Working Group starts with three, four or five people?

The [provisional Charter, version 1.0.2](../governance/working_group_charter.md#article-iii-membership),
revised on 19 December 2026, sets both the formation floor (§3.4) and the
continuation floor (§3.3) at three. The [September 2026 paper](../manuscript/20_appendix_a.md#article-iii-membership)
proposed five for both. [Issue #3](https://github.com/ActiveInferenceInstitute/Working_Groups/issues/3)
suggested three or four.

Charter footnote 11 cites [RFC 2418 §2.1](https://www.rfc-editor.org/rfc/rfc2418.html#section-2.1)
for comparison. Its estimate of four or five people covers IETF management
roles alongside a larger group of meeting and mailing list participants.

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
  The Chair tracks participation under [Operating Procedures §7.1](../governance/operating_procedures.md#7-member-participation-and-inactivity).
- **Leadership under [§§4.1 and 4.1(a)](../governance/working_group_charter.md#article-iv-officers)**
  requires a Chair and Vice Chair. Without elected officers the group
  remains constituted but inactive at its first regular meeting. Vacancies
  that persist for ninety days after constitution pause the group.

Suppose three people commit in writing to an education group's year-one
product. One is both an active-inference expert and a practising teacher.
Together they meet §3.4. If only two later meet the six-month activity test,
the group falls below the minimum in §3.3 despite all three commitments.

## How many people can make a decision?

The calculations below use [§§6.1–6.3 and 6.8](../governance/working_group_charter.md#article-vi-quorum-and-decision-making).
Assume all active members are eligible and everyone present votes. The first
row shows the current minimum. The other rows show how quorum and voting
thresholds change as the group grows.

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
   threshold. The [document status](../README.md#status) gives the ratification
   period as running to 11 February 2027.
