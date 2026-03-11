"""
下载 OSTEP（操作系统导论）中文版全部章节 PDF。
来源：https://pages.cs.wisc.edu/~remzi/OSTEP/Chinese/
"""

import os
import urllib.request
import urllib.error

BASE_URL = "https://pages.cs.wisc.edu/~remzi/OSTEP/Chinese/"
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "materials", "pdf")

# 全部章节文件名
FILES = (
    # 前言和目录
    ["preface.pdf", "toc.pdf", "d-yb.pdf"]
    # 主体章节 01-50
    + [f"{i:02d}.pdf" for i in range(1, 51)]
    # 过渡对话
    + ["BF1.pdf", "bf2.pdf", "bf3.pdf"]
    # 附录
    + ["a-fy.pdf", "b-bq.pdf", "fla.pdf", "flb.pdf", "flc.pdf", "fld.pdf", "fle.pdf", "flf.pdf", "flg.pdf"]
)


def download_file(filename: str) -> bool:
    url = BASE_URL + filename
    output_path = os.path.join(OUTPUT_DIR, filename)

    if os.path.exists(output_path):
        print(f"  [跳过] {filename} 已存在")
        return True

    try:
        print(f"  [下载] {filename} ...", end="", flush=True)
        urllib.request.urlretrieve(url, output_path)
        size_kb = os.path.getsize(output_path) / 1024
        print(f" OK ({size_kb:.0f} KB)")
        return True
    except urllib.error.URLError as e:
        print(f" 失败: {e}")
        return False


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print(f"开始下载 OSTEP 中文版 PDF 到 {OUTPUT_DIR}")
    print(f"共 {len(FILES)} 个文件\n")

    success = 0
    failed = []

    for f in FILES:
        if download_file(f):
            success += 1
        else:
            failed.append(f)

    print(f"\n完成: {success}/{len(FILES)} 个文件下载成功")
    if failed:
        print(f"失败: {failed}")


if __name__ == "__main__":
    main()
