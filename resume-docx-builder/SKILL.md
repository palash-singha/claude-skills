---
name: resume-docx-builder
description: Use when generating or editing a resume as .docx/PDF: two-page ATS-friendly layout with docx-js, aligned company/date rows, single-line title, page-break hygiene and rendered visual checks.
---

# Resume DOCX Builder

A technical recipe for clean, two-page, ATS-friendly resumes. Content decisions come from the job-search strategy work. This skill is about building the file reliably.

**Content source rule:** every word on the resume comes from the user's confirmed evidence bank. If it doesn't exist yet, run the discovery interview first (see the `job-search-strategist` skill). Don't reuse wording or numbers from any template or example. Section headings, capability rows and subsection themes are chosen to fit the user's own profession and target role. The layout below is the stable part; the structure of the content is not.

## Content guardrails (check every build)

- **Retired claims and banned terms:** keep the user's list (figures they corrected, internal code names, version numbers or terms they don't want shown) and `grep` the PDF text for each one before sending.
- **Same fact, same wording** across every variant and every form already submitted.
- **Titles:** the functional title can describe the role, but never claim a title the user didn't hold. Background-check forms take the official designation, so the resume must not contradict it.
- **Production status:** don't present prototypes or personal automations as production systems.
- **Show first:** title line, summary and capability rows go to the user in chat for approval before the file is built.

## Stack

- **Build:** Node with `docx` (docx-js), run with `NODE_PATH=$(npm root -g) node build.js`.
- **Convert:** `soffice --headless --convert-to pdf file.docx`.
- **Verify:**
  - `pdfinfo` for the page count
  - `pdftotext -layout` for text checks
  - `pdftoppm -jpeg -r 75` to render pages, then view the images
- **Editing an existing .docx you didn't build:** unzip it, edit `word/document.xml` with exact string replacements, then re-zip. Diff the old and new `pdftotext` output to prove only the intended text changed.

## Layout standard

- A4 (11906 x 16838 twips). Margins about 600 top/bottom and 700 left/right.
- Calibri. Body size 19 half-points (9.5pt). Name 36. Section headings 22 in an accent colour, e.g. 1F3864, with a bottom border.
- **Title line:** one line only, size 17–20 depending on length. Check it: `pdftotext -layout` must show the title on a single line. Otherwise shorten it or drop a segment before shrinking below about 8.5pt.
- **Contact line:** City | Phone | Email | LinkedIn.
- **Sections:** Summary (2 short paragraphs), Core Capabilities (label: pipe-separated items, 4–6 rows), Experience, Certifications & Education.
- **Bullets:** justified, small spacing after. Keep each to 1–2 lines. If one wraps to a single orphan word, reword it.
- **Length:** two pages exactly. A half-empty page 2 is fine. Never three pages.
- **No graphics, columns or text boxes** that break ATS parsing.

## Critical layout fixes

1. **Company and date alignment:** use a borderless two-column table, not right-aligned tab stops. Tabs mis-render in Google Docs and on mobile.
2. **Keep headers with content:** set `keepNext` on sub-headings, on the paragraphs inside the company/date table cells, on the job-title paragraph and on the role intro. That stops a company header being stranded at the bottom of a page.
3. **Apostrophes in JS strings:** use the escape sequence `\u2019` (or escape them with a backslash). A raw `'` inside single-quoted strings breaks the build.
4. **Bullet numbering:** define one bullet numbering config (`LevelFormat.BULLET`, indent left 300, hanging 220).

## Helper skeleton

```js
const { Document, Packer, Paragraph, TextRun, AlignmentType, LevelFormat, BorderStyle, Table, TableRow, TableCell, WidthType } = require('docx');
const FONT='Calibri', ACCENT='1F3864', SZ=19, RIGHT_TAB=10506;
const t=(text,o={})=>new TextRun({text,font:FONT,size:SZ,...o});
const section=(x)=>new Paragraph({spacing:{before:160,after:80},border:{bottom:{style:BorderStyle.SINGLE,size:6,color:ACCENT,space:1}},children:[t(x,{bold:true,color:ACCENT,size:22})]});
const sub=(x)=>new Paragraph({keepNext:true,spacing:{before:80,after:30},children:[t(x,{bold:true,italics:true,color:ACCENT})]});
const bullet=(x)=>new Paragraph({numbering:{reference:'bullets',level:0},spacing:{after:30},alignment:AlignmentType.JUSTIFIED,children:[t(x)]});
const para=(c,o={})=>new Paragraph({spacing:{after:60},alignment:AlignmentType.JUSTIFIED,...o,children:Array.isArray(c)?c:[t(c)]});
const caps=(label,items)=>para([t(label+': ',{bold:true}),t(items)],{spacing:{after:40}});
const NOB={style:BorderStyle.NONE,size:0,color:'FFFFFF'};
const role=(company,place,title,intro)=>{
  const cell=(w,al,run)=>new TableCell({width:{size:w,type:WidthType.DXA},borders:{top:NOB,bottom:NOB,left:NOB,right:NOB},margins:{top:0,bottom:0,left:0,right:0},
    children:[new Paragraph({keepNext:true,keepLines:true,alignment:al,spacing:{before:100,after:0},children:[run]})]});
  const out=[new Table({width:{size:RIGHT_TAB,type:WidthType.DXA},columnWidths:[6206,RIGHT_TAB-6206],
      borders:{top:NOB,bottom:NOB,left:NOB,right:NOB,insideHorizontal:NOB,insideVertical:NOB},
      rows:[new TableRow({children:[cell(6206,AlignmentType.LEFT,t(company,{bold:true,color:ACCENT})),cell(RIGHT_TAB-6206,AlignmentType.RIGHT,t(place,{bold:true}))]})]}),
    new Paragraph({keepNext:true,spacing:{after:40},children:[t(title,{bold:true,italics:true})]})];
  if(intro) out.push(para(intro,{keepNext:true}));
  return out;
};
```

## Workflow

1. **First build:** create one script per role family, using the helper skeleton and content from the evidence bank. **Later builds:** copy the closest existing script for the role family and change only the content blocks: title, summary, capabilities, the bullets that differ.
2. **Edit with exact-string replacements.** Assert each target string exists exactly once before replacing it.
3. **Build, convert and run the checks:**
   - page count = 2
   - the title is one line
   - no orphaned headers
   - spot-check that removed claims are really gone, e.g. `grep` for old numbers or banned terms
4. **Render pages 1–2 as images** and look at them before sending.
5. **Name the output** by role family and date, or by target employer. Send the PDF, plus the .docx if the user wants to edit it.
