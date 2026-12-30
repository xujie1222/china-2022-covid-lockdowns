# Lockdown Data in China During 2022 COVID Wave

[English version](#english)

**2022年中国新冠封控数据**，包括：

- 全国各省市每日中/高风险区个数，精确到地级市
- 上海3.28-6.1封城时期封控区/管控区/防范区涉及人口数（单位：万人）

### 结构

- `/raw_data`: [不同渠道](#数据来源)获取到的原始官方数据，包括图片和文本
- `/scripts`: 根据数据类型，将原数据整理为可用数据的脚本
- `China_admin_lookup_table.csv`: 中国省市行政规划查询表
- `risk_level_num.csv`: 整理后的每日中/高风险区个数
- `sh_risk_level_03-06.csv`: 整理后的上海封城期间封控区/管控区/防范区涉及人口数（单位：万人）

### 数据来源

- [深圳市卫健委官方微博](https://weibo.com/2831150640)
- [江苏省卫健委官方微博](https://weibo.com/u/3652095184)
- [天津市武清区人民政府官方微博](https://weibo.com/3245376904)，[天津市卫健委官方微博](https://weibo.com/u/3244253572)
- [北京日报战疫专栏](https://xinwen.bjd.com.cn/redian_std/60ff7e4de4b02a450efe4723)
- 11.24后：[China's Last Month of Covid-19 Lockdowns](https://github.com/xiaoeva/china-last-month-covid-lockdowns)
- 上海封城期间数据：[上海市政府新闻办公室官方微博](https://weibo.com/u/2539961154)

### 注意事项

- `/raw_data`中部分月份有数据缺失，是因为当前数据在数据来源中本就缺失或在某一天更改了数据格式，在寻找到下一个数据来源前进行了人工整理，故没有整合进文件夹。
- 2022.11.11起取消划定中风险区，但规定下发后官方数据中还有几天保留了中风险区，故在数据中仍然保留。

### 工具

- 爬取微博数据：[weiboSpider](https://github.com/dataabc/weiboSpider)
- 中文OCR文字识别：[chineseocr_lite](https://github.com/DayBreak-u/chineseocr_lite)

### 官方文档

- 2020.2.21起：[新型冠状病毒肺炎防控方案（第五版）](https://www.nhc.gov.cn/jkj/c100063/202002/e8630139a42947a4bfce3ac40552c906.shtml)
- 2022.6.28起：[新型冠状病毒肺炎防控方案（第九版）](https://www.nhc.gov.cn/jkj/c100063/202206/43d498a7de214a5fac8c24b58cf44902.shtml)
- 上海2022.4.1-2022.6.1：[上海“三区”划分标准](https://www.shanghai.gov.cn/nw12344/20220331/e7847f76666d4365b984999570c64130.html)
- 2022.11.11起：[二十条（将风险区由“高、中、低”调整为“高、低”）](https://www.nhc.gov.cn/xcs/zhengcwj/202211/c95de5f0be9b4e49b99517385aa662a0.shtml)
- 2022.12.7：[新十条（结束清零政策）](https://www.nhc.gov.cn/xcs/zhengcwj/202212/15457b5897ba42c991e3ee3b1f1f4bed.shtml)

---

<br>
<a id="english"></a>

**COVID Lockdown Data from mainland China in 2022**, including:
- Daily amount of [high/mid risk areas](#definitions) by [prefecture-level cities](https://en.wikipedia.org/wiki/Prefecture-level_city) in China
- Amount of involved population (in ten thousand) in [Closed/Control/Prevention areas](#definition-of-closedcontrolprevention-areas-during-shanghai-lockdown) during [Shanghai lockdown](https://en.wikipedia.org/wiki/2022_Shanghai_COVID-19_outbreak#Lockdown) between 3.28 and 6.1

### Definitions

#### From 2020.02.21
Source in Chinese: [Protocol on Prevention and Control of Novel Coronavirus Pneumonia (COVID-19) (Edition 5)](https://www.nhc.gov.cn/jkj/c100063/202002/e8630139a42947a4bfce3ac40552c906.shtml) and [Criteria](https://sichuan.scol.com.cn/xwtg/202111/58336020.html)

- **High risk area**: more than 10 confirmed cases within 14 days in the region
- **Mid risk area**: less than 10 confirmed cases within 14 days in the region

#### From 2022.6.28
Source in Chinese: [Protocol on Prevention and Control of Novel Coronavirus Pneumonia (COVID-19) (Edition 9)](https://www.nhc.gov.cn/jkj/c100063/202206/43d498a7de214a5fac8c24b58cf44902.shtml)

- **High risk area**: areas where confirmed patients reside, work and frequently visit
- **Mid risk area**: no newly confirmed patients in high-risk region within 7 days, or locations where confirmed cases have stayed or been active for a certain period of time

#### From 2022.11.11
Source in Chinese: [New Optimizing Protocol on Prevention and Control of Novel Coronavirus Pneumonia (COVID-19) - "20 measures"](https://www.nhc.gov.cn/xcs/zhengcwj/202211/c95de5f0be9b4e49b99517385aa662a0.shtml)

- Same criteria for **High risk area** as before
- No more **Mid risk area**

#### 2022.12.7
The nationwide end of the "zero-COVID" policy ([source in Chinese](https://www.nhc.gov.cn/xcs/zhengcwj/202212/15457b5897ba42c991e3ee3b1f1f4bed.shtml))

#### Definition of Closed/Control/Prevention areas during Shanghai lockdown
[Source in Chinese](https://www.shanghai.gov.cn/nw12344/20220331/e7847f76666d4365b984999570c64130.html)

- **Closed areas**: confirmed cases in the region
- **Control areas**:  the rest of the subdistrict in which a closed area is located
- **Prevention areas**: remaining parts from control and closed areas

### Structure

- `/raw_data`: raw official data from different [sources](#data-source)
- `/scripts`: scripts processing raw data
- `China_admin_lookup_table.csv`: administrative division look up table
- `risk_level_num.csv`: daily amount of high/mid risk areas
- `sh_risk_level_03-06.csv`: amount of involved population (in ten thousand) in Closed/Control/Prevention areas during Shanghai lockdown

### Data Source

- [National Health Commission of Shenzhen](https://weibo.com/2831150640)
- [Jiangsu Commission of Health](https://weibo.com/u/3652095184)
- [Tianjin Municipal People’s Government](https://weibo.com/3245376904), [Tianjin Commission of Health](https://weibo.com/u/3244253572)
- [Beijing Daily](https://xinwen.bjd.com.cn/redian_std/60ff7e4de4b02a450efe4723)
- [China's Last Month of Covid-19 Lockdowns](https://github.com/xiaoeva/china-last-month-covid-lockdowns)
- [Shanghai Municipal People’s Government](https://weibo.com/u/2539961154)

### Note

- There are some raw data missing under `/raw_data` because the data is either missing from the data source or the data format is changed, and thus corresponding data was manually organized and not included in the folder.
- The designation of Mid risk areas were cancelled on 2022.11.11. However, official data continued to list them for a few days, therefore the entries were included in the final result.

### Tools

- crawl raw data from weibo: [weiboSpider](https://github.com/dataabc/weiboSpider)
- Chinese text recognition: [chineseocr_lite](https://github.com/DayBreak-u/chineseocr_lite)