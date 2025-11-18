"""核心 PDF 合并逻辑模块。

提供 merge_pdfs 函数：
- 去重并保持原始顺序
- 跳过不存在或非 .pdf 文件
- 捕获单个文件读取错误
- 返回结果摘要字典，便于 GUI 展示

依赖: pypdf
"""
from __future__ import annotations
from pathlib import Path
from typing import Iterable, List, Dict, Any

try:
    from pypdf import PdfMerger, PdfReader, PdfWriter  # 推荐使用 pypdf (PyPDF2 的延续)
except ImportError:  # 兜底兼容
    from PyPDF2 import PdfMerger, PdfReader, PdfWriter  # type: ignore


def merge_pdfs(files: Iterable[str], output_path: str, strict: bool = True) -> Dict[str, Any]:
    """合并多个 PDF 文件.

    参数:
        files: 可迭代文件路径 (相对或绝对)。
        output_path: 输出 PDF 路径。
        strict: 是否在出现读取问题时立即抛出异常，否则记录错误继续。

    返回:
        {
            'output': 输出文件路径,
            'merged_count': 成功合并的文件数量,
            'skipped': 被跳过的文件列表,
            'errors': 出现错误的 (path, message) 列表
        }
    """
    files_unique: List[Path] = []
    seen = set()
    for f in files:
        p = Path(f).expanduser().resolve()
        if p in seen:
            continue
        seen.add(p)
        files_unique.append(p)

    merger = PdfMerger()
    skipped: List[str] = []
    errors: List[Dict[str, str]] = []
    merged_count = 0

    for p in files_unique:
        if not p.exists() or p.suffix.lower() != '.pdf':
            skipped.append(str(p))
            continue
        try:
            merger.append(str(p))
            merged_count += 1
        except Exception as e:  # 单文件错误处理
            if strict:
                merger.close()
                raise
            errors.append({'path': str(p), 'error': str(e)})

    out_path = Path(output_path).expanduser().resolve()
    # 确保输出目录存在
    out_path.parent.mkdir(parents=True, exist_ok=True)
    merger.write(str(out_path))
    merger.close()

    return {
        'output': str(out_path),
        'merged_count': merged_count,
        'skipped': skipped,
        'errors': errors,
    }


def delete_pdf_pages(input_path: str, output_path: str, pages_to_delete: Iterable[int]) -> Dict[str, Any]:
    """从PDF文件中删除指定页面.

    参数:
        input_path: 输入PDF文件路径。
        output_path: 输出PDF文件路径。
        pages_to_delete: 要删除的页码列表 (从1开始计数)。

    返回:
        {
            'output': 输出文件路径,
            'original_pages': 原始文件页数,
            'deleted_pages': 删除的页数,
            'remaining_pages': 剩余的页数
        }
    """
    input_p = Path(input_path).expanduser().resolve()
    if not input_p.exists():
        raise FileNotFoundError(f"输入文件不存在: {input_path}")
    if input_p.suffix.lower() != '.pdf':
        raise ValueError(f"输入文件不是PDF: {input_path}")

    reader = PdfReader(str(input_p))
    writer = PdfWriter()
    
    original_pages = len(reader.pages)
    
    # 将页码转换为集合并转换为0-based索引
    pages_to_delete_set = {p - 1 for p in pages_to_delete if 1 <= p <= original_pages}
    
    # 将未被删除的页面添加到writer
    for i in range(original_pages):
        if i not in pages_to_delete_set:
            writer.add_page(reader.pages[i])
    
    remaining_pages = len(writer.pages)
    
    if remaining_pages == 0:
        raise ValueError("不能删除所有页面,至少需要保留一页")
    
    output_p = Path(output_path).expanduser().resolve()
    output_p.parent.mkdir(parents=True, exist_ok=True)
    
    with open(str(output_p), 'wb') as f:
        writer.write(f)
    
    return {
        'output': str(output_p),
        'original_pages': original_pages,
        'deleted_pages': len(pages_to_delete_set),
        'remaining_pages': remaining_pages,
    }


if __name__ == "__main__":  # 简单命令行用法
    import sys
    if len(sys.argv) < 3:
        print("用法: python core.py 输出文件.pdf 输入1.pdf 输入2.pdf ...")
        sys.exit(1)
    out = sys.argv[1]
    inputs = sys.argv[2:]
    summary = merge_pdfs(inputs, out)
    print("合并完成:")
    print(summary)
