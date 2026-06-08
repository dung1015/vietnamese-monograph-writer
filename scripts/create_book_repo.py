#!/usr/bin/env python3
"""Create a Vietnamese scholarly monograph repository scaffold."""

from __future__ import annotations

import argparse
import re
import unicodedata
from pathlib import Path
from textwrap import dedent


def slugify(value: str) -> str:
    value = value.strip().lower().replace("đ", "d")
    value = unicodedata.normalize("NFD", value)
    value = "".join(ch for ch in value if unicodedata.category(ch) != "Mn")
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "vietnamese-monograph"


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")


def chapter_filename(index: int, title: str) -> str:
    labels = {
        1: "gioi-thieu",
        2: "boi-canh",
        3: "co-so-ly-thuyet",
        4: "mo-hinh-phuong-phap",
    }
    label = labels.get(index, slugify(title) if title else f"chuong-{index}")
    return f"{index:02d}_chuong_{index}_{label}.md"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a Vietnamese monograph book repository scaffold.")
    parser.add_argument("--title", required=True, help="Vietnamese book title")
    parser.add_argument("--subtitle", default="", help="Optional subtitle")
    parser.add_argument("--slug", default="", help="ASCII repository slug")
    parser.add_argument("--chapters", type=int, default=8, help="Number of main chapters")
    parser.add_argument("--field", default="economics/business management/public administration")
    parser.add_argument("--out", default=".", help="Output directory")
    args = parser.parse_args()

    if args.chapters < 5 or args.chapters > 12:
        raise SystemExit("--chapters should normally be between 5 and 12 for a scholarly monograph")

    slug = slugify(args.slug or args.title)
    root = Path(args.out).expanduser().resolve() / slug
    root.mkdir(parents=True, exist_ok=True)

    dirs = [
        "manuscript",
        "literature",
        "data/raw",
        "data/processed",
        "data/codebook",
        "analysis/scripts",
        "analysis/outputs",
        "analysis/logs",
        "figures",
        "tables",
        "appendices",
        "reviews",
        "publisher",
        "admin",
    ]
    for d in dirs:
        (root / d).mkdir(parents=True, exist_ok=True)

    write(
        root / "README.md",
        f"""
        # {args.title}

        {args.subtitle}

        ## Luận đề trung tâm

        [Viết 1 đoạn nêu luận đề trung tâm của cuốn sách.]

        ## Lĩnh vực

        {args.field}

        ## Độc giả mục tiêu

        - Nhà nghiên cứu
        - Học viên sau đại học
        - Nhà hoạch định chính sách/nhà quản lý
        - Độc giả thực hành chuyên môn

        ## Cấu trúc thư mục

        - `manuscript/`: bản thảo các chương.
        - `literature/`: tài liệu tham khảo, ma trận tổng quan, kiểm toán trích dẫn.
        - `data/`: dữ liệu thô, dữ liệu xử lý, codebook.
        - `analysis/`: mã phân tích, kết quả, nhật ký phân tích.
        - `figures/`, `tables/`: hình và bảng đưa vào sách.
        - `reviews/`: phản biện nội bộ, kiểm toán bản thảo, kế hoạch sửa chữa.
        - `publisher/`: đề xuất xuất bản, synopsis, tiểu sử tác giả.
        - `admin/`: tiến độ, quyền sử dụng dữ liệu/hình ảnh, ghi chú quản trị dự án.

        ## Chính sách nguồn và dữ liệu

        Không đưa vào bản thảo các số liệu, tài liệu, hoặc trích dẫn chưa được kiểm chứng. Đánh dấu các điểm thiếu nguồn bằng `[CẦN NGUỒN]`.
        """,
    )

    write(
        root / "book.yaml",
        f"""
        title: "{args.title}"
        subtitle: "{args.subtitle}"
        language: "vi"
        field: "{args.field}"
        citation_style: "apa_7_or_publisher_required_style"
        central_thesis: ""
        target_readers:
          - "nhà nghiên cứu"
          - "học viên sau đại học"
          - "nhà hoạch định chính sách/nhà quản lý"
        methods: []
        chapters: {args.chapters}
        status: "planning"
        """,
    )

    write(root / "manuscript" / "00_front_matter.md", f"# {args.title}\n\n## Lời nói đầu\n\n[Viết sau khi hoàn thiện bản thảo.]\n")

    default_titles = [
        "Giới thiệu",
        "Bối cảnh nghiên cứu",
        "Cơ sở lý thuyết và tổng quan nghiên cứu",
        "Mô hình phân tích và phương pháp nghiên cứu",
        "Phân tích thực nghiệm hoặc phân tích chủ đề thứ nhất",
        "Phân tích thực nghiệm hoặc phân tích chủ đề thứ hai",
        "Thảo luận và tổng hợp",
        "Hàm ý và kết luận",
        "Chương mở rộng",
        "Chương mở rộng",
        "Chương mở rộng",
        "Chương mở rộng",
    ]

    for i in range(1, args.chapters + 1):
        title = default_titles[i - 1]
        write(
            root / "manuscript" / chapter_filename(i, title),
            f"""
            # Chương {i}. {title}

            ## Mục tiêu chương

            [Nêu mục tiêu của chương và vai trò của chương đối với luận đề trung tâm.]

            ## Luận điểm chính

            [Viết một câu luận điểm chính của chương.]

            ## 1. Dẫn nhập

            [Viết đoạn mở đầu rõ ràng, dễ đọc, tránh văn phong hành chính.]

            ## 2. Nội dung phân tích chính

            [Tổ chức theo luận điểm, cơ chế, bằng chứng, phản biện.]

            ## 3. Tổng hợp chương

            [Tóm lược đóng góp của chương và kết nối sang chương tiếp theo.]
            """,
        )

    write(root / "manuscript" / "99_back_matter.md", "# Tài liệu sau văn bản\n\n## Phụ lục\n\n## Bảng thuật ngữ\n\n## Tài liệu tham khảo\n")

    write(root / "literature" / "literature_matrix.csv", "author_year,full_reference,theory_or_framework,constructs_or_concepts,method,data_context,key_findings,limitations,relevance_to_book,citation_status\n")
    write(root / "literature" / "citation_audit.csv", "chapter,claim,claim_type,source_needed,current_source,status,notes\n")
    write(root / "literature" / "references.bib", "% Add BibTeX entries here.\n")

    write(
        root / "data" / "README.md",
        """
        # Data Documentation

        ## Data sources

        | Dataset | Source | Date accessed | Permission/license | Notes |
        |---|---|---|---|---|

        ## Data processing

        Document every transformation from raw to processed data.
        """,
    )

    write(
        root / "reviews" / "chapter_review_checklist.md",
        """
        # Chapter Review Checklist

        - [ ] Chapter advances the central thesis.
        - [ ] Main claim appears early.
        - [ ] Concepts are defined consistently.
        - [ ] Empirical and policy claims have sources.
        - [ ] Causal language is justified.
        - [ ] Vietnamese prose is clear and readable.
        - [ ] Chapter ends with synthesis and transition.
        """,
    )

    write(root / "reviews" / "manuscript_audit.md", "# Manuscript Audit\n\n[Run audit_manuscript.py or add manual review notes here.]\n")
    write(root / "publisher" / "book_proposal.md", "# Đề xuất xuất bản\n\n## Tên sách\n\n## Luận đề\n\n## Độc giả\n\n## Cấu trúc chương\n\n## Đóng góp\n")
    write(root / "publisher" / "synopsis.md", "# Synopsis\n\n[Viết tóm tắt 800-1200 từ về cuốn sách.]\n")
    write(root / "publisher" / "author_bio.md", "# Author Bio\n\n[Tiểu sử học thuật của tác giả.]\n")
    write(root / "admin" / "timeline.md", "# Timeline\n\n| Milestone | Target date | Status | Notes |\n|---|---|---|---|\n")
    write(root / "admin" / "permissions_log.md", "# Permissions Log\n\n| Item | Owner/source | Permission status | Notes |\n|---|---|---|---|\n")

    print(f"Created Vietnamese monograph repository at {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
