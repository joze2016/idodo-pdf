# PDF 合并桌面工具 (Tkinter)

一个轻量级的本地 PDF 合并小工具，使用 Python + Tkinter 开发，可通过 PyInstaller 打包为独立可执行文件。

## 功能特性
- **PDF合并功能**
  - 多选添加 PDF 文件，自动去重
  - 移除/清空文件列表
  - 上移 / 下移 排序
  - 设置输出文件名与路径
  - 合并结果摘要（成功数量 / 跳过 / 错误）
  - 容错模式：单个文件错误不会中断整体（strict=False）

- **PDF页面删除功能** ⭐ 新增
  - 从PDF文件中删除指定页面
  - 支持删除单个页面或多个页面
  - 灵活的页码输入格式（如：1,3,5-7）
  - 自动验证页码范围
  - 防止删除所有页面

## 目录结构
```
pdf-merge-app/
  core.py               # 核心逻辑 merge_pdfs, delete_pdf_pages
  app.py                # Tkinter GUI 入口
  requirements.txt      # 依赖 (pypdf)
  pdf_merge.spec        # PyInstaller 打包配置示例
  demo_delete_pages.py  # 删除页面功能演示脚本
  tests/
    test_merge.py       # 合并功能单元测试
    test_delete_pages.py # 删除页面功能单元测试
```

## 快速运行 (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

## 打包为单文件可执行
```powershell
pyinstaller --noconfirm --onefile --windowed app.py
```
生成的可执行位于 `dist/` 目录。

### 使用自定义图标 (可选)
准备一个 `icon.ico`，然后：
```powershell
pyinstaller --noconfirm --onefile --windowed --icon icon.ico app.py
```

### 使用 spec 文件
```powershell
pyinstaller pdf_merge.spec
```

## 核心函数示例

### 合并PDF
```python
from core import merge_pdfs
summary = merge_pdfs(["a.pdf", "b.pdf"], "merged.pdf", strict=False)
print(summary)
# {'output': 'merged.pdf', 'merged_count': 2, 'skipped': [], 'errors': []}
```

### 删除PDF页面
```python
from core import delete_pdf_pages

# 删除单个页面
result = delete_pdf_pages("input.pdf", "output.pdf", [3])
print(result)
# {'output': 'output.pdf', 'original_pages': 10, 'deleted_pages': 1, 'remaining_pages': 9}

# 删除多个页面
result = delete_pdf_pages("input.pdf", "output.pdf", [1, 3, 5, 7])
print(result)

# 删除页面范围
pages_to_delete = list(range(5, 11))  # 删除第5-10页
result = delete_pdf_pages("input.pdf", "output.pdf", pages_to_delete)
```

### 演示删除页面功能
```powershell
python demo_delete_pages.py
```

## 测试运行
```powershell
# 运行所有测试
pytest -q

# 运行合并功能测试
pytest tests/test_merge.py -v

# 运行删除页面功能测试
pytest tests/test_delete_pages.py -v
```
(如果尚未安装 pytest: `pip install pytest`)

## 使用说明

### 合并PDF
1. 点击"添加文件"选择多个PDF文件
2. 使用"上移"/"下移"调整文件顺序
3. 点击"移除选中"删除不需要的文件
4. 设置输出文件路径
5. 点击"合并"按钮

### 删除PDF页面
1. 点击"删除页面"按钮
2. 选择要处理的PDF文件
3. 在对话框中输入要删除的页码
   - 单个页面：输入页码，如 `3`
   - 多个页面：用逗号分隔，如 `1,3,5`
   - 连续范围：用横杠连接，如 `5-10`
   - 混合格式：`1,3,5-7,10` (删除第1,3,5,6,7,10页)
4. 选择输出文件路径
5. 点击"确定"执行删除

## 可能的后续增强
- 拖拽文件到窗口自动添加
- 进度条 / 合并耗时显示
- 处理加密 PDF (密码输入弹窗)
- 最近使用路径记忆 (配置文件)
- Dark 模式 / 主题切换

## 常见问题
1. 打包后运行闪退：在 PowerShell 中直接运行查看错误输出，可能路径无权限或文件损坏。
2. 中文路径问题：使用最新 `pypdf`，一般可正常处理；若仍报错，尝试放置到英文目录再测试。
3. 加密 PDF：当前会抛异常或被跳过；需要后续增加解密逻辑。

## 许可证
仅示例代码，可自由修改与集成到你的项目中。
