"""
医保支付目录数据适配器测试
"""
import pytest
import json
from pathlib import Path
from src.data.insurance_adapter import InsuranceCatalogAdapter


class TestInsuranceCatalogAdapter:
    """InsuranceCatalogAdapter 测试用例"""

    def test_read_json_normal(self, tmp_path):
        """正常读取 JSON 格式医保目录"""
        data = [
            {"drug_code": "D001", "medical_insurance_limit": 1000, "reimbursement_rate": 0.65, "effective_date": "2024-01-01"},
            {"drug_code": "D002", "medical_insurance_limit": 2000, "reimbursement_rate": 0.70, "effective_date": "2024-01-01"},
        ]
        file_path = tmp_path / "insurance.json"
        file_path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')

        adapter = InsuranceCatalogAdapter(str(file_path))
        result = adapter.read()

        assert len(result) == 2
        assert result[0]['drug_code'] == 'D001'
        assert result[0]['medical_insurance_limit'] == 1000.0
        assert result[0]['reimbursement_rate'] == 0.65
        assert result[1]['drug_code'] == 'D002'

    def test_read_json_with_wrapper(self, tmp_path):
        """读取包含 data 包装的 JSON 格式"""
        data = {"data": [
            {"drug_code": "D001", "medical_insurance_limit": 1000, "reimbursement_rate": 0.65},
            {"drug_code": "D002", "medical_insurance_limit": 2000, "reimbursement_rate": 0.70},
        ]}
        file_path = tmp_path / "insurance.json"
        file_path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')

        adapter = InsuranceCatalogAdapter(str(file_path))
        result = adapter.read()

        assert len(result) == 2

    def test_read_csv_normal(self, tmp_path):
        """正常读取 CSV 格式医保目录"""
        content = """drug_code,medical_insurance_limit,reimbursement_rate,effective_date
D001,1000,0.65,2024-01-01
D002,2000,0.70,2024-01-01"""
        file_path = tmp_path / "insurance.csv"
        file_path.write_text(content, encoding='utf-8')

        adapter = InsuranceCatalogAdapter(str(file_path))
        result = adapter.read()

        assert len(result) == 2
        assert result[0]['drug_code'] == 'D001'
        assert result[0]['medical_insurance_limit'] == 1000.0
        assert result[0]['reimbursement_rate'] == 0.65

    def test_file_not_exists(self, tmp_path):
        """文件不存在"""
        adapter = InsuranceCatalogAdapter(str(tmp_path / "not_exist.json"))
        result = adapter.read()

        assert result == []
        assert len(adapter.get_errors()) > 0

    def test_empty_file(self, tmp_path):
        """空文件"""
        file_path = tmp_path / "empty.json"
        file_path.write_text("", encoding='utf-8')

        adapter = InsuranceCatalogAdapter(str(file_path))
        result = adapter.read()

        assert result == []

    def test_missing_drug_code(self, tmp_path):
        """缺少 drug_code 字段"""
        data = [
            {"medical_insurance_limit": 1000, "reimbursement_rate": 0.65},
        ]
        file_path = tmp_path / "insurance.json"
        file_path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')

        adapter = InsuranceCatalogAdapter(str(file_path))
        result = adapter.read()

        assert len(result) == 0

    def test_rate_percentage_format(self, tmp_path):
        """报销比例使用百分比格式"""
        data = [
            {"drug_code": "D001", "medical_insurance_limit": "1,000", "reimbursement_rate": "65%", "effective_date": "2024-01-01"},
        ]
        file_path = tmp_path / "insurance.json"
        file_path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')

        adapter = InsuranceCatalogAdapter(str(file_path))
        result = adapter.read()

        assert len(result) == 1
        assert result[0]['reimbursement_rate'] == 0.65
        assert result[0]['medical_insurance_limit'] == 1000.0

    def test_alternative_column_names(self, tmp_path):
        """测试替代列名"""
        data = [
            {"药品代码": "D001", "医保额度": 1000, "报销比例": 0.65},
        ]
        file_path = tmp_path / "insurance.json"
        file_path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')

        adapter = InsuranceCatalogAdapter(str(file_path))
        result = adapter.read()

        assert len(result) == 1
        assert result[0]['drug_code'] == 'D001'