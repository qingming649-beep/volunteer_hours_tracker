import argparse
import os
from data_reader import DataReader
from statistics import Statistics
from exporter import Exporter


def main():
    parser = argparse.ArgumentParser(
        description='校园志愿服务时长统计系统',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
示例用法:
  python main.py -i volunteer_records.csv
  python main.py -i data.csv -o ./output
  python main.py -i data.csv --threshold 30
        '''
    )
    
    parser.add_argument('-i', '--input', 
                        required=True,
                        help='输入CSV文件路径')
    
    parser.add_argument('-o', '--output', 
                        default='./output',
                        help='输出目录路径 (默认: ./output)')
    
    parser.add_argument('--threshold', 
                        type=float, 
                        default=20.0,
                        help='时长不足阈值 (默认: 20小时)')
    
    parser.add_argument('--verbose', '-v',
                        action='store_true',
                        help='显示详细统计信息')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"错误: 输入文件不存在: {args.input}")
        return 1
    
    try:
        print("=" * 50)
        print("校园志愿服务时长统计系统")
        print("=" * 50)
        
        print("\n[1/4] 读取数据...")
        reader = DataReader()
        all_records = reader.read_from_csv(args.input)
        approved_records = reader.get_approved_records()
        print(f"    - 总记录数: {len(all_records)}")
        print(f"    - 审核通过记录数: {len(approved_records)}")
        
        if len(approved_records) == 0:
            print("\n警告: 没有审核通过的记录，无法进行统计")
            return 0
        
        print("\n[2/4] 统计分析...")
        stats = Statistics(approved_records)
        
        student_stats = stats.by_student()
        type_stats = stats.by_activity_type()
        summary = stats.get_summary()
        
        print(f"    - 参与学生数: {summary['总学生数']}")
        print(f"    - 活动类型数: {summary['总活动类型数']}")
        print(f"    - 总服务时长: {summary['总服务时长']} 小时")
        print(f"    - 人均时长: {summary['人均时长']} 小时")
        
        print("\n[3/4] 筛选时长不足学生...")
        low_hours_students = stats.get_students_with_low_hours(args.threshold)
        print(f"    - 时长不足 {args.threshold} 小时的学生数: {len(low_hours_students)}")
        
        print("\n[4/4] 导出结果...")
        exporter = Exporter(args.output)
        
        low_hours_file = exporter.export_low_hours_students(
            low_hours_students, 
            'low_hours_students.csv'
        )
        print(f"    - 时长不足学生名单: {low_hours_file}")
        
        student_stats_file = exporter.export_student_statistics(
            student_stats, 
            'student_statistics.csv'
        )
        print(f"    - 学生统计数据: {student_stats_file}")
        
        type_stats_file = exporter.export_activity_type_statistics(
            type_stats, 
            'activity_type_statistics.csv'
        )
        print(f"    - 活动类型统计数据: {type_stats_file}")
        
        if args.verbose:
            print("\n" + "=" * 50)
            print("详细统计信息")
            print("=" * 50)
            
            print("\n【按学生统计】")
            print("-" * 40)
            for student_id, data in sorted(student_stats.items(), 
                                           key=lambda x: x[1]['总时长'], reverse=True):
                print(f"  {data['姓名']} ({data['学号']}): {data['总时长']:.2f} 小时, {data['参与活动数']} 个活动")
            
            print("\n【按活动类型统计】")
            print("-" * 40)
            for activity_type, data in sorted(type_stats.items(),
                                               key=lambda x: x[1]['总时长'], reverse=True):
                print(f"  {activity_type}: {data['总时长']:.2f} 小时, {data['参与人次']} 人次")
        
        print("\n" + "=" * 50)
        print("统计完成!")
        print("=" * 50)
        
        return 0
        
    except Exception as e:
        print(f"\n错误: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    exit(main())
