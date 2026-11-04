# Claude Skills for Job Seekers

Two [Claude skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) built from a real, hands-on job search. They turn an AI assistant into a disciplined job-search partner: honest, consistent and practical.

| Skill | What it does |
|---|---|
| [`job-search-strategist`](job-search-strategist/SKILL.md) | The method: interview you to build an accurate evidence bank of your own experience and achievements, keep a library of resume variants, score fit against a job description, decide when to tailor or build a custom resume, write recruiter outreach, answer application questions, handle salary and offers, vet recruiters and companies, and use job portals well. |
| [`resume-docx-builder`](resume-docx-builder/SKILL.md) | The craft: generate clean, two-page, ATS-friendly resumes as Word and PDF files, with layout fixes for date alignment on mobile, headers that stay with their content, single-line titles and visual checks. |

## Works for any background

The skills don't contain anyone's resume. They start with a short **discovery interview**: your targets, your role history, and the achievements behind your numbers. Everything is built only from your confirmed answers. Service management, product, engineering, data, operations: the method is the same, and the resume is yours.

## Principles baked in

- **Truth first:** no invented or inflated claims. Every line should survive an interview.
- **Ask before writing:** gaps get a question, not a guess.
- **Consistency:** the same fact reads the same way in every resume and application.
- **Balance:** real metrics where they exist, plain narrative where they don't.
- **No JD mirroring:** tailor without looking desperate, and keep your core identity.
- **Draft, agree, then generate:** nothing gets built until you've approved the wording.

## How to install (Claude app)

1. Download this repository (**Code > Download ZIP**) and unzip it.
2. Zip **one skill folder** at a time, for example the `job-search-strategist` folder with its `SKILL.md` inside.
3. In Claude, go to **Customize > Skills** and upload the ZIP. Code execution must be enabled.
4. Repeat for the other skill.

Claude uses a skill automatically when your request matches it, e.g. "analyse this job description" or "build my resume as a PDF".

**Claude Code:** copy the skill folders into `~/.claude/skills/` (personal) or `.claude/skills/` in a project.

## Tips for best results

- Give Claude your real career facts once: roles, dates, projects, verified numbers. Let the skill reuse them.
- Share full job descriptions, not just titles.
- Salary guidance uses Indian market norms. Adjust for your location.

## License

MIT. Free to use, adapt and share.
