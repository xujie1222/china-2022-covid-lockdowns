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
    lookup_df = []
    prov_list = []
    city_list = []
    lookup_dict = {}
    for row in lookup_table.iterrows():
        p = row[1]["省"]
        c = row[1]["市"]
        if p not in prov_list:
            prov_list.append(p)
        if c not in city_list:
            city_list.append(c)
        if (p, c) not in lookup_df:
            lookup_df.append((p, c))
        lookup_dict[f"{p}{c}"] = (p, c)
    # print(lookup_dict)
    direct_city_list = ["上海市", "北京市", "重庆市", "天津市"]
    cn_pattern = re.compile("[\u4e00-\u9fa5]+")

    crawl_csv = pd.read_csv(csv_path)
    # result_csv = []
    texts = []
    for row in crawl_csv.iterrows():
        idx, text = row
        texts.append(text["text"])
    # print(texts)
    current_prov = ""
    valid_high_pair = []
    valid_mid_pair = []
    result_csv = []
    for idx, text in enumerate(texts):
        high_risk = 0
        mid_risk = 0
        if ("国务院客户端" in text) or (idx == len(texts) - 1):
            break
        if "全国疫情" in text:
            continue

        # print(text)

        # if cn_pattern.findall(text) == []:
        if "截至" in text:
            if result_csv != []:
                result_df = pd.DataFrame(result_csv)
                print(result_df)
                result_df.to_csv(args.output, index=False, encoding="utf_8_sig", mode="a+")
            risk = ""
            current_prov = ""
            valid_high_pair = []
            valid_mid_pair = []
            high_risk = 0
            mid_risk = 0
            result_csv = []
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

        # if current_t == "低风险区":
        #     break

        next_t = cn_pattern.findall(texts[idx + 1])
        if next_t == []:
            continue
        next_t = next_t[0]
        # next_t_num = next_t_num[0]
        
        if (current_t == "高风险地区") or (current_t == "高风险等级地区名单") or (current_t == "高风险区"):
            current_risk = "high"
            continue
        if (current_t == "中风险地区") or (current_t == "中风险等级地区") or (current_t == "中风险区"):
            current_risk = "mid"
            continue

        print("current_prov: ", current_prov)
        if current_t in prov_list:
            if current_t in direct_city_list:
                current_prov = current_t
                current_pair = (current_t, current_t)
                city_num = current_t_num
            elif next_t in city_list:
                current_prov = current_t
                city = next_t
                city_num = re.findall(r'\d+', texts[idx + 1])[0]
                current_pair = (current_t, city)
        elif (current_t in city_list) and (current_prov != "") and (current_t not in direct_city_list):
            city_num = current_t_num
            current_pair = (current_prov, current_t)
        else:
            continue

        #------ high risk
        if current_risk == "high":
            risk = "high_risk"
            if current_pair not in valid_high_pair:
                valid_high_pair.append(current_pair)
                high_risk = int(city_num)
                
        #-------- mid risk
        elif current_risk == "mid":
            risk = "mid_risk"
            if current_pair not in valid_mid_pair:
                valid_mid_pair.append(current_pair)
                mid_risk = int(city_num)

        if (risk == "high_risk") and (high_risk != 0):
            result_csv.append({
                "date": date,
                "prov": current_pair[0],
                "city": current_pair[1],
                "high_risk": high_risk,
                "mid_risk": mid_risk,
                })
        if (risk == "mid_risk") and (mid_risk != 0):
            if current_pair in valid_high_pair:
                for r in result_csv:
                    if (r["prov"], r["city"]) == current_pair:
                        r.update({"mid_risk": mid_risk})
            else:
                result_csv.append({
                    "date": date,
                    "prov": current_pair[0],
                    "city": current_pair[1],
                    "high_risk": high_risk,
                    "mid_risk": mid_risk,
                    })


    result_df = pd.DataFrame(result_csv)
    print(result_df)
    result_df.to_csv(args.output, index=False, encoding="utf_8_sig", mode="a+")

if __name__ == "__main__":
    main()
