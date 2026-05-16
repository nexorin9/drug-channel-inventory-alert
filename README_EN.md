# National Negotiated Drug Dual-Channel Inventory Alert

Under the national negotiation drug dual-channel policy, hospital pharmacy inventory, pharmacy supply chain, and medical insurance payment quotas are not linked in real-time, forcing pharmacists to discover quota exhaustion only when patients arrive for medication. This tool fuses three-source data to calculate overdose risk in real-time and generates warning notifications.

## Core Features

- **Three-Source Data Fusion**: Horizontal correlation of hospital pharmacy inventory + pharmacy supply chain + medical insurance payment catalog
- **Risk Calculation DSL**: Multi-parameter weighted risk calculation, outputting high/medium/low risk levels with recommended actions
- **Multi-Format Output**: CLI color dashboard + PDF warning letters (stampable) + JSON API

## Directory Structure

```
drug-channel-inventory-alert/
├── src/
│   ├── data/          # Data adapters (hospital/pharmacy/insurance)
│   ├── engine/        # Risk calculation DSL + action recommendations
│   └── output/        # CLI/PDF/JSON output
├── tests/             # Unit tests
├── data/              # Sample data
├── docs/              # Documentation
├── cli.py             # Main entry point
└── requirements.txt   # Dependencies
```

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```bash
# CLI warning dashboard
python cli.py --mode cli --hospital-stock data/hospital_stock_sample.csv --pharmacy-stock data/pharmacy_stock_sample.csv --insurance-catalog data/insurance_catalog_sample.json

# PDF warning letter
python cli.py --mode pdf --hospital-stock data/hospital_stock_sample.csv --pharmacy-stock data/pharmacy_stock_sample.csv --insurance-catalog data/insurance_catalog_sample.json --output data/warning_letter.pdf

# JSON risk report
python cli.py --mode json --hospital-stock data/hospital_stock_sample.csv --pharmacy-stock data/pharmacy_stock_sample.csv --insurance-catalog data/insurance_catalog_sample.json --output data/risk_report.json
```

## Data Format

**Hospital Pharmacy Inventory (CSV)**
- drug_code, drug_name, hospital_stock, unit, update_time

**Pharmacy Supply Chain (CSV)**
- drug_code, pharmacy_stock, pharmacy_in_transit, update_time

**Medical Insurance Payment Catalog (JSON/CSV)**
- drug_code, medical_insurance_limit, reimbursement_rate, effective_date

---

## Support the Author

如果您觉得这个项目对您有帮助，欢迎打赏支持！
Wechat:gdgdmp
![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |