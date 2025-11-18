"""快速验证所有功能是否正常工作"""
from core import merge_pdfs, delete_pdf_pages, PdfWriter
from pathlib import Path

def test_imports():
    """测试所有必需的导入"""
    print("测试导入...")
    try:
        from core import merge_pdfs, delete_pdf_pages, PdfReader, PdfWriter
        print("✓ 核心模块导入成功")
        return True
    except Exception as e:
        print(f"✗ 导入失败: {e}")
        return False

def test_create_pdf():
    """测试创建PDF"""
    print("\n测试创建PDF...")
    try:
        writer = PdfWriter()
        writer.add_blank_page(width=200, height=200)
        with open("test_temp.pdf", 'wb') as f:
            writer.write(f)
        print("✓ PDF创建成功")
        return True
    except Exception as e:
        print(f"✗ PDF创建失败: {e}")
        return False

def test_delete_function():
    """测试删除页面功能"""
    print("\n测试删除页面功能...")
    try:
        # 创建测试PDF
        writer = PdfWriter()
        for i in range(5):
            writer.add_blank_page(width=200, height=200)
        with open("test_input.pdf", 'wb') as f:
            writer.write(f)
        
        # 删除页面
        result = delete_pdf_pages("test_input.pdf", "test_output.pdf", [2, 4])
        
        # 验证结果
        assert result['original_pages'] == 5
        assert result['deleted_pages'] == 2
        assert result['remaining_pages'] == 3
        
        print(f"✓ 删除功能正常")
        print(f"  - 原始页数: {result['original_pages']}")
        print(f"  - 删除页数: {result['deleted_pages']}")
        print(f"  - 剩余页数: {result['remaining_pages']}")
        
        # 清理
        Path("test_input.pdf").unlink()
        Path("test_output.pdf").unlink()
        return True
    except Exception as e:
        print(f"✗ 删除功能测试失败: {e}")
        return False

def test_merge_function():
    """测试合并功能"""
    print("\n测试合并功能...")
    try:
        # 创建两个测试PDF
        for i, filename in enumerate(["test1.pdf", "test2.pdf"]):
            writer = PdfWriter()
            for j in range(3):
                writer.add_blank_page(width=200, height=200)
            with open(filename, 'wb') as f:
                writer.write(f)
        
        # 合并
        result = merge_pdfs(["test1.pdf", "test2.pdf"], "test_merged.pdf")
        
        # 验证
        assert result['merged_count'] == 2
        
        print(f"✓ 合并功能正常")
        print(f"  - 合并文件数: {result['merged_count']}")
        
        # 清理
        Path("test1.pdf").unlink()
        Path("test2.pdf").unlink()
        Path("test_merged.pdf").unlink()
        return True
    except Exception as e:
        print(f"✗ 合并功能测试失败: {e}")
        return False

def main():
    print("=" * 50)
    print("PDF工具功能验证")
    print("=" * 50)
    
    results = []
    results.append(("导入测试", test_imports()))
    results.append(("PDF创建", test_create_pdf()))
    results.append(("删除功能", test_delete_function()))
    results.append(("合并功能", test_merge_function()))
    
    # 清理临时文件
    for f in ["test_temp.pdf"]:
        p = Path(f)
        if p.exists():
            p.unlink()
    
    print("\n" + "=" * 50)
    print("测试总结")
    print("=" * 50)
    
    for name, passed in results:
        status = "✓ 通过" if passed else "✗ 失败"
        print(f"{name}: {status}")
    
    all_passed = all(r[1] for r in results)
    if all_passed:
        print("\n🎉 所有测试通过！功能正常。")
    else:
        print("\n⚠️  部分测试失败，请检查错误信息。")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
