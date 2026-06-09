# Orbit Test — 中国债券市场数据工具

一个用于获取中国债券市场数据、解析中文金融文本的 Python 工具项目。

## 项目结构

```
├── src/
│   ├── search_and_save.py   # 从中国货币网爬取国债数据
│   └── re_test.py           # 基于正则表达式的中文金融文本解析工具
├── output/
│   └── treasury_bond_2023.csv  # 已爬取的 2023 年国债发行数据
└── README.md
```

## 模块说明

### `search_and_save.py` — 国债数据爬取工具

从[中国货币网（CFETS）](https://www.chinamoney.com.cn)英文版 API 爬取 **2023 年中国国债** 发行记录，并保存为 CSV 文件。

**工作原理：**
- 向债券市场信息 API 发送分页 POST 请求
- 提取关键字段：ISIN 代码、债券代码、发行人、债券类型、发行日期、评级
- 将所有记录写入 `output/treasury_bond_2023.csv`（UTF-8 BOM 编码，兼容 Excel 直接打开）

**运行方式：**
```bash
cd src
python search_and_save.py
```

**依赖：** `requests`、`pandas`

### `re_test.py` — 中文金融文本正则解析工具

基于自定义正则表达式规则，从中文金融文档中提取结构化信息。

**功能：**
- `normalize_date(date_str)` — 将中文日期格式（`2023年6月2日`）转换为 ISO 8601 标准格式（`2023-06-02`）
- `reg_search(text, re_list)` — 接收一组命名的正则表达式规则，返回结构化匹配结果。支持多值提取等特殊场景（如换股期限的起止日期范围）。

**使用示例：**
```python
from re_test import reg_search

text = """
标的证券：本期发行的证券为可交换为发行人所持中国长江电力股份有限公司股票
（股票代码：600900.SH，股票简称：长江电力）的可交换公司债券。
换股期限：即2023年6月2日至2027年6月1日止。
"""

regex_list = [{
    "标的证券": r"股票代码[：:]\s*([0-9]{6}\.[A-Z]+)",
    "换股期限": r"(\d{4}年\d{1,2}月\d{1,2}日)"
}]

results = reg_search(text, regex_list)
# [{"标的证券": "600900.SH", "换股期限": ["2023-06-02", "2027-06-01"]}]
```

## 输出数据

`output/treasury_bond_2023.csv` 包含中华人民共和国财政部 2023 年度发行的全部国债记录，字段说明如下：

| 列名 | 说明 |
|------|------|
| ISIN | 国际证券识别编码 |
| Bond Code | 国内债券代码 |
| Issuer | 发行主体 |
| Bond Type | 债券类型 |
| Issue Start Date | 发行起始日期 |
| Issue End Date | 发行截止日期 |
| Rating | 信用评级 |

## 环境要求

- Python 3.7+
- `requests`
- `pandas`

安装依赖：
```bash
pip install requests pandas
```
