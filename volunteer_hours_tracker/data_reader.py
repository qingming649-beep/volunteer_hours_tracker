import csv
from typing import List, Dict, Any
from datetime import datetime


class DataReader:
    REQUIRED_FIELDS = [
        '姓名', '学号', '活动名称', '活动类型', 
        '服务日期', '服务时长', '审核状态'
    ]
    APPROVED_STATUS = '通过'

    def __init__(self):
        self.records = []

    def read_from_csv(self, file_path: str) -> List[Dict[str, Any]]:
        self.records = []
        
        with open(file_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            
            self._validate_header(reader.fieldnames)
            
            for row in reader:
                record = self._parse_row(row)
                if self._is_valid_record(record):
                    self.records.append(record)
        
        return self.records

    def get_approved_records(self) -> List[Dict[str, Any]]:
        return [
            record for record in self.records 
            if record.get('审核状态') == self.APPROVED_STATUS
        ]

    def _validate_header(self, fieldnames: List[str]) -> None:
        missing_fields = [
            field for field in self.REQUIRED_FIELDS 
            if field not in fieldnames
        ]
        if missing_fields:
            raise ValueError(f"CSV文件缺少必要字段: {', '.join(missing_fields)}")

    def _parse_row(self, row: Dict[str, str]) -> Dict[str, Any]:
        parsed = dict(row)
        
        try:
            parsed['服务时长'] = float(row['服务时长'])
        except (ValueError, KeyError):
            parsed['服务时长'] = 0.0
        
        try:
            parsed['服务日期'] = datetime.strptime(
                row['服务日期'], '%Y-%m-%d'
            ).strftime('%Y-%m-%d')
        except (ValueError, KeyError):
            parsed['服务日期'] = row.get('服务日期', '')
        
        return parsed

    def _is_valid_record(self, record: Dict[str, Any]) -> bool:
        required_valid = all(
            record.get(field) 
            for field in ['姓名', '学号', '活动名称', '审核状态']
        )
        hours_valid = record.get('服务时长', 0) >= 0
        
        return required_valid and hours_valid
