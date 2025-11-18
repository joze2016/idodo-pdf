"""测试PDF页面删除功能"""
import pytest
from pathlib import Path
import sys

# 添加父目录到路径以导入 core
sys.path.insert(0, str(Path(__file__).parent.parent))

from core import delete_pdf_pages, PdfReader, PdfWriter


def create_test_pdf(path: str, num_pages: int = 5):
    """创建一个测试用的PDF文件"""
    writer = PdfWriter()
    for i in range(num_pages):
        # 创建空白页
        writer.add_blank_page(width=200, height=200)
    
    with open(path, 'wb') as f:
        writer.write(f)


def test_delete_single_page(tmp_path):
    """测试删除单个页面"""
    input_pdf = tmp_path / "input.pdf"
    output_pdf = tmp_path / "output.pdf"
    
    # 创建5页的PDF
    create_test_pdf(str(input_pdf), 5)
    
    # 删除第3页
    result = delete_pdf_pages(str(input_pdf), str(output_pdf), [3])
    
    assert result['original_pages'] == 5
    assert result['deleted_pages'] == 1
    assert result['remaining_pages'] == 4
    assert Path(output_pdf).exists()
    
    # 验证输出文件
    reader = PdfReader(str(output_pdf))
    assert len(reader.pages) == 4


def test_delete_multiple_pages(tmp_path):
    """测试删除多个页面"""
    input_pdf = tmp_path / "input.pdf"
    output_pdf = tmp_path / "output.pdf"
    
    create_test_pdf(str(input_pdf), 10)
    
    # 删除第2,4,6页
    result = delete_pdf_pages(str(input_pdf), str(output_pdf), [2, 4, 6])
    
    assert result['original_pages'] == 10
    assert result['deleted_pages'] == 3
    assert result['remaining_pages'] == 7
    
    reader = PdfReader(str(output_pdf))
    assert len(reader.pages) == 7


def test_delete_consecutive_pages(tmp_path):
    """测试删除连续页面"""
    input_pdf = tmp_path / "input.pdf"
    output_pdf = tmp_path / "output.pdf"
    
    create_test_pdf(str(input_pdf), 10)
    
    # 删除第3-7页
    result = delete_pdf_pages(str(input_pdf), str(output_pdf), [3, 4, 5, 6, 7])
    
    assert result['original_pages'] == 10
    assert result['deleted_pages'] == 5
    assert result['remaining_pages'] == 5


def test_delete_all_pages_error(tmp_path):
    """测试删除所有页面应该抛出错误"""
    input_pdf = tmp_path / "input.pdf"
    output_pdf = tmp_path / "output.pdf"
    
    create_test_pdf(str(input_pdf), 3)
    
    # 尝试删除所有页面
    with pytest.raises(ValueError, match="不能删除所有页面"):
        delete_pdf_pages(str(input_pdf), str(output_pdf), [1, 2, 3])


def test_delete_invalid_page_numbers(tmp_path):
    """测试删除超出范围的页码"""
    input_pdf = tmp_path / "input.pdf"
    output_pdf = tmp_path / "output.pdf"
    
    create_test_pdf(str(input_pdf), 5)
    
    # 删除超出范围的页码会被忽略
    result = delete_pdf_pages(str(input_pdf), str(output_pdf), [1, 100])
    
    # 只会删除第1页，100会被忽略
    assert result['deleted_pages'] == 1
    assert result['remaining_pages'] == 4


def test_delete_duplicate_pages(tmp_path):
    """测试删除重复的页码"""
    input_pdf = tmp_path / "input.pdf"
    output_pdf = tmp_path / "output.pdf"
    
    create_test_pdf(str(input_pdf), 5)
    
    # 重复指定同一页
    result = delete_pdf_pages(str(input_pdf), str(output_pdf), [2, 2, 2])
    
    # 应该只删除一次
    assert result['deleted_pages'] == 1
    assert result['remaining_pages'] == 4


def test_file_not_found():
    """测试输入文件不存在"""
    with pytest.raises(FileNotFoundError):
        delete_pdf_pages("nonexistent.pdf", "output.pdf", [1])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
