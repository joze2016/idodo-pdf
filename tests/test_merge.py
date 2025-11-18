"""针对 merge_pdfs 的简单测试。
使用临时文件生成三个单页 PDF 并验证合并页数。"""
from pathlib import Path
import tempfile
import sys
from pathlib import Path

# 确保可以导入同目录下 core 模块
CURRENT_DIR = Path(__file__).parent.parent
if str(CURRENT_DIR) not in sys.path:
    sys.path.insert(0, str(CURRENT_DIR))

from core import merge_pdfs

try:
    from pypdf import PdfWriter
except ImportError:
    from PyPDF2 import PdfWriter  # type: ignore


def _make_pdf(path: Path, pages: int = 1):
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=595.2, height=841.8)  # A4 尺寸近似
    with path.open('wb') as f:
        writer.write(f)


def test_merge_basic():
    with tempfile.TemporaryDirectory() as td:
        tmpdir = Path(td)
        p1 = tmpdir / 'a.pdf'
        p2 = tmpdir / 'b.pdf'
        p3 = tmpdir / 'c.pdf'
        _make_pdf(p1, 1)
        _make_pdf(p2, 2)
        _make_pdf(p3, 3)
        out = tmpdir / 'merged.pdf'
        summary = merge_pdfs([str(p1), str(p2), str(p3)], str(out))
        assert summary['merged_count'] == 3
        # 验证页数
        from pypdf import PdfReader
        reader = PdfReader(str(out))
        assert len(reader.pages) == 1 + 2 + 3


def test_skip_nonexistent():
    with tempfile.TemporaryDirectory() as td:
        tmpdir = Path(td)
        p1 = tmpdir / 'a.pdf'
        _make_pdf(p1, 1)
        out = tmpdir / 'merged.pdf'
        summary = merge_pdfs([str(p1), str(tmpdir/'no.pdf')], str(out), strict=False)
        assert summary['merged_count'] == 1
        assert summary['skipped']
