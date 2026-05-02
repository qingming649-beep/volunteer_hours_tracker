import os
import sys
import csv
import shutil
import tempfile

sys.path.insert(0, os.path.dirname(__file__))

from data_reader import DataReader
from statistics import Statistics
from exporter import Exporter


class TestResult:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.errors = []

    def add_pass(self, message):
        self.passed += 1
        print(f"  [PASS] {message}")

    def add_fail(self, message, expected=None, actual=None):
        self.failed += 1
        error_msg = f"  [FAIL] {message}"
        if expected is not None and actual is not None:
            error_msg += f" (期望: {expected}, 实际: {actual})"
        self.errors.append(error_msg)
        print(error_msg)

    def summary(self):
        total = self.passed + self.failed
        print("\n" + "=" * 50)
        print(f"测试结果: {self.passed}/{total} 通过")
        if self.errors:
            print("\n失败详情:")
            for error in self.errors:
                print(error)
        return self.failed == 0


def create_test_csv(filepath, records):
    with open(filepath, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=[
            '姓名', '学号', '活动名称', '活动类型', '服务日期', '服务时长', '审核状态'
        ])
        writer.writeheader()
        writer.writerows(records)


def test_only_approved_records(data_reader, result):
    all_records = data_reader.records
    approved_records = data_reader.get_approved_records()

    total_count = len(all_records)
    approved_count = len(approved_records)
    pending_count = sum(1 for r in all_records if r.get('审核状态') == '待审核')
    rejected_count = sum(1 for r in all_records if r.get('审核状态') == '不通过')

    if total_count == 23 and approved_count == 21:
        result.add_pass(f"只统计审核通过记录: 总记录23条, 通过21条 (待审核2条, 不通过0条)")
    else:
        result.add_fail(
            "只统计审核通过记录",
            expected=f"总23条, 通过21条",
            actual=f"总{total_count}条, 通过{approved_count}条"
        )

    for record in approved_records:
        if record.get('审核状态') != '通过':
            result.add_fail(f"通过记录中包含非通过状态: {record.get('姓名')}")
            break
    else:
        result.add_pass("所有返回记录审核状态均为'通过'")

    for record in all_records:
        if record.get('审核状态') == '待审核' or record.get('审核状态') == '不通过':
            if record in approved_records:
                result.add_fail(f"待审核/不通过记录被错误包含: {record.get('姓名')}")
                break
    else:
        result.add_pass("待审核和不通过记录正确排除")


def test_student_total_hours(stats, result):
    student_stats = stats.by_student()

    zhengshi = student_stats.get('2021008')
    if zhengshi and abs(zhengshi['总时长'] - 27.0) < 0.01:
        result.add_pass(f"郑十(2021008)总时长正确: 27.0小时")
    else:
        actual = zhengshi['总时长'] if zhengshi else 0
        result.add_fail("郑十(2021008)总时长", expected=27.0, actual=actual)

    zhaoliu = student_stats.get('2021004')
    if zhaoliu and abs(zhaoliu['总时长'] - 23.0) < 0.01:
        result.add_pass(f"赵六(2021004)总时长正确: 23.0小时")
    else:
        actual = zhaoliu['总时长'] if zhaoliu else 0
        result.add_fail("赵六(2021004)总时长", expected=23.0, actual=actual)

    zhangsan = student_stats.get('2021001')
    if zhangsan and abs(zhangsan['总时长'] - 18.0) < 0.01:
        result.add_pass(f"张三(2021001)总时长正确: 18.0小时")
    else:
        actual = zhangsan['总时长'] if zhangsan else 0
        result.add_fail("张三(2021001)总时长", expected=18.0, actual=actual)

    summary = stats.get_summary()
    if abs(summary['总服务时长'] - 113.0) < 0.01:
        result.add_pass(f"所有学生总时长正确: 113.0小时")
    else:
        result.add_fail("所有学生总时长", expected=113.0, actual=summary['总服务时长'])

    if summary['总学生数'] == 8:
        result.add_pass(f"参与学生数量正确: 8人")
    else:
        result.add_fail("参与学生数量", expected=8, actual=summary['总学生数'])


def test_activity_type_total_hours(stats, result):
    type_stats = stats.by_activity_type()

    jiuyefuwu = type_stats.get('就业服务')
    if jiuyefuwu and abs(jiuyefuwu['总时长'] - 32.0) < 0.01:
        result.add_pass(f"就业服务总时长正确: 32.0小时")
    else:
        actual = jiuyefuwu['总时长'] if jiuyefuwu else 0
        result.add_fail("就业服务总时长", expected=32.0, actual=actual)

    shequfuwu = type_stats.get('社区服务')
    if shequfuwu and abs(shequfuwu['总时长'] - 29.0) < 0.01:
        result.add_pass(f"社区服务总时长正确: 29.0小时")
    else:
        actual = shequfuwu['总时长'] if shequfuwu else 0
        result.add_fail("社区服务总时长", expected=29.0, actual=actual)

    tiyufuwu = type_stats.get('体育服务')
    if tiyufuwu and abs(tiyufuwu['总时长'] - 25.0) < 0.01:
        result.add_pass(f"体育服务总时长正确: 25.0小时")
    else:
        actual = tiyufuwu['总时长'] if tiyufuwu else 0
        result.add_fail("体育服务总时长", expected=25.0, actual=actual)

    wenhuafuwu = type_stats.get('文化服务')
    if wenhuafuwu and abs(wenhuafuwu['总时长'] - 15.0) < 0.01:
        result.add_pass(f"文化服务总时长正确: 15.0小时")
    else:
        actual = wenhuafuwu['总时长'] if wenhuafuwu else 0
        result.add_fail("文化服务总时长", expected=15.0, actual=actual)

    jinglaofuwu = type_stats.get('敬老服务')
    if jinglaofuwu and abs(jinglaofuwu['总时长'] - 12.0) < 0.01:
        result.add_pass(f"敬老服务总时长正确: 12.0小时")
    else:
        actual = jinglaofuwu['总时长'] if jinglaofuwu else 0
        result.add_fail("敬老服务总时长", expected=12.0, actual=actual)

    if len(type_stats) == 5:
        result.add_pass(f"活动类型数量正确: 5种")
    else:
        result.add_fail("活动类型数量", expected=5, actual=len(type_stats))


def test_low_hours_export(stats, result):
    low_hours_students = stats.get_students_with_low_hours(20.0)

    if len(low_hours_students) == 6:
        result.add_pass(f"低时长学生数量正确: 6人 (阈值20小时)")
    else:
        result.add_fail("低时长学生数量", expected=6, actual=len(low_hours_students))

    names = [s['姓名'] for s in low_hours_students]
    expected_names = ['周八', '吴九', '孙七', '李四', '王五', '张三']
    if names == expected_names:
        result.add_pass(f"低时长学生名单正确: {', '.join(expected_names)}")
    else:
        result.add_fail("低时长学生名单", expected=expected_names, actual=names)

    if low_hours_students[0]['姓名'] == '周八' and abs(low_hours_students[0]['总时长'] - 5.0) < 0.01:
        result.add_pass("低时长名单排序正确: 第一名周八(5.0小时)")
    else:
        result.add_fail("低时长名单排序", expected="周八(5.0小时)", actual=f"{low_hours_students[0]['姓名']}({low_hours_students[0]['总时长']})")

    if low_hours_students[-1]['姓名'] == '张三' and abs(low_hours_students[-1]['总时长'] - 18.0) < 0.01:
        result.add_pass("低时长名单排序正确: 最后一名张三(18.0小时)")
    else:
        result.add_fail("低时长名单排序", expected="张三(18.0小时)", actual=f"{low_hours_students[-1]['姓名']}({low_hours_students[-1]['总时长']})")


def test_export_file(output_dir, result):
    filepath = os.path.join(output_dir, 'low_hours_students.csv')

    if not os.path.exists(filepath):
        result.add_fail(f"导出文件不存在: {filepath}")
        return False

    result.add_pass(f"导出文件存在: low_hours_students.csv")

    with open(filepath, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if len(rows) == 6:
        result.add_pass(f"导出文件记录数正确: 6条")
    else:
        result.add_fail("导出文件记录数", expected=6, actual=len(rows))

    expected_headers = ['姓名', '学号', '总时长', '参与活动数']
    if reader.fieldnames == expected_headers:
        result.add_pass(f"导出文件表头正确: {', '.join(expected_headers)}")
    else:
        result.add_fail("导出文件表头", expected=expected_headers, actual=reader.fieldnames)

    first_row = rows[0]
    if first_row['姓名'] == '周八' and first_row['学号'] == '2021006':
        result.add_pass("导出文件第一行数据正确: 周八, 2021006")
    else:
        result.add_fail("导出文件第一行数据", expected="周八, 2021006", actual=f"{first_row['姓名']}, {first_row['学号']}")

    return True


def main():
    print("=" * 50)
    print("校园志愿服务时长统计系统 - 功能测试")
    print("=" * 50)

    result = TestResult()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, 'volunteer_records.csv')
    output_dir = os.path.join(script_dir, 'output')

    if not os.path.exists(input_file):
        result.add_fail(f"测试数据文件不存在: {input_file}")
        result.summary()
        return 1

    print("\n[测试1] 数据读取与审核状态过滤")
    print("-" * 40)
    reader = DataReader()
    reader.read_from_csv(input_file)
    test_only_approved_records(reader, result)

    print("\n[测试2] 按学生统计总时长")
    print("-" * 40)
    approved_records = reader.get_approved_records()
    stats = Statistics(approved_records)
    test_student_total_hours(stats, result)

    print("\n[测试3] 按活动类型统计总时长")
    print("-" * 40)
    test_activity_type_total_hours(stats, result)

    print("\n[测试4] 低时长学生名单筛选")
    print("-" * 40)
    test_low_hours_export(stats, result)

    print("\n[测试5] 导出文件验证")
    print("-" * 40)
    exporter = Exporter(output_dir)
    low_hours_students = stats.get_students_with_low_hours(20.0)
    try:
        exporter.export_low_hours_students(low_hours_students, 'low_hours_students.csv')
        test_export_file(output_dir, result)
    except Exception as e:
        result.add_fail(f"导出文件时发生异常: {str(e)}")

    print()
    success = result.summary()

    return 0 if success else 1


if __name__ == '__main__':
    exit(main())
