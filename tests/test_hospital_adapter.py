"""
医院药房库存数据适配器单元测试
"""
import pytest
import csv
import os
from pathlib import Path
from src.data.hospital_adapter import HospitalStockAdapter

# 获取测试文件所在目录
TEST_DIR = Path(__file__).parent
PROJECT_DIR = TEST_DIR.parent


class TestHospitalStockAdapter:
    """HospitalStockAdapter 单元测试"""

    def test_normal_read(self):
        """测试正常读取 CSV 文件"""
        # 创建测试 CSV 文件
        test_file = PROJECT_DIR / "data" / "test_hospital_stock.csv"
        test_file.parent.mkdir(exist_ok=True)

        with open(test_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['drug_code', 'drug_name', 'hospital_stock', 'unit', 'update_time'])
            writer.writerow(['D001', '阿莫西林胶囊', '500', '盒', '2026-05-15'])
            writer.writerow(['D002', '布洛芬片', '300', '盒', '2026-05-15'])
            writer.writerow(['D003', '头孢克肟分散片', '200', '盒', '2026-05-16'])

        adapter = HospitalStockAdapter(str(test_file))
        result = adapter.read()

        assert len(result) == 3
        assert result[0]['drug_code'] == 'D001'
        assert result[0]['drug_name'] == '阿莫西林胶囊'
        assert result[0]['hospital_stock'] == 500.0
        assert result[0]['unit'] == '盒'
        assert result[0]['update_time'] == '2026-05-15 00:00:00'

        assert result[1]['drug_code'] == 'D002'
        assert result[2]['drug_code'] == 'D003'

        # 清理测试文件
        os.remove(test_file)

    def test_empty_file(self):
        """测试空文件"""
        test_file = PROJECT_DIR / "data" / "test_hospital_empty.csv"
        test_file.parent.mkdir(exist_ok=True)

        # 创建空文件
        with open(test_file, 'w', encoding='utf-8') as f:
            pass

        adapter = HospitalStockAdapter(str(test_file))
        result = adapter.read()

        assert result == []
        assert len(adapter.get_errors()) > 0

        # 清理测试文件
        os.remove(test_file)

    def test_missing_fields(self):
        """测试缺少字段的 CSV"""
        test_file = PROJECT_DIR / "data" / "test_hospital_missing.csv"
        test_file.parent.mkdir(exist_ok=True)

        with open(test_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            # 缺少 hospital_stock 列
            writer.writerow(['drug_code', 'drug_name', 'unit', 'update_time'])
            writer.writerow(['D001', '阿莫西林胶囊', '盒', '2026-05-15'])

        adapter = HospitalStockAdapter(str(test_file))
        result = adapter.read()

        # 应该返回空列表并记录错误
        assert result == []
        assert len(adapter.get_errors()) > 0
        assert any('hospital_stock' in err for err in adapter.get_errors())

        # 清理测试文件
        os.remove(test_file)

    def test_nonexistent_file(self):
        """测试文件不存在"""
        adapter = HospitalStockAdapter("/nonexistent/path/hospital.csv")
        result = adapter.read()

        assert result == []
        assert len(adapter.get_errors()) > 0

    def test_alternative_column_names(self):
        """测试不同的列名映射"""
        test_file = PROJECT_DIR / "data" / "test_hospital_alt_cols.csv"
        test_file.parent.mkdir(exist_ok=True)

        # 使用不同的列名
        with open(test_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['药品代码', '药品名称', '库存', '计量单位', '日期'])
            writer.writerow(['D001', '阿莫西林胶囊', '500', '盒', '2026-05-15'])

        adapter = HospitalStockAdapter(str(test_file))
        result = adapter.read()

        assert len(result) == 1
        assert result[0]['drug_code'] == 'D001'
        assert result[0]['drug_name'] == '阿莫西林胶囊'
        assert result[0]['hospital_stock'] == 500.0

        # 清理测试文件
        os.remove(test_file)