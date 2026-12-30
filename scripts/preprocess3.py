import argparse
import re
from pathlib import Path

import pandas as pd
import datetime

from fuzzywuzzy import fuzz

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
    result_dict = {}
    cn_pattern = re.compile("[\u4e00-\u9fa5]+")

    crawl_csv = pd.read_csv(csv_path)
    # result_csv = []
    texts = []
    for row in crawl_csv.iterrows():
        idx, text = row
        texts.append(text["text"])
    # print(texts)

    # high_risk = 0
    # mid_risk = 0
    # current_pair = ""
    for idx, text in enumerate(texts):
        # if ("国务院客户端" in text) or (idx == len(texts) - 1):
        #     break
        if idx == len(texts) - 1:
            break
        # if "全国疫情中高风险地区一览" in text:
        #     continue

        # print(text)
        # if cn_pattern.findall(text) == []:
        if "截至" in text:
            risk = ""
            high_risk = 0
            mid_risk = 0
            valid_high_pair = []
            valid_mid_pair = []
            current_pair = ""
            # result_csv = []
            # result_dict = {}
            if result_dict != {}:
                temp_list = []
                for k, v in result_dict.items():
                    # temp_dict = {}
                    if k == "date":
                        date = date
                        continue
                    prov, city, level = k.split("_")
                    if (prov, city) not in temp_list:
                        temp_list.append((prov, city))
                        if level == "high":
                            result_csv.append({
                                "date": date,
                                "prov": prov,
                                "city": city,
                                "high_risk": v
                                })
                        else:
                            result_csv.append({
                                "date": date,
                                "prov": prov,
                                "city": city,
                                "high_risk": 0,
                                "mid_risk": v
                                })
                    else:
                        for r in result_csv:
                            if (r["prov"], r["city"]) == (prov, city):
                                r.update({"mid_risk": v})
                result_df = pd.DataFrame(result_csv)
                # print(result_df)
                result_df.to_csv(args.output, index=False, encoding="utf_8_sig", mode="a+")
            result_dict = {}
            result_csv = []
            date_time = re.findall(r'\d+', text)
            if "2022-" in text:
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
            result_dict["date"] = date
            continue

        
        current_text = cn_pattern.findall(text)
        # current_t_num = re.findall(r'\d+', text)
        if current_text == []:
            continue

        current_t = current_text[0]
        # if ("高风险" in current_text[-1]) and (current_t != "高风险") and (current_t != "高风险区"):
        #     current_t = "高风险"
        # if ("中风险" in current_text[-1]) and (current_t != "中风险") and (current_t != "中风险区"):
        #     current_t = "中风险"

        if current_t == "低风险区":
            continue
        if (len(current_t) < 6) and (current_t != "高风险") and (current_t != "中风险") and (current_t != "高风险区") and (current_t != "中风险区"):
            continue
        if (current_risk == "mid") and ("高风险区" in current_t):
            continue
        if current_t == "高风险区":
            current_risk = "high"
            continue
        if current_t == "中风险区":
            current_risk = "mid"
            continue



        print("---------", current_t)
        for p in lookup_dict.keys():
            if current_t[0:3] in direct_city_list:
                if fuzz.partial_ratio(current_t, p) == 50:
                    prov, city = lookup_dict[p]
                    if (prov, city) != current_pair:
                        if current_pair != "":
                            if (current_risk == "high") and (current_pair not in valid_high_pair):
                                result_dict.update({f"{current_pair[0]}_{current_pair[1]}_high": high_risk})
                                valid_high_pair.append(current_pair)
                            if (current_risk == "mid") and (current_pair not in valid_mid_pair):
                                result_dict.update({f"{current_pair[0]}_{current_pair[1]}_mid": mid_risk})
                                valid_mid_pair.append(current_pair)
                        high_risk = 0
                        mid_risk = 0
                        current_pair = (prov, city)
            else:
                if fuzz.partial_ratio(current_t, p) == 100:
                    prov, city = lookup_dict[p]
                    if (prov, city) != current_pair:
                        if current_pair != "":
                            if (current_risk == "high") and (current_pair not in valid_high_pair):
                                result_dict.update({f"{current_pair[0]}_{current_pair[1]}_high": high_risk})
                                valid_high_pair.append(current_pair)
                            if (current_risk == "mid") and (current_pair not in valid_mid_pair):
                                result_dict.update({f"{current_pair[0]}_{current_pair[1]}_mid": mid_risk})
                                valid_mid_pair.append(current_pair)
                        high_risk = 0
                        mid_risk = 0
                        current_pair = (prov, city)

        print(current_pair, high_risk, mid_risk, result_dict)

        if current_t == "高风险":
            high_risk += 1
        elif current_t == "中风险":
            mid_risk += 1


    print(result_dict)
    temp_list = []
    for k, v in result_dict.items():
        # temp_dict = {}
        if k == "date":
            date = date
            continue
        prov, city, level = k.split("_")
        if (prov, city) not in temp_list:
            temp_list.append((prov, city))
            if level == "high":
                result_csv.append({
                    "date": date,
                    "prov": prov,
                    "city": city,
                    "high_risk": v
                    })
            else:
                result_csv.append({
                    "date": date,
                    "prov": prov,
                    "city": city,
                    "high_risk": 0,
                    "mid_risk": v
                    })
        else:
            for r in result_csv:
                if (r["prov"], r["city"]) == (prov, city):
                    r.update({"mid_risk": v})
    result_df = pd.DataFrame(result_csv)
    print(result_df)
    result_df.to_csv(args.output, index=False, encoding="utf_8_sig", mode="a+")

if __name__ == "__main__":
    main()
