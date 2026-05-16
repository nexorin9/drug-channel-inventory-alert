"""
三源数据融合引擎测试
"""
import pytest
from src.data.merger import DataMerger


class TestDataMerger:
    """DataMerger 测试用例"""

    def test_merge_normal(self):
        """正常融合三源数据"""
        hospital_data = [
            {'drug_code': 'D001', 'drug_name': '药品A', 'hospital_stock': 100, 'unit': '盒', 'update_time': '2024-01-01'},
            {'drug_code': 'D002', 'drug_name': '药品B', 'hospital_stock': 50, 'unit': '盒', 'update_time': '2024-01-01'},
        ]
        pharmacy_data = [
            {'drug_code': 'D001', 'pharmacy_stock': 200, 'pharmacy_in_transit': 30, 'update_time': '2024-01-01'},
        ]
        insurance_data = [
            {'drug_code': 'D001', 'medical_insurance_limit': 1000, 'reimbursement_rate': 0.65, 'effective_date': '2024-01-01'},
            {'drug_code': 'D002', 'medical_insurance_limit': 500, 'reimbursement_rate': 0.70, 'effective_date': '2024-01-01'},
        ]

        merger = DataMerger(hospital_data, pharmacy_data, insurance_data)
        result = merger.merge()

        assert len(result) == 2
        assert result[0]['drug_code'] == 'D001'
        assert result[0]['hospital_stock'] == 100
        assert result[0]['pharmacy_stock'] == 200
        assert result[0]['pharmacy_in_transit'] == 30
        assert result[0]['medical_insurance_limit'] == 1000
        assert result[1]['drug_code'] == 'D002'
        assert result[1]['pharmacy_stock'] is None
        assert result[1]['medical_insurance_limit'] == 500

    def test_merge_partial_missing(self):
        """部分数据源缺失时融合"""
        hospital_data = [
            {'drug_code': 'D001', 'drug_name': '药品A', 'hospital_stock': 100, 'unit': '盒', 'update_time': '2024-01-01'},
        ]
        pharmacy_data = []  # 药店数据为空
        insurance_data = [
            {'drug_code': 'D001', 'medical_insurance_limit': 1000, 'reimbursement_rate': 0.65, 'effective_date': '2024-01-01'},
        ]

        merger = DataMerger(hospital_data, pharmacy_data, insurance_data)
        result = merger.merge()

        assert len(result) == 1
        assert result[0]['drug_code'] == 'D001'
        assert result[0]['pharmacy_stock'] is None
        assert result[0]['medical_insurance_limit'] == 1000

    def test_merge_all_missing(self):
        """三源数据全缺失"""
        hospital_data = []
        pharmacy_data = []
        insurance_data = []

        merger = DataMerger(hospital_data, pharmacy_data, insurance_data)
        result = merger.merge()

        assert result == []

    def test_validate_duplicate_drug_code(self):
        """检测重复 drug_code"""
        hospital_data = [
            {'drug_code': 'D001', 'drug_name': '药品A', 'hospital_stock': 100, 'unit': '盒'},
            {'drug_code': 'D001', 'drug_name': '药品A-2', 'hospital_stock': 50, 'unit': '盒'},
        ]
        pharmacy_data = []
        insurance_data = []

        merger = DataMerger(hospital_data, pharmacy_data, insurance_data)
        merger.merge()
        warnings = merger.get_warnings()

        assert len(warnings) > 0
        assert '重复' in warnings[0] or 'duplicate' in warnings[0].lower()

    def test_validate_invalid_rate(self):
        """检测无效的报销比例"""
        hospital_data = [
            {'drug_code': 'D001', 'drug_name': '药品A', 'hospital_stock': 100, 'unit': '盒'},
        ]
        pharmacy_data = []
        insurance_data = [
            {'drug_code': 'D001', 'medical_insurance_limit': 1000, 'reimbursement_rate': 1.5, 'effective_date': '2024-01-01'},
        ]

        merger = DataMerger(hospital_data, pharmacy_data, insurance_data)
        is_valid, errors = merger.validate()

        assert is_valid is False
        assert len(errors) > 0

    def test_validate_negative_stock(self):
        """检测负数库存"""
        hospital_data = [
            {'drug_code': 'D001', 'drug_name': '药品A', 'hospital_stock': -10, 'unit': '盒'},
        ]
        pharmacy_data = []
        insurance_data = []

        merger = DataMerger(hospital_data, pharmacy_data, insurance_data)
        is_valid, errors = merger.validate()

        assert is_valid is False
        assert any('负数' in e for e in errors)