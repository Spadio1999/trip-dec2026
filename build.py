#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""爸妈北海道行程站 构建脚本
输出：index.html（总览）+ day-1..day-5.html（每天）+ self.html（自己版，含费用）+ assets/style.css
用法：python3 build.py  然后 git add -A && git commit -m 'update' && git push
"""
import os, html

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- 数据
DAYS = [
    dict(n=1, img=("assets/img/d1_station.jpg", "雪中的札幌站（资料图）"), date="12/25", wd="周五", title="到札幌", tag="落地日，不赶",
         key="13:10 落地新千歳",
         rows=[
             ("11:30", "羽田机场起飞 <b>JL513</b>", "从羽田 T1 出发，A350"),
             ("13:10", "到新千歳机场 → 取行李", "国际转国内的话，先在到达口会合"),
             ("14:00", "JR「快速エアポート」→ 札幌站", "约 40 分钟 / 1,230 日元／人 / 每 12–15 分一班，不用买指定席"),
             ("15:00", "到民宿、放行李", "楼下超市买水和第二天的早饭"),
             ("18:30", "晚饭：大通・すすきの 一带", "想看灯饰就在大通公园走一圈"),
         ],
         tips=["夜里零下 5 度上下，室外别久站", "第一晚不排景点，先把超市、地铁口认清"],
         maps=[("新千歳机场", "新千歳空港"), ("札幌站", "札幌駅"), ("大通公园", "大通公園 札幌")],
         next_hint="明天去小樽，只带随身包"),
    dict(n=2, img=("assets/img/d2_otaru.jpg", "小樽運河（资料图）"), date="12/26", wd="周六", title="小樽当天往返", tag="住札幌，不搬行李",
         key="09:30 出发，海边坐右侧",
         rows=[
             ("09:30", "札幌站 → 小樽站，JR 快速列车", "32–40 分钟 / 800 日元／人 / 坐右边靠海"),
             ("10:20", "小樽运河（走 10 分钟）→ 堺町通", "沿运河慢慢走，风大就进店"),
             ("12:30", "午饭：寿司屋通り 或 堺町的海鲜丼", "人多的话往运河方向退一条街"),
             ("14:00", "堺町通：玻璃店、LeTAO、音乐盒堂", "全在室内，暖和"),
             ("16:30", "回札幌，晚饭在すすきの", "晚上回程车少，回站前先看时刻表"),
         ],
         tips=["箱子留在民宿，只带随身包", "小樽比札幌冷、风大，帽子和手套别忘"],
         maps=[("小樽運河", "小樽運河"), ("堺町通り", "小樽 堺町通り"), ("小樽駅", "小樽駅")],
         next_hint="明天札幌市内，可以晚点出门"),
    dict(n=3, img=("assets/img/d3_clock.jpg", "札幌市時計台"), date="12/27", wd="周日", title="札幌市内慢慢逛", tag="缓冲日",
         key="08:30 二条市場早饭",
         rows=[
             ("08:30", "二条市場 吃早饭", "海鲜丼、烤鱼；从民宿走过去不远"),
             ("10:00", "大通公园、札幌市時計台 拍照", "室外 20 分钟就够"),
             ("11:30", "大丸・PARCO・狸小路", "全程室内／地下街，不冷"),
             ("14:00", "可选：白い恋人パーク", "室内参观＋点心体验，地铁＋巴士 25 分钟"),
             ("18:00", "晚饭：汤咖喱 或 成吉思汗", "回民宿收行李，明天要搬一次家"),
         ],
         tips=["这天故意留松，累了就回民宿歇着", "明天要带着箱子坐车，今晚把行李整理好"],
         maps=[("二条市場", "二条市場 札幌"), ("札幌市時計台", "札幌市時計台"), ("白い恋人パーク", "白い恋人パーク")],
         next_hint="明天换住处，10:00 退房"),
    dict(n=4, img=("assets/img/hero_shikotsu.jpg", "丸駒温泉 露天風呂（旅馆官网）"), date="12/28", wd="周一", title="去支笏湖温泉", tag="唯一换住处",
         key="14:43 那班巴士，别错过",
         rows=[
             ("10:00", "退民宿，行李带上", "二条市場早饭，再逛大通・狸小路"),
             ("13:00", "札幌站 → 千歳站，JR 快速列车", "约 31 分钟 / 1,040 日元／人"),
             ("14:43", "千歳站前 3 号站台 → 支笏湖（巴士）", "44 分钟 / 1,140 日元／人 ★ 只有这一班能接上旅馆的车"),
             ("15:27", "支笏湖站 → 丸駒温泉 免费接送", "20 分钟，免费，我们已经预约"),
             ("15:50", "到旅馆办入住 → 泡温泉", "晚饭 18:00，有毛蟹和牛"),
         ],
         tips=["巴士一天只有 4 班（千歳駅前 8:38 / 11:48 / 14:43 / 16:45），接送车只有 15:27／17:30，时间别改",
              "行李要带上 JR 和巴士：一个箱子＋背包最省事",
              "到旅馆先把第二天 10:00 的接送车约好"],
         maps=[("千歳駅", "千歳駅"), ("支笏湖バスターミナル", "支笏湖バスターミナル"), ("丸駒温泉", "丸駒温泉旅館")],
         taxi="北海道千歳市支笏湖幌美内７番地",
         next_hint="明天 17:10 的飞机，早上不赶"),
    dict(n=5, img=("assets/img/d5_jal.jpg", "新千歳空港的 JAL A350（资料图）"), date="12/29", wd="周二", title="温泉早晨 → 回东京", tag="17:10 起飞，不赶",
         key="12:50 从温泉出发",
         rows=[
             ("06:30", "泡早汤", "露天风吕和湖水一样高，天没亮时湖面起雾"),
             ("07:30", "早饭", ""),
             ("09:30", "结账", "到店付，现金或卡都行"),
             ("10:00", "旅馆接送车 → 支笏湖巴士站", "办入住时约好了这班"),
             ("10:20", "温泉街午饭、湖边走走", "冷就进游客中心（免费，室内）"),
             ("12:50", "巴士 → 新千歳机场 13:39 到", "52 分钟 / 1,260 日元／人"),
             ("17:10", "JL518 起飞 → 19:00 到羽田", "办好手续还能逛 3 小时，土产慢慢买"),
         ],
         tips=["雪天车会晚点，不过仍留 3.5 小时", "土产别留到最后一刻买"],
         maps=[("支笏湖温泉", "支笏湖温泉"), ("新千歳空港", "新千歳空港")],
         next_hint="回东京，19:00 落地"),
]

# ---------------------------------------------------------------- 链接
from urllib.parse import quote as _q
def gmap(q):  return "https://www.google.com/maps/search/?api=1&query=" + _q(q)
def gdir(o,d,mode="transit"):
    return "https://www.google.com/maps/dir/?api=1&origin=" + _q(o) + "&destination=" + _q(d) + "&travelmode=" + mode

COORD = {
 "新千歳空港": "42.786787,141.682960",
 "札幌駅": "43.068656,141.350787",
 "大通公園": "43.059902,141.347510",
 "二条市場": "43.058247,141.358460",
 "札幌市時計台": "43.062554,141.353645",
 "白い恋人パーク": "43.088690,141.271680",
 "小樽駅": "43.197344,140.994151",
 "小樽運河": "43.202023,141.000601",
 "堺町通り": "43.194351,141.006072",
 "千歳駅": "42.828257,141.651856",
}
def mp(name):
    return gmap(COORD.get(name, name))

SITES = {
 "airbnb_trips": "https://www.airbnb.jp/trips/v2/upcoming",
 "airbnb_cancel": "https://www.airbnb.jp/help/article/2867",
 "marukoma": "https://www.marukoma.co.jp/",
 "marukoma_access": "https://www.marukoma.co.jp/access/",
 "marukoma_shuttle": "https://inquiry2.talkappi.com/inquiry/input?id=93fb704f932f99b3&member_id=ffbcf4c4-0e92-c303-5cc7-6efac4ece858&facility_cd=marukoma-hp&lang_cd=ja&channel=wb&line_id=",
 "jal": "https://www.jal.co.jp/",
 "cts": "https://www.hokkaido-airports.com/ja/new-chitose/",
 "hnd": "https://www.tokyo-airport-bldg.co.jp/",
 "jr": "https://www.jrhokkaido.co.jp/",
 "jr_cn": "https://www.jrhokkaido.co.jp/global/chinese/",
 "chuo": "https://www.chuo-bus.co.jp/",
 "chuo_pdf": "https://www.chuo-bus.co.jp/city_route/pdf/chitose.pdf",
 "otaru": "https://otaru.gr.jp/",
 "letao": "https://www.letao.jp/",
 "kitaichi": "https://kitaichiglass.co.jp/",
 "orgel": "https://www.otaru-orgel.jp/",
 "nijo": "https://nijomarket.com/",
 "tokeidai": "https://sapporoshi-tokeidai.jp/",
 "odori": "https://odori-park.jp/",
 "shiroikoibito": "https://www.shiroikoibitopark.jp/",
 "shikotsuko": "https://www.shikotsuko.com/",
 "shikotsuko_access": "https://www.shikotsuko.com/access/",
 "jma": "https://www.jma.go.jp/bosai/forecast/#area_type=offices&area_code=016000",
 "chitose_city": "https://www.city.chitose.lg.jp/",
 "consulate": "https://sapporo.china-consulate.gov.cn/",
}

def L(icon, label, url, kind=""):
    return (icon, label, url, kind)

# 每天页面里的链接（按 地图 → 路线 → 官网 排）
DAY_LINKS = {
 1: [L("📍","新千歳空港 地图", mp("新千歳空港")),
     L("📍","札幌駅 地图", mp("札幌駅")),
     L("🚉","空港 → 札幌駅 路线", gdir("新千歳空港","札幌駅")),
     L("🌐","新千歳空港 官网", SITES["cts"]),
     L("🌐","JR 北海道", SITES["jr"])],
 2: [L("📍","小樽駅 地图", mp("小樽駅")),
     L("📍","小樽運河 地图", mp("小樽運河")),
     L("📍","堺町通り 地图", mp("堺町通り")),
     L("🚉","札幌駅 → 小樽駅 路线", gdir("札幌駅","小樽駅")),
     L("🌐","小樽観光協会", SITES["otaru"]),
     L("🌐","LeTAO 官网", SITES["letao"]),
     L("🌐","北一硝子", SITES["kitaichi"]),
     L("🌐","小樽オルゴール堂", SITES["orgel"])],
 3: [L("📍","二条市場 地图", mp("二条市場")),
     L("📍","札幌市時計台 地图", mp("札幌市時計台")),
     L("📍","大通公園 地图", mp("大通公園")),
     L("📍","白い恋人パーク 地图", mp("白い恋人パーク")),
     L("🌐","二条市場 官网", SITES["nijo"]),
     L("🌐","札幌市時計台", SITES["tokeidai"]),
     L("🌐","大通公園", SITES["odori"]),
     L("🌐","白い恋人パーク", SITES["shiroikoibito"])],
 4: [L("📍","千歳駅 地图", mp("千歳駅")),
     L("📍","支笏湖バスターミナル 地图", mp("支笏湖温泉バスターミナル")),
     L("📍","丸駒温泉 地图", mp("丸駒温泉旅館 千歳市")),
     L("🚉","札幌駅 → 千歳駅 路线", gdir("札幌駅","千歳駅")),
     L("🚌","千歳駅 → 支笏湖 路线", gdir("千歳駅","支笏湖温泉バスターミナル")),
     L("🕘","中央バス 时刻表（PDF）", SITES["chuo_pdf"]),
     L("🚐","丸駒 接送车 预约", SITES["marukoma_shuttle"]),
     L("🌐","丸駒温泉 官网", SITES["marukoma"])],
 5: [L("📍","支笏湖温泉 地图", mp("支笏湖温泉")),
     L("📍","新千歳空港 地图", mp("新千歳空港")),
     L("🌐","支笏湖观光官网", SITES["shikotsuko"]),
     L("🚌","支笏湖 → 空港 路线", gdir("支笏湖温泉バスターミナル","新千歳空港")),
     L("🕘","中央バス 时刻表（PDF）", SITES["chuo_pdf"]),
     L("✈️","JAL 官网（查航班）", SITES["jal"]),
     L("🌤","北海道 天气", SITES["jma"])],
}

# 链接总表的分类
LINK_GROUPS = [
 ("住宿", [
   L("🔒","Airbnb 我的行程（需登录）", SITES["airbnb_trips"]),
   L("📄","Airbnb 取消政策说明", SITES["airbnb_cancel"]),
   L("♨️","丸駒温泉 官网", SITES["marukoma"]),
   L("🚐","丸駒 接送车 预约表单", SITES["marukoma_shuttle"]),
   L("🗺","丸駒 交通・接送说明", SITES["marukoma_access"]),
   L("📞","丸駒温泉 前台 <b>0123-25-2341</b>", "tel:0123252341", "tel"),
 ]),
 ("飞机", [
   L("✈️","JAL 官网", SITES["jal"]),
   L("🛫","新千岁机场（新千歳空港）", SITES["cts"]),
   L("🛬","羽田机场（HND）", SITES["hnd"]),
   L("💺","JAL 国内线 航班动态", "https://www.jal.co.jp/dom/"),
 ]),
 ("铁道・巴士", [
   L("🚄","JR 北海道 官网", SITES["jr"]),
   L("🀄","JR 北海道（中文）", SITES["jr_cn"]),
   L("🚌","北海道中央バス 官网", SITES["chuo"]),
   L("🕘","千歳线 时刻表（PDF）", SITES["chuo_pdf"]),
   L("📞","中央バス 千歳営業所 <b>0123-23-2171</b>", "tel:0123232171", "tel"),
 ]),
 ("12/25 用", [
   L("📍","新千歳空港", mp("新千歳空港")),
   L("📍","札幌駅", mp("札幌駅")),
   L("🚉","空港 → 札幌駅 路线", gdir("新千歳空港","札幌駅")),
 ]),
 ("12/26 用", [
   L("📍","小樽駅", mp("小樽駅")),
   L("📍","小樽運河", mp("小樽運河")),
   L("📍","堺町通り", mp("堺町通り")),
   L("🚉","札幌駅 → 小樽駅 路线", gdir("札幌駅","小樽駅")),
   L("🌐","小樽観光協会", SITES["otaru"]),
 ]),
 ("12/27 用", [
   L("📍","二条市場", mp("二条市場")),
   L("📍","札幌市時計台", mp("札幌市時計台")),
   L("📍","大通公園", mp("大通公園")),
   L("📍","白い恋人パーク", mp("白い恋人パーク")),
 ]),
 ("12/28 用", [
   L("📍","千歳駅", mp("千歳駅")),
   L("📍","支笏湖バスターミナル", mp("支笏湖温泉バスターミナル")),
   L("📍","丸駒温泉旅館", mp("丸駒温泉旅館 千歳市")),
   L("🚌","千歳駅 → 支笏湖 路线", gdir("千歳駅","支笏湖温泉バスターミナル")),
 ]),
 ("12/29 用", [
   L("📍","支笏湖温泉", mp("支笏湖温泉")),
   L("📍","新千歳空港", mp("新千歳空港")),
   L("🚌","支笏湖 → 空港 路线", gdir("支笏湖温泉バスターミナル","新千歳空港")),
   L("✈️","JAL 官网", SITES["jal"]),
 ]),
 ("吃・逛的官网", [
   L("🌐","二条市場", SITES["nijo"]),
   L("🌐","札幌市時計台", SITES["tokeidai"]),
   L("🌐","大通公園", SITES["odori"]),
   L("🌐","白い恋人パーク", SITES["shiroikoibito"]),
   L("🌐","LeTAO", SITES["letao"]),
   L("🌐","北一硝子", SITES["kitaichi"]),
   L("🌐","小樽オルゴール堂", SITES["orgel"]),
   L("🌐","支笏湖观光", SITES["shikotsuko"]),
 ]),
 ("实用", [
   L("🌤","北海道 天气（気象庁）", SITES["jma"]),
   L("🏙","千歳市 官网", SITES["chitose_city"]),
   L("🇨🇳","中国驻札幌总领事馆", SITES["consulate"]),
   L("📞","打给我 <b>+81 70-1258-8158</b>", "tel:+817012588158", "tel"),
   L("🚑","急救 119", "tel:119", "tel"),
   L("🚓","报警 110", "tel:110", "tel"),
 ]),
]

HOTEL = ("丸駒温泉旅館", "0123-25-2341", "0123252341")
ME = ("我", "+81 70-1258-8158", "+817012588158")

CSS = """
:root{--ink:#18202b;--ink2:#4e5a6a;--line:#e4e1da;--paper:#fbfaf7;--card:#fff;
--accent:#0d655d;--accentSoft:#e8f2f0;--warm:#a9551a;--warmSoft:#fdf1e0;--tap:#f3f1ea;}
*{box-sizing:border-box;-webkit-text-size-adjust:100%;-webkit-tap-highlight-color:transparent}
body{margin:0;background:var(--paper);color:var(--ink);font-size:17px;line-height:1.7;
font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP","PingFang SC","Microsoft YaHei",sans-serif;
-webkit-font-smoothing:antialiased;padding-bottom:env(safe-area-inset-bottom)}
.wrap{max-width:680px;margin:0 auto;padding:14px 16px 56px}
a{color:var(--accent);text-decoration:none}
/* 顶栏 */
.bar{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:10px;
background:color-mix(in srgb,var(--paper) 92%,transparent);backdrop-filter:blur(8px);
border-bottom:1px solid var(--line);padding:10px 12px;min-height:56px;
padding-top:calc(10px + env(safe-area-inset-top))}
.bar .back{display:inline-flex;align-items:center;gap:4px;font-size:16px;color:var(--accent);
padding:10px 12px;margin:-10px 0;border-radius:10px;min-height:44px}
.bar .ttl{font-weight:700;font-size:16px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.bar .sub{font-size:13px;color:var(--ink2);margin-left:auto;white-space:nowrap}
/* 标题 */
header.top{border-bottom:3px solid var(--ink);padding-bottom:12px;margin:6px 0 16px}
.eyebrow{font-size:12px;letter-spacing:.14em;color:var(--accent);font-weight:700}
h1{font-size:24px;line-height:1.35;margin:6px 0}
h2{font-size:18px;margin:28px 0 10px;padding-left:9px;border-left:4px solid var(--accent)}
h3{font-size:17px;margin:0}
p{margin:8px 0}
/* 大按钮 */
.btn{display:flex;align-items:center;justify-content:center;gap:6px;min-height:52px;padding:12px 14px;
border-radius:14px;border:1px solid var(--line);background:var(--card);color:var(--ink);
font-size:16px;font-weight:600;box-shadow:0 1px 0 rgba(0,0,0,.03)}
.btn:active{transform:scale(.985);background:var(--tap)}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}
.btn.warm{background:var(--warm);border-color:var(--warm);color:#fff}
.btn.ghost{background:transparent}
.btnrow{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0}
.btnrow.three{grid-template-columns:1fr 1fr 1fr}
/* 日期卡（总览） */
.daylist{display:grid;gap:10px;margin:14px 0}
a.daycard{display:flex;gap:12px;align-items:center;background:var(--card);border:1px solid var(--line);
border-radius:16px;padding:14px 14px;color:var(--ink);min-height:76px}
a.daycard:active{background:var(--tap)}
a.daycard .d{flex:0 0 54px;text-align:center}
a.daycard .d b{display:block;font-size:19px;font-variant-numeric:tabular-nums;color:var(--accent)}
a.daycard .d span{font-size:13.5px;color:var(--ink2);font-weight:600}
a.daycard .tx{flex:1;min-width:0}
a.daycard .tx b{display:block;font-size:17px}
a.daycard .tx span{display:block;font-size:14px;color:var(--ink2);margin-top:3px}
a.daycard .tx span b{color:var(--ink);font-size:15px;font-variant-numeric:tabular-nums}
a.daycard .go{font-size:15px;font-weight:700;color:#fff;background:var(--accent);border-radius:99px;padding:5px 10px;white-space:nowrap}
/* 信息卡 */
.stay{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:13px 15px;margin:10px 0}
.stay b{font-size:16px}
.stay .meta{font-size:14px;color:var(--ink2);margin-top:3px}
.note{font-size:14.5px;color:var(--ink2);margin-top:8px;padding-left:10px;border-left:3px solid var(--line)}
.warn{background:var(--warmSoft);border-left:4px solid var(--warm);border-radius:12px;padding:12px 14px;font-size:15.5px;margin:12px 0}
.warn h4{margin:0 0 5px;font-size:15.5px;color:var(--warm)}
.ok{background:var(--accentSoft);border-left:3px solid var(--accent);border-radius:10px;padding:9px 12px;font-size:14.5px;margin:10px 0;line-height:1.6}
.ok h4{margin:0 0 5px;font-size:15.5px;color:var(--accent)}
/* 时间轴（可勾） */
.tl{list-style:none;margin:0;padding:0}
.tl li{display:flex;gap:10px;align-items:flex-start;padding:16px 2px;border-bottom:1px solid var(--line);cursor:pointer;position:relative}
.tl li:last-child{border-bottom:0}
.tl li .t{flex:0 0 58px;font-size:16.5px;font-weight:700;color:var(--accent);font-variant-numeric:tabular-nums;padding-top:1px}
.tl li .c{flex:1;min-width:0}
.tl li .c b{font-weight:600}
.tl li .c .n{display:block;font-size:14px;color:var(--ink2);margin-top:4px}
.tl li .ck{flex:0 0 32px;height:32px;border-radius:10px;border:2px solid #9faaa6;margin-top:1px;
display:grid;place-items:center;font-size:17px;color:transparent;background:var(--card)}
.tl li.done .ck{background:var(--accent);border-color:var(--accent);color:#fff}
.tl li.done .c b{text-decoration:line-through;color:var(--ink2)}
.tl li.done .t{color:var(--ink2)}
.progress{display:flex;align-items:center;gap:10px;margin:6px 0 2px;font-size:13.5px;color:var(--ink2)}
.progress .bar2{flex:1;height:6px;border-radius:99px;background:var(--line);overflow:hidden}
.progress .bar2 i{display:block;height:100%;width:0;background:var(--accent);transition:width .25s}
/* 底部导航 */
.dock{position:fixed;left:0;right:0;bottom:0;z-index:30;display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;
background:color-mix(in srgb,var(--paper) 94%,transparent);backdrop-filter:blur(10px);
border-top:1px solid var(--line);padding:8px 12px calc(8px + env(safe-area-inset-bottom))}
.dock a{display:flex;align-items:center;justify-content:center;min-height:50px;border-radius:12px;
font-size:15.5px;font-weight:600;background:var(--card);border:1px solid var(--line);color:var(--ink)}
.dock a.mid{background:var(--accentSoft);color:var(--accent);border-color:#c7ded9;font-weight:700}
.dock a:not(.off):active{background:var(--tap)}
.dock a:active{transform:scale(.98)}
.dock a.off{opacity:.3;pointer-events:none;color:var(--ink2);background:transparent;border-style:dashed;box-shadow:none}
.hasdock{padding-bottom:230px}
/* 出租车卡 */
.taxi{background:var(--card);border:2px dashed var(--accent);border-radius:14px;padding:14px;margin:12px 0;text-align:center}
.taxi .jp{font-size:19px;font-weight:700;letter-spacing:.02em}
.taxi .lbl{font-size:12.5px;color:var(--ink2);margin-bottom:4px}
/* 表格化费用（自己版） */
.row{display:flex;justify-content:space-between;gap:10px;padding:9px 0;border-bottom:1px dotted var(--line);font-size:15.5px}
.row:last-child{border-bottom:0}
.row span:last-child{font-variant-numeric:tabular-nums;white-space:nowrap;color:var(--ink2)}
.foot{margin-top:30px;padding-top:12px;border-top:1px solid var(--line);font-size:12.5px;color:var(--ink2)}
.daytitle{font-size:19px;font-weight:700;color:var(--ink2);margin:2px 0 0;letter-spacing:.01em}
.tagline{font-size:13px;color:var(--accent);background:var(--accentSoft);border-radius:99px;padding:2px 10px;font-weight:700}
.quick{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:12px 0}
.quick .q{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.quick .q b{display:block;font-size:14px;color:var(--accent)}
.quick .q span{font-size:13px;color:var(--ink2)}
/* 图片 */
.hero{position:relative;border-radius:18px;overflow:hidden;margin:2px 0 12px;background:#0e151c}
.hero img{width:100%;height:clamp(168px,43vw,250px);object-fit:cover;object-position:center;display:block}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,17,.34) 0%,rgba(8,12,17,.12) 30%,rgba(8,12,17,.62) 62%,rgba(8,12,17,.94) 100%)}
.hero .in{position:absolute;left:16px;right:16px;bottom:13px;color:#fff;z-index:2}
.hero .in .eb{display:inline-block;font-size:11.5px;letter-spacing:.16em;font-weight:700;opacity:.98;background:rgba(10,16,22,.34);border-radius:99px;padding:2px 9px;text-shadow:0 1px 6px rgba(0,0,0,.5)}
.hero .in h1{font-size:clamp(23px,6.2vw,30px);font-weight:700;letter-spacing:.01em;margin:5px 0 3px;line-height:1.3;text-shadow:0 1px 14px rgba(0,0,0,.7)}
.hero .in p{margin:2px 0 0;font-size:15.5px;font-weight:500;opacity:.97;line-height:1.5;text-shadow:0 1px 12px rgba(0,0,0,.65)}
.banner{position:relative;border-radius:16px;overflow:hidden;margin:0 0 14px;background:#0e151c}
.banner img{width:100%;height:clamp(150px,38vw,215px);object-fit:cover;display:block}
.banner::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,16,20,.06) 55%,rgba(10,16,20,.42) 100%)}
.banner .bcap{position:absolute;left:12px;bottom:10px;z-index:2;color:#fff;font-size:12.5px;font-weight:600;letter-spacing:.02em;
background:rgba(10,15,20,.62);backdrop-filter:blur(4px);border-radius:99px;padding:4px 10px;text-shadow:0 1px 6px rgba(0,0,0,.45)}
.thumb{flex:0 0 72px;height:64px;border-radius:12px;overflow:hidden;background:#e9e6df}
.thumb img{width:100%;height:100%;object-fit:cover;display:block}
.stay{display:flex;gap:12px;align-items:flex-start}
.stay .sx{flex:1;min-width:0}
.credit{font-size:11.5px;color:var(--ink2);line-height:1.6}
.linklist{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;margin:10px 0}
.linklist a{display:flex;align-items:center;gap:11px;min-height:50px;padding:10px 14px;border-bottom:1px solid var(--line);
color:var(--ink);font-size:15.5px;text-decoration:none}
.linklist a:last-child{border-bottom:0}
.linklist a:active{background:var(--tap)}
.linklist .ic{flex:0 0 22px;text-align:center;font-size:16px}
.linklist .lb{flex:1;min-width:0}
.linklist .ch{color:var(--ink2);font-size:15px}
.telrow{display:flex;align-items:center;gap:11px;min-height:50px;padding:10px 14px;border-bottom:1px solid var(--line);font-size:15.5px}
.telrow:last-child{border-bottom:0}
.telrow .ch{background:var(--accentSoft);color:var(--accent);border:1px solid #c7ded9;border-radius:99px;padding:4px 12px;font-size:13.5px;font-weight:700;text-decoration:none;white-space:nowrap}
.linkgroup h3{font-size:16px;font-weight:700;margin:22px 0 8px;color:var(--accent);letter-spacing:.02em;padding:6px 0 6px 9px;
border-left:4px solid var(--accent);position:sticky;top:56px;background:color-mix(in srgb,var(--paper) 96%,transparent);backdrop-filter:blur(6px);z-index:5}
.linkgroup h3 span{font-weight:400;color:var(--ink2);font-size:13px;margin-left:6px}
.maplink{display:inline-flex;align-items:center;gap:4px;font-size:13.5px;color:var(--accent);border-bottom:1px solid #cfe0dc}

/* 关键行强调 */
.tl li.key{background:var(--warmSoft);border-radius:12px;border-bottom-color:transparent;padding-left:8px;padding-right:8px;margin:4px 0}
.tl li.key.done{background:transparent}
.tl li.key.done .badge{display:none}
.tl li.key.done .t{color:var(--ink2)}
.tl li.key .t{color:var(--warm)}
.badge{display:inline-block;font-size:12px;font-weight:700;color:#fff;background:var(--warm);border-radius:6px;padding:1px 7px;margin-right:6px;vertical-align:2px}
.hint{font-size:13.5px;color:var(--ink2);margin:2px 0 10px}
.clearline{margin-top:26px;text-align:center}
.clearline a{font-size:13.5px;color:var(--ink2);text-decoration:underline}

"""

JS_CHECK = """
(function(){
  var key='hk2026-'+document.body.dataset.day;
  var items=[].slice.call(document.querySelectorAll('.tl li'));
  var fill=document.getElementById('pfill'), cnt=document.getElementById('pcnt');
  var state={};
  try{state=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
  function paint(){
    var n=0;
    items.forEach(function(li,i){
      if(state[i]){li.classList.add('done');n++}else{li.classList.remove('done')}
    });
    if(reset){reset.parentNode.style.display = n? 'block':'none'}
    if(fill){fill.style.width=(items.length?Math.round(n/items.length*100):0)+'%'}
    if(cnt){cnt.textContent=n+'/'+items.length}
  }
  items.forEach(function(li,i){
    li.addEventListener('click',function(){
      state[i]=!state[i];
      try{localStorage.setItem(key,JSON.stringify(state))}catch(e){}
      paint();
    });
  });
  var reset=document.getElementById('preset');
  if(reset){reset.addEventListener('click',function(ev){
    ev.preventDefault();
    if(confirm('要清空这一天的勾选吗？')){state={};try{localStorage.removeItem(key)}catch(e){};paint();}
  });}
  paint();
})();
"""

def esc(s): return html.escape(s, quote=True)

def shell(title, body, back="./", day=None, dock="", cls="", sub="5 天 4 晚"):
    backhtml = f'<a class="back" href="{back}">‹ 返回</a>' if back else ''
    bar = f'<div class="bar">{backhtml}<div class="ttl">{title}</div><div class="sub">{sub}</div></div>'
    script = f"<script>{JS_CHECK}</script>" if day else ""
    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#fbfaf7">
<title>{title} · 爸妈北海道 12/25–12/29</title>
<link rel="stylesheet" href="assets/style.css?v=20261209d">
</head>
<body class="{cls}" data-day="{day or ''}">
{bar}
<div class="wrap { 'hasdock' if dock else '' }">
{body}
</div>
{dock}
{script}
</body></html>"""

def render_links(items):
    rows = "\n".join(
        f'<a href="{u}" target="_blank" rel="noopener"><span class="ic">{ic}</span><span class="lb">{lb}</span><span class="ch">›</span></a>'
        if kind != "tel" else
        f'<div class="telrow"><span class="ic">{ic}</span><span class="lb">{lb}</span><a class="ch" href="{u}">拨号</a></div>'
        for ic, lb, u, kind in items)
    return f'<div class="linklist">\n{rows}\n</div>'

def build_links():
    parts = []
    for title, items in LINK_GROUPS:
        parts.append(f'<div class="linkgroup"><h3>{title}</h3>{render_links(items)}</div>')
    body = """<header class="top">
  <div class="eyebrow">12/25 – 12/29 用得到的</div>
  <h1>全部链接</h1>
  <div class="daytitle">点一下就能打开；电话可以直接拨</div>
</header>
<div class="ok">🔒 那一行要先登录 Airbnb 账号；日本官网在国内偶尔慢，打不开就换个网络。</div>
""" + "\n".join(parts) + """
<div class="btnrow"><a class="btn primary" href="./">回到总览</a><a class="btn" href="day-4.html">12/28 怎么走</a></div>
<div class="foot">链接核对时间 2026-12-09 22:50 ／ 打不开的话告诉我，我换一个。</div>"""
    return shell("全部链接", body, sub="53 个")

def build_index():
    def key_html(k):
        parts = k.split(" ", 1)
        if len(parts) == 2 and ":" in parts[0]:
            return f"<b>{parts[0]}</b> {parts[1]}"
        return k
    cards = "\n".join(
        f"""<a class="daycard" href="day-{d['n']}.html">
  <div class="d"><b>{d['date']}</b><span>{d['wd']}</span></div>
  <div class="tx"><b>{d['title']}</b><span>{key_html(d['key'])}</span></div>
  <div class="thumb"><img src="{d.get('thumb', d['img'][0])}" alt=""></div>
</a>""" for d in DAYS)
    body = f"""<section class="hero">
  <img src="assets/img/hero_shikotsu.jpg" alt="支笏湖的冬天">
  <div class="in">
    <div class="eb">爸妈日本行 · 北海道</div>
    <h1>12月25日 – 12月29日</h1>
    <p>札幌 3 晚 ＋ 支笏湖温泉 1 晚 · 三人</p>
  </div>
</section>

<div class="ok">点日期看每天；勾掉做过的事会自动记住。</div>

<div class="daylist">
{cards}
</div>

<h2>住哪儿</h2>
<div class="stay"><div class="thumb"><img src="assets/img/d3_clock.jpg" alt=""></div><div class="sx">
<b>① 札幌・中央区 民宿（12/25 – 12/28）</b>
<div class="meta">大通・すすきの 附近，走路能到地铁和超市。没有早餐，楼下便利店解决；门牌和钥匙方式出发前另发。</div>
<div class="btnrow" style="margin-top:10px;grid-template-columns:1fr 1fr">
  <a class="btn ghost" href="{SITES['airbnb_trips']}" target="_blank">🏠 Airbnb 行程</a>
  <a class="btn ghost" href="{SITES['airbnb_cancel']}" target="_blank">📄 取消政策</a>
</div></div></div>
<div class="stay"><div class="thumb"><img src="assets/img/d4_onsen.jpg" alt=""></div><div class="sx">
<b>② 支笏湖・丸駒温泉旅馆（12/28 – 12/29）</b>
<div class="meta">国家公园里、湖边，湖侧和室、睡布团。一晚含早晚饭；露天温泉和湖水一样高。<br>预约号 <b>9661</b>（办入住时报名字即可）</div>
<div class="btnrow" style="margin-top:10px;grid-template-columns:1fr 1fr">
  <a class="btn" href="tel:{HOTEL[2]}">📞 打给旅馆</a>
  <a class="btn" href="{mp('丸駒温泉旅館 千歳市')}" target="_blank">📍 看地图</a>
</div>
<div class="btnrow" style="grid-template-columns:1fr 1fr">
  <a class="btn ghost" href="{SITES['marukoma_access']}" target="_blank">🚐 接送说明</a>
  <a class="btn ghost" href="{SITES['marukoma_shuttle']}" target="_blank">🕘 预约接送</a>
</div></div></div>

<div class="warn"><h4>12/28 这天请按时间走</h4>
去支笏湖的巴士一天只有 4 班，旅馆接送车只有 15:27 和 17:30 两班。<b>千歳站 14:43 那班是唯一能接上接送车的</b>，早到或晚到都会卡在巴士站（离旅馆还有 12 公里山路）。</div>

<h2>交通速查</h2>
<div class="stay">
<div class="row"><span><a href="{SITES['jr']}" target="_blank">新千歳空港 → 札幌</a></span><span>JR 40 分 1,230 円</span></div>
<div class="row"><span><a href="{SITES['jr']}" target="_blank">札幌 ⇄ 小樽</a></span><span>JR 32–40 分 800 円</span></div>
<div class="row"><span><a href="{SITES['jr']}" target="_blank">札幌 → 千歳</a></span><span>JR 31 分 1,040 円</span></div>
<div class="row"><span><a href="{SITES['chuo_pdf']}" target="_blank">千歳 → 支笏湖</a></span><span>巴士 44 分 1,140 円</span></div>
<div class="row"><span><a href="{SITES['chuo_pdf']}" target="_blank">支笏湖 → 新千歳空港</a></span><span>巴士 52 分 1,260 円</span></div>
<div class="row"><span><a href="{SITES['marukoma_shuttle']}" target="_blank">支笏湖 ⇄ 丸駒</a></span><span>旅馆接送车 20 分 免费</span></div>
<div class="row"><span><a href="links.html">全部链接 ›</a></span><span>官网・预约・电话</span></div>
</div>

<h2>有事打给我</h2>
<div class="btnrow">
  <a class="btn primary" href="links.html">🔗 全部链接（地图・官网・预约）</a>
  <a class="btn" href="tel:{ME[2]}">📞 {ME[1]}</a>
</div>
<div class="btnrow" style="grid-template-columns:1fr">
  <a class="btn" href="day-4.html">📅 12/28 怎么走（最容易出错的一天）</a>
</div>

<div class="foot">更新 2026-12-09 ／ 行程以这里为准，出发前有变动我会改，链接不变。<br>
<span class="credit">图片来源：支笏湖 Prosperosity (CC BY-SA 3.0)／札幌站 スミス1919 (CC BY-SA 4.0)／小樽運河 663highland (CC BY 2.5)／時計台 MiNe (CC BY 2.0)／JAL S5A-0043 (CC BY 4.0)，均来自 Wikimedia Commons；丸駒温泉露天風呂为旅馆官网照片。</span></div>"""
    return shell("总览", body, back="", sub="5 天 4 晚")

def build_day(d):
    rows = []
    for i,(t,c,note) in enumerate(d["rows"]):
        key = "★" in note
        note2 = note.replace("★","").strip()
        cls = ' class="key"' if key else ''
        badge = '<span class="badge">别错过</span>' if key else ''
        n = f'<span class="n">{note2}</span>' if note2 else ''
        rows.append(f'<li data-i="{i}"{cls}><div class="t">{t}</div><div class="c"><b>{badge}{c}</b>{n}</div><div class="ck">✓</div></li>')
    rows = "\n".join(rows)
    links = render_links(DAY_LINKS.get(d["n"], []))
    tips = "".join(f"<li>{t}</li>" for t in d["tips"])
    taxi = ""
    if d.get("taxi"):
        taxi = f"""<div class="taxi"><div class="lbl">给出租车司机看</div><div class="jp">{esc(d['taxi'])}</div>
<div class="lbl" style="margin-top:6px">丸駒温泉旅館 ／ 0123-25-2341</div></div>"""
    prev_a = f'<a href="day-{d["n"]-1}.html">‹ 前一天</a>' if d["n"]>1 else '<a class="off">‹ 前一天</a>'
    next_a = f'<a href="day-{d["n"]+1}.html">后一天 ›</a>' if d["n"]<len(DAYS) else '<a class="off">后一天 ›</a>'
    dock = f'<div class="dock">{prev_a}<a class="mid" href="./">总览</a>{next_a}</div>'
    body = f"""<div class="banner"><img src="{d['img'][0]}" alt=""><div class="bcap">{d['img'][1]}</div></div>
<header class="top" style="border-bottom-width:2px">
  <div class="eyebrow">第 {d['n']} 天 · {d['tag']}</div>
  <h1>{d['date'].replace('/', '月')}日 {d['wd']}</h1>
  <div class="daytitle">{d['title']}</div>
</header>

<div class="progress"><span>已完成 <b id="pcnt">0/0</b></span><div class="bar2"><i id="pfill"></i></div></div>
<div class="hint">点一下整行就打勾（关掉再开还在）</div>

<ul class="tl">
{rows}
</ul>
<div class="ok" style="margin-top:16px"><h4>这一天的提醒</h4><ul style="margin:6px 0 0;padding-left:20px">{tips}</ul></div>
<div class="note" style="margin-top:10px"><b>下一步：</b>{d['next_hint']}</div>
{taxi}

<h2 style="font-size:16px;margin-top:22px">这一天的链接</h2>
{links}
<div class="btnrow" style="grid-template-columns:1fr;margin-top:10px"><a class="btn ghost" href="links.html">🔗 全部链接（官网・预约・电话）</a></div>

<div class="btnrow">
  <a class="btn" href="tel:{ME[2]}">📞 打给我（我的日本号）</a>
  <a class="btn" href="#" onclick="window.scrollTo({{top:0,behavior:'smooth'}});return false;">↑ 回到开头</a>
</div>
<div class="clearline" style="display:none"><a id="preset" href="#">清空今天的勾选</a></div>"""
    return shell(f"{d['date']}", body, day=f"d{d['n']}", dock=dock, sub=f"{d['wd']}")

def main():
    os.makedirs(f"{OUT}/assets", exist_ok=True)
    open(f"{OUT}/assets/style.css","w").write(CSS)
    open(f"{OUT}/index.html","w").write(build_index())
    for d in DAYS:
        open(f"{OUT}/day-{d['n']}.html","w").write(build_day(d))
    open(f"{OUT}/links.html","w").write(build_links())
    for f in ("self.html","full-x7q4.html"):
        fp=f"{OUT}/{f}"
        if os.path.exists(fp): os.remove(fp)
    print("built:", sorted(os.listdir(OUT)))

if __name__ == "__main__":
    main()
