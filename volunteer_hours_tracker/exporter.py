import csv
from typing import List, Dict, Any
import os


class Exporter:
    def __init__(self, output_dir: str = None):
        self.output_dir = output_dir or os.getcwd()
        os.makedirs(self.output_dir, exist_ok=True)

    def export_low_hours_students(
        self, 
        students: List[Dict[str, Any]], 
        filename: str = 'low_hours_students.csv'
    ) -> str:
        if not students:
            raise ValueError("没有需要导出的学生数据")
        
        filepath = os.path.join(self.output_dir, filename)
        
        fieldnames = ['姓名', '学号', '总时长', '参与活动数']
        
        with open(filepath, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for student in students:
                writer.writerow({
                    '姓名': student['姓名'],
                    '学号': student['学号'],
                    '总时长': student['总时长'],
                    '参与活动数': student['参与活动数']
                })
        
        return filepath

    def export_student_statistics(
        self, 
        student_stats: Dict[str, Dict[str, Any]], 
        filename: str = 'student_statistics.csv'
    ) -> str:
        if not student_stats:
            raise ValueError("没有需要导出的学生统计数据")
        
        filepath = os.path.join(self.output_dir, filename)
        
        fieldnames = ['姓名', '学号', '总时长', '参与活动数']
        
        with open(filepath, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for student_id, stats in student_stats.items():
                writer.writerow({
                    '姓名': stats['姓名'],
                    '学号': stats['学号'],
                    '总时长': round(stats['总时长'], 2),
                    '参与活动数': stats['参与活动数']
                })
        
        return filepath

    def export_activity_type_statistics(
        self, 
        type_stats: Dict[str, Dict[str, Any]], 
        filename: str = 'activity_type_statistics.csv'
    ) -> str:
        if not type_stats:
            raise ValueError("没有需要导出的活动类型统计数据")
        
        filepath = os.path.join(self.output_dir, filename)
        
        fieldnames = ['活动类型', '总时长', '参与人次', '活动数量']
        
        with open(filepath, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for activity_type, stats in type_stats.items():
                writer.writerow({
                    '活动类型': stats['活动类型'],
                    '总时长': round(stats['总时长'], 2),
                    '参与人次': stats['参与人次'],
                    '活动数量': len(stats['活动名称列表'])
                })
        
        return filepath
