# Claude Skills for Job Seekers

Four [Claude skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) built from a real job switch: a layoff with a fixed end date, a soft market, competing offers, interviewing with an offer in hand, joining one company and moving to another within weeks. They turn an AI assistant into a disciplined partner for the whole journey, not just the resume.

## The journey

```
Role ending / exploring
        │
        ▼
job-search-strategist ──► resume-docx-builder
 (plan, fit, outreach,     (build the file)
  interviews)
        │
        ▼
offer-evaluator
 (compare, negotiate, read the letter, decide)
        │
        ▼
job-switch-onboarding
 (exit, resign, documents, background checks, first 90 days)
```

| Skill | What it does |
|---|---|
| [`job-search-strategist`](job-search-strategist/SKILL.md) | Triage the situation and deadline, run a discovery interview to build an evidence bank, plan channels and weekly targets, analyse JD fit, tailor resume variants, handle recruiter calls and outreach, prepare honest answers to awkward questions (layoffs, offer in hand, title vs designation), and coach interviews round by round with question banks, mock interviews and debriefs. |
| [`resume-docx-builder`](resume-docx-builder/SKILL.md) | Generate clean, two-page, ATS-friendly resumes as Word and PDF, with layout fixes, content guardrails and visual checks. |
| [`offer-evaluator`](offer-evaluator/SKILL.md) | Normalise offers like for like (fixed, variable, PF, gratuity, joining bonus), compute monthly take-home (includes an India calculator script), read offer-letter clauses before signing, negotiate on facts, handle competing deadlines, and decide with a switch rule. |
| [`job-switch-onboarding`](job-switch-onboarding/SKILL.md) | Review a separation or settlement, resign cleanly (even during probation), collect letters and PF records, turn the new employer's emails into one tracker, prepare background-check forms and documents, and plan the first 90 days. |

## How this is different

There's no shortage of AI job tools. Most of them automate the mechanics: auto-apply, scrape listings, rewrite your resume until it echoes the job description. These skills focus on judgment instead: what actually moves the needle and what turns out to be noise.

- **Judgment, not automation.** Helps you decide *what* to say and *where* to aim, not just how many applications to fire off.
- **Won't parrot the job description.** Tailoring keeps your real strengths visible. A resume that mirrors the JD word for word reads as desperate, and recruiters notice.
- **Stories *and* numbers.** Quantified wins where they're real, plain-English impact where they aren't. No forced metrics, no filler.
- **The whole journey.** From the first search to your first 90 days in the new role, not just the resume.
- **Free and open.** No sign-up, no browser extension. Your career details stay in your own Claude conversation.

### What it doesn't do

- Apply to jobs on your behalf
- Scrape LinkedIn or contact people for you
- Promise interviews in X days

If you want a tool that does the busywork for you, there are plenty of good ones. Use this one when you want to get the strategy right first.

## Works for any background

The skills contain no one's resume, pay or history. They start by interviewing you and build everything only from your confirmed facts. Pay, tax, PF and document guidance is India-specific where marked; the method works anywhere, with local rules looked up first.

## Principles baked in

- **Truth first:** no invented claims, reasons, offers or documents. Every line should survive an interview and a background check.
- **Ask before writing:** gaps get a question, not a guess.
- **Consistency:** the same fact reads the same way on every resume and form.
- **Like-for-like numbers:** fixed vs fixed, assumptions stated, variable treated as a probability.
- **You stay in control:** drafts first; nothing is sent, submitted or signed without your approval.

## How to install (Claude app)

1. Download this repository (**Code > Download ZIP**) and unzip it.
2. Zip **one skill folder** at a time, e.g. `offer-evaluator` with its `SKILL.md` and subfolders inside.
3. In Claude, go to **Customize > Skills** and upload the ZIP. Code execution must be enabled.
4. Repeat for the other skills. Install all four so they can hand off to each other.

**Claude Code:** copy the skill folders into `~/.claude/skills/` (personal) or `.claude/skills/` in a project.

## Tips for best results

- Give Claude your real career facts once, plus appraisals and payslips; let the skills reuse them.
- Share full job descriptions and full offer letters, not summaries.
- Connect your email and cloud storage if you want Claude to find recruiter emails and documents for you. Keep sensitive files private and check your AI privacy settings first.
- Tax slabs, visa rules and statutory limits change every year: the skills tell Claude to look up current figures, and you should verify anything you act on.

## License

MIT. Free to use, adapt and share.
