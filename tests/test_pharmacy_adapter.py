"""
药店供应链数据适配器单元测试
"""
import pytest
import csv
import os
from pathlib import Path
from src.data.pharmacy_adapter import PharmacyStockAdapter

# 获取测试文件所在目录
TEST_DIR = Path(__file__).parent
PROJECT_DIR = TEST_DIR.parent


class TestPharmacyStockAdapter:
    """PharmacyStockAdapter 单元测试"""

    def test_normal_read(self):
        """测试正常读取 CSV 文件"""
        test_file = PROJECT_DIR / "data" / "test_pharmacy_stock.csv"
        test_file.parent.mkdir(exist_ok=True)

        with open(test_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['drug_code', 'pharmacy_stock', 'pharmacy_in_transit', 'update_time'])
            writer.writerow(['D001', '200', '50', '2026-05-15'])
            writer.writerow(['D002', '150', '30', '2026-05-15'])
            writer.writerow(['D003', '100', '20', '2026-05-16'])

        adapter = PharmacyStockAdapter(str(test_file))
        result = adapter.read()

        assert len(result) == 3
        assert result[0]['drug_code'] == 'D001'
        assert result[0]['pharmacy_stock'] == 200.0
        assert result[0]['pharmacy_in_transit'] == 50.0
        assert result[0]['update_time'] == '2026-05-15 00:00:00'

        assert result[1]['drug_code'] == 'D002'
        assert result[2]['drug_code'] == 'D003'

        # 清理测试文件
        os.remove(test_file)

    def test_empty_file(self):
        """测试空文件"""
        test_file = PROJECT_DIR / "data" / "test_pharmacy_empty.csv"
        test_file.parent.mkdir(exist_ok=True)

        with open(test_file, 'w', encoding='utf-8') as f:
            pass

        adapter = PharmacyStockAdapter(str(test_file))
        result = adapter.read()

        assert result == []
        assert len(adapter.get_errors()) > 0

        # 清理测试文件
        os.remove(test_file)

    def test_missing_drug_code(self):
        """测试缺少 drug_code 列的 CSV"""
        test_file = PROJECT_DIR / "data" / "test_pharmacy_missing.csv"
        test_file.parent.mkdir(exist_ok=True)

        with open(test_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['pharmacy_stock', 'pharmacy_in_transit', 'update_time'])
            writer.writerow(['200', '50', '2026-05-15'])

        adapter = PharmacyStockAdapter(str(test_file))
        result = adapter.read()

        assert result == []
        assert len(adapter.get_errors()) > 0

        # 清理测试文件
        os.remove(test_file)

    def test_nonexistent_file(self):
        """测试文件不存在"""
        adapter = PharmacyStockAdapter("/nonexistent/path/pharmacy.csv")
        result = adapter.read()

        assert result == []
        assert len(adapter.get_errors()) > 0

    def test_alternative_column_names(self):
        """测试不同的列名映射"""
        test_file = PROJECT_DIR / "data" / "test_pharmacy_alt_cols.csv"
        test_file.parent.mkdir(exist_ok=True)

        with open(test_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['药品代码', '药店库存', '在途量', '日期'])
            writer.writerow(['D001', '200', '50', '2026-05-15'])

        adapter = PharmacyStockAdapter(str(test_file))
        result = adapter.read()

        assert len(result) == 1
        assert result[0]['drug_code'] == 'D001'
        assert result[0]['pharmacy_stock'] == 200.0
        assert result[0]['pharmacy_in_transit'] == 50.0

        # 清理测试文件
        os.remove(test_file)

    def test_partial_data(self):
        """测试部分数据缺失（pharmacy_in_transit 为空）"""
        test_file = PROJECT_DIR / "data" / "test_pharmacy_partial.csv"
        test_file.parent.mkdir(exist_ok=True)

        with open(test_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['drug_code', 'pharmacy_stock', 'pharmacy_in_transit', 'update_time'])
            writer.writerow(['D001', '200', '', '2026-05-15'])
            writer.writerow(['D002', '150', '30', '2026-05-15'])

        adapter = PharmacyStockAdapter(str(test_file))
        result = adapter.read()

        assert len(result) == 2
        assert result[0]['pharmacy_in_transit'] is None
        assert result[1]['pharmacy_in_transit'] == 30.0

        # 清理测试文件
        os.remove(test_file)