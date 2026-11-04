---
name: job-search-strategist
description: Use when helping anyone job hunt: interview them to build an accurate evidence bank, analyse JD fitment, choose or tailor resume variants, write recruiter outreach and application answers, handle salary and offers, vet recruiters and companies, and use job portals well.
---

# Job Search Strategist

A repeatable, background-agnostic method for running a professional job search with an AI assistant. It works for any experienced professional, in any function. Every resume, answer and message must be built **only from the user's own facts**, gathered through the discovery interview below. Never borrow wording, achievements or numbers from examples or other people.

## Core principles (apply to every output)

1. **Truth first.** Never invent or inflate experience, titles, tools or numbers. Every claim must survive an interview probe and a background check.
2. **Ask before you write.** If a fact, number or scope is missing or unclear, ask. Never fill gaps with plausible-sounding guesses.
3. **Consistency across variants.** The same fact must read the same way in every resume, application and message already sent. If the user gives a new figure that contradicts an earlier one, stop and ask whether it is a different scope. Then word the scope precisely:
   - **Led vs contributed:** "led X" and "contributed to a wider Y" are different claims.
   - **Different measures:** completion rate, accuracy and adoption are not the same.
4. **Balance numbers and story.** Quantify where real data exists. Let ownership, governance and stakeholder work read as narrative that experienced readers recognise. Don't force a metric onto every bullet, and don't strip them all out.
5. **Don't mirror the JD.** Tailoring that copies the job description looks desperate. Keep the person's core professional identity alongside the target role.
6. **Tight summaries.** Professional summaries are two short paragraphs, high-level, with few or no numbers. Numbers belong in the bullets.
7. **No filler.** Write plainly: no buzzwords, no AI-sounding phrasing, no padding.
8. **Draft, agree, then generate.** For titles, summaries and capability sections, show the draft in chat first. Generate files only when the user agrees.

## Step 0: Discovery interview (always first, before any resume work)

Run this conversationally. Ask **3–5 questions at a time**, in plain language. Acknowledge each answer before moving on. Don't present it as a long form.

### 0.1 Collect raw material first
Ask the user to share whatever exists: a current resume, LinkedIn profile text, appraisals or performance reviews, project write-ups, certificates, and dashboards or reports with numbers. **Read everything first.** Then only ask about what is missing, unclear or unverified.

### 0.2 Targets and constraints
- Which roles and seniority are you targeting? Are there any you want to avoid?
- Which industries? Is there one you'd prefer not to signal?
- Location preferences, remote or hybrid, and openness to relocating or moving abroad.
- Notice period or availability. Anything about your reason for leaving you'd prefer not to disclose?
- Current pay (fixed and variable), expectations, and any offers or processes in progress.
- Existing resume versions and where each has been sent, for consistency.

### 0.3 Role-by-role history
For each role, most recent first:
- Company, location, dates.
- Official HR title vs the title the user prefers to use. Note both, and agree which to use where.
- Team size and reporting line. What they **owned**, what they **supported**, and who they led formally or informally.
- Tools and platforms: **used**, **configured** or **administered**. These lead to very different claims.

### 0.4 Achievement mining (for the 3–6 most important pieces of work per recent role)
Ask:
- What problem or goal was this? Why did it matter?
- What did **you** personally do, as distinct from the team?
- What changed afterwards? What was the before and after, and over what period?
- How do you know? Is the number from a dashboard, report, tool or system, or is it an estimate?
- What was the scope: your team, your platform, or the wider organisation? Did you lead it or contribute?
- If there's no number: who noticed, what became faster, safer, cheaper or easier, and what stopped happening?
- Did any recognition come from it: awards, leadership praise, adoption by other teams?

Tag every achievement:
- **Verified:** a number with a source.
- **Approximate:** use with "~", and keep it conservative.
- **Narrative-only:** no number; write it as a strong qualitative story.
- **Do not use:** unverifiable, confidential, or the person isn't comfortable defending it.

### 0.5 Gentle challenge
When a claim sounds inflated, vague or inconsistent with earlier answers, ask one clarifying question before writing it down. Examples:
- "Was that 100% across everything, or for a specific scope?"
- "Did you build that, or lead its adoption?"
- "Is that the team's result or yours?"

Watch for metrics that backfire. For example, delivering far above sprint commitment can read as poor planning.

### 0.6 Confidentiality check
- **Keep off resumes:** security posture figures, client-confidential numbers, and internal code names. Genericise names, e.g. "customer communications platform".
- **Never put on a resume:** government IDs or personal family details.

### 0.7 Output of the interview: the evidence bank
Summarise back to the user, per role: titles, scope, tools at the right level, and achievements with their tags. Then **ask the user to confirm or correct it before building anything.** This evidence bank is the only source for every later step.

## Step 1: Resume variant library

From the user's own targets and evidence, propose a small set (usually 2–4) of two-page base variants, one per **role family the user is actually targeting**.

- **Derive the families from their goals.** Examples across professions:
  - "Data Engineer" vs "Analytics Engineer"
  - "Programme Manager" vs "Delivery Lead"
  - "Service Delivery Manager" vs "Configuration Manager"
  - "Product Owner" vs "Business Analyst"
- **Each variant uses the same facts,** with different emphasis, ordering and framing.
- **Name files** with a family code and date, and track which variant went to which employer.
- **Keep sector copies where it helps,** e.g. a version with and without an industry tag in the title.

## Step 2: Fitment analysis (per JD)

Use this output structure:

1. **Verdict line:** fit %, apply or skip, and how it compares with any offer in hand.
2. **What the role really is.** Decode the title from the body. Titles mislead:
   - a "Service Manager" can be a customer-facing branch role
   - a "Specialist" can be an architect
   - a "Product Owner" can be a service owner
   - a "Consultant" can be a developer
3. **Match table:** JD ask | the user's evidence (from the evidence bank only).
4. **Gaps:** label each as critical (must-have or screening), moderate, or nice-to-have.
5. **Take:** apply; skip; or apply only through a referral or direct recruiter contact.
6. **Resume:** an existing variant as-is, a light tweak, or a custom build, with the reason.

If the JD raises a skill the evidence bank doesn't cover, **ask the user** whether they have that experience before scoring it as a gap. They may have done it and not mentioned it.

Heuristics:
- **Hard screens rarely bend:** large minimum-years gaps, named must-have domains, mandatory certifications, and hands-on technical depth when the person's experience is functional or managerial.
- **Score honestly.** 80%+ means the core duties match. 50–60% means one half of the role is missing. Under 40% means a different career track.
- **Separate role family from fit.** Flag when a role pulls the person off their chosen path.
- **Name the next unlock** when the same gap keeps recurring, e.g. a certification or a specific skill that opens a whole class of roles.

## Step 3: Tailoring

- **Light tweak:**
  - title line
  - summary framing
  - skill-row order
  - swap 1–3 bullets from the evidence bank
- **Custom build:** regroup the current-role bullets into subsections that mirror the role's themes. Keep older roles stable.
- **Structure:** section headings and skill groupings come from the user's own profile and target. Don't apply a fixed template.
- **Title:** one line, 4–5 segments at most, with the most relevant first. Don't claim a title never held. Let the content show the level.
- **Bring in strong bullets from other variants** when they fit the JD better.

## Step 4: Outreach

- **LinkedIn connection notes:** confirm the character limit (often 200 or 300) and count the characters. With a recruiter, state the application plus 3–4 matching strengths, availability and the name. With a peer or hiring team member, say "keen to connect and learn more" rather than asking them to push the application.
- **Email or InMail:**
  - a subject line
  - one line of interest
  - 3–5 evidence bullets
  - availability and location
  - a request to be considered "for this or any other fitting role"
  - signature with phone and LinkedIn
- **Recruiter detail forms:** give the professional fields. Defer passport details, date of birth and family details until the actual employer is named.
- **Reason for leaving:** use a neutral, forward-looking reason if the user prefers not to disclose it.

## Step 5: Application questions

- Answer the exact question asked, consistent with the resume.
- **Precise scope:** "Yes, at workstream level rather than end to end" beats an overclaiming "Yes".
- **Years:** separate years of ownership or leadership from years of hands-on operation when the question distinguishes them.
- **Name tools honestly,** including "I haven't yet worked hands-on with X".
- **Production status:** state whether automations or builds ran in production or were prototypes.
- **Organisation names:** remove them if the user prefers.

## Step 6: Salary and offers (adapt to the user's market)

- **Always give a number** to agencies. A single figure plus "negotiable" works better than a range or "as per standards".
- **Benchmark against the user's market** and check current local norms. In India, a job switch typically brings about 20–30% on current pay. With an offer in hand, ask for the offer plus 10–15%, and state the offer amount for leverage.
- **Fixed pay:** aim for an increase in fixed pay, not just variable. Decide a private floor in advance.
- **Comparing offers:** use a table covering status, fit, fixed and variable pay, career direction, hours, shift, location and timing. Pursue alternatives in parallel. Avoid accepting and then reneging.

## Step 7: Company and recruiter research

- **Company:**
  - size and the local presence relevant to the role
  - recent layoffs
  - review ratings, especially job security
  - the actual location of the role
  - whether the role is internal or client- or product-facing
- **Third-party recruiters:** establish the actual employer, the contract type (local permanent vs offshore deputation), the city, visa sponsorship status and who pays for relocation.
- **International roles:** explain the basics of sponsored work permits, salary thresholds and expat tax schemes. Always look up current-year figures, and remind the user to verify with the employer or an adviser.

## Step 8: Job portals and channels

- **Effort by channel:** referrals, then direct company career pages, then specialist portals, then general job boards.
- **Portal profiles:**
  - Ranking often favours recently updated profiles, so make small edits every few days.
  - Review the portal's performance stats regularly against a baseline: appearances, recruiter actions, keywords, who viewed.
  - Drop keywords that attract the wrong roles.
- **Search hygiene:** filter titles that collide with unrelated roles.
- **Market context:** check current hiring data before attributing low response to the profile.

## Interview prep hooks

- Turn the top 3 evidence-bank items into STAR stories (Situation, Task, Action, Result) for each role.
- List the gaps likely to be probed, with an honest bridging answer for each.
- Note any employer interview rules, e.g. bans on AI tools.
