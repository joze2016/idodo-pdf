"""清理演示脚本生成的临时文件"""
import os
from pathlib import Path

def clean_demo_files():
    """删除演示脚本生成的临时PDF文件"""
    demo_files = [
        "demo_input.pdf",
        "demo_output_single.pdf",
        "demo_output_multiple.pdf",
        "demo_output_range.pdf",
        "demo_output_error.pdf"
    ]
    
    cleaned = 0
    for filename in demo_files:
        filepath = Path(filename)
        if filepath.exists():
            try:
                filepath.unlink()
                print(f"✓ 已删除: {filename}")
                cleaned += 1
            except Exception as e:
                print(f"✗ 删除失败 {filename}: {e}")
        else:
            print(f"- 不存在: {filename}")
    
    print(f"\n清理完成！共删除 {cleaned} 个文件。")

if __name__ == "__main__":
    clean_demo_files()
