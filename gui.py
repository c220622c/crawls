#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
海关数据爬取工具 - GUI 版本
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import sys
from io import StringIO


# 所有可用的数据类型
ALL_DATA_TYPES = {
    "包装种类": "CusWrap",
    "包装种类（对应原报关、报检）": "CusMappingPackagekindCode",
    "包装种类（运输工具、舱单）": "SwPackType",
    "币制（货币）": "CusCurr",
    "成交方式": "CusTransac",
    "船舶监管类型": "CusCds8MonitorShipType",
    "船舶种类": "SwCbzldm",
    "地区性质": "CusDistType",
    "港口": "CusPort",
    "港口（对应原报关、报检）": "CusMappingPortCode",
    "港口（运输工具、舱单）": "SwCdsPortCode",
    "关联理由": "CiqCorrelationReason",
    "国别(地区)": "CusCountry",
    "国别(地区)（对应原报关、报检）": "CusMappingCountryCode",
    "国内地区": "CusDistrict",
    "国内口岸": "CusInlandPortCode",
    "海关关区": "CusCustoms",
    "海关税则编号(HS编码)": "CusComplex",
    "货币（币制）（对应原报关、报检）": "CusMappingCurrencyCode",
    "货币（币制）（国标）": "CusMappingCurrencyCode2",
    "货物属性": "CiqGoodsAttr",
    "货物种类（运输工具）": "SwGoodsType",
    "集装箱规格": "CusContaModel",
    "集装箱规格（对应原报关、报检）": "CusMappingNormsCode",
    "集装箱规格型号": "SwContaModel",
    "计量单位": "CusUnit",
    "监管方式": "CusTrade",
    "监管方式（对应原报关、报检）": "CusMappingTradeCode",
    "监管类别名称": "CiqCiqCode2",
    "检验检疫机关": "CiqCusOrganization",
    "检验检疫名称": "CiqCiqCode",
    "结汇方式": "CusLcType",
    "来港目的（运输工具）": "SwShipAim",
    "企业产品许可类别（出口）": "CiqLicenseE",
    "企业产品许可类别（进口）": "CiqLicenseI",
    "企业性质": "CusCoType",
    "申报要素(规格型号)": "CusMerchElement",
    "随附单证（监管证件）": "CusLicensedocu",
    "危包规格": "CiqDangerPackType",
    "物品类型": "CusCds8ShipMaterielType",
    "性别": "SwSex",
    "用途": "CusUsedTo",
    "原产地区": "CiqOriginPlace",
    "运输方式": "CusTransf",
    "运输方式（对应原报关、报检）": "CusMappingTransportCode",
    "运输方式（国标）": "CusCds8ParaTransportType",
    "征减免税方式": "CusLevymode",
    "征免性质": "CusLevytype",
    "证件类型": "SwCertificateType",
    "职务": "SwZwwCbygzwdm",
    "中华人民共和国行政区划": "CusQualAdDivCode",
    "注册食品产品信息编码": "CusCiferHsCiqCodeV",
}


class TextRedirector:
    """将输出重定向到文本框"""
    def __init__(self, widget, tag="stdout"):
        self.widget = widget
        self.tag = tag

    def write(self, text):
        self.widget.insert(tk.END, text, (self.tag,))
        self.widget.see(tk.END)
        self.widget.update_idletasks()

    def flush(self):
        pass


class CustomsCrawlerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("海关数据爬取工具")
        self.root.geometry("800x700")

        self.selected_items = {}

        self.create_widgets()

    def create_widgets(self):
        # 标题
        title_frame = ttk.Frame(self.root, padding=10)
        title_frame.pack(fill=tk.X)

        ttk.Label(title_frame, text="海关数据爬取工具",
                 font=("Arial", 16, "bold")).pack()

        # 数据选择区域
        select_frame = ttk.LabelFrame(self.root, text="选择要爬取的数据类型",
                                     padding=10)
        select_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # 全选/全不选 - 放在外层
        btn_frame = ttk.Frame(select_frame)
        btn_frame.pack(fill=tk.X, padx=10, pady=(0, 5))

        ttk.Button(btn_frame, text="全选", command=self.select_all,
                  width=8).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="全不选", command=self.deselect_all,
                  width=8).pack(side=tk.LEFT, padx=5)

        # 创建带滚动条的画布
        canvas_frame = ttk.Frame(select_frame)
        canvas_frame.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(canvas_frame, highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # 数据类型复选框
        self.check_vars = {}
        # 排序以方便查找
        sorted_types = sorted(ALL_DATA_TYPES.items())
        
        for i, (name, code) in enumerate(sorted_types):
            var = tk.BooleanVar(value=False) # 默认全不选，避免误操作爬太多
            self.check_vars[code] = var

            chk = ttk.Checkbutton(self.scrollable_frame, text=f"{name} ({code})",
                                 variable=var)
            chk.grid(row=i // 3, column=i % 3, sticky=tk.W, padx=10, pady=2)

        # 操作按钮
        action_frame = ttk.Frame(self.root, padding=10)
        action_frame.pack(fill=tk.X)

        self.start_btn = ttk.Button(action_frame, text="开始爬取",
                                    command=self.start_crawl)
        self.start_btn.pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)

        ttk.Button(action_frame, text="清除数据",
                  command=self.clear_cache).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)

        ttk.Button(action_frame, text="清空日志",
                  command=self.clear_log).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)

        # 日志区域
        log_frame = ttk.LabelFrame(self.root, text="运行日志", padding=10)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.log_text = scrolledtext.ScrolledText(log_frame, height=12,
                                                  state=tk.NORMAL)
        self.log_text.pack(fill=tk.BOTH, expand=True)

        # 配置日志颜色
        self.log_text.tag_config("stdout", foreground="black")
        self.log_text.tag_config("stderr", foreground="red")
        self.log_text.tag_config("info", foreground="blue")

        # 重定向输出
        sys.stdout = TextRedirector(self.log_text, "stdout")
        sys.stderr = TextRedirector(self.log_text, "stderr")

    def select_all(self):
        for var in self.check_vars.values():
            var.set(True)

    def deselect_all(self):
        for var in self.check_vars.values():
            var.set(False)

    def clear_log(self):
        self.log_text.delete(1.0, tk.END)

    def clear_cache(self):
        """清理加密文件、解密JSON和CSV结果"""
        import shutil
        import os
        
        if not messagebox.askyesno("确认", "确定要删除所有已爬取的数据、解密文件和CSV文件吗？"):
            return
            
        dirs = ["encrypted_files", "decrypted_json", "csv_files"]
        count = 0
        print("\n" + "-" * 30)
        print("开始清理缓存...")
        
        for d in dirs:
            if os.path.exists(d):
                for f in os.listdir(d):
                    fp = os.path.join(d, f)
                    try:
                        if os.path.isfile(fp) or os.path.islink(fp):
                            os.unlink(fp)
                            count += 1
                        elif os.path.isdir(fp):
                            shutil.rmtree(fp)
                            count += 1
                    except Exception as e:
                        print(f"删除失败 {fp}: {e}")
        
        print(f"清理完成，共删除 {count} 个文件/文件夹")
        print("-" * 30)
        messagebox.showinfo("成功", f"已清理 {count} 个缓存文件")

    def get_selected_codes(self):
        return [code for code, var in self.check_vars.items() if var.get()]

    def start_crawl(self):
        selected = self.get_selected_codes()
        if not selected:
            messagebox.warning("警告", "请至少选择一种数据类型!")
            return

        # 禁用按钮
        self.start_btn.config(state=tk.DISABLED)

        # 在新线程中运行
        thread = threading.Thread(target=self.run_crawl, args=(selected,))
        thread.daemon = True
        thread.start()

    def run_crawl(self, selected_codes):
        try:
            import crawler
            import decrypt_manager
            import json_to_csv

            # 修正：保持 {名称: 代码} 的映射关系，之前这里写反了
            original_types = crawler.DATA_TYPES
            crawler.DATA_TYPES = {k: v for k, v in ALL_DATA_TYPES.items()
                                  if v in selected_codes}

            print("\n" + "=" * 50)
            print("开始爬取...")

            # 1. 爬取
            print("\n[步骤 1/3] 爬取加密数据")
            print("-" * 50)
            crawler.fetch_all()

            # 2. 解密
            print("\n[步骤 2/3] 解密数据")
            print("-" * 50)
            decrypt_manager.decrypt_all_files()

            # 3. 转换 CSV
            print("\n[步骤 3/3] 转换 CSV")
            print("-" * 50)
            json_to_csv.batch_convert()

            print("\n" + "=" * 50)
            print("全部完成!")
            print("=" * 50)

            # 恢复原始配置
            crawler.DATA_TYPES = original_types

        except Exception as e:
            print(f"\n错误: {e}")
            import traceback
            traceback.print_exc()
        finally:
            # 重新启用按钮
            self.root.after(0, lambda: self.start_btn.config(state=tk.NORMAL))


def main():
    root = tk.Tk()
    app = CustomsCrawlerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
