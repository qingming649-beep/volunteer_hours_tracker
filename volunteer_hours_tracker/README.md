# 校园志愿服务时长统计系统

一个基于 Python 的模块化校园志愿服务时长统计系统，支持从 CSV 文件读取志愿记录并进行多维度统计分析。

## 功能特性

- **数据读取与验证**：从 CSV 文件读取志愿记录，自动验证字段完整性
- **审核状态过滤**：只统计审核状态为"通过"的记录
- **多维度统计**：
  - 按学生统计总时长和参与活动数
  - 按活动类型统计总时长和参与人次
- **智能筛选**：自动筛选出服务时长不足阈值的学生（默认20小时）
- **数据导出**：支持将统计结果导出为 CSV 文件
- **模块化设计**：清晰的代码结构，便于后续扩展（如证书生成功能）

## 项目结构

```
volunteer_hours_tracker/
├── __init__.py           # 包初始化文件
├── data_reader.py        # 数据读取和验证模块
├── statistics.py         # 统计分析模块
├── exporter.py           # 数据导出模块
├── main.py               # 主程序入口
├── test_system.py        # 系统测试脚本
├── volunteer_records.csv # 示例数据文件
├── README.md             # 说明文档
└── output/               # 输出目录（运行时生成）
    ├── low_hours_students.csv       # 时长不足20小时的学生名单
    ├── student_statistics.csv        # 学生统计数据
    └── activity_type_statistics.csv  # 活动类型统计数据
```

## 输入数据格式

CSV 文件需要包含以下字段：

| 字段名 | 说明 | 示例 |
|--------|------|------|
| 姓名 | 学生姓名 | 张三 |
| 学号 | 学生学号 | 2021001 |
| 活动名称 | 志愿活动名称 | 校园招聘会志愿者 |
| 活动类型 | 活动分类 | 就业服务 |
| 服务日期 | 服务日期 | 2026-03-15 |
| 服务时长 | 服务时长（小时） | 8 |
| 审核状态 | 审核状态 | 通过/待审核/不通过 |

## 安装与运行

### 环境要求

- Python 3.6+
- 无额外第三方库依赖（使用 Python 标准库）

### 基本用法

```bash
# 使用默认设置运行
python main.py -i volunteer_records.csv

# 自定义输出目录
python main.py -i volunteer_records.csv -o ./results

# 自定义时长阈值
python main.py -i volunteer_records.csv --threshold 30

# 显示详细统计信息
python main.py -i volunteer_records.csv -v
```

### 命令行参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `-i, --input` | 输入 CSV 文件路径 | **必填** |
| `-o, --output` | 输出目录路径 | `./output` |
| `--threshold` | 时长不足阈值（小时） | `20.0` |
| `-v, --verbose` | 显示详细统计信息 | 关闭 |

## 输出文件说明

### 1. low_hours_students.csv

服务时长不足阈值（默认20小时）的学生名单。

| 字段名 | 说明 |
|--------|------|
| 姓名 | 学生姓名 |
| 学号 | 学生学号 |
| 总时长 | 累计服务时长（小时） |
| 参与活动数 | 参与的志愿活动数量 |

### 2. student_statistics.csv

所有学生的统计数据。

| 字段名 | 说明 |
|--------|------|
| 姓名 | 学生姓名 |
| 学号 | 学生学号 |
| 总时长 | 累计服务时长（小时） |
| 参与活动数 | 参与的志愿活动数量 |

### 3. activity_type_statistics.csv

按活动类型的统计数据。

| 字段名 | 说明 |
|--------|------|
| 活动类型 | 活动分类 |
| 总时长 | 该类型累计服务时长（小时） |
| 参与人次 | 该类型参与总人次 |
| 活动数量 | 该类型包含的不同活动数量 |

## 运行测试

系统包含一个完整的测试脚本，可以验证核心功能：

```bash
# 运行测试脚本
python test_system.py
```

测试脚本会验证以下功能：
1. 数据读取和审核状态过滤（只统计"通过"的记录）
2. 按学生统计总时长的准确性
3. 按活动类型统计总时长的准确性
4. 低时长学生名单的正确导出
5. 输出文件的完整性

## 模块说明

### 1. data_reader.py - 数据读取模块

**类：`DataReader`**

- `read_from_csv(file_path)`：从 CSV 文件读取数据
- `get_approved_records()`：获取所有审核通过的记录
- `_validate_header()`：验证 CSV 表头是否完整
- `_parse_row()`：解析单行数据（转换日期和时长格式）
- `_is_valid_record()`：验证记录是否有效

**关键特性**：
- 自动验证 7 个必要字段
- 智能解析日期格式（支持 YYYY-MM-DD）
- 服务时长自动转换为浮点数
- 无效记录自动过滤并提示

### 2. statistics.py - 统计分析模块

**类：`Statistics`**

- `by_student()`：按学生统计服务时长
- `by_activity_type()`：按活动类型统计服务时长
- `get_students_with_low_hours(threshold)`：获取时长不足阈值的学生
- `get_summary()`：获取统计概要信息

**统计口径说明**：
- **只统计审核通过的记录**：审核状态必须为"通过"
- **总时长计算**：同一学生多条记录的时长累加
- **参与活动数**：同一学生参与的不同活动次数
- **时长排序**：低时长名单按时长从少到多排序

### 3. exporter.py - 数据导出模块

**类：`Exporter`**

- `export_low_hours_students(students, filename)`：导出低时长学生名单
- `export_student_statistics(student_stats, filename)`：导出学生统计数据
- `export_activity_type_statistics(type_stats, filename)`：导出活动类型统计数据

**导出特性**：
- 使用 UTF-8-BOM 编码，确保 Excel 打开不乱码
- 自动创建输出目录（如果不存在）
- 数值自动四舍五入保留 2 位小数

### 4. main.py - 主程序入口

负责：
- 命令行参数解析
- 模块调用与流程控制
- 用户交互与进度显示
- 异常处理与错误提示

## 统计口径详细说明

### 审核状态过滤机制

系统严格按照以下规则处理审核状态：

| 审核状态 | 是否统计 | 说明 |
|----------|----------|------|
| 通过 | ✅ 是 | 正常计入统计 |
| 待审核 | ❌ 否 | 不计入任何统计 |
| 不通过 | ❌ 否 | 不计入任何统计 |
| （其他值） | ❌ 否 | 按未通过处理 |

**设计原理**：
- 只有经过审核确认的志愿服务才是有效的
- 待审核状态表示还在审批流程中，不应计入
- 不通过状态表示服务记录存在问题，需要修正

### 时长计算规则

1. **累计规则**：同一学生的多条记录时长累加
   - 示例：张三参与了 3 个活动，时长分别为 8、4、6 小时
   - 结果：总时长 = 8 + 4 + 6 = 18 小时

2. **活动计数规则**：每条有效记录算一个活动
   - 示例：张三有 3 条审核通过的记录
   - 结果：参与活动数 = 3 个

3. **浮点精度处理**：
   - 输入支持整数和小数（如 8、4.5、6.0）
   - 内部按浮点数存储
   - 输出时四舍五入保留 2 位小数

### 活动类型统计规则

1. **分类依据**：按"活动类型"字段分组
2. **总时长计算**：该类型下所有记录的时长累加
3. **参与人次**：该类型下的记录条数
4. **活动数量**：该类型下不同"活动名称"的去重数量

**示例**：
- 记录1：就业服务 - 校园招聘会
- 记录2：就业服务 - 校园招聘会
- 记录3：就业服务 - 创业讲座
- 统计结果：总时长=3条记录时长和，参与人次=3，活动数量=2

### 低时长学生筛选规则

1. **筛选条件**：总时长 < 阈值（默认 20 小时）
2. **包含范围**：所有参与过志愿服务且审核通过的学生
3. **排序规则**：按时长从少到多排序
4. **边界处理**：
   - 总时长 = 20 小时：不包含在低时长名单中
   - 总时长 = 19.99 小时：包含在低时长名单中
   - 总时长 = 0 小时：不参与统计（没有有效记录）

## 扩展开发指南

系统采用模块化设计，便于后续功能扩展。以下是常见的扩展方向：

### 1. 添加证书生成功能

建议创建独立的 `certificate_generator.py` 模块：

```python
class CertificateGenerator:
    def __init__(self, template_path=None):
        self.template_path = template_path
    
    def generate_for_student(self, student_data, output_path):
        # 实现证书生成逻辑
        # 可以使用 PIL、reportlab 等库
        pass
    
    def batch_generate(self, students_stats, output_dir):
        # 批量生成所有学生的证书
        pass
```

**设计建议**：
- 支持多种模板（Word、PDF、图片）
- 可配置证书内容和样式
- 支持批量生成和单个生成

### 2. 添加数据库支持

创建 `database.py` 模块，支持从数据库读取数据：

```python
class DatabaseReader:
    def __init__(self, db_config):
        self.db_config = db_config
    
    def connect(self):
        pass
    
    def get_volunteer_records(self, start_date=None, end_date=None):
        # 从数据库查询记录
        pass
```

### 3. 添加 Web 界面

使用 Flask 或 Django 创建 Web 界面：

```python
# app.py (Flask 示例)
from flask import Flask, render_template, request
from data_reader import DataReader
from statistics import Statistics

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    # 处理文件上传和统计
    pass
```

## 常见问题

### Q1: CSV 文件打开乱码怎么办？

**A**: 系统导出时使用 UTF-8-BOM 编码，这是为了确保 Excel 能正确识别中文。如果使用其他编辑器打开乱码：

1. **Excel 打开**：直接双击 CSV 文件即可，Excel 会自动识别 BOM
2. **记事本打开**：Windows 记事本也能正确识别 UTF-8-BOM
3. **VS Code 打开**：需要手动设置编码为 UTF-8 with BOM

### Q2: 为什么有些学生没有出现在统计结果中？

**A**: 可能的原因：
1. 该学生的所有记录审核状态都不是"通过"
2. 该学生的记录数据不完整（缺少必要字段）
3. 该学生的服务时长为负数或无效值

**排查方法**：
- 检查 CSV 文件中该学生的审核状态字段
- 检查是否缺少姓名、学号等关键字段
- 检查服务时长是否为有效的正数

### Q3: 如何修改默认的时长阈值？

**A**: 有两种方式：

1. **命令行参数**（推荐）：
   ```bash
   python main.py -i data.csv --threshold 30
   ```

2. **修改代码**：
   在 `main.py` 中修改默认值：
   ```python
   parser.add_argument('--threshold', 
                       type=float, 
                       default=30.0,  # 修改这里
                       help='时长不足阈值 (默认: 20小时)')
   ```

### Q4: 支持哪些日期格式？

**A**: 系统默认支持 `YYYY-MM-DD` 格式（如 2026-03-15）。

如果需要支持其他格式，可以修改 `data_reader.py` 中的 `_parse_row` 方法：

```python
def _parse_row(self, row: Dict[str, str]) -> Dict[str, Any]:
    parsed = dict(row)
    
    try:
        parsed['服务时长'] = float(row['服务时长'])
    except (ValueError, KeyError):
        parsed['服务时长'] = 0.0
    
    # 支持多种日期格式
    date_formats = ['%Y-%m-%d', '%Y/%m/%d', '%m-%d-%Y']
    parsed['服务日期'] = row.get('服务日期', '')
    for fmt in date_formats:
        try:
            parsed['服务日期'] = datetime.strptime(
                row['服务日期'], fmt
            ).strftime('%Y-%m-%d')
            break
        except (ValueError, KeyError):
            continue
    
    return parsed
```

### Q5: 如何添加新的统计维度？

**A**: 在 `statistics.py` 中添加新的统计方法：

```python
class Statistics:
    # ... 现有方法 ...
    
    def by_date(self) -> Dict[str, Dict[str, Any]]:
        """按日期统计"""
        date_stats = defaultdict(lambda: {
            '日期': '',
            '总时长': 0.0,
            '参与人次': 0
        })
        
        for record in self.records:
            date = record['服务日期']
            date_stats[date]['日期'] = date
            date_stats[date]['总时长'] += record['服务时长']
            date_stats[date]['参与人次'] += 1
        
        return dict(date_stats)
    
    def by_month(self) -> Dict[str, Dict[str, Any]]:
        """按月份统计"""
        # 实现按月统计逻辑
        pass
```

然后在 `exporter.py` 中添加对应的导出方法，在 `main.py` 中添加调用逻辑。

## 更新日志

### v1.0.0 (2026-05-01)

**新增功能**：
- 实现从 CSV 文件读取志愿记录
- 实现审核状态过滤（只统计"通过"的记录）
- 实现按学生统计总时长和参与活动数
- 实现按活动类型统计总时长和参与人次
- 实现低时长学生筛选（默认阈值 20 小时）
- 实现 CSV 格式数据导出
- 添加完整的测试脚本
- 添加详细的说明文档

**文件结构**：
- `data_reader.py` - 数据读取和验证模块
- `statistics.py` - 统计分析模块
- `exporter.py` - 数据导出模块
- `main.py` - 主程序入口
- `test_system.py` - 系统测试脚本
- `volunteer_records.csv` - 示例数据文件
- `README.md` - 说明文档

## 许可证

本项目采用 MIT 许可证，可自由使用和修改。

## 联系方式

如有问题或建议，欢迎提交 Issue 或 Pull Request。
