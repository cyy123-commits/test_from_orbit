import requests
import pandas as pd

URL = (
    "https://www.chinamoney.com.cn/ags/ms/cm-u-bond-md/BondMarketInfoListEN"
)

headers = {
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'Referer': 'https://www.chinamoney.com.cn/english/bdInfo/',
    'X-Requested-With': 'XMLHttpRequest',
}

payload = {
    'pageNo': '1',
    'pageSize': '15',
    'bondType': '100001',
    'issueYear': '2023',
}

session = requests.Session()

records = []

page_no = 1

while True:

    payload["pageNo"] = page_no

    response = session.post(
        URL,
        headers=headers,
        data=payload,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    result_list = data["data"]["resultList"]

    print(
        f"Page {page_no}: "
        f"{len(result_list)} records"
    )

    # 没有数据说明已经到最后一页
    if not result_list:
        break

    for item in result_list:

        records.append({
            "ISIN": item.get("isin"),
            "Bond Code": item.get("bondCode"),
            "Issuer": item.get("entyFullName"),
            "Bond Type": item.get("bondType"),
            "Issue Start Date": item.get("issueStartDate"),
            "Issue End Date": item.get("issueEndDate"),
            "Rating": item.get("debtRtng")
        })

    page_no += 1


df = pd.DataFrame(records)

output_file = "../output/treasury_bond_2023.csv"

df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print(f"Saved {len(df)} records")
print(f"Output file: {output_file}")