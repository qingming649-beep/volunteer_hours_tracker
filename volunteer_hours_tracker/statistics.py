from typing import List, Dict, Any
from collections import defaultdict


class Statistics:
    def __init__(self, records: List[Dict[str, Any]]):
        self.records = records

    def by_student(self) -> Dict[str, Dict[str, Any]]:
        student_stats = defaultdict(lambda: {
            '姓名': '',
            '学号': '',
            '总时长': 0.0,
            '参与活动数': 0,
            '活动列表': []
        })

        for record in self.records:
            student_id = record['学号']
            student_stats[student_id]['姓名'] = record['姓名']
            student_stats[student_id]['学号'] = record['学号']
            student_stats[student_id]['总时长'] += record['服务时长']
            student_stats[student_id]['参与活动数'] += 1
            student_stats[student_id]['活动列表'].append({
                '活动名称': record['活动名称'],
                '活动类型': record['活动类型'],
                '服务时长': record['服务时长'],
                '服务日期': record['服务日期']
            })

        return dict(student_stats)

    def by_activity_type(self) -> Dict[str, Dict[str, Any]]:
        type_stats = defaultdict(lambda: {
            '活动类型': '',
            '总时长': 0.0,
            '参与人次': 0,
            '活动名称列表': set()
        })

        for record in self.records:
            activity_type = record['活动类型']
            type_stats[activity_type]['活动类型'] = activity_type
            type_stats[activity_type]['总时长'] += record['服务时长']
            type_stats[activity_type]['参与人次'] += 1
            type_stats[activity_type]['活动名称列表'].add(record['活动名称'])

        for stats in type_stats.values():
            stats['活动名称列表'] = list(stats['活动名称列表'])

        return dict(type_stats)

    def get_students_with_low_hours(self, threshold: float = 20.0) -> List[Dict[str, Any]]:
        student_stats = self.by_student()
        
        low_hours_students = []
        for student_id, stats in student_stats.items():
            if stats['总时长'] < threshold:
                low_hours_students.append({
                    '姓名': stats['姓名'],
                    '学号': stats['学号'],
                    '总时长': stats['总时长'],
                    '参与活动数': stats['参与活动数']
                })
        
        return sorted(low_hours_students, key=lambda x: x['总时长'])

    def get_summary(self) -> Dict[str, Any]:
        student_stats = self.by_student()
        type_stats = self.by_activity_type()
        
        total_hours = sum(record['服务时长'] for record in self.records)
        total_students = len(student_stats)
        total_activities = len(type_stats)
        
        return {
            '总记录数': len(self.records),
            '总学生数': total_students,
            '总活动类型数': total_activities,
            '总服务时长': round(total_hours, 2),
            '人均时长': round(total_hours / total_students, 2) if total_students > 0 else 0.0
        }
