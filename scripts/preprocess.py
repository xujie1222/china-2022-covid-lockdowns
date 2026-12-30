import argparse
import re
from pathlib import Path

import pandas as pd
import datetime

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv")
    parser.add_argument(
        "--output",
        "-o",
    )
    args = parser.parse_args()

    csv_path = Path(args.csv)
    lookup_table = pd.read_csv("China_admin_lookup_table.csv")
    lookup_dict = {}
    for row in lookup_table.iterrows():
        p = row[1]["省"]
        c = row[1]["市"]
        lookup_dict[f"{p}{c}"] = (p, c)
    # print(lookup_dict)
    direct_city_list = ["上海市", "北京市", "重庆市", "天津市"]
    direct_city_re = {}
    cn_pattern = re.compile("[\u4e00-\u9fa5]+")

    crawl_csv = pd.read_csv(csv_path)

    # result_csv = []
    for row in crawl_csv.iterrows():
        # risk = ""
        high_risk = 0
        mid_risk = 0
        idx, text = row
        text = text["内容"]
        if "全国疫情" in text:
            continue
        print(text)
        # if cn_pattern.findall(text) == []:
        if "截至" in text:
            risk = ""
            # high_risk = 0
            # mid_risk = 0
            result_csv = []
            if direct_city_re != {}:
                for k, v in direct_city_re.items():
                    if k == "date":
                        date = date
                        continue
                    result_csv.append({
                        "date": date,
                        "prov": k[0],
                        "city": k[1],
                        "high_risk": v[0],
                        "mid_risk": v[1],
                        })
                result_df = pd.DataFrame(result_csv)
                print(result_df)
                result_df.to_csv(args.output, index=False, encoding="utf_8_sig", mode="a+")
            direct_city_re = {}
            # result_csv = []
            date_time = re.findall(r'\d+', text)
            if "2022年" in text:
                year, month, day = date_time[0], date_time[1], date_time[2]
                time = date_time[3]
                date = datetime.datetime.strptime(f"{year}/{month}/{day}", "%Y/%m/%d")
            else:
                month, day = date_time[0], date_time[1]
                time = date_time[2]
                date = datetime.datetime.strptime(f"2022/{month}/{day}", "%Y/%m/%d")
            # date = datetime.datetime.strptime(f"{year}/{month}/{day}", "%Y/%m/%d")#.strftime("%Y/%m/%d")
            # date = datetime.datetime.strptime(text, "%Y%m%d").strftime("%Y/%m/%d")
                # if "零" in clean_text:
                #     time = 0
                # else:
            if int(time) <= 12:
                date = date - datetime.timedelta(days=1)       
            date = date.strftime("%Y/%m/%d")
            current_risk = "high"
            print(date)
            continue

        current_t = cn_pattern.findall(text)
        current_t_num = re.findall(r'\d+', text)
        if (current_t_num == []) or (current_t == []):
            continue
        current_t = current_t[0]
        current_t_num = current_t_num[0]
        
        if (current_t == "高风险地区") or (current_t == "高风险等级地区名单") or (current_t == "高风险区") or (current_t == "个高风险区"):
            current_risk = "high"
            continue
        if (current_t == "中风险地区") or (current_t == "中风险等级地区") or (current_t == "中风险区") or (current_t == "个中风险区"):
            current_risk = "mid"
            continue

        direct_city_re["date"] = date
        
        if current_t in lookup_dict.keys():
            prov, city = lookup_dict[current_t]
            
        if current_t[0:3] in direct_city_list:
            prov = current_t[0:3]
            city = current_t[0:3]

        current_pair = (prov, city)
        print(current_pair)
        #------ high risk
        if current_risk == "high":
            risk = "high_risk"
            high_risk = int(current_t_num)
                
        #-------- mid risk
        elif current_risk == "mid":
            risk = "mid_risk"
            mid_risk = int(current_t_num)
        print(risk, high_risk, mid_risk)

        if prov in direct_city_list:
            if (prov, prov) in direct_city_re.keys():
                if risk == "high_risk":
                    high_risk += direct_city_re[(prov, prov)][0]
                    mid_risk = direct_city_re[(prov, prov)][1]
                if risk == "mid_risk":
                    mid_risk += direct_city_re[(prov, prov)][1]
                    high_risk = direct_city_re[(prov, prov)][0]

            direct_city_re.update({(prov, prov): (high_risk, mid_risk)})
        else:
            if (prov, city) in direct_city_re.keys():
                if risk == "high_risk":
                    mid_risk = direct_city_re[(prov, city)][1]
                if risk == "mid_risk":
                    high_risk = direct_city_re[(prov, city)][0]   
            direct_city_re.update({(prov, city): (high_risk, mid_risk)})


    print(direct_city_re)
    for k, v in direct_city_re.items():
        if k == "date":
            date = date
            continue
        result_csv.append({
            "date": date,
            "prov": k[0],
            "city": k[1],
            "high_risk": v[0],
            "mid_risk": v[1],
            })
    result_df = pd.DataFrame(result_csv)
    print(result_df)
    result_df.to_csv(args.output, index=False, encoding="utf_8_sig", mode="a+")

if __name__ == "__main__":
    main()
