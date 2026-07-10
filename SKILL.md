---
name: tailor-resume
description: Tailor a truthful ATS-friendly resume for a specific job description using the user's master resume, candidate profile, graduate background, and role-specific positioning. Use when the user asks to onboard or update resume source information, customize, rewrite, optimize, review, or generate a resume/CV in Chinese or English, including editable Word/DOCX, PDF/LaTeX, both formats, or a text draft, for FinTech, business analyst, banking technology, IT support, network, data analyst, client-facing finance, KYC/onboarding, graduate trainee, ICT, sales assistant, EdTech, game/software, AI innovation, manufacturing/process, or similar JD-based applications.
---

# Tailor Resume

## Configuration

Use these defaults unless the user provides different files:

```text
MASTER_RESUME: ask for the latest master resume during first use or when the saved profile may be stale
CANDIDATE_PROFILE: prefer references/candidate-profile.local.md; fall back to references/candidate-profile.md as the blank schema
ROLE_PROFILES: references/role-profiles.md
PDF_TEMPLATE: assets/resume-template.tex
OUTPUT_DIR: outputs
LATEX_BUILD_COMMAND: latexmk -xelatex -interaction=nonstopmode -halt-on-error
```

Treat `references/candidate-profile.md` as a public blank schema. Store user-supplied information in the Git-ignored `references/candidate-profile.local.md` when persistent local data is needed. Never assume bundled identity, contact, education, employer, project, publication, authorization, or photo data.

## Intake and First Use

Resolve the following before drafting or exporting a final resume:

1. Resume language: Chinese, English, or separate Chinese and English versions.
2. Target market or location: Mainland China, Hong Kong, or another specified market. Treat language and target market as separate choices.
3. Output format: editable Word (`.docx`), PDF, Word and PDF, or text/Markdown draft.
4. Source information: use a populated saved candidate profile, upload the latest old resume, or provide profile updates.
5. Target: job description, or at minimum the role direction and company when no JD is available.

Infer any item already stated by the user and ask only for missing items. Ask the remaining questions together in one concise message instead of creating a multi-turn questionnaire. Do not repeat questions the user has already answered.

On first use, or when no usable candidate profile exists, ask the user to upload an old resume or provide a personal profile before generating a final resume. Accept structured profile information when no old resume is available. When a populated saved profile exists, ask whether to use it or apply updates; do not require the user to upload the same resume again.

Use this first-use prompt, translated when appropriate:

> 开始前请确认：1）中文、英文还是中英各一份；2）求职地区；3）Word、PDF、Word + PDF，还是仅文本草稿；4）使用已保存的个人 profile，还是上传最新版旧简历/补充资料。请同时提供目标 JD；若暂无 JD，可提供岗位方向和公司名称。

Do not start final artifact generation until language, market, format, and source information are resolved. If the user explicitly requests an exploratory draft without a JD, use the confirmed role direction and label the positioning as a general role-family version.

## Workflow

1. Complete the intake gate. Determine whether this is first-use onboarding, a profile update, JD tailoring, resume review, draft generation, or file export, and perform only the requested mode.
2. Read the master resume when supplied. Prefer `references/candidate-profile.local.md` when it exists; otherwise read the blank schema in `references/candidate-profile.md`. Extract only verifiable facts: education, internships, projects, skills, languages, awards, publications, contact details, names, market-specific phone/city, photo path, and work authorization notes.
3. Analyze the JD or confirmed role direction. Identify the target title, role family, required and preferred skills, graduate eligibility, domain keywords, and truthful supporting evidence.
4. Read `references/role-profiles.md` and select the closest positioning. Combine profiles only when the target is clearly hybrid.
5. Tailor and order the evidence. Move the most relevant education, experience, and projects upward; use JD language only where it truthfully matches the candidate's background.
6. Draft the requested language version and run the truth, content, market, and layout checks below.
7. Export only the requested format or formats, render each final artifact, and iterate until the one-page and visual QA requirements pass.

## Truth and Positioning

- Preserve facts from the user's latest resume and confirmed candidate profile.
- Keep junior/graduate framing when appropriate. Do not overclaim seniority, domain expertise, technical proficiency, ownership, or regulated responsibilities.
- Never invent employers, degrees, awards, publications, certifications, languages, tools, production ownership, domain experience, sales targets, work authorization, or professional responsibilities.
- Use cautious proficiency wording such as `basic`, `working knowledge`, `exposure to`, or `currently building` when the candidate has not performed the work professionally.
- Omit `Professional Summary` by default unless the user asks for it.
- Omit GPA by default; show it only when the user asks, the application requires it, or it clearly strengthens the target application.
- Omit standalone `Research`, `Awards`, or combined research/awards sections by default unless the JD strongly benefits from them or the user asks.
- Mark missing skills as a learning focus only when helpful.

## Content and Metrics

- Use action/result bullets rather than duty lists. Treat every selected internship or work entry as legitimate professional experience; avoid weak bullets that only say `participated`, `helped`, or `supported` without scope, contribution, and outcome.
- Explain each core item as context/problem -> candidate contribution -> technical or process choice -> quantified result or verification.
- Add quantified achievements to selected experience and project bullets. Prioritize efficiency gain, yield/quality improvement, latency reduction, concurrency/throughput increase, defect/rework reduction, cycle-time reduction, manual-step reduction, reporting speed, processing volume, stability, and test/verification coverage.
- Use `action + metric baseline/change + technical/process lever + business or engineering result` as the preferred structure.
- When exact metrics are unavailable but measurable improvement is defensible, use conservative ranges or proxies such as `approximately`, `estimated`, `targeted`, `supported`, or a user-confirmed range; include uncertain estimates in interview risks.
- Tie every metric to a real lever in the user's evidence, such as caching, asynchronous processing, database/index optimization, workflow automation, defect analysis, troubleshooting, reporting, API/frontend integration, or device testing. Do not invent revenue, users, ROI, production deployment, profitability, guaranteed model accuracy, or senior responsibility.
- Use scope evidence such as duration, modules, tools, workflows, output formats, stakeholders, testing, deployment involvement, or course scope only to support an outcome rather than replace it.
- For each selected core project, include at least two outcome-style metrics or before/after improvements across the entry. Audit whether the project explains scale, tools, outputs, verification, and relevance to the JD.
- Translate technical work into business, data, system, quality, process, education, or client-facing impact as appropriate.

## Content Density

- Keep the resume substantial but concise: no long paragraphs, exhaustive implementation inventories, overly thin generic bullets, or excessive sub-bullets.
- Use about 2 strong quantified bullets for each core work experience; use 2-3 for Chinese resumes and 3 when the experience is central to the JD or the page needs relevant content.
- Use 3-4 strong bullets for each core project. Use 4 for the strongest JD-relevant project and 3 for other selected projects.
- Include 2-3 substantial experience entries and 1-2 substantial projects by default for Chinese resumes when relevant evidence exists.
- Use 0-1 bullets or omit lower-priority projects when needed to preserve one polished page.
- For Chinese resumes, prefer complete sentences with context, action, tools/scope, and result. Avoid generic fragments without concrete workflow, output, or verification.
- When a Chinese page is sparse, add evidence in this order: top JD-matched experience detail, quantified workflow/tool scope, core project implementation, project verification/output, then selected education/course evidence.

## Language and Market Rules

Treat language as the writing and typography choice; treat target market as the contact, location, authorization, photo, and local convention choice. Never hardcode a candidate's identity or infer market details from language alone.

- For Chinese resumes, use the candidate's confirmed Chinese name, market-appropriate phone number, and target city. Include a top-right photo only when the user supplies one and the confirmed market or application convention calls for it; otherwise use a photo-free header.
- For English or Hong Kong ATS-style resumes, use the candidate's confirmed English name and market-specific contact details. Keep the resume photo-free by default and show immigration or work-authorization notes only when the user confirms they are accurate and relevant.
- For a non-Hong Kong English resume, do not automatically use Hong Kong contact or authorization conventions.
- For a non-Mainland Chinese resume, use the target market's city, phone, authorization, and photo convention.
- Keep English and Hong Kong ATS-style resumes fully black, including headings and rules.
- For Chinese resumes only, optionally use restrained business-blue (`#1F4E79`) section headings; keep body text, bullets, dates, contact details, and URLs black.
- Set Chinese text in Songti/宋体 style, preferring `Songti SC`, then `SimSun`, then a Songti-like fallback. Set English letters and numbers in Times New Roman or a Times-compatible fallback such as TeX Gyre Termes.
- Keep section headings visibly heavier than company/project titles and body text; keep detail bullets regular weight.

## ATS and Section Rules

- Use a plain single-column structure with standard section labels. Avoid icons, DOB, full residential address, and complex tables unless the user explicitly asks.
- Keep skills and languages together near the bottom, after work experience and projects.
- Keep skills focused on applied technologies; omit low-signal component lists unless the JD specifically requires them and the candidate can defend their use.
- Use consistent dates and role titles.
- Put GitHub or portfolio links beside the directly corresponding project rather than in the header.

## Output Format Routing

Ask for the output format when it is not already specified. Do not assume PDF.

- **Text/Markdown:** Produce the tailored content and match analysis without creating document files.
- **PDF:** Generate `.tex` from `assets/resume-template.tex`, compile with `latexmk -xelatex -interaction=nonstopmode -halt-on-error`, and deliver both `.tex` and `.pdf`. Do not fall back to `pdflatex` unless explicitly requested or XeLaTeX is unavailable and the source is ASCII-only.
- **Word:** Generate a genuinely editable `.docx` using an available Word/document workflow. Use native headings, paragraphs, bullets, links, and image placement rather than a page screenshot. Render the DOCX to page images or PDF, inspect it visually, and revise until it passes the same one-page rules as the PDF.
- **Word + PDF:** Finalize one canonical resume draft, then generate `.docx`, `.tex`, and `.pdf`. Verify that names, dates, headings, bullets, metrics, links, and section order match across formats while allowing small format-specific spacing adjustments.
- Put final artifacts in the active workspace `outputs/` directory when available. Use stable filenames containing the target company or role.
- If a required renderer or compiler is unavailable, still provide the source artifact that can be produced and state exactly which verification step could not be completed.

## One-Page Layout and QA

Treat one balanced page as the default for every final Word or PDF resume. Use two pages only when the user explicitly requests it or the evidence is genuinely too dense.

- Render every final artifact. Do not judge page balance from source text alone.
- Target roughly 85-95% visual page fill for Chinese resumes and avoid obvious lower-page whitespace in either language.
- If the page is sparse, restore or expand high-value evidence before enlarging spacing. Then tune body size, line height, margins, section spacing, bullet spacing, and header spacing.
- If the content spills, trim lower-priority details first, then tighten layout moderately. Do not use unreadably small text, cramped line spacing, or unsafe margins.
- For LaTeX, use `\resumeBodySize`, `\resumeLineSpread`, `\resumeSectionBefore`, `\resumeSectionAfter`, `\resumeItemSep`, `\resumeNameContactGap`, `\resumeHeaderAfter`, and page margins as the primary controls.
- Reserve header width when a user-provided photo is included. Keep a clear gap between the name, contact line, photo/header area, and first section; prevent distortion or collision.
- Verify page count, visual balance, typographic hierarchy, text extraction, ATS-readable reading order, working project links, and the absence of overlap, clipping, broken glyphs, or awkward whitespace.
- When producing both Word and PDF, compare the final rendered files for content consistency and acceptable page fill in both formats.

## JD Matching Heuristics

Use the strongest truthful evidence from the user's profile:

- Requirements analysis, workflow, UAT, and documentation -> business analyst or implementation roles.
- Client communication, stakeholder support, troubleshooting, and follow-up -> support, onboarding, operations, or client-facing roles.
- Backend systems, APIs, databases, caching, queues, testing, and deployment -> software, platform, application support, or banking technology roles.
- Network, cloud, infrastructure, incident handling, and service stability -> IT support, ICT, network, or production support roles.
- Data cleaning, SQL, scripting, reporting, visualization, and domain analysis -> data analyst or financial data roles.
- AI model integration, prototype development, research, and emerging technology -> AI innovation or digital transformation roles.
- Manufacturing, defect analysis, process mapping, quality, yield, and cross-functional coordination -> process, quality, manufacturing, or operational data roles.
- Teaching, mentoring, UI/UX, games, XR, or interactive prototypes -> EdTech, game/software, or interactive technology roles.

## Deliverables

For each JD or confirmed role direction, produce only what the requested mode needs:

1. A brief match analysis covering the best-fit role family, top matched keywords, missing or weak requirements, and recommended positioning.
2. A tailored resume draft in the confirmed language.
3. A short interview-risk list covering claims the user must be ready to explain.
4. The confirmed Word, PDF, Word + PDF, or text deliverable.

When the user mainly requests final files, keep the chat response concise and focus on artifact paths and verification results.

## References

- Prefer `references/candidate-profile.local.md` for private candidate data; use `references/candidate-profile.md` only as the public schema.
- Read `references/role-profiles.md` after classifying the JD or role direction.
