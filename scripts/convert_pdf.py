"""
将 materials/pdf/ 下的 OSTEP PDF 批量转换为 Markdown。
使用 pymupdf4llm 进行转换，图片提取到 materials/md/images/。
"""

import os
import sys
import pymupdf4llm
import pathlib

PDF_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "materials", "pdf")
MD_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "materials", "md")
IMG_DIR = os.path.join(MD_DIR, "images")

# 文件名到友好章节名的映射
CHAPTER_NAMES = {
    "preface.pdf": "preface",
    "toc.pdf": "toc",
    "d-yb.pdf": "intro-dialogue",
}

# 01-50 映射为 ch01-ch50
for i in range(1, 51):
    CHAPTER_NAMES[f"{i:02d}.pdf"] = f"ch{i:02d}"

# 过渡对话和附录
CHAPTER_NAMES.update({
    "BF1.pdf": "dialogue-virtualization",
    "bf2.pdf": "dialogue-memory",
    "bf3.pdf": "dialogue-concurrency",
    "a-fy.pdf": "appendix-a",
    "b-bq.pdf": "appendix-b",
    "fla.pdf": "appendix-fa",
    "flb.pdf": "appendix-fb",
    "flc.pdf": "appendix-fc",
    "fld.pdf": "appendix-fd",
    "fle.pdf": "appendix-fe",
    "flf.pdf": "appendix-ff",
    "flg.pdf": "appendix-fg",
})


def convert_one(pdf_path: str, md_name: str) -> bool:
    md_path = os.path.join(MD_DIR, md_name + ".md")

    if os.path.exists(md_path):
        print(f"  [跳过] {md_name}.md 已存在")
        return True

    try:
        print(f"  [转换] {os.path.basename(pdf_path)} → {md_name}.md ...", end="", flush=True)
        md_text = pymupdf4llm.to_markdown(pdf_path, write_images=True, image_path=IMG_DIR)
        pathlib.Path(md_path).write_bytes(md_text.encode("utf-8"))
        size_kb = os.path.getsize(md_path) / 1024
        print(f" OK ({size_kb:.0f} KB)")
        return True
    except Exception as e:
        print(f" 失败: {e}")
        return False


def main():
    os.makedirs(MD_DIR, exist_ok=True)
    os.makedirs(IMG_DIR, exist_ok=True)

    # 确定要转换的文件
    if len(sys.argv) > 1:
        # 可以指定单个文件或范围，如: python convert_pdf.py 01 02 03
        # 或: python convert_pdf.py 01-10
        targets = []
        for arg in sys.argv[1:]:
            if "-" in arg:
                start, end = arg.split("-")
                for i in range(int(start), int(end) + 1):
                    targets.append(f"{i:02d}.pdf")
            else:
                targets.append(f"{int(arg):02d}.pdf")
    else:
        # 转换所有找到的 PDF
        targets = sorted(CHAPTER_NAMES.keys())

    pdf_files = [f for f in targets if os.path.exists(os.path.join(PDF_DIR, f))]

    if not pdf_files:
        print(f"在 {PDF_DIR} 中未找到 PDF 文件。请先运行 download_ostep.py。")
        return

    print(f"开始转换 {len(pdf_files)} 个 PDF 文件\n")

    success = 0
    failed = []

    for pdf_file in pdf_files:
        md_name = CHAPTER_NAMES.get(pdf_file, pdf_file.replace(".pdf", ""))
        pdf_path = os.path.join(PDF_DIR, pdf_file)
        if convert_one(pdf_path, md_name):
            success += 1
        else:
            failed.append(pdf_file)

    print(f"\n完成: {success}/{len(pdf_files)} 个文件转换成功")
    if failed:
        print(f"失败: {failed}")


if __name__ == "__main__":
    main()
