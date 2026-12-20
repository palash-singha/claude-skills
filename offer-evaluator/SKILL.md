---
name: offer-evaluator
description: Use when a job seeker has an offer, a salary annexure or a pay quote to understand, compare or negotiate: normalise CTC like for like (fixed, variable, PF, gratuity, bonuses), work out monthly take-home, read offer-letter clauses (notice, probation, non-compete, disclosures), handle competing offers and deadlines, and decide whether to switch or back out of a signed offer.
---

# Offer Evaluator

Turns offers into numbers people can actually compare, and catches the clauses that matter before signing. Pay-structure and tax details here are India-specific where marked; for other countries, look up the local equivalents first.

Part of a suite: **job-search-strategist** (search and interviews), **resume-docx-builder**, **job-switch-onboarding** (exit and joining).

## Principles

1. **Read the source documents, not the recruiter's summary.** The offer letter, the salary annexure and the last few payslips. Where two documents disagree (e.g. annexure vs letter), flag it and get the governing figure in writing.
2. **Compare like for like.** "CTC" means different things at different companies. Normalise before comparing anything.
3. **Fixed first.** Guaranteed pay is the anchor. Variable is a probability, not a number.
4. **Show the working.** Tables plus one chart where it helps. State every assumption (tax regime, basic %, bonus payout) and check the method against a real payslip when one exists.
5. **Facts, not leverage games.** Share real numbers when asked; never invent a competing offer or inflate current pay. It is verified.
6. **Never resign on a verbal offer.** Only a signed written offer letter counts.

## Step 1: Normalise every package

Build one table with a column per option (current job, each offer). Rows:

| Row | What to put |
|---|---|
| Cash fixed | Basic + allowances paid monthly (the "gross" on a payslip × 12) |
| Employer PF / pension | Often inside "fixed" in Indian offers (12% of basic) |
| Gratuity | Often inside "fixed" (~4.81% of basic in India), but only paid after the qualifying service period – exclude it from cash comparisons |
| **Total fixed as quoted** | The company's own figure, so the user can match it to the letter |
| Variable / bonus | Target %, "up to" vs target, typical payout history, **when eligibility starts** (many plans pay nothing in year one) |
| Joining bonus | Amount, when paid, and the clawback (often full gross repayable if leaving within 12 months or if checks fail) |
| Benefits | Medical cover (amount, who's covered), life and accident cover, allowances (shift, internet) |
| **Total CTC** | As quoted |

Then add the comparisons that matter:
- **Fixed vs fixed** on the same definition (say which: cash only, or incl. PF and gratuity).
- **% change vs current** for total, fixed and variable separately.
- **Year-one cash** (no variable if eligibility starts later; add the joining bonus).
- **Bonus break-even:** the payout % at which a higher-variable offer catches up with a higher-fixed one.

When the user quotes their own pay to an employer, give them an unambiguous phrasing: *"Gross fixed ₹X a year, excluding employer PF, gratuity and variable of up to ₹Y."* Don't let "basic" be confused with "fixed".

Reconcile CTC gaps for the user when two figures don't match (a fixed-pay gap in CTC terms often shrinks by roughly 40% by the time it reaches take-home): the bridge is employer PF and gratuity that never reach the bank, plus the user's own PF and the marginal tax on the difference.

## Step 2: Monthly take-home

Use `scripts/india_inhand.py` (India; edit the slab table for the current year – **always look up current slabs first**). It takes cash fixed, basic %, variable and regime, and returns monthly gross, employee PF, professional tax, income tax and in-hand, plus variable after tax at the marginal rate. Validate against a real payslip: if the method reproduces last month's net pay within a few hundred, say so; it builds trust.

Note what PF and gratuity are: savings and deferred pay, not lost money.

## Step 3: Read the offer letter clause by clause

Checklist (quote the exact clause and page when the user asks where something is):

- **Personal details:** name and date of birth exactly as on government ID. Errors here cause background-check and payroll problems; ask for a corrected letter before signing.
- **Grade and designation:** the exact grade, not just a title. Titles mean different levels at different firms.
- **Probation length and notice periods:** during probation and after confirmation, and any "the company may hold you until your assignment completes" or "notice depends on role code / separation policy" caveat. Ask HR to confirm the notice for the user's role in writing.
- **Notice buyout:** "or salary thereof" means pay in lieu may be possible, at the company's discretion.
- **Variable plan:** eligibility start, payout timing, employment-on-payment-date conditions.
- **Joining bonus clawback.**
- **Working hours and shifts:** weekly hours, shift requirement, shift allowance (often missing from the letter – ask).
- **Work model:** hybrid days are often only in a recruiter email; ask for them in writing.
- **Location and transfer:** boilerplate transfer clauses are normal in services firms; ask informally about expected base location.
- **Outside activities:** many letters require disclosure of side work (consulting, monetised channels) before joining – the offer may be contingent on it.
- **Exclusivity, non-compete, non-solicit:** read them; post-employment non-competes are often hard to enforce, but confidentiality, IP and non-solicitation of clients usually bind.
- **Independence rules (audit/Big 4 firms):** disclosure of investments, possible sale of shares in audit clients.
- **Background checks:** police clearance, previous-employer verification, document deadlines.
- **Acceptance deadline.**

## Step 4: Negotiate on facts

- **Ask once, with a reason:** "My current fixed is X; the other offer is Y fixed. Could you bring fixed closer to Z?"
- **Levers when CTC is "the max":** shift variable into fixed; a joining bonus to cover the year-one gap or a forfeited bonus; a higher grade or band (companies sometimes move a candidate from an individual-contributor band to a manager band to fit the pay); pro-rated variable from joining; certification sponsorship; notice-buyout reimbursement; base location and hybrid terms in writing.
- **Mention a competing offer as a fact with a deadline, not a bid:** "I've received another offer that I need to respond to by Saturday. Your role remains one I'm keen on – could your offer be released by Friday?" Don't name the company or figures unless asked.
- **When they say no, believe it** after one polite push, and decide on what's in writing.

## Step 5: Decide

Set a **switch rule** before offers arrive, e.g. "grade X or above, fixed at least ~10% above my best current option, written offer in hand." Weigh beyond pay: role scope and career direction, title and level, stability of the employer (revenue trend, restructuring), shifts and work-life balance, commute and work model, brand value on the CV, probation and notice terms. With equal pay, choose the role that builds the career the user wants.

**Timing with a signed offer and a later, better one:**
- Never delay or skip a confirmed joining for a maybe.
- If the better offer lands before joining, decline the first company promptly and politely.
- If it lands after joining, a short probation notice may allow a move – confirm the clause first, and see job-switch-onboarding for the resignation conversation.
- Declining a signed offer before joining is common and rarely pursued legally; the cost is the relationship. Do it early and honestly.

## Output

A short verdict first (which option wins on fixed, on expected total, on year one; the recommendation and why), then the normalised table, take-home table, a chart where it helps, clauses to clarify, and a draft clarification or negotiation email for the user to send.
