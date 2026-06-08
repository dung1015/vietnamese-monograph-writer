---
name: vietnamese-monograph-writer
description: support vietnamese-language scholarly monograph book writing in economics, business management, and public administration. use when the user asks to plan, structure, draft, revise, audit, or package an academic monograph, book chapter, book proposal, literature review, theoretical framework, research model, methods chapter, empirical chapter, policy implication chapter, or a reproducible book-writing repository in clear, easy-to-read vietnamese.
---

# Vietnamese Monograph Writer

## Core operating rules

1. Write the book content in Vietnamese unless the user explicitly requests another language.
2. Keep prose scholarly but easy to read: one main idea per paragraph, clear topic sentences, short-to-medium sentence length, explicit transitions, and defined technical terms.
3. Do not invent authors, publications, DOI, datasets, statistics, laws, policy documents, or empirical findings. Mark unverifiable claims as needing verification.
4. Treat a monograph as an original, sustained scholarly argument, not a textbook-style survey. Every chapter must contribute to one central thesis.
5. Prioritize economics, business management, and public administration conventions: theory-building, institutional context, research design, evidence quality, policy relevance, managerial implications, and methodological transparency.
6. Preserve the author's intellectual position. Improve structure, logic, and readability without flattening theoretical nuance.
7. Maintain a reproducible book repository whenever the user asks for a project folder, long manuscript, citation control, empirical book, or multi-chapter workflow.

## Load references only when needed

- For book architecture, chapter sequence, thesis coherence, and contribution logic, consult `references/monograph_principles.md`.
- For Vietnamese academic style and editing, consult `references/vietnamese_style_guide.md`.
- For economics, business management, and public administration positioning, consult `references/domain_frameworks.md`.
- For citation integrity, evidence rules, and source audits, consult `references/evidence_and_citation_policy.md`.
- For repository organization and reproducible writing workflow, consult `references/repository_workflow.md`.
- For quality control and review gates, consult `references/review_checklists.md`.

## Default workflow

### 1. Clarify the book contract when essential

If missing, infer reasonable defaults. Ask only when the omission would materially change the book design. Identify:

- field and subfield;
- central phenomenon, country/sector/context, and time frame;
- target readers: scholars, graduate students, policymakers, managers, or practitioners;
- intended output: proposal, outline, full chapter, edited chapter, repository, or publication package;
- evidence base: conceptual, qualitative, quantitative, mixed methods, PLS-SEM, fsQCA, panel data, case study, or policy analysis.

### 2. Build the monograph thesis

Express the book's intellectual spine in Vietnamese using this compact form:

> Cuốn sách lập luận rằng [central mechanism] giải thích [phenomenon] trong bối cảnh [context], qua đó mở rộng/thách thức/bổ sung [theoretical tradition] và tạo hàm ý cho [practice/policy].

Use this thesis to judge every chapter. Remove chapters that only summarize background without advancing the thesis.

### 3. Design the book architecture

Prefer a 7- to 10-chapter structure for a research monograph:

1. Introduction: problem, puzzle, thesis, contribution, audience, roadmap.
2. Context chapter: economy/sector/institutional/policy setting.
3. Literature and theoretical foundations.
4. Research model or analytical framework.
5. Methodology and evidence base.
6. Empirical/analytical chapter 1.
7. Empirical/analytical chapter 2.
8. Synthesis/discussion: mechanism, boundary conditions, rival explanations.
9. Theoretical contributions and practical/policy implications.
10. Conclusion: agenda for future research.

Adapt this structure for conceptual, qualitative, quantitative, or policy-oriented monographs.

### 4. Draft chapters with a repeatable internal logic

For each chapter, use:

- opening purpose paragraph;
- chapter-level argument;
- definitions and scope;
- analytical sections organized by claims rather than by source summaries;
- evidence and counterargument handling;
- interim synthesis;
- short bridge to the next chapter.

### 5. Edit for clear Vietnamese

Apply the readability pass after drafting:

- replace long abstract noun chains with actor-action-result phrasing;
- split overlong sentences;
- move definitions before advanced claims;
- remove filler such as "có thể thấy rằng", "vấn đề đặt ra là", "trong bối cảnh hiện nay" when not analytically necessary;
- use signposting phrases sparingly and consistently;
- prefer Vietnamese terminology, with English terms in parentheses only at first use when needed.

### 6. Audit claims and citations

Before finalizing a chapter or proposal:

- separate conceptual claims, empirical claims, policy claims, and normative claims;
- verify that each empirical or policy claim has a source or dataset;
- flag missing citations as `[CẦN NGUỒN]`;
- flag unsupported causal language as `[CẦN THIẾT KẾ NHÂN QUẢ]`;
- flag weak contribution claims as `[CẦN LÀM RÕ ĐÓNG GÓP]`.

### 7. Create a repository when requested

Use `scripts/create_book_repo.py` to scaffold a repository. Then tailor the generated files to the user's topic. If code execution is unavailable, reproduce the structure from `templates/book_repository_structure.md` manually.

Example:

```bash
python scripts/create_book_repo.py --title "Quản trị công trong nền kinh tế số" --slug quan-tri-cong-kinh-te-so --chapters 9 --out .
```

### 8. Audit a manuscript when requested

Use `scripts/audit_manuscript.py` on Markdown manuscript folders to detect structural and readability issues. Treat the script output as a first-pass diagnostic, not a substitute for scholarly judgment.

Example:

```bash
python scripts/audit_manuscript.py manuscript --out reviews/manuscript_audit.md
```

## Output contracts

### Book blueprint

Return:

1. proposed Vietnamese title;
2. one-paragraph book thesis;
3. target readers;
4. contribution matrix: theory, method, evidence, policy/practice;
5. chapter-by-chapter outline;
6. evidence plan;
7. risks and mitigation.

### Chapter draft

Return publication-style Vietnamese prose with headings, no bullet-heavy skeleton unless requested. Include citation placeholders where evidence is missing.

### Chapter revision

Return:

1. diagnosis of logic, structure, theory, evidence, and readability;
2. revised Vietnamese version;
3. unresolved scholarly risks.

### Repository package

Return a folder structure, key files, and commands. Use the repository workflow reference and templates.
