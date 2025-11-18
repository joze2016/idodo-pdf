"""基于 Tkinter 的简易 PDF 合并桌面应用。

功能:
- 添加多个 PDF (多选)
- 移除选中
- 上移/下移排序
- 清空列表
- 设置输出文件
- 执行合并并展示结果/错误

打包建议 (PowerShell 示例):
py -m pip install --upgrade pip
pip install -r requirements.txt
pyinstaller --noconfirm --onefile --windowed app.py

"""
from __future__ import annotations
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from pathlib import Path
from typing import List
from core import merge_pdfs, delete_pdf_pages

APP_TITLE = "PDF合并工具"
DEFAULT_OUTPUT = "merged.pdf"

class PdfMergeApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("640x420")
        self.file_list: List[str] = []
        self.output_path_var = tk.StringVar(value=DEFAULT_OUTPUT)
        self.status_var = tk.StringVar(value="准备就绪")
        self._build_ui()

    # ---------------- UI -----------------
    def _build_ui(self):
        # 文件列表
        frame_list = tk.Frame(self)
        frame_list.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10,4))

        self.listbox = tk.Listbox(frame_list, selectmode=tk.EXTENDED)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(frame_list, orient=tk.VERTICAL, command=self.listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox.config(yscrollcommand=scrollbar.set)

        # 操作按钮
        frame_btns = tk.Frame(self)
        frame_btns.pack(fill=tk.X, padx=10)

        tk.Button(frame_btns, text="添加文件", command=self.add_files).pack(side=tk.LEFT)
        tk.Button(frame_btns, text="移除选中", command=self.remove_selected).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_btns, text="上移", command=lambda: self.move_selected(-1)).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_btns, text="下移", command=lambda: self.move_selected(1)).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_btns, text="清空", command=self.clear_list).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_btns, text="删除页面", command=self.delete_pages_action, bg="#FF9800", fg="white").pack(side=tk.LEFT, padx=4)

        # 输出与执行
        frame_out = tk.Frame(self)
        frame_out.pack(fill=tk.X, padx=10, pady=8)
        tk.Label(frame_out, text="输出文件:").pack(side=tk.LEFT)
        tk.Entry(frame_out, textvariable=self.output_path_var, width=40).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_out, text="选择...", command=self.choose_output).pack(side=tk.LEFT)
        tk.Button(frame_out, text="合并", command=self.merge_action, bg="#4CAF50", fg="white").pack(side=tk.RIGHT, padx=4)

        # 状态栏
        frame_status = tk.Frame(self, relief=tk.SUNKEN, bd=1)
        frame_status.pack(fill=tk.X, side=tk.BOTTOM)
        tk.Label(frame_status, textvariable=self.status_var, anchor='w').pack(fill=tk.X)

    # --------------- 逻辑操作 -----------------
    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        for f in self.file_list:
            self.listbox.insert(tk.END, f)

    def add_files(self):
        paths = filedialog.askopenfilenames(title="选择PDF文件", filetypes=[("PDF文件", "*.pdf")])
        if not paths:
            return
        added = 0
        for p in paths:
            if p not in self.file_list:
                self.file_list.append(p)
                added += 1
        self.refresh_listbox()
        self.status_var.set(f"添加 {added} 个文件，总数 {len(self.file_list)}")

    def remove_selected(self):
        sel = list(self.listbox.curselection())
        if not sel:
            return
        for idx in reversed(sel):  # 逆序删除
            del self.file_list[idx]
        self.refresh_listbox()
        self.status_var.set(f"删除完成，剩余 {len(self.file_list)}")

    def move_selected(self, direction: int):
        sel = list(self.listbox.curselection())
        if not sel:
            return
        # 仅处理连续选择场景简化实现
        if direction < 0:
            first = sel[0]
            if first == 0:
                return
            block = [self.file_list[i] for i in sel]
            del self.file_list[first:first+len(block)]
            new_pos = first - 1
            for i, item in enumerate(block):
                self.file_list.insert(new_pos + i, item)
            self.refresh_listbox()
            for i in range(len(block)):
                self.listbox.selection_set(new_pos + i)
        else:
            last = sel[-1]
            if last == len(self.file_list) - 1:
                return
            block = [self.file_list[i] for i in sel]
            del self.file_list[sel[0]:sel[0]+len(block)]
            new_pos = sel[0] + 1
            for i, item in enumerate(block):
                self.file_list.insert(new_pos + i, item)
            self.refresh_listbox()
            for i in range(len(block)):
                self.listbox.selection_set(new_pos + i)
        self.status_var.set("排序已更新")

    def clear_list(self):
        self.file_list.clear()
        self.refresh_listbox()
        self.status_var.set("列表已清空")

    def choose_output(self):
        path = filedialog.asksaveasfilename(title="选择输出文件", defaultextension=".pdf", filetypes=[("PDF文件", "*.pdf")])
        if path:
            self.output_path_var.set(path)

    def merge_action(self):
        if not self.file_list:
            messagebox.showwarning("提示", "请先添加至少一个PDF文件。")
            return
        output_path = self.output_path_var.get().strip() or DEFAULT_OUTPUT
        try:
            summary = merge_pdfs(self.file_list, output_path, strict=False)
        except Exception as e:
            messagebox.showerror("错误", f"合并失败: {e}")
            self.status_var.set("合并失败")
            return
        msg_lines = [
            f"输出: {summary['output']}",
            f"成功: {summary['merged_count']}",
        ]
        if summary['skipped']:
            msg_lines.append(f"跳过: {len(summary['skipped'])}")
        if summary['errors']:
            msg_lines.append(f"错误: {len(summary['errors'])}")
        messagebox.showinfo("完成", "\n".join(msg_lines))
        self.status_var.set("合并完成")

    def delete_pages_action(self):
        """删除PDF页面的操作"""
        # 选择输入文件
        input_file = filedialog.askopenfilename(
            title="选择要删除页面的PDF文件",
            filetypes=[("PDF文件", "*.pdf")]
        )
        if not input_file:
            return

        # 获取PDF总页数
        try:
            from core import PdfReader
            reader = PdfReader(input_file)
            total_pages = len(reader.pages)
        except Exception as e:
            messagebox.showerror("错误", f"无法读取PDF文件: {e}")
            return

        # 创建对话框让用户输入要删除的页码
        dialog = DeletePagesDialog(self, total_pages)
        self.wait_window(dialog)

        if not dialog.result:
            return

        pages_to_delete = dialog.result

        # 选择输出文件
        output_file = filedialog.asksaveasfilename(
            title="保存删除页面后的PDF",
            defaultextension=".pdf",
            filetypes=[("PDF文件", "*.pdf")],
            initialfile=Path(input_file).stem + "_deleted.pdf"
        )
        if not output_file:
            return

        # 执行删除操作
        try:
            summary = delete_pdf_pages(input_file, output_file, pages_to_delete)
            msg_lines = [
                f"输出: {summary['output']}",
                f"原始页数: {summary['original_pages']}",
                f"删除页数: {summary['deleted_pages']}",
                f"剩余页数: {summary['remaining_pages']}",
            ]
            messagebox.showinfo("完成", "\n".join(msg_lines))
            self.status_var.set("删除页面完成")
        except Exception as e:
            messagebox.showerror("错误", f"删除页面失败: {e}")
            self.status_var.set("删除页面失败")


class DeletePagesDialog(tk.Toplevel):
    """删除页面的对话框"""
    def __init__(self, parent, total_pages: int):
        super().__init__(parent)
        self.title("删除页面")
        self.total_pages = total_pages
        self.result = None
        self.transient(parent)
        self.grab_set()

        # 说明文本
        tk.Label(self, text=f"PDF总页数: {total_pages}").pack(pady=10)
        tk.Label(self, text="请输入要删除的页码 (从1开始):").pack()
        tk.Label(self, text="示例: 1,3,5-7 表示删除第1,3,5,6,7页", fg="gray").pack()

        # 输入框
        self.entry = tk.Entry(self, width=40)
        self.entry.pack(pady=10, padx=20)
        self.entry.focus()
        self.entry.bind("<Return>", lambda e: self.ok())

        # 按钮
        frame_btns = tk.Frame(self)
        frame_btns.pack(pady=10)
        tk.Button(frame_btns, text="确定", command=self.ok, width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btns, text="取消", command=self.cancel, width=10).pack(side=tk.LEFT, padx=5)

        # 居中显示
        self.geometry("400x200")
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (self.winfo_width() // 2)
        y = (self.winfo_screenheight() // 2) - (self.winfo_height() // 2)
        self.geometry(f"+{x}+{y}")

    def parse_pages(self, text: str) -> List[int]:
        """解析页码字符串，例如 "1,3,5-7" -> [1,3,5,6,7]"""
        pages = []
        parts = text.split(',')
        for part in parts:
            part = part.strip()
            if '-' in part:
                start, end = part.split('-')
                start, end = int(start.strip()), int(end.strip())
                if start > end:
                    start, end = end, start
                pages.extend(range(start, end + 1))
            elif part:
                pages.append(int(part))
        
        # 验证页码范围
        invalid_pages = [p for p in pages if p < 1 or p > self.total_pages]
        if invalid_pages:
            raise ValueError(f"页码超出范围: {invalid_pages}")
        
        return sorted(set(pages))

    def ok(self):
        try:
            text = self.entry.get().strip()
            if not text:
                messagebox.showwarning("警告", "请输入要删除的页码")
                return
            
            pages = self.parse_pages(text)
            if not pages:
                messagebox.showwarning("警告", "未指定有效的页码")
                return
            
            if len(pages) >= self.total_pages:
                messagebox.showwarning("警告", "不能删除所有页面，至少需要保留一页")
                return
            
            self.result = pages
            self.destroy()
        except ValueError as e:
            messagebox.showerror("错误", f"页码格式错误: {e}")

    def cancel(self):
        self.destroy()


def main():
    app = PdfMergeApp()
    app.mainloop()


if __name__ == '__main__':
    main()
