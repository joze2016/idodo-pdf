"""演示PDF页面删除功能的脚本"""
from core import delete_pdf_pages, PdfWriter

def create_demo_pdf(filename: str, num_pages: int = 10):
    """创建一个演示用的PDF文件，每页包含页码文本"""
    writer = PdfWriter()
    
    for i in range(num_pages):
        # 创建空白页
        writer.add_blank_page(width=200, height=200)
    
    with open(filename, 'wb') as f:
        writer.write(f)
    
    print(f"创建了包含 {num_pages} 页的演示PDF: {filename}")


def demo_delete_single_page():
    """演示删除单个页面"""
    print("\n=== 演示1: 删除单个页面 ===")
    input_file = "demo_input.pdf"
    output_file = "demo_output_single.pdf"
    
    # 创建10页的PDF
    create_demo_pdf(input_file, 10)
    
    # 删除第5页
    result = delete_pdf_pages(input_file, output_file, [5])
    
    print(f"原始页数: {result['original_pages']}")
    print(f"删除页数: {result['deleted_pages']}")
    print(f"剩余页数: {result['remaining_pages']}")
    print(f"输出文件: {result['output']}")


def demo_delete_multiple_pages():
    """演示删除多个页面"""
    print("\n=== 演示2: 删除多个页面 ===")
    input_file = "demo_input.pdf"
    output_file = "demo_output_multiple.pdf"
    
    # 创建10页的PDF
    create_demo_pdf(input_file, 10)
    
    # 删除第2,4,6,8页
    result = delete_pdf_pages(input_file, output_file, [2, 4, 6, 8])
    
    print(f"原始页数: {result['original_pages']}")
    print(f"删除的页码: 2, 4, 6, 8")
    print(f"删除页数: {result['deleted_pages']}")
    print(f"剩余页数: {result['remaining_pages']}")
    print(f"输出文件: {result['output']}")


def demo_delete_range():
    """演示删除连续范围的页面"""
    print("\n=== 演示3: 删除连续页面范围 ===")
    input_file = "demo_input.pdf"
    output_file = "demo_output_range.pdf"
    
    # 创建10页的PDF
    create_demo_pdf(input_file, 10)
    
    # 删除第3-7页
    pages_to_delete = list(range(3, 8))  # [3, 4, 5, 6, 7]
    result = delete_pdf_pages(input_file, output_file, pages_to_delete)
    
    print(f"原始页数: {result['original_pages']}")
    print(f"删除的页码范围: 3-7")
    print(f"删除页数: {result['deleted_pages']}")
    print(f"剩余页数: {result['remaining_pages']}")
    print(f"输出文件: {result['output']}")


def demo_error_handling():
    """演示错误处理"""
    print("\n=== 演示4: 错误处理 ===")
    input_file = "demo_input.pdf"
    output_file = "demo_output_error.pdf"
    
    # 创建3页的PDF
    create_demo_pdf(input_file, 3)
    
    # 尝试删除所有页面
    try:
        result = delete_pdf_pages(input_file, output_file, [1, 2, 3])
        print("删除成功 (不应该到达这里)")
    except ValueError as e:
        print(f"捕获到预期的错误: {e}")


if __name__ == "__main__":
    print("PDF页面删除功能演示")
    print("=" * 50)
    
    demo_delete_single_page()
    demo_delete_multiple_pages()
    demo_delete_range()
    demo_error_handling()
    
    print("\n" + "=" * 50)
    print("演示完成！")
    print("\n提示: 可以运行 'python app.py' 启动图形界面使用删除页面功能")
