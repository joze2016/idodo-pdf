# PDF页面删除功能快速入门

## 功能说明
此功能允许你从PDF文件中删除一个或多个指定的页面。

## 使用方法

### 方法1: 图形界面（推荐）

1. **启动应用程序**
   ```powershell
   python app.py
   ```

2. **点击"删除页面"按钮**
   - 橙色按钮，位于文件操作栏

3. **选择输入文件**
   - 选择要删除页面的PDF文件
   - 程序会自动读取文件的总页数

4. **输入要删除的页码**
   
   支持多种输入格式：
   
   | 输入格式 | 说明 | 示例 |
   |---------|------|------|
   | 单个页码 | 删除一页 | `3` (删除第3页) |
   | 多个页码 | 用逗号分隔 | `1,3,5` (删除第1,3,5页) |
   | 连续范围 | 用横杠连接 | `5-10` (删除第5到10页) |
   | 混合格式 | 组合使用 | `1,3,5-7,10` (删除1,3,5,6,7,10页) |

5. **选择输出文件**
   - 默认文件名为原文件名加 `_deleted` 后缀
   - 可自定义输出路径

6. **查看结果**
   - 显示原始页数、删除页数和剩余页数

### 方法2: Python代码调用

```python
from core import delete_pdf_pages

# 示例1: 删除单个页面
result = delete_pdf_pages(
    input_path="document.pdf",
    output_path="document_new.pdf",
    pages_to_delete=[5]  # 删除第5页
)

# 示例2: 删除多个页面
result = delete_pdf_pages(
    input_path="document.pdf",
    output_path="document_new.pdf",
    pages_to_delete=[1, 3, 5, 7, 9]  # 删除奇数页
)

# 示例3: 删除页面范围
result = delete_pdf_pages(
    input_path="document.pdf",
    output_path="document_new.pdf",
    pages_to_delete=list(range(10, 21))  # 删除第10-20页
)

# 查看结果
print(f"原始页数: {result['original_pages']}")
print(f"删除页数: {result['deleted_pages']}")
print(f"剩余页数: {result['remaining_pages']}")
print(f"输出文件: {result['output']}")
```

### 方法3: 运行演示脚本

```powershell
python demo_delete_pages.py
```

演示脚本会自动创建测试PDF并执行多种删除操作。

## 重要提示

### ✅ 可以做的
- 删除任意数量的页面（不超过总页数）
- 删除不连续的页面
- 删除连续范围的页面
- 输入重复的页码（会自动去重）

### ❌ 不能做的
- **不能删除所有页面** - 至少需要保留一页
- 页码必须在有效范围内（1到总页数）
- 输入文件必须是有效的PDF文件

### 页码说明
- 页码从 **1** 开始计数（不是从0开始）
- 例如：一个10页的PDF，有效页码是 1-10

## 错误处理

程序会自动处理以下情况：

1. **超出范围的页码** - 自动忽略
   ```
   输入: 1,2,100  (PDF只有10页)
   实际删除: 1,2
   ```

2. **重复的页码** - 自动去重
   ```
   输入: 1,1,2,2,3
   实际删除: 1,2,3
   ```

3. **尝试删除所有页面** - 显示错误提示
   ```
   错误: 不能删除所有页面，至少需要保留一页
   ```

## 示例场景

### 场景1: 删除封面和封底
```python
# 假设PDF有100页，删除第1页（封面）和第100页（封底）
delete_pdf_pages("book.pdf", "book_content.pdf", [1, 100])
```

### 场景2: 删除空白页
```python
# 假设第3,7,15页是空白页
delete_pdf_pages("document.pdf", "document_clean.pdf", [3, 7, 15])
```

### 场景3: 保留特定章节
```python
# 假设要删除第1-10页（前言）和第90-100页（附录）
pages_to_delete = list(range(1, 11)) + list(range(90, 101))
delete_pdf_pages("manual.pdf", "manual_main.pdf", pages_to_delete)
```

### 场景4: 删除每隔一页
```python
# 删除所有偶数页
even_pages = [i for i in range(2, 101, 2)]  # 2,4,6,8...100
delete_pdf_pages("document.pdf", "odd_pages.pdf", even_pages)
```

## 性能提示

- 处理大型PDF（100+页）时可能需要几秒钟
- 删除大量页面比删除少量页面稍慢
- 建议先测试小文件确认页码正确

## 故障排除

### 问题1: 无法读取PDF
**原因**: 文件可能已损坏或加密  
**解决**: 确认文件可以用PDF阅读器正常打开

### 问题2: 页码输入错误
**原因**: 格式不正确  
**解决**: 参考上面的输入格式说明，确保使用正确的格式

### 问题3: 输出文件无法保存
**原因**: 输出路径无写入权限  
**解决**: 选择有权限的目录，或以管理员身份运行

## 技术细节

**使用的库**: `pypdf` (或 `PyPDF2`)  
**页面编号**: 内部使用0-based索引，用户界面使用1-based索引  
**内存使用**: 整个PDF会加载到内存中处理  

## 下一步

想要更多功能？可以考虑：
- 页面重排序
- 页面提取（保留指定页面，删除其他）
- 页面旋转
- 页面合并

这些功能可以基于现有代码轻松扩展！
