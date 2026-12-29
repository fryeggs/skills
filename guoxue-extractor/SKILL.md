---
name: guoxue-extractor
description: 国学提炼法：紫微/八字/六爻/易经/倪师等术数书高保真四层无损提取、GPU识图、PDF与Qdrant建库。
---

# 国学提炼法（Guoxue Extractor Skill）

当用户触发「**国学提炼法**」并提供一本国学/术数类书籍（扫描 PDF、电子书或文本，如慧心斋主、倪海厦等著作）时，严格按以下 SOP 执行。**严禁做普通文章“精简摘要”，严禁在 MacBook 本机跑 PaddleOCR。**

## 一、核心资产与唯一真源
- 完整提取与质检 Prompt：`/Users/qingshan/myproject/guoxue-books/PROMPT.md`
- 目录与工作流手册：`/Users/qingshan/myproject/guoxue-books/README.md`
- 视觉转录脚本（GPU）：`/Users/qingshan/myproject/guoxue-books/scripts/vision_ocr_qwen4.py`
- 防上下文膨胀真 LLM 分章编译提速脚本：`/Users/qingshan/myproject/guoxue-books/scripts/compile_chapter_qwen4.py`
- Qdrant 按书名/作者独立建表入库脚本：`/Users/qingshan/myproject/guoxue-books/scripts/ingest_qdrant.py`
- 精读学习 PDF 合订脚本：`/Users/qingshan/myproject/guoxue-books/scripts/build_pdf.py`

## 二、标准执行流程（一书一独立 DSH 窗口）

1. **窗口与模型**：
   - 一本书对应一个独立 `DSH` 窗口（`dsh / ["qwen4","qwen4-35b-uncensored"]`，零 AGY 额度消耗，利用持久 Goal 续航）。
   - 必须先读取 `/Users/qingshan/myproject/guoxue-books/PROMPT.md` 全文，不得凭记忆省略任何规则字段。

2. **阶段 1：GPU 视觉无损转录（扫描 PDF 必走）**：
   - 严禁在本机运行 PaddleOCR（易引发 30GB+ 原生内存泄漏）。
   - 调用 `vision_ocr_qwen4.py` 请求 `server` 的 `[qwen4-35b-vision]` GPU 预设（双页自动中缝按右开本先右后左拆单页、横印命盘自动旋正 90°、单并发断点续跑、逐页落盘）。

3. **阶段 2：两阶段无损规则编译（防上下文膨胀提速）**：
   - **提速驱动**：优先调用 `scripts/compile_chapter_qwen4.py`（默认 `--batch-chars 5500`）按页码切片并分批发起**零历史独立真 LLM 请求**（单次锁死 `8K–18K tokens`），自动完成 Pass 1 合并落盘、零历史 Pass 2 审计补录合并及质量门禁自检。
   - **Pass 1（按章提取，每批 3,000–8,000 字）**：严格按 `PROMPT.md` 输出四层结构（**L1 心法总纲** / **L2 原子断法规则卡**含必填 `UNLESS` 与交叉索引表 / **L3 完整原书实战命例库** / **L4 实战决策树**）。
   - **硬禁忌**：严禁漏星/漏卦、严禁打省略号 `……`、严禁鸡汤化压缩、严禁拿其他流派常识篡改原书作者口径；**严禁编写正则/按空行硬切脚本伪装 L2 规则卡跳过 LLM Pass 1/Pass 2 提炼**（不得把目录/版权页当规则卡，不得留空 `palaces`/`sihua` 或漏提 L3 原书命例）。
   - **Pass 2（真·零历史独立质检补漏）**：对照转录原文逐章核查漏星、漏 `UNLESS` 例外、断宫位联动与跨派别脑补，审计日志追加至 `_pass2_audit.md` 并自动去重合并补录卡片；入库前须核验质量门禁指标达标。

4. **阶段 3：双形态交付（两者都要）**：
   - **个人精读学习 PDF**：调用 `build_pdf.py` 将全书 L1~L4 合订为可检索中文 PDF 留存。
   - **Qdrant 知识库按作者或书名独立建表（Collection）**：
     - 命名规范：`guoxue_<作者或书名拼音>_bge_m3`（如慧心斋主按书或作者独立建表 `guoxue_huixin_qiancai_bge_m3` / `guoxue_huixinzhaizhu_bge_m3`、古籍推荐书按书名独立建表 `guoxue_shenxiang_tieguandao_bge_m3`、`guoxue_wumingxiu_yijing_bge_m3` 等，**严禁将非同作者/非同流派典籍混塞同一集合**）。
     - 调用 `ingest_qdrant.py` 将 L2 原子规则卡与 L3 命例向量化幂等入库（`bge-m3:latest` 1024 维 Cosine + Payload 索引）。
