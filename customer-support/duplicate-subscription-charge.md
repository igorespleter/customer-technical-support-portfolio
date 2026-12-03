# CS-001 | Duplicate Subscription Charge

**End-to-end SaaS customer support case study**  
**Author:** Igor Espleter  
**Environment:** Simulated Zendesk-style workflow · **Channel:** Email · **Language:** English

> **Training disclosure:** This is an educational role-play with fictional customers, companies, transactions and policies, completed through an AI-assisted training exercise. It is not a real support ticket, employment experience, or a live Zendesk implementation. I submitted the agent responses and decisions; the scenario, simulated system evidence and feedback were supplied by an AI training assistant. The published case includes editorial refinements, documented at the end.

## Executive summary

A CloudDesk customer reported two $29 subscription charges for the same billing period and was considering cancellation. I assessed the issue, requested transaction details, reviewed simulated payment records, escalated the duplicate charge to Billing and communicated the outcome. In the scenario, Billing issued a $29 refund, Engineering corrected the payment retry issue, and the subscription remained active. I marked the ticket Solved after communicating the resolution and defined a follow-up process for any refund delay.

| Case outcome | Result in the simulation |
| --- | --- |
| Expected monthly charge | $29.00 |
| Captured payments | $58.00 |
| Refund issued | $29.00 |
| Net amount after issued refund | $29.00 |
| Subscription | Active; Pro plan unchanged |
| Final ticket status | Solved |
| Refund receipt / customer retention | Not confirmed |

**Skills demonstrated:** customer communication, empathy, ticket triage, billing investigation, escalation, internal documentation, cross-functional coordination, expectation management and follow-up planning.

## 1. Business context and policies

CloudDesk is a fictional SaaS provider offering project and team management software. Its plans are Free ($0), Pro ($29/month) and Business ($79/month). Customer Support handles initial requests; Billing reviews payments and authorizes refunds; Engineering investigates and fixes software defects.

| Policy | Training scenario rule |
| --- | --- |
| First response target | Within one business hour |
| Billing review target | Within one business day |
| Refund authorization | Billing only |
| Refund processing | 5–10 business days after issuance |
| Identity verification | Use the approved secure process |
| Data handling | Never request passwords, CVV or full card numbers |
| Customer updates | Communicate progress and next steps |
| Resolution | Mark Solved after required actions are completed |

These are fictional training policies, not universal Zendesk rules. Identity verification is assumed complete before the agent accesses payment records in Phase 2. Full timestamps are not available; SLA compliance cannot be independently measured.

## 2. Phase 1 — Ticket intake and first response

### Incoming customer email

**Ticket:** CS-001 · **Requester:** Michael Anderson · **Channel:** Email · **Initial status:** New · **Time shown:** 09:12 AM (date not specified)

> Hi,
>
> I just checked my bank account and noticed that CloudDesk charged me $29 twice this month.
>
> I've been a customer for eight months and this has never happened before.
>
> I need my money back as soon as possible. If this isn't resolved, I'm seriously considering canceling my subscription.
>
> Please help.
>
> Michael

### Initial assessment (refined after training feedback)

The customer reports two $29 payments for the monthly subscription, a potential $29 overcharge. This is the first such issue in eight months as a customer. He is frustrated and considering cancellation. Further investigation is needed to establish whether both transactions were captured or one is a temporary authorization. Billing review may be required; the agent cannot independently authorize a refund.

### Ticket classification

| Field | Agent decision |
| --- | --- |
| Priority | High |
| Group selected | Billing (formal handoff follows in Phase 2) |
| Type | Incident |
| Tags | `subscription`, `payment`, `duplicate`, `billing` |
| Status after reply | Open |

High priority reflects financial impact and cancellation risk. Open is appropriate because internal investigation remains active even while customer information is requested. Incident is a defensible classification under the simulated workflow; a real organization may classify it differently. The agent retains responsibility for customer communication.

### First public reply (agent submission)

> Hello Michael,
>
> I'm sorry to hear about the trouble you're having with your subscription billing. Let's sort this out.
>
> I'm here to help, and if we identify an issue on our end, I'll work with our billing team to make sure it is addressed appropriately.
>
> Could you please confirm the dates of both charges and whether they appear as completed or pending transactions in your bank account? This will help us investigate further while our billing team reviews your subscription charges.
>
> I'll provide you with an update within one business day and keep you informed throughout the process.
>
> Thank you for your patience.
>
> Best regards,  
> Igor Espleter  
> Customer Support

**Review point:** do not state that Billing is already reviewing the issue unless the handoff has actually been initiated. A safer first-response phrase would be “This will help us investigate further and coordinate with our Billing team if needed.” The original reply is retained above for transparency.

## 3. Phase 2 — Investigation and escalation

### Customer follow-up

**Time shown:** 10:04 AM (date not specified)

> Hi Igor,
>
> Thank you for getting back to me so quickly.
>
> Both charges were made on December 1st, and both are showing as completed transactions in my bank account.
>
> Each charge was $29, so I've paid $58 instead of the usual $29.
>
> I really need this sorted out because I wasn't expecting this extra expense. I'd rather not cancel my subscription because I use CloudDesk for work, but I don't want this happening again.
>
> Thanks,
>
> Michael

### Simulated payment evidence

Account `CUS-10482` was active on the Pro plan. Previous monthly charges (May–November 2026) were $29 each. No plan changes, additional purchases or outstanding balance were identified.

| Field | Transaction A | Transaction B |
| --- | --- | --- |
| Transaction ID | TXN-829104 | TXN-829105 |
| Date | Dec 1, 2026 | Dec 1, 2026 |
| Time (UTC) | 08:00:14 | 08:00:17 |
| Amount | $29.00 | $29.00 |
| Payment status | Captured | Captured |
| Invoice | INV-2026-12048 | INV-2026-12048 |
| Payment method | Visa ending 4821 | Visa ending 4821 |

Simulated monitoring alert: “Multiple captured payments detected for the same invoice reference. Manual review by the Billing department is required.”

### Investigation findings (agent submission)

After reviewing the customer's payment history, I confirmed two captured payments of $29 each on December 1, 2026, resulting in a total charge of $58 instead of the expected $29.

Both transactions (TXN-829104 and TXN-829105) share the same invoice reference (INV-2026-12048) and were processed three seconds apart.

No subscription changes or additional purchases were identified. These findings confirm a duplicate charge of $29, although the underlying cause has not yet been determined.

Further review by the Billing team is required.

### Internal note to Billing (agent submission)

**Billing Escalation — Duplicate Subscription Charge**

**Customer:** Michael Anderson  
**Customer ID:** CUS-10482  
**Ticket:** CS-001  
**Plan:** Pro — $29/month

**Issue:** Two payments of $29 were captured on December 1, 2026, for the same invoice.

**Transaction details:**
- TXN-829104 — $29
- TXN-829105 — $29
- Invoice: INV-2026-12048
- Total charged: $58
- Expected charge: $29
- Potential refund: $29

**Investigation:** Both transactions were captured three seconds apart. No plan changes or additional purchases were identified. The payment monitoring system flagged the duplicate transactions.

**Customer impact:** Unexpected financial expense and potential subscription cancellation.

**Action requested:** Please review the duplicate charge, authorize and process the appropriate $29 refund if approved, and investigate the cause to help prevent recurrence.

The customer has been promised an update within one business day.

Priority: High.

### Public customer update (agent submission)

> Hello Michael,
>
> Thank you for your patience.
>
> After reviewing your payment history, I can confirm that you were charged twice for your monthly subscription.
>
> I've already escalated the issue to our Billing team for review and refund authorization.
>
> Once the refund has been approved and issued, it may take 5–10 business days to appear in your bank account.
>
> I sincerely apologize for the inconvenience. I'll continue monitoring your case and provide you with an update within one business day.
>
> Best regards,  
> Igor Espleter  
> Customer Support

### Ticket management and reasoning

**Priority:** High · **Group:** Billing · **Status:** On-hold

The case depends on Billing's review and refund authorization. High priority remains justified by financial impact and cancellation risk. Under this simulation's shared workflow, Billing performs the financial review while the support agent retains responsibility for customer communication. If Billing instead owned the ticket and were actively working it, Open could be more appropriate under the organization's workflow. Pending would normally indicate waiting for the requester.

## 4. Phase 3 — Final resolution and customer retention

### Internal response from Billing (simulated)

**Sarah Reynolds, Billing Specialist · December 3, 2026 · 11:42 AM**

> Hi Igor,
>
> Thank you for the detailed investigation.
>
> We've confirmed that the duplicate charge resulted from an automated payment retry that incorrectly processed a second payment for the same invoice.
>
> A full refund of the duplicate $29 charge has been approved and successfully issued to the customer's original payment method.
>
> The customer should receive the funds within 5–10 business days, depending on their financial institution.
>
> Engineering has also corrected the identified payment retry issue and implemented additional monitoring.
>
> The customer's subscription remains active, with no outstanding balance or changes to the current plan.
>
> Please inform the customer and proceed with the ticket resolution.
>
> Thank you,  
> Sarah Reynolds  
> Billing Department

### Verified refund and subscription information (simulated)

| Field | Result |
| --- | --- |
| Refund ID | REF-392810 |
| Original transaction | TXN-829105 |
| Invoice reference | INV-2026-12048 |
| Refund amount | $29.00 |
| Refund date | December 3, 2026 |
| Refund status | Issued successfully |
| Payment method | Visa ending 4821 |
| Estimated processing | 5–10 business days |
| Subscription | Active, Pro $29/month |
| Next scheduled payment | January 1, 2027 — $29.00 |
| Outstanding balance | $0.00 |

### Customer follow-up

**December 3, 2026 · 11:48 AM**

> Hi Igor,
>
> Just checking in to see if there's any update regarding the duplicate charge.
>
> I appreciate your help so far, but I'm still concerned about being charged twice again next month.
>
> Can you confirm that this has been fixed and that my subscription will continue normally?
>
> Thanks,
>
> Michael

### Resolution findings (agent submission)

Following the Billing team's investigation, we've confirmed that the duplicate charge resulted from an automated payment retry that incorrectly processed a second payment for the same invoice.

A full refund of $29.00 was approved and successfully issued on December 3, 2026, to the customer's original payment method. The refund is expected to appear in the customer's account within 5–10 business days, depending on their financial institution.

Engineering has corrected the identified payment retry issue and implemented additional monitoring to help prevent recurrence.

The customer's Pro subscription remains active at $29 per month, with no outstanding balance or changes to the current plan. The next scheduled payment is January 1, 2027.

### Final public reply (agent submission, lightly edited)

> Hello Michael,
>
> Thank you again for your patience.
>
> I understand your concern about another duplicate charge, and I'm sorry for the inconvenience this unexpected charge has caused.
>
> We've identified and corrected an automated payment retry issue that caused the duplicate charge. Our Engineering team has also implemented additional monitoring to help prevent it from happening again.
>
> Your $29 refund was approved and successfully issued on December 3 to your original payment method. It should appear in your account within 5–10 business days, depending on your financial institution.
>
> As for your subscription, it remains active at $29 per month, and your next scheduled payment is January 1. Your current plan remains unchanged, and there is no outstanding balance.
>
> Thank you for your understanding throughout this process. If your refund hasn't appeared after 10 business days, please reply to this email so we can investigate further.
>
> Best regards,  
> Igor Espleter  
> Customer Support

### Internal resolution note (agent submission)

**Resolution Summary — Duplicate Subscription Charge**

**Customer:** Michael Anderson  
**Customer ID:** CUS-10482  
**Ticket:** CS-001  
**Plan:** Pro — $29/month

**Root Cause:**

An automated payment retry incorrectly processed a second payment for the same invoice, resulting in a duplicate charge of $29.

**Corrective Actions:**

- Billing confirmed the duplicate charge and approved a full refund of $29.
- Engineering corrected the payment retry issue and implemented additional monitoring to help prevent recurrence.

**Refund Details:**

- Refund ID: REF-392810
- Original transaction: TXN-829105
- Invoice reference: INV-2026-12048
- Refund amount: $29.00
- Refund date: December 3, 2026
- Refund status: Successfully issued
- Payment method: Original payment method
- Estimated processing time: 5–10 business days

**Subscription Status:**

- Status: Active
- Monthly subscription: $29.00
- Outstanding balance: $0.00
- Next scheduled payment: January 1, 2027
- No changes to the current plan

**Customer Communication:**

The customer has been informed of the root cause, corrective actions, refund confirmation, estimated processing time, and current subscription status.

**Final Resolution:**

All required internal actions have been completed. The ticket is being marked as Solved. Further investigation will be initiated if the customer reports that the refund has not been received after 10 business days.

### Final ticket management and reasoning

**Priority:** High · **Group:** Customer Support · **Status:** Solved

All required internal actions have been completed: the duplicate charge was investigated, the cause was identified and corrected, and the refund was issued. The customer was informed of the resolution and expected refund processing time. Customer Support retains ownership because no additional Billing or Engineering action is currently required. High priority preserves the original impact in this simulated workflow.

### Follow-up strategy (agent submission)

If the customer contacts us again after 10 business days and reports that the refund has not been received, I would first acknowledge his concern and apologize for the additional delay.

I would review the original ticket and refund details, including the refund ID, transaction reference, issue date, and current payment status.

If the original ticket is still marked as Solved, it can be reopened. If it has already been Closed, I would work from a follow-up ticket linked to the original case.

I would then escalate the issue to the Billing team, providing the existing refund details and requesting further investigation into the payment delay.

I would not request or issue a second refund without confirming the status of the original transaction.

Finally, I would inform the customer of the actions being taken, provide a clear timeframe for the next update, and continue monitoring the case until the issue is resolved.

## 5. Ticket lifecycle at a glance

| Stage | Status | Group | Reason |
| --- | --- | --- | --- |
| Intake | New | Not specified | Incoming request |
| Initial response | Open | Billing selected; support investigating | Active internal investigation |
| Billing escalation | On-hold | Billing | Awaiting financial review; support monitors |
| Resolution | Solved | Customer Support | Refund issued and resolution communicated |
| If refund delayed | Reopened or linked follow-up | Customer Support / Billing | Investigate the original refund |

Closed was not reached during this simulation. No post-resolution customer reply, CSAT result or actual refund receipt was supplied. Retention is therefore not a measured outcome.

## 6. Lessons learned and training review

- Distinguish reported symptoms, verified findings and confirmed root causes.
- Make clear commitments and record the timestamps needed to validate them.
- Preserve customer-facing ownership even when another team performs specialist work.
- Distinguish a captured payment from an authorization and an issued refund from a received refund.
- Avoid duplicate refunds; verify the existing transaction first.
- Explain technical fixes in plain language without guaranteeing that an incident can never recur.

### Educational QA scorecard

The following scores were assigned by the AI training assistant using a custom rubric. They are formative feedback, not independently verified, an employer assessment, or a Zendesk certification result.

| Criterion | Maximum | Phase 1 | Phase 2 | Phase 3 |
| --- | ---: | ---: | ---: | ---: |
| Problem identification & accuracy | 20 | 17 | 20 | 20 |
| Empathy & de-escalation | 15 | 14 | 14 | 15 |
| Written English & clarity | 15 | 14 | 15 | 14 |
| Ownership & resolution mindset | 15 | 15 | 15 | 15 |
| Ticket workflow & management | 15 | 13 | 13 | 15 |
| Policy compliance & data security | 10 | 10 | 10 | 10 |
| Documentation & follow-up | 10 | 9 | 10 | 9 |
| **Total** | **100** | **92** | **97** | **98** |

Equal-weight average: **95.7/100** (rounded). The scores evaluate the submitted written responses only, not live platform proficiency, real SLA performance, or independent work under pressure.

### Editorial notes

- Phase 1 initial assessment was expanded after training feedback to include financial impact, customer frustration, cancellation risk and possible authorization versus capture.
- Phase 1 decision reasoning and Phase 2/3 ticket management reasoning were condensed for readability without changing the submitted decisions. The shared ownership arrangement is an explicit simulation assumption.
- Phase 1 and Phase 2 public replies, Phase 2 investigation and escalation note, and Phase 3 findings, internal resolution note and follow-up strategy are preserved as submitted, with formatting adjustments only.
- Phase 3 public reply: “being charged twice again” was changed to “another duplicate charge”; “There are no changes to your current plan or outstanding charges” was changed to “Your current plan remains unchanged, and there is no outstanding balance.”
- The summary, tables, lifecycle and lessons learned are editorial synthesis of the exercise, not additional activities performed or claims of real results.

---

[Back to portfolio](../README.md) · [LinkedIn](https://www.linkedin.com/in/igor-espleter/)
