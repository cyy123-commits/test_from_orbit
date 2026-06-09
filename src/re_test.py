import re
from datetime import datetime


def normalize_date(date_str):
    """
    将:
        2023年6月2日
    转换为:
        2023-06-02
    """

    dt = datetime.strptime(
        date_str,
        "%Y年%m月%d日"
    )

    return dt.strftime("%Y-%m-%d")


def reg_search(text, re_list):
    """
    实现自定义正则匹配文本内容

    :param text: 待匹配文本内容
    :param re_list: 自定义的正则表达式
    :return:
    """
    results = []

    for rule in re_list:

        result = {}

        for re_name, pattern in rule.items():

            matches = re.findall(
                pattern,
                text,
                flags=re.S#匹配任意字符
            )

            if re_name == "换股期限":

                result[re_name] = [
                    normalize_date(x)
                    for x in matches[:2]
                ]

            elif matches:

                result[re_name] = matches[0]

            else:

                result[re_name] = None

        results.append(result)

    return results


if __name__ == "__main__":

    text = """
    标的证券：本期发行的证券为可交换为发行人所持中国长江电力股份有限公司股票（股票代码：600900.SH，股票简称：长江电力）的可交换公司债券。

    换股期限：本期可交换公司债券换股期限自可交换公司债券发行结束之日满12个月后的第一个交易日起至可交换债券到期日止，即2023年6月2日至2027年6月1日止。
    """

    regex_list = [
        {
            "标的证券":
                r"股票代码[：:]\s*([0-9]{6}\.[A-Z]+)",

            "换股期限":
                r"(\d{4}年\d{1,2}月\d{1,2}日)"
        }
    ]

    result = reg_search(
        text,
        regex_list
    )

    print(result)