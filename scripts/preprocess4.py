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
    lookup_table = pd.read_csv("D:/desktop/covid_cluster/datasets/China_admin_lookup_table.csv")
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
    current_pair = ""
    for idx, text in enumerate(texts):
        # risk = ""
        # high_risk = 0
        # mid_risk = 0
        # if ("国务院客户端" in text) or (idx == len(texts) - 1):
        #     break
        # if idx == len(texts) - 1:
        #     break
        # if "全国疫情中高风险地区一览" in text:
        #     continue

        # print(text)
        if cn_pattern.findall(text) == []:
            if (current_pair != "") and (result_dict != {}):
                result_dict.update({f"{current_pair[0]}_{current_pair[1]}": high_risk})
        # if "截至" in text:
            high_risk = 0
            valid_high_pair = []
            current_pair = ""
            # result_csv = []
            # result_dict = {}
            if result_dict != {}:
                temp_list = []
                for k, v in result_dict.items():
                    if k == "date":
                        date = date
                        continue
                    prov, city = k.split("_")
                    if (prov, city) not in temp_list:
                        temp_list.append((prov, city))
                        # if level == "high":
                        result_csv.append({
                            "date": date,
                            "prov": prov,
                            "city": city,
                            "high_risk": v
                            })
                result_df = pd.DataFrame(result_csv)
                print(result_df)
                result_df.to_csv(args.output, index=False, encoding="utf_8_sig", mode="a+")
            result_dict = {}
            result_csv = []
            date_time = re.findall(r'\d+', text)[0]
            date = datetime.datetime.strptime(date_time, "%Y%m%d").strftime("%Y/%m/%d")
            print(date)
            result_dict["date"] = date
            continue

        current_text = text.split(",")

        if current_text[0] in direct_city_list:
            current_t = current_text[0]
            prov = current_t
            city = current_t
            if (prov, city) != current_pair:
                if current_pair != "":
                    if current_pair not in valid_high_pair:
                        result_dict.update({f"{current_pair[0]}_{current_pair[1]}": high_risk})
                        valid_high_pair.append(current_pair)
                high_risk = 1
                current_pair = (prov, city)
            else:
                high_risk += 1
        else:
            current_t = current_text[1]
            for p in lookup_dict.keys():
                if fuzz.partial_ratio(current_t, p) == 100:
                    prov, city = lookup_dict[p]
                    if (prov, city) != current_pair:
                        if current_pair != "":
                            if current_pair not in valid_high_pair:
                                result_dict.update({f"{current_pair[0]}_{current_pair[1]}": high_risk})
                                valid_high_pair.append(current_pair)
                        high_risk = 1
                        current_pair = (prov, city)
                        break
                    else:
                        high_risk += 1

        if idx == len(texts) - 1:
            result_dict.update({f"{current_pair[0]}_{current_pair[1]}": high_risk})

    temp_list = []
    for k, v in result_dict.items():
        if k == "date":
            date = date
            continue
        prov, city = k.split("_")
        if (prov, city) not in temp_list:
            temp_list.append((prov, city))
            result_csv.append({
                "date": date,
                "prov": prov,
                "city": city,
                "high_risk": v
                })
    result_df = pd.DataFrame(result_csv)
    print(result_df)
    result_df.to_csv(args.output, index=False, encoding="utf_8_sig", mode="a+")

if __name__ == "__main__":
    main()
