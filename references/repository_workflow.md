# Repository Workflow for Vietnamese Monograph Projects

## Repository principles

A monograph repository should make the book project understandable, reproducible, auditable, and easy to maintain. Use a structure that separates manuscript text, references, data, analysis, figures, tables, reviews, and publisher materials.

## Default repository structure

```text
book-slug/
├── README.md
├── book.yaml
├── manuscript/
│   ├── 00_front_matter.md
│   ├── 01_chuong_1_gioi_thieu.md
│   ├── 02_chuong_2_boi_canh.md
│   ├── 03_chuong_3_co_so_ly_thuyet.md
│   ├── 04_chuong_4_mo_hinh_phuong_phap.md
│   ├── 05_chuong_5_phan_tich_1.md
│   ├── 06_chuong_6_phan_tich_2.md
│   ├── 07_chuong_7_thao_luan.md
│   ├── 08_chuong_8_ham_y_ket_luan.md
│   └── 99_back_matter.md
├── literature/
│   ├── references.bib
│   ├── literature_matrix.csv
│   └── citation_audit.csv
├── data/
│   ├── README.md
│   ├── raw/
│   ├── processed/
│   └── codebook/
├── analysis/
│   ├── scripts/
│   ├── outputs/
│   └── logs/
├── figures/
├── tables/
├── appendices/
├── reviews/
│   ├── chapter_review_checklist.md
│   └── manuscript_audit.md
├── publisher/
│   ├── book_proposal.md
│   ├── synopsis.md
│   └── author_bio.md
└── admin/
    ├── timeline.md
    └── permissions_log.md
```

## File naming rules

- Use lowercase ASCII filenames for compatibility.
- Use chapter numbers with two digits.
- Keep Vietnamese diacritics inside the manuscript text, not filenames.
- Keep one chapter per Markdown file unless the user specifies another format.

## README sections

1. Book title and subtitle
2. Central thesis
3. Field and audience
4. Chapter map
5. Evidence base
6. Repository structure
7. Writing workflow
8. Citation and data policy
9. Version history

## Writing workflow

1. Create `book.yaml` with title, subtitle, thesis, field, audience, methods, citation style, and chapter list.
2. Draft chapter skeletons in `manuscript/`.
3. Build `literature/literature_matrix.csv` before writing the literature chapter.
4. Place data documentation in `data/README.md` before analysis.
5. Put generated tables in `tables/` and figures in `figures/`.
6. Use `reviews/` for chapter audits, reviewer comments, and revision plans.
7. Use `publisher/` for proposal, synopsis, author bio, sample chapter, and market/readership notes.

## Version control rules

- Commit each chapter milestone separately.
- Use descriptive commit messages: `draft chapter 3 theory framework`, `revise chapter 1 contribution`, `add literature matrix digital governance`.
- Do not commit confidential raw data unless permitted.
- Keep sensitive data outside the repository or anonymized.

## Reproducibility rules

- Data files must have source, date, license/permission, and transformation notes.
- Tables and figures must be traceable to analysis scripts or documented manual construction.
- Empirical claims in manuscript files should map to sources in `literature/` or outputs in `analysis/outputs/`.
