# 国谈药双通道库存联动预警器

国谈药双通道政策下，医院药房库存、药店供应链、医保支付额度三方数据不联动，药剂师在患者来取药时才发现额度已用完。本工具通过三源数据融合，实时计算超量风险，生成预警通知书。

## 核心功能

- **三源数据融合**：医院药房库存 + 药店供应链 + 医保支付目录横向关联
- **风险计算 DSL**：多参数加权风险计算，输出高/中/低风险等级与建议动作
- **多形态输出**：CLI 彩色看板 + PDF 预警通知书（可盖章）+ JSON API

## 目录结构

```
drug-channel-inventory-alert/
├── src/
│   ├── data/          # 数据适配器（医院/药店/医保）
│   ├── engine/        # 风险计算 DSL + 动作推荐
│   └── output/        # CLI/PDF/JSON 输出
├── tests/             # 单元测试
├── data/              # 样例数据
├── docs/              # 文档
├── cli.py             # 主入口
└── requirements.txt   # 依赖
```

## 安装

```bash
pip install -r requirements.txt
```

## 快速开始

```bash
# CLI 预警看板
python cli.py --mode cli --hospital-stock data/hospital_stock_sample.csv --pharmacy-stock data/pharmacy_stock_sample.csv --insurance-catalog data/insurance_catalog_sample.json

# PDF 预警通知书
python cli.py --mode pdf --hospital-stock data/hospital_stock_sample.csv --pharmacy-stock data/pharmacy_stock_sample.csv --insurance-catalog data/insurance_catalog_sample.json --output data/warning_letter.pdf

# JSON 风险报告
python cli.py --mode json --hospital-stock data/hospital_stock_sample.csv --pharmacy-stock data/pharmacy_stock_sample.csv --insurance-catalog data/insurance_catalog_sample.json --output data/risk_report.json
```

## 数据格式

**医院药房库存 (CSV)**
- drug_code, drug_name, hospital_stock, unit, update_time

**药店供应链 (CSV)**
- drug_code, pharmacy_stock, pharmacy_in_transit, update_time

**医保支付目录 (JSON/CSV)**
- drug_code, medical_insurance_limit, reimbursement_rate, effective_date

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！
Wechat:gdgdmp
![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |