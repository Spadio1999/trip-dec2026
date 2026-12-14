#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""爸妈北海道行程站 · 2026-12 v12 「Liquid Paper」Perplexity × Liquid Glass（单页 · 手机优先）
数据源：Obsidian 项目笔记《202612🎯爸妈日本旅游.md》+ 旧版 v3 build.py
用法：python3 build.py 然后 git add -A && git commit && git push
"""
import os, html, re, shutil

OUT = os.path.dirname(os.path.abspath(__file__))
UPDATED = "2026-12-14"

DAYS = [
    dict(n=1, img=("assets/img/d1_station.jpg", "雪中的札幌站（资料图）"), date="12/25", wd="周五",
         title="到札幌", tag="落地日，不赶", key="13:10 落地新千歳 · JL513 11:30 羽田起飞",
         rows=[
             ("11:30", "羽田机场起飞 <b>JL513</b>", "从羽田 T1 出发，A350"),
             ("13:10", "到新千歳机场 → 取行李", "国际转国内的话，先在到达口会合"),
             ("14:00", "JR「快速エアポート」→ 札幌站", "约 40 分钟 / 1,230 日元／人 / 每 12–15 分一班，不用买指定席"),
             ("15:00", "到 Airbnb、放行李", "地址・入住方式・退房时间还没确认 → 看 Airbnb App"),
             ("18:30", "晚饭：大通・すすきの 一带", "想看灯饰就在大通公园走一圈"),
         ],
         tips=["夜里零下 5 度上下，室外别久站", "第一晚不排景点，先把超市、地铁口认清"],
         pending=["Airbnb 地址・入住方式・退房时间未知（从 Airbnb App 取）", "12/25 羽田国际转国内时间够不够"],
         maps=[("新千歳机场", "新千歳空港"), ("札幌站", "札幌駅"), ("大通公园", "大通公園 札幌")],
         next_hint="明天去小樽，只带随身包"),
    dict(n=2, img=("assets/img/d2_otaru.jpg", "小樽運河（资料图）"), date="12/26", wd="周六",
         title="小樽当天往返", tag="住札幌，不搬行李", key="09:30 出发，海边坐右侧",
         rows=[
             ("09:30", "札幌站 → 小樽站，JR 快速列车", "32–40 分钟 / 800 日元／人 / 坐右边靠海"),
             ("10:20", "小樽运河（走 10 分钟）→ 堺町通", "沿运河慢慢走，风大就进店"),
             ("12:30", "午饭：寿司屋通り 或 堺町的海鲜丼", "人多的话往运河方向退一条街"),
             ("14:00", "堺町通：玻璃店、LeTAO、音乐盒堂", "全在室内，暖和"),
             ("16:30", "回札幌，晚饭在すすきの", "晚上回程车少，回站前先看时刻表"),
         ],
         tips=["箱子留在民宿，只带随身包", "小樽比札幌冷、风大，帽子和手套别忘"],
         pending=[],
         maps=[("小樽運河", "小樽運河"), ("堺町通り", "小樽 堺町通り"), ("小樽駅", "小樽駅")],
         next_hint="明天札幌市内，可以晚点出门"),
    dict(n=3, img=("assets/img/d3_clock.jpg", "札幌市時計台"), date="12/27", wd="周日",
         title="札幌市内慢慢逛", tag="缓冲日", key="08:30 二条市場早饭",
         rows=[
             ("08:30", "二条市場 吃早饭", "海鲜丼、烤鱼；从民宿走过去不远"),
             ("10:00", "大通公园、札幌市時計台 拍照", "室外 20 分钟就够"),
             ("11:30", "大丸・PARCO・狸小路", "全程室内／地下街，不冷"),
             ("14:00", "可选：白い恋人パーク", "室内参观＋点心体验，地铁＋巴士 25 分钟"),
             ("18:00", "晚饭：汤咖喱 或 成吉思汗", "回民宿收行李，明天要搬一次家"),
         ],
         tips=["这天故意留松，累了就回民宿歇着", "明天要带着箱子坐车，今晚把行李整理好"],
         pending=[],
         maps=[("二条市場", "二条市場 札幌"), ("札幌市時計台", "札幌市時計台"), ("白い恋人パーク", "白い恋人パーク")],
         next_hint="明天换住处，10:00 退房（退房时间待确认）"),
    dict(n=4, img=("assets/img/d4_onsen.jpg", "露天風呂（资料图）"), date="12/28", wd="周一",
         title="去支笏湖温泉", tag="唯一换住处", key="14:43 那班巴士，只有它接得上 15:27 的旅馆送迎",
         rows=[
             ("10:00", "退民宿，行李带上", "二条市場早饭，再逛大通・狸小路"),
             ("13:00", "札幌站 → 千歳站，JR 快速列车", "约 31 分钟 / 1,040 日元／人"),
             ("14:43", "千歳站前 3 号站台 → 支笏湖（巴士）", "44 分钟 / 1,140 日元／人 ★ 只有这一班能接上旅馆的车"),
             ("15:27", "支笏湖站 → 丸駒温泉 免费送迎", "20 分钟，免费 ／ <b>要 WEB 事前预约（还没约）</b>"),
             ("15:50", "到旅馆办入住 → 泡温泉", "15:00 入・10:00 出 ／ 男 2・女 1 ／ 湖側和室・朝夕食付 ／ 禁煙未写明"),
         ],
         tips=["巴士一天只有 4 班（千歳駅前 8:38 / 11:48 / 14:43 / 16:45），接送车只有 15:27／17:30，时间别改",
              "行李要带上 JR 和巴士：一个箱子＋背包最省事",
              "去程 15:27 和回程约 10:00 的送迎都要 WEB 事前预约，现在还没约"],
         pending=["丸駒送迎 WEB 事前预约未做（12/28 15:27 ・ 回程约 12/29 10:00）",
                  "丸駒「湖側和室」禁煙未写明 → 电话确认 0123-25-2341"],
         maps=[("千歳駅", "千歳駅"), ("支笏湖バスターミナル", "支笏湖バスターミナル"), ("丸駒温泉", "丸駒温泉旅館")],
         taxi="北海道千歳市支笏湖幌美内７番地",
         next_hint="明天 17:10 的飞机，早上不赶"),
    dict(n=5, img=("assets/img/d5_jal.jpg", "新千歳空港的 JAL A350（资料图）"), date="12/29", wd="周二",
         title="温泉早晨 → 回东京", tag="17:10 起飞，不赶", key="12:50 从支笏湖出发 → 13:39 空港 → JL518 17:10",
         rows=[
             ("06:30", "泡早汤", "露天风吕和湖水一样高，天没亮时湖面起雾"),
             ("07:30", "早饭", "朝夕食付已含"),
             ("09:30", "结账", "92,850 円 現地決済＋宿泊税（预约号 9661）"),
             ("10:00", "旅馆送迎车 → 支笏湖巴士站", "回程约 10:00 ・ 要 WEB 事前预约（待确认）"),
             ("10:20", "温泉街午饭、湖边走走", "冷就进游客中心（免费，室内）"),
             ("12:50", "巴士 → 新千歳机场 13:39 到", "约 49 分钟 / 1,260 日元／人"),
             ("17:10", "JL518 起飞 → 19:00 到羽田", "办好手续还能逛 3 小时，土产慢慢买"),
         ],
         tips=["雪天车会晚点，不过仍留 3.5 小时", "土产别留到最后一刻买"],
         pending=["回程 10:00 送迎要事前预约（待确认）", "12/29 19:00 到羽田后回中国怎么接（未定）"],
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


# ---------------------------------------------------------------- 样式
CSS = r"""
/* ============================================================
   v12 — 「Liquid Paper」: Perplexity × iOS 26 Liquid Glass.
   Same paper/ink/peacock-teal/serif language as v11, stripped to
   three layers only: a huge serif heading, one floating glass
   control, one calm column. Glass = tinted blur + saturated
   backdrop + specular rim + ambient double shadow; concentric
   radii (28/22, sheet 32); one slow ease; 8pt rhythm.
   ============================================================ */
:root{
  --bg:#FBFAF4; --card:#FCFCF9; --white:#FFFFFF;
  --ink:#091717; --ink2:#4A5858; --ink3:#677373;
  --line:#E4E4DC; --line2:#EFEFE9;
  --accent:#20808D; --accentHover:#1A6873; --accentText:#195A64;
  --accentSoft:#E5F2F2; --accentInk:#13343B; --accentOn:#FFFFFF;
  --warn:#9A4720; --warnSoft:#F7EDE6; --warnOn:#FFFFFF;
  --glass:linear-gradient(158deg,rgba(255,255,255,.78) 0%,rgba(255,255,255,.52) 100%);
  --glassRing:rgba(255,255,255,.92);
  --glassEdge:rgba(9,23,23,.13);
  --glassInner:rgba(9,23,23,.05);
  --glassShadow:0 1px 1px rgba(9,23,23,.04),0 18px 44px -20px rgba(9,23,23,.22);
  --glassBar:linear-gradient(158deg,rgba(255,255,255,.95) 0%,rgba(255,255,255,.84) 100%);
  --ease:cubic-bezier(.16,1,.3,1); --spring:var(--ease); --sheetEase:var(--ease);
  --r-outer:28px; --r-inner:22px; --r-sheet:32px; --r-cap:999px;
  --serif:"New York",ui-serif,"Iowan Old Style","Palatino Linotype","Songti SC","Noto Serif CJK SC",Georgia,serif;
  --sans:-apple-system,BlinkMacSystemFont,"SF Pro Text","PingFang SC","Hiragino Sans GB",system-ui,sans-serif;
  --mono:"SF Mono",ui-monospace,"JetBrains Mono",Menlo,Consolas,monospace;
}
@media (prefers-color-scheme: dark){
  :root{
    --bg:#0B0E11; --card:#13171B; --white:#161B22;
    --ink:#F2F2ED; --ink2:#B0B7BD; --ink3:#98A1A8;
    --line:#232629; --line2:#1B1F23;
    --accent:#34B4C4; --accentHover:#4AC6D5; --accentText:#4FC3D2;
    --accentSoft:rgba(52,180,196,.15); --accentInk:#9FE3EC; --accentOn:#061417;
    --warn:#E0A45A; --warnSoft:rgba(224,164,90,.14); --warnOn:#1A1106;
    --glass:linear-gradient(158deg,rgba(36,44,48,.66) 0%,rgba(14,19,22,.58) 100%);
    --glassRing:rgba(255,255,255,.30);
    --glassEdge:rgba(255,255,255,.14);
    --glassInner:rgba(0,0,0,.45);
    --glassShadow:0 1px 1px rgba(0,0,0,.32),0 20px 46px -18px rgba(0,0,0,.62);
    --glassBar:linear-gradient(158deg,rgba(32,40,44,.95) 0%,rgba(15,20,23,.90) 100%);
  }
}
*{box-sizing:border-box;-webkit-text-size-adjust:100%;-webkit-tap-highlight-color:transparent}
html{background:var(--bg);scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:var(--sans);font-size:16px;line-height:1.65;letter-spacing:-.004em;
  -webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility;
  overscroll-behavior-y:none;font-kerning:normal}
/* ambient light behind the glass — barely there, gives the lens something to bend */
body::before{content:"";position:fixed;inset:0;z-index:0;pointer-events:none;
  background:
    radial-gradient(520px 440px at 10% 6%, rgba(32,128,141,.075), transparent 70%),
    radial-gradient(480px 400px at 96% 34%, rgba(178,88,45,.05), transparent 72%),
    radial-gradient(560px 460px at 38% 96%, rgba(32,128,141,.055), transparent 72%)}
@media (prefers-color-scheme: dark){
  body::before{background:
    radial-gradient(520px 440px at 10% 6%, rgba(52,180,196,.10), transparent 70%),
    radial-gradient(480px 400px at 96% 34%, rgba(224,164,90,.05), transparent 72%),
    radial-gradient(560px 460px at 38% 96%, rgba(52,180,196,.07), transparent 72%)}
}
/* paper grain — whisper-quiet */
body::after{content:"";position:fixed;inset:0;z-index:200;pointer-events:none;opacity:.05;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
  background-size:180px 180px}
@media (prefers-color-scheme: dark){ body::after{opacity:.035} }
body.sheet-open{overflow:hidden}
::selection{background:var(--accentSoft);color:var(--accentInk)}
button{font:inherit;color:inherit}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:8px}
a{color:var(--accentText);text-decoration:none}

/* ---------- inline citations: 地名 + 上标数字 ---------- */
a.pl{color:inherit;text-decoration:none;white-space:nowrap;
  border-bottom:.5px solid color-mix(in srgb,var(--accent) 45%,transparent);
  padding:3px 0;margin:-3px 0;counter-increment:cite;
  -webkit-box-decoration-break:clone;box-decoration-break:clone}
a.pl::after{content:counter(cite);font-family:var(--mono);font-size:.6em;font-weight:600;
  color:var(--accentText);vertical-align:super;line-height:0;margin-left:1px;letter-spacing:0;
  font-variant-numeric:tabular-nums}
a.pl:active{background:var(--accentSoft);border-radius:3px}
.tabpage,.sheet{counter-reset:cite}
.dayrow a.pl{counter-increment:none;border-bottom:0}
.dayrow .dtitle a.pl,.dayrow .dsub a.pl{color:inherit;text-decoration:none;pointer-events:none}
.dayrow .dtitle a.pl::after,.dayrow .dsub a.pl::after{content:"";margin:0}

.num,.tnum,.price,.tm,.fn,.dnum,.dprog,.ring-num b,.cd-sub,.date,.ddate,.eyebrow,.seyebrow,.ver{
  font-variant-numeric:tabular-nums;font-feature-settings:"tnum" 1}
svg.ic{width:1em;height:1em;display:inline-block;vertical-align:-.14em;stroke:currentColor;fill:none;
  stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;flex:none}
.wrap{max-width:600px;margin:0 auto;min-height:100vh;position:relative;z-index:1;
  padding-bottom:calc(132px + env(safe-area-inset-bottom))}
.pad{padding-left:20px;padding-right:20px}

/* ============================================================
   LIQUID GLASS MATERIAL — one recipe, shared by every floating piece
   body (tint + blur + saturate) + specular rim (inset light/dark) +
   curved sheen (::after) + ambient double shadow.
   ============================================================ */
.countdown,.keycard,.qbtn,.mapbtn,.bigbtn,.acopy,.tabbar,.topbar.scrolled .inner,
.sheet,.plate,.sheet .sclose,.shot .cap,.hero .plate figcaption,.glass{
  position:relative;isolation:isolate;
  background:var(--glass);
  -webkit-backdrop-filter:blur(24px) saturate(180%);
  backdrop-filter:blur(24px) saturate(180%);
  box-shadow:
    inset 0 1px .5px var(--glassRing),
    inset 0 -1px 1px var(--glassInner),
    inset 0 0 0 .5px var(--glassEdge),
    var(--glassShadow);
}
.countdown::after,.keycard::after,.qbtn::after,.mapbtn::after,.bigbtn::after,.acopy::after,
.tabbar::after,.topbar.scrolled .inner::after,.shot .cap::after,.hero .plate figcaption::after,.glass::after{
  content:"";position:absolute;inset:0;z-index:-1;border-radius:inherit;pointer-events:none;
  background:linear-gradient(180deg,rgba(255,255,255,.55) 0%,rgba(255,255,255,.12) 15%,transparent 36%,rgba(255,255,255,.14) 100%)}
.sheet{background:linear-gradient(158deg,rgba(255,255,255,.74) 0%,rgba(255,255,255,.58) 100%);
  -webkit-backdrop-filter:blur(30px) saturate(190%) contrast(1.03);backdrop-filter:blur(30px) saturate(190%) contrast(1.03)}
.sheet::after{content:"";position:absolute;inset:0;z-index:-1;border-radius:inherit;pointer-events:none;
  background:linear-gradient(180deg,rgba(255,255,255,.55) 0%,transparent 9%)}
.plate::after{content:"";position:absolute;inset:0;z-index:1;border-radius:inherit;pointer-events:none;
  background:linear-gradient(180deg,rgba(255,255,255,.42) 0%,transparent 12%,transparent 88%,rgba(255,255,255,.12) 100%)}
@media (prefers-color-scheme: dark){
  .countdown::after,.keycard::after,.qbtn::after,.mapbtn::after,.bigbtn::after,.acopy::after,
  .tabbar::after,.topbar.scrolled .inner::after,.shot .cap::after,.hero .plate figcaption::after,.glass::after{
    background:linear-gradient(180deg,rgba(255,255,255,.16) 0%,rgba(255,255,255,.04) 14%,transparent 34%,rgba(255,255,255,.05) 100%)}
  .sheet::after{background:linear-gradient(180deg,rgba(255,255,255,.10) 0%,transparent 9%)}
  .plate::after{background:linear-gradient(180deg,rgba(255,255,255,.14) 0%,transparent 10%,transparent 90%,rgba(255,255,255,.05) 100%)}
}
@supports not ((-webkit-backdrop-filter: blur(1px)) or (backdrop-filter: blur(1px))){
  .countdown,.keycard,.qbtn,.mapbtn,.bigbtn,.acopy,.tabbar,.topbar.scrolled .inner,
  .sheet,.plate,.sheet .sclose,.shot .cap,.hero .plate figcaption,.glass{background:var(--card)}
}

/* ---------- 毛玻璃折叠导航（悬浮胶囊） ---------- */
.topbar{position:fixed;top:0;left:0;right:0;z-index:60;padding-top:calc(8px + env(safe-area-inset-top));
  background:transparent;pointer-events:none}
.topbar .inner{max-width:600px;margin:0 auto;width:fit-content;height:44px;display:flex;align-items:baseline;justify-content:center;gap:8px;
  padding:0 20px;border-radius:var(--r-cap);
  opacity:0;transform:translateY(6px) scale(.98);
  transition:opacity .4s var(--ease),transform .55s var(--ease)}
.topbar.scrolled .inner{opacity:1;transform:none;background:var(--glassBar)}
.topbar .nt{font-family:var(--serif);font-size:18px;font-weight:500;letter-spacing:-.01em}
.topbar .ns{font-family:var(--mono);font-size:10px;color:var(--ink3);letter-spacing:.08em}

/* ---------- 大标题页头（衬线） ---------- */
.largehead{padding:calc(88px + env(safe-area-inset-top)) 20px 34px}
.largehead .eyebrow{font-family:var(--mono);font-size:10.5px;font-weight:600;letter-spacing:.18em;
  color:var(--accentText);display:flex;align-items:center;gap:8px}
.largehead .eyebrow::before{content:"";width:18px;height:1px;background:var(--accent);display:inline-block}
.largehead h1{font-family:var(--serif);font-size:clamp(3.9rem,17.5vw,4.9rem);font-weight:500;
  letter-spacing:-.02em;line-height:1;margin:16px 0 14px;color:var(--ink)}
.largehead .sub{font-size:15px;font-weight:400;letter-spacing:.005em;color:var(--ink2);line-height:1.6;margin:0;
  padding-bottom:26px;border-bottom:.5px solid var(--line)}

/* ---------- 卡片：默认隐形，只留内容 ---------- */
.card{background:transparent;border:0;border-radius:0;box-shadow:none;overflow:visible;margin:0 0 26px}
.cardpad{padding:16px 0}
.rowline{display:flex;gap:12px;padding:14px 0;position:relative}
.rowline + .rowline::before{content:"";position:absolute;left:0;right:0;top:0;height:.5px;background:var(--line2)}
.cardfoot{padding:12px 0 0;font-size:12px;color:var(--ink3);letter-spacing:0;line-height:1.6}

/* ---------- Tab 页 ---------- */
.tabpage{display:none}
.tabpage.on{display:block;animation:tabIn .65s var(--ease)}
@keyframes tabIn{from{opacity:0;transform:translateY(18px) scale(.995)}to{opacity:1;transform:none}}

/* ---------- 行程 Hero：杂志封面 ---------- */
.hero{position:relative;padding:calc(80px + env(safe-area-inset-top)) 20px 0;background:transparent;overflow:visible}
.hero .ht{font-family:var(--mono);font-size:10.5px;font-weight:600;letter-spacing:.18em;
  color:var(--ink2);display:flex;align-items:center;line-height:1}
.hero .cursor{display:inline-block;width:7px;height:15px;background:var(--accent);margin-right:10px;
  vertical-align:-2px;animation:blink 1.15s steps(1) infinite}
@keyframes blink{0%,55%{opacity:1}56%,100%{opacity:0}}
.hero h1{font-family:var(--serif);font-size:clamp(4.5rem,21vw,5.6rem);font-weight:500;
  letter-spacing:-.025em;line-height:.96;margin:20px 0 16px;color:var(--ink)}
.hero .hsub{font-size:15.5px;font-weight:400;letter-spacing:.008em;color:var(--ink2);line-height:1.55;margin:0}
.hero .hsub .sep{color:var(--accent);margin:0 .45em;font-family:var(--mono)}
.hero .plate{margin:32px 0 0;padding:4px;border-radius:26px}
.hero .plate img{width:100%;height:238px;object-fit:cover;object-position:36% 50%;display:block;
  border-radius:22px;filter:saturate(.86) contrast(1.02)}
.hero .plate figcaption{position:absolute;left:18px;bottom:18px;z-index:2;font-family:var(--sans);font-style:normal;
  font-size:11px;color:var(--ink);padding:6px 12px;border-radius:var(--r-cap);letter-spacing:.01em;line-height:1.4;
  display:flex;align-items:center}
@media (prefers-color-scheme: dark){
  .countdown{background:linear-gradient(158deg,rgba(52,180,196,.22) 0%,rgba(20,28,32,.68) 100%)}
  .shot img{filter:saturate(.82) contrast(1.02) brightness(.86)}
}

/* ---------- 倒数胶囊 ---------- */
.countdown{display:flex;align-items:center;gap:18px;margin:34px 16px 46px;padding:16px 22px;border-radius:var(--r-cap);position:relative;z-index:2;
  background:linear-gradient(158deg,color-mix(in srgb,var(--accentSoft) 70%,white) 0%,rgba(255,255,255,.62) 100%)}
.ringwrap{position:relative;width:54px;height:54px;flex:none}
.ringwrap svg{width:54px;height:54px;transform:rotate(-90deg)}
.ring-bg{fill:none;stroke:var(--line);stroke-width:1.4}
.ring-fg{fill:none;stroke:var(--accent);stroke-width:1.6;stroke-linecap:round;transition:stroke-dashoffset 1.2s var(--ease)}
.ring-num{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}
.ring-num b{font-family:var(--serif);font-size:24px;font-weight:500;letter-spacing:-.02em}
.ring-num span{font-family:var(--mono);font-size:8px;font-weight:600;color:var(--ink3);margin-top:3px;letter-spacing:.08em}
.cd-info{min-width:0;flex:1}
.cd-title{font-family:var(--serif);font-size:20px;font-weight:500;letter-spacing:-.008em;line-height:1.25}
.cd-sub{font-family:var(--mono);font-size:10.5px;color:var(--ink2);letter-spacing:0;margin-top:4px;line-height:1.5}
.cd-meta{font-size:11.5px;color:var(--ink3);margin-top:5px;letter-spacing:0}

/* ---------- 章节 ---------- */
.section{padding:0 20px}
.sechead{display:flex;align-items:baseline;justify-content:space-between;padding:0 2px 16px}
.sechead h2{font-family:var(--serif);font-size:32px;font-weight:500;letter-spacing:-.015em;margin:0;line-height:1.12}
.sechead .cap{display:none}

/* ---------- 行程列表：目录，无卡片无分隔线 ---------- */
.card.daylist{background:transparent;border:0;border-radius:0;box-shadow:none;overflow:visible;margin-bottom:28px}
.daylist{padding:0}
.dayrow{display:flex;align-items:center;gap:18px;width:100%;padding:22px 2px;border:0;background:transparent;text-align:left;
  cursor:pointer;position:relative;min-height:94px;transition:opacity .3s var(--ease),transform .45s var(--ease)}
.dayrow:active{opacity:.55;transform:scale(.992)}
.dayrow .dnum{flex:none;width:52px;font-family:var(--serif);font-style:italic;font-size:36px;font-weight:400;
  letter-spacing:-.02em;color:var(--accentText);line-height:1;opacity:.92}
.dayrow.cur .dnum{color:var(--accent)}
.dayrow .dmid{flex:1;min-width:0}
.dayrow .ddate,.dayrow .dtitle,.dayrow .dsub{display:block}
.dayrow .ddate{font-family:var(--mono);font-size:10px;font-weight:500;letter-spacing:.14em;color:var(--ink3)}
.dayrow .dtitle{font-family:var(--serif);font-size:25px;font-weight:500;letter-spacing:-.014em;line-height:1.25;margin-top:5px}
.dayrow .dsub{font-size:13.5px;color:var(--ink2);letter-spacing:0;margin-top:5px;display:-webkit-box;-webkit-line-clamp:2;
  -webkit-box-orient:vertical;overflow:hidden;line-height:1.5;text-overflow:ellipsis}
.dayrow .dright{display:none}
.footnote{font-size:12px;color:var(--ink3);padding:6px 22px 40px;line-height:1.7;letter-spacing:0}
.footnote a.pl{color:var(--ink2)}

/* ---------- 预订 ---------- */
.brow{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding:4px 0 8px}
.brow .bt{font-family:var(--serif);font-size:22px;font-weight:500;letter-spacing:-.01em;line-height:1.3}
.brow .bt a.pl{white-space:nowrap;border-bottom:0}
.brow .bt a.pl::after{content:"";margin:0}
.brow .price{font-family:var(--mono);font-size:15px;font-weight:600;letter-spacing:-.02em;white-space:nowrap;color:var(--accentText)}
.bsub{font-size:13.5px;color:var(--ink2);letter-spacing:0;padding:2px 0 14px;line-height:1.65}
.chips{display:flex;flex-wrap:wrap;gap:6px;padding:0 0 14px}
.badge{font-family:var(--mono);font-size:9.5px;font-weight:600;letter-spacing:.06em;padding:4px 10px;border-radius:var(--r-cap);
  background:var(--accentSoft);color:var(--accentInk);white-space:nowrap}
.badge.warn{background:var(--warnSoft);color:var(--warn)}
.badge.gray{background:var(--line2);color:var(--ink2)}
.badge.ok{background:var(--accentSoft);color:var(--accentInk)}
.meta{display:grid;grid-template-columns:auto 1fr;gap:0 16px;font-size:14px;padding:0 0 12px;margin:0}
.meta dt{font-family:var(--mono);font-size:10px;letter-spacing:.08em;color:var(--ink3);padding:12px 0;text-transform:uppercase;align-self:center}
.meta dd{margin:0;padding:12px 0;min-width:0;letter-spacing:0;line-height:1.5}
.meta dt,.meta dd{position:relative}
.meta dt::before,.meta dd::before{content:"";position:absolute;left:0;right:0;top:0;height:.5px;background:var(--line2)}
.meta dt:first-of-type::before,.meta dd:first-of-type::before{display:none}
.flight{display:flex;align-items:center;gap:12px;padding:15px 0;position:relative;font-size:14px;letter-spacing:0}
.flight + .flight::before{content:"";position:absolute;left:0;right:0;top:0;height:.5px;background:var(--line2)}
.flight .fn{font-family:var(--mono);font-size:12.5px;font-weight:600;letter-spacing:.06em;min-width:50px;color:var(--accentText)}
.flight .rt{font-size:13.5px;color:var(--ink2);min-width:0}
.flight .tm{font-family:var(--mono);font-size:12px;letter-spacing:0;color:var(--ink2);margin-left:auto;white-space:nowrap}
.acopy{display:inline-flex;align-items:center;gap:6px;border:0;color:var(--ink);
  border-radius:var(--r-cap);min-height:44px;padding:0 16px;font-family:var(--mono);font-size:11px;font-weight:600;cursor:pointer;
  margin-left:8px;vertical-align:middle;transition:transform .35s var(--ease),opacity .3s var(--ease)}
.acopy:active{transform:scale(.95);opacity:.85}
.acopy.copied{color:var(--accentText)}
.btnrows{padding:10px 0 0;display:flex;flex-direction:column;gap:10px}
.btnrow2{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px 0 0}
.btnrows .btnrow2{padding:0}
.bigbtn{display:flex;align-items:center;justify-content:center;gap:8px;min-height:52px;border-radius:var(--r-cap);font-size:15px;
  font-weight:600;letter-spacing:.008em;cursor:pointer;border:0;width:100%;text-decoration:none;
  transition:transform .4s var(--ease),opacity .25s var(--ease),box-shadow .4s var(--ease)}
.bigbtn svg{width:16px;height:16px;stroke-width:1.7}
.bigbtn.primary{background:linear-gradient(180deg,color-mix(in srgb,var(--accent) 88%,white),var(--accent));color:var(--accentOn)}
.bigbtn.tinted{background:linear-gradient(158deg,color-mix(in srgb,var(--accentSoft) 55%,white),var(--accentSoft));color:var(--accentInk)}
.bigbtn.gray{background:var(--glass);color:var(--ink)}
.bigbtn:active{transform:scale(.97);opacity:.9}

/* ---------- 待确认 ---------- */
.pendlist{list-style:none;margin:0;padding:0;counter-reset:q}
.pendlist li{counter-increment:q;position:relative;padding:22px 0 22px 48px;font-size:15.5px;line-height:1.65;letter-spacing:0}
.pendlist li::before{content:counter(q,decimal-leading-zero);position:absolute;left:2px;top:24px;
  font-family:var(--serif);font-style:italic;font-size:20px;font-weight:400;color:var(--warn);letter-spacing:0;line-height:1}
.pendlist li b{font-weight:600;color:var(--warn)}

/* ---------- 交通速查（竖排条目） ---------- */
.trrow{padding:22px 0;position:relative}
.trrow + .trrow::before{content:"";position:absolute;left:0;right:0;top:0;height:.5px;background:var(--line2)}
.trr{font-family:var(--serif);font-size:20px;font-weight:500;letter-spacing:-.01em;line-height:1.35}
.trm{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 14px;margin-top:8px;font-size:14px;color:var(--ink2);line-height:1.5}
.trt{color:var(--ink);font-weight:500}
.trd{font-family:var(--mono);font-size:11.5px;color:var(--accentText);letter-spacing:0}
.trn{font-size:13px;color:var(--ink3);margin-top:8px;line-height:1.65;letter-spacing:0}

/* ---------- 链接列表 ---------- */
details.disc{position:relative}
details.disc + details.disc::before{content:"";position:absolute;left:0;right:0;top:0;height:.5px;background:var(--line2)}
details.disc summary{display:flex;align-items:center;gap:10px;padding:20px 2px;min-height:54px;cursor:pointer;list-style:none;
  font-size:15.5px;font-weight:500;letter-spacing:0}
details.disc summary::-webkit-details-marker{display:none}
details.disc summary .chev{margin-left:auto;color:var(--ink3);transition:transform .45s var(--ease);width:14px;height:14px;stroke-width:1.5}
details.disc summary .cnt{font-family:var(--mono);font-size:10.5px;color:var(--ink3)}
details.disc[open] summary .chev{transform:rotate(90deg)}
details.disc .body{padding:0 2px 16px;position:relative}
details.disc .body ul{margin:0;padding:4px 0 2px 18px;font-size:13.5px;line-height:1.7;color:var(--ink2)}
details.disc .body a.linkrow{display:flex;align-items:center;gap:8px;padding:13px 0;font-size:14px;color:var(--accentText);letter-spacing:0}
details.disc .body a.linkrow + a.linkrow{box-shadow:0 -.5px 0 var(--line2)}

/* ---------- Tab bar：悬浮玻璃胶囊 ---------- */
.tabbar{position:fixed;left:16px;right:16px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:70;
  max-width:480px;margin:0 auto;display:flex;justify-content:center;padding:0;height:64px;border-radius:var(--r-cap);
  background:var(--glassBar);-webkit-backdrop-filter:blur(26px) saturate(180%);backdrop-filter:blur(26px) saturate(180%)}
.tabbar .inner{display:grid;grid-template-columns:repeat(4,1fr);width:100%;height:64px;padding:5px}
.tab{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;border:0;background:transparent;
  color:var(--ink3);cursor:pointer;padding:4px 0 2px;position:relative;-webkit-appearance:none;min-width:0;border-radius:var(--r-cap);
  transition:transform .4s var(--ease),color .35s var(--ease)}
.tab svg{width:22px;height:22px;stroke-width:1.5;transition:opacity .3s var(--ease),color .3s var(--ease)}
.tab .tl{font-family:var(--sans);font-size:10px;font-weight:600;letter-spacing:.03em;transition:color .3s var(--ease)}
.tab.on{color:var(--accent)}
.tab.on::before{content:"";position:absolute;inset:3px 4px;border-radius:var(--r-cap);z-index:-1;
  background:var(--accentSoft);box-shadow:inset 0 .5px 0 rgba(255,255,255,.55)}
.tab.on .tl{color:var(--accentText)}
.tab:active{transform:scale(.94)}
.tab:active svg{opacity:.55}
.tab .tbadge{position:absolute;top:5px;left:calc(50% + 9px);min-width:15px;height:15px;border-radius:8px;background:var(--warn);
  color:var(--warnOn);font-family:var(--mono);font-size:8.5px;font-weight:600;display:grid;place-items:center;padding:0 3px;line-height:1}
.lgroups .items a{display:flex;align-items:center;gap:8px;padding:13px 2px;font-size:14px;color:var(--accentText);letter-spacing:0}
.lgroups .items a + a{box-shadow:0 -.5px 0 var(--line2)}

/* ---------- Sheets：一整块悬浮玻璃 ---------- */
.backdrop{position:fixed;inset:0;z-index:80;background:rgba(9,23,23,.34);opacity:0;pointer-events:none;
  transition:opacity .55s var(--ease);-webkit-backdrop-filter:blur(0);backdrop-filter:blur(0)}
.backdrop.show{opacity:1;pointer-events:auto;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
.sheet{position:fixed;left:8px;right:8px;bottom:0;z-index:90;max-width:584px;margin:0 auto;height:min(93vh,820px);
  border-radius:var(--r-sheet) var(--r-sheet) 0 0;
  transform:translateY(102%);transition:transform .68s var(--ease);display:flex;flex-direction:column;
  padding-bottom:env(safe-area-inset-bottom);will-change:transform;visibility:hidden}
.sheet.open{transform:translateY(0);visibility:visible}
.sheet.dragging{transition:none}
.sheet .grabzone{flex:none;padding:12px 0 6px;display:flex;justify-content:center;cursor:grab;touch-action:none}
.sheet .grab{width:34px;height:4px;border-radius:2px;background:var(--ink3);opacity:.3}
.sheet .shead{flex:none;position:relative;padding:2px 68px 18px 24px}
.sheet .seyebrow{font-family:var(--mono);font-size:10px;font-weight:600;letter-spacing:.16em;color:var(--accentText)}
.sheet h2{font-family:var(--serif);font-size:34px;font-weight:500;letter-spacing:-.018em;line-height:1.1;margin:8px 0 0}
.sheet .sclose{position:absolute;right:16px;top:0;width:44px;height:44px;border-radius:50%;border:0;
  color:var(--ink2);display:grid;place-items:center;cursor:pointer;
  transition:transform .4s var(--ease),opacity .3s var(--ease)}
.sheet .sclose:active{transform:scale(.9);opacity:.8}
.sheet .sclose svg{width:14px;height:14px;stroke-width:1.8}
.sheet .sscroll{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:18px 8px 30px;overscroll-behavior:contain}
.quickacts{display:flex;gap:10px;padding:0 12px 20px}
.qbtn{flex:1;display:flex;align-items:center;justify-content:center;gap:6px;min-height:46px;border-radius:var(--r-cap);
  border:0;color:var(--ink);font-family:var(--mono);font-size:11px;font-weight:600;letter-spacing:.02em;cursor:pointer;
  transition:transform .4s var(--ease),opacity .3s var(--ease)}
.qbtn:active{transform:scale(.97);opacity:.85}
.qbtn svg{width:14px;height:14px;stroke-width:1.7;color:var(--accent)}
.shot{position:relative;border-radius:26px;overflow:hidden;margin:0 12px 20px;box-shadow:0 0 0 .5px var(--glassEdge)}
.shot img{width:100%;height:184px;object-fit:cover;display:block}
.shot .cap{position:absolute;right:14px;bottom:14px;font-family:var(--sans);font-size:10px;color:var(--ink);
  padding:5px 11px;border-radius:var(--r-cap);letter-spacing:.01em;display:flex;align-items:center;line-height:1.4}
.shot .cap a.pl{color:inherit;border-bottom:0}
.shot .cap a.pl::after{content:"";margin:0}
.keycard{display:flex;align-items:center;gap:14px;padding:16px 20px;margin:0 12px 22px;border-radius:26px}
.keycard .badgeicon{flex:none;width:36px;height:36px;border-radius:50%;background:var(--accentSoft);color:var(--accentText);display:grid;place-items:center}
.keycard .badgeicon svg{width:16px;height:16px;stroke-width:1.7}
.keycard .lt{font-family:var(--mono);font-size:9.5px;font-weight:600;letter-spacing:.12em;color:var(--accentText);text-transform:uppercase}
.keycard .tx{font-family:var(--serif);font-size:18px;font-weight:500;letter-spacing:-.005em;line-height:1.45;margin-top:3px;text-wrap:balance}
.progressrow{display:flex;align-items:center;gap:12px;padding:16px 20px 4px}
.progressrow .plabel{font-family:var(--mono);font-size:10px;font-weight:600;color:var(--ink2);letter-spacing:.06em;white-space:nowrap}
.progressrow .pbar{flex:1;height:2px;border-radius:2px;background:var(--line);overflow:hidden}
.progressrow .pfill{height:100%;width:0%;border-radius:2px;background:var(--accent);transition:width .7s var(--ease)}
.progressrow .pnum{font-family:var(--mono);font-size:10.5px;font-weight:600;color:var(--ink2);min-width:28px;text-align:right}
.tl{list-style:none;margin:0;padding:0}
.tl li{display:flex;align-items:flex-start;gap:14px;padding:18px 20px;position:relative;cursor:pointer;min-height:64px;
  transition:opacity .3s var(--ease)}
.tl li + li::before{content:"";position:absolute;left:82px;right:20px;top:0;height:.5px;background:var(--line2)}
.tl li:active{opacity:.6}
.tl .tm{flex:none;width:48px;font-family:var(--mono);font-size:11.5px;font-weight:600;letter-spacing:0;color:var(--accentText);padding-top:4px}
.tl .bd{flex:1;min-width:0}
.tl .t1{font-size:16px;font-weight:400;letter-spacing:-.004em;line-height:1.55}
.tl .t2{font-size:13px;color:var(--ink2);letter-spacing:0;line-height:1.6;margin-top:4px}
.tl .ck{flex:none;width:24px;height:24px;border-radius:50%;border:1.5px solid color-mix(in srgb,var(--ink) 26%,transparent);margin-top:2px;display:grid;place-items:center;
  color:var(--accentOn);transition:background-color .4s var(--ease),border-color .4s var(--ease),transform .5s var(--ease)}
.tl .ck svg{width:11px;height:11px;stroke-width:2.2;opacity:0;transform:scale(.4);transition:opacity .3s var(--ease),transform .5s var(--ease)}
.tl li.done .t1,.tl li.done .tm{color:var(--ink3)}
.tl li.done .ck{background:var(--accent);border-color:var(--accent)}
.tl li.done .ck svg{opacity:1;transform:none}
.tl li:active .ck{transform:scale(.9)}
.warncard{margin:0 0 18px;padding:0 12px}
.warncard .wh{display:flex;align-items:center;gap:8px;padding:16px 8px 2px;font-family:var(--mono);font-size:9.5px;
  font-weight:600;letter-spacing:.12em;color:var(--warn);text-transform:uppercase}
.warncard .wh svg{width:14px;height:14px;stroke-width:1.8}
.warncard ul{list-style:none;margin:0;padding:4px 8px 6px}
.warncard li{position:relative;padding:10px 0 10px 14px;font-size:13.5px;line-height:1.65}
.warncard li::before{content:"";position:absolute;left:0;top:19px;width:4px;height:4px;border-radius:50%;background:var(--warn)}
.mapcard{margin:0 0 18px}
.maps{display:flex;flex-wrap:wrap;gap:8px;padding:6px 12px 4px}
.mapbtn{display:inline-flex;align-items:center;gap:5px;padding:8px 15px;min-height:44px;border-radius:var(--r-cap);
  color:var(--ink);font-size:12.5px;font-weight:500;letter-spacing:0;
  transition:transform .4s var(--ease),opacity .25s var(--ease)}
.mapbtn svg{width:12px;height:12px;stroke-width:1.8;color:var(--accent)}
.mapbtn:active{transform:scale(.96);opacity:.85}
.mapnote{font-family:var(--mono);font-size:9.5px;color:var(--ink3);padding:6px 20px 14px;letter-spacing:.04em}
.taxi{padding:16px 20px 6px;text-align:center;position:relative}
.taxi::before{content:"";position:absolute;left:20px;right:20px;top:0;height:.5px;background:var(--line2)}
.taxi .l{font-family:var(--mono);font-size:9px;letter-spacing:.12em;color:var(--ink3);text-transform:uppercase;margin-bottom:4px}
.taxi .jp{font-family:var(--serif);font-size:17px;font-weight:500;letter-spacing:0}
.sheet .note{font-size:11.5px;color:var(--ink3);padding:6px 20px 16px;letter-spacing:0;line-height:1.65}

@media (prefers-color-scheme: dark){
  .countdown{background:linear-gradient(158deg,rgba(52,180,196,.20) 0%,rgba(20,28,32,.72) 100%)}
  .ring-bg{stroke:rgba(255,255,255,.16)}
}

/* ---------- 页脚 ---------- */
footer{padding:24px 22px 16px;color:var(--ink3);font-size:11px;line-height:1.8;letter-spacing:0}
footer .ver{margin-top:12px;font-family:var(--mono);font-size:9.5px;letter-spacing:.08em;opacity:.8}

/* ---------- 响应式 ---------- */
@media (min-width:600px){
  .hero .plate img{height:310px}
  .sheet{height:min(88vh,840px)}
}
/* ---------- 无障碍 ---------- */
@media (prefers-reduced-motion: reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation:none !important;transition:none !important}
  .tl li:active,.mapbtn:active,.qbtn:active,.bigbtn:active,.acopy:active,.tab:active,.tab:active svg,.dayrow:active,.sheet .sclose:active{transform:none}
  .hero .cursor{animation:none}
}
@media (prefers-reduced-transparency: reduce){
  .countdown,.keycard,.qbtn,.mapbtn,.bigbtn,.acopy,.tabbar,.topbar.scrolled .inner,
  .sheet,.plate,.sheet .sclose,.shot .cap,.hero .plate figcaption,.glass{
    -webkit-backdrop-filter:none;backdrop-filter:none;background:var(--card)}
  .countdown::after,.keycard::after,.qbtn::after,.mapbtn::after,.bigbtn::after,.acopy::after,
  .tabbar::after,.topbar.scrolled .inner::after,.sheet::after,.plate::after,.shot .cap::after,.hero .plate figcaption::after{display:none}
  .backdrop.show{background:rgba(9,23,23,.55)}
}
@media (prefers-contrast: more){
  :root{--line:#8A9494;--line2:#B8BDBD;--ink2:var(--ink);--ink3:#3A4747;--glassEdge:rgba(9,23,23,.55)}
  .card,.shot{box-shadow:0 0 0 1px var(--line)}
}
@media (prefers-color-scheme: dark) and (prefers-contrast: more){
  :root{--line:#6E7A7F;--line2:#3E4A4F;--ink2:var(--ink);--ink3:#C8CDD0;--glassEdge:rgba(255,255,255,.5)}
}
"""


def esc(s): return html.escape(str(s), quote=True)


def link_html(item):
    icon, label, url, kind = item
    if kind == "tel":
        return f'<a href="{esc(url)}">{esc(icon)} <span>{label}</span></a>'
    return f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(icon)} <span>{label}</span></a>'


# ---------------------------------------------------------------- 地点 → 谷歌地图
# 日本地点用日文原名；没把握精确点位的一律用通用搜索链接（不编坐标）
PLACES = {
 "新千歳机场": "新千歳空港",
 "新千歳空港": "新千歳空港",
 "新千歳": "新千歳空港",
 "空港": "新千歳空港",
 "羽田机场": "羽田空港 第1ターミナル",
 "羽田 T1": "羽田空港 第1ターミナル",
 "羽田": "羽田空港",
 "札幌站": "JR札幌駅",
 "札幌駅": "JR札幌駅",
 "札幌市中央区": "札幌市中央区",
 "大通公园": "大通公園",
 "大通公園": "大通公園",
 "大通": "大通公園",
 "すすきの": "すすきの 札幌",
 "小樽站": "JR小樽駅",
 "小樽駅": "JR小樽駅",
 "小樽运河": "小樽運河",
 "小樽運河": "小樽運河",
 "堺町通り": "小樽 堺町通り",
 "堺町通": "小樽 堺町通り",
 "堺町": "小樽 堺町通り",
 "寿司屋通り": "小樽 寿司屋通り",
 "LeTAO": "ルタオ 本店 小樽",
 "音乐盒堂": "小樽オルゴール堂 本館",
 "二条市場": "二条市場 札幌",
 "札幌市時計台": "札幌市時計台",
 "時計台": "札幌市時計台",
 "大丸": "大丸札幌店",
 "PARCO": "札幌PARCO",
 "狸小路": "狸小路商店街",
 "白い恋人パーク": "白い恋人パーク",
 "千歳駅前": "千歳駅前",
 "千歳駅": "JR千歳駅",
 "千歳站前": "千歳駅前",
 "千歳站": "JR千歳駅",
 "支笏湖バスターミナル": "支笏湖温泉バスターミナル",
 "支笏湖巴士站": "支笏湖温泉バスターミナル",
 "支笏湖站": "支笏湖温泉バスターミナル",
 "支笏湖温泉街": "支笏湖温泉街",
 "温泉街": "支笏湖温泉街",
 "丸駒温泉旅館": "丸駒温泉旅館",
 "丸駒温泉": "丸駒温泉旅館",
 "丸駒": "丸駒温泉旅館",
 "游客中心": "支笏湖ビジターセンター",
 "支笏湖温泉": "支笏湖温泉",
 "支笏湖": "支笏湖",
}
_PLACE_RE = re.compile("(" + "|".join(re.escape(k) for k in sorted(PLACES, key=len, reverse=True)) + ")")
_MAP = "https://www.google.com/maps/search/?api=1&query="

def map_url(name):
    return _MAP + _q(PLACES[name])

def _linkify_text(txt):
    def rep(m):
        name = m.group(0)
        return f'<a class="pl" href="{esc(map_url(name))}" target="_blank" rel="noopener">{name}</a>'
    return _PLACE_RE.sub(rep, txt)

def linkify_body(doc):
    """把正文文字节点里的地名变成谷歌地图链接；跳过已有 <a>、脚本、样式、head。"""
    i = doc.index("</head>")
    head, body = doc[:i], doc[i:]
    parts = re.split(r"(<[^>]+>)", body)
    out, in_a, skip, depth_skip = [], False, False, 0
    for p in parts:
        if p.startswith("<"):
            low = p.lower()
            if low.startswith("<a ") or low == "<a>" or low.startswith("<a\n"):
                in_a = True
            elif low.startswith("</a"):
                in_a = False
            elif low.startswith("<script") or low.startswith("<style") or low.startswith("<title") or low.startswith("<h1") or low.startswith("<h2"):
                skip = True
            elif low.startswith("</script") or low.startswith("</style") or low.startswith("</title") or low.startswith("</h1") or low.startswith("</h2"):
                skip = False
            out.append(p)
        else:
            out.append(p if (in_a or skip) else _linkify_text(p))
    return head + "".join(out)


def build():
    CHEV = '<svg class="ic chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
    CHECK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
    PIN = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6.2 7-11.2A7 7 0 0 0 5 9.8C5 14.8 12 21 12 21z"/><circle cx="12" cy="10" r="2.4"/></svg>'
    BOLT = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2L4.5 13.5H11L10 22l9-12h-6.5L13 2z"/></svg>'
    WARN = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5L22 20H2L12 3.5z"/><path d="M12 10v4.5"/><circle cx="12" cy="17" r=".6"/></svg>'
    XCLOSE = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    LINKIC = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1.4 1.4"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1.4-1.4"/></svg>'
    PHONE = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h3.5l1.8 4.4-2.1 1.5a11.5 11.5 0 0 0 5.9 5.9l1.5-2.1L20 15.5V19a1.5 1.5 0 0 1-1.6 1.5C10.6 20 4 13.4 3.5 5.6A1.5 1.5 0 0 1 5 4z"/></svg>'
    GLOBE = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.7 12h16.6M12 3.5c2.4 2.4 3.6 5.3 3.6 8.5s-1.2 6.1-3.6 8.5c-2.4-2.4-3.6-5.3-3.6-8.5S9.6 5.9 12 3.5z"/></svg>'
    VAN = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 7h11l3.5 4h2.5v5h-2M3.5 16V7"/><circle cx="7.5" cy="16.5" r="2"/><circle cx="16.5" cy="16.5" r="2"/><path d="M9.5 16.5h5"/></svg>'
    COPYI = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" style="width:12px;height:12px"><rect x="8" y="8" width="11" height="11" rx="2.5"/><path d="M16 8V6.5A2.5 2.5 0 0 0 13.5 4h-7A2.5 2.5 0 0 0 4 6.5v7A2.5 2.5 0 0 0 6.5 16H8"/></svg>'

    DAY_IMGS = {
        1: ("assets/img/d1_station.jpg", "雪中的札幌站（资料图）"),
        2: ("assets/img/d2_otaru.jpg", "小樽運河（资料图）"),
        3: ("assets/img/d3_clock.jpg", "札幌市時計台"),
        4: ("assets/img/d4_winter.jpg", "支笏湖 露天風呂（AI 原创图）"),
        5: ("assets/img/d5_jal.jpg", "新千歳空港 JAL A350（资料图）"),
    }

    dayrows = "".join(
        f'<button class="dayrow" type="button" data-day="{d["n"]}">'
        f'<span class="dnum">0{d["n"]}</span>'
        f'<span class="dmid"><span class="ddate">{esc(d["date"])} · {esc(d["wd"])}</span>'
        f'<span class="dtitle">{esc(d["title"])}</span>'
        f'<span class="dsub">{esc(d["key"])}</span></span>'
        f'<span class="dright"><span class="dprog" data-prog="{d["n"]}">0/0</span>{CHEV}</span></button>'
        for d in DAYS
    )

    sheets = []
    for d in DAYS:
        img, cap = DAY_IMGS[d["n"]]
        rows = "".join(
            f'<li data-k="d{d["n"]}-{j}"><div class="tm">{esc(t)}</div>'
            f'<div class="bd"><div class="t1">{t1}</div>'
            + (f'<div class="t2">{t2}</div>' if t2 else '')
            + f'</div><span class="ck" aria-hidden="true">{CHECK}</span></li>'
            for j, (t, t1, t2) in enumerate(d["rows"])
        )
        tips = "".join(f"<li>{esc(x)}</li>" for x in d["tips"])
        pend = ""
        if d["pending"]:
            pend = ('<div class="card warncard"><div class="wh">' + WARN + '待确认</div><ul>'
                    + "".join(f"<li>{esc(p)}</li>" for p in d["pending"]) + "</ul></div>")
        taxi = ""
        if d.get("taxi"):
            taxi = (f'<div class="taxi"><div class="l">给出租车司机看</div>'
                    f'<div class="jp">{esc(d["taxi"])}</div></div>')
        maps = "".join(
            f'<a class="mapbtn" href="{esc(mp(q))}" target="_blank" rel="noopener">{PIN}{esc(lbl)}</a>'
            for lbl, q in d["maps"]
        )
        dlinks = "".join(link_html(x) for x in DAY_LINKS[d["n"]])
        sheets.append(f"""
<div class="sheet" id="sheet-{d["n"]}" role="dialog" aria-modal="true" aria-label="{esc(d["date"])} {esc(d["title"])}">
  <div class="grabzone" data-drag><span class="grab"></span></div>
  <div class="shead" data-drag>
    <div class="seyebrow">DAY 0{d["n"]} · {esc(d["date"])} · {esc(d["wd"])}</div>
    <h2>{esc(d["title"])}</h2>
    <button class="sclose" type="button" data-close aria-label="关闭">{XCLOSE}</button>
  </div>
  <div class="sscroll">
    <div class="quickacts">
      <button class="qbtn" type="button" data-jump="maps-{d["n"]}">{PIN}地图 · {len(d["maps"])}</button>
      <button class="qbtn" type="button" data-jump="links-{d["n"]}">{LINKIC}链接 · {len(DAY_LINKS[d["n"]])}</button>
    </div>
    <figure class="shot">
      <img src="{esc(img)}" alt="{esc(cap)}" loading="lazy" decoding="async" width="1100" height="620">
      <span class="cap">{esc(cap)}</span>
    </figure>
    <div class="card keycard">
      <span class="badgeicon">{BOLT}</span>
      <div><div class="lt">今日关键 · {esc(d["tag"])}</div><div class="tx">{esc(d["key"])}</div></div>
    </div>
    <div class="card">
      <ul class="tl">{rows}</ul>
      <div class="progressrow">
        <span class="plabel">今天进度</span>
        <span class="pbar"><span class="pfill" data-fill="{d["n"]}"></span></span>
        <span class="pnum" data-pnum="{d["n"]}">0/{len(d["rows"])}</span>
      </div>
    </div>
    {pend}
    <div class="card">
      <details class="disc">
        <summary>注意事项 <span class="cnt">{len(d["tips"])}</span>{CHEV}</summary>
        <div class="body"><ul>{tips}</ul></div>
      </details>
    </div>
    <div class="card mapcard" id="maps-{d["n"]}">
      <div class="maps">{maps}</div>
      <div class="mapnote">按当天时间顺序</div>
      {taxi}
    </div>
    <div class="card" id="links-{d["n"]}">
      <details class="disc">
        <summary>这一天的链接 <span class="cnt">{len(DAY_LINKS[d["n"]])}</span>{CHEV}</summary>
        <div class="body">{dlinks}</div>
      </details>
    </div>
    <div class="note">点时间轴可打勾（存在本机）· {esc(d["next_hint"])}</div>
  </div>
</div>""")

    stays = f"""
  <section class="section">
    <div class="sechead"><h2>住宿</h2><span class="cap">2 STAYS</span></div>
    <div class="card">
      <div class="brow"><span class="bt">Airbnb 札幌市中央区</span><span class="price">149,230 円</span></div>
      <div class="chips"><span class="badge ok">已付</span><span class="badge warn">入住信息待确认</span></div>
      <div class="bsub">12/25 – 12/28 ・ 3 晚 ・ 3 人 ・ 12/9 三菱UFJ-JCB デビット 海外利用分</div>
      <div class="btnrows">
        <a class="bigbtn tinted" href="https://www.airbnb.jp/trips/v2/upcoming" target="_blank" rel="noopener">{GLOBE}打开 Airbnb「我的行程」</a>
      </div>
    </div>
    <div class="card">
      <div class="brow"><span class="bt">湖畔の宿 支笏湖 丸駒温泉旅館</span><span class="price">92,850 円</span></div>
      <div class="chips"><span class="badge gray">現地決済</span></div>
      <div class="bsub">12/28 – 12/29 ・ 1 晚 ・ 男 2・女 1 ・ 湖側和室・朝夕食付<br>预约号 <b style="font-variant-numeric:tabular-nums">9661</b><button class="acopy" type="button" data-copy="9661"><span class="clabel">{COPYI}复制</span></button></div>
      <dl class="meta">
        <dt>入住／退房</dt><dd>15:00 入 ・ 10:00 出</dd>
        <dt>付款</dt><dd>現地決済 ＋ 宿泊税</dd>
        <dt>禁煙</dt><dd><span style="color:var(--orange);font-weight:600">未写明 → 电话确认</span></dd>
      </dl>
      <div class="btnrows">
        <div class="btnrow2">
          <a class="bigbtn primary" href="tel:0123252341">{PHONE}打电话</a>
          <a class="bigbtn gray" href="https://www.marukoma.co.jp/" target="_blank" rel="noopener">{GLOBE}官网</a>
        </div>
        <a class="bigbtn tinted" href="https://inquiry2.talkappi.com/inquiry/input?id=93fb704f932f99b3&amp;member_id=ffbcf4c4-0e92-c303-5cc7-6efac4ece858&amp;facility_cd=marukoma-hp&amp;lang_cd=ja&amp;channel=wb&amp;line_id=" target="_blank" rel="noopener">{VAN}送迎 WEB 预约</a>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="sechead"><h2>航班</h2><span class="cap">JAL · ¥7,017</span></div>
    <div class="card">
      <div class="brow"><span class="bt">机票 · JAL 订单</span><span class="price">7,017 円</span></div>
      <div class="chips"><span class="badge ok">已订</span></div>
      <div class="flight"><span class="fn">JL513</span><span class="rt">12/25 羽田 → 新千歳</span><span class="tm">11:30 <span class="ar">→</span> 13:10</span></div>
      <div class="flight"><span class="fn">JL518</span><span class="rt">12/29 新千歳 → 羽田</span><span class="tm">17:10 <span class="ar">→</span> 19:00</span></div>
      <div class="cardfoot">没有确认邮件在邮箱里（8 个账号都查过）；以 JAL 订单为准</div>
    </div>
    <div class="card">
      <div class="brow"><span class="bt">住宿合计</span><span class="price">242,080 円</span></div>
      <div class="bsub">149,230（已付）＋ 92,850（現地決済＋宿泊税）</div>
    </div>
  </section>"""

    pend_items = [
        "<b>丸駒送迎 WEB 事前预约</b>：12/28 15:27 去程 ／ 回程约 10:00 —— 表单在预订页住宿卡，还没提交",
        "<b>丸駒「湖側和室」禁煙</b>未写明 → 打 <span style=\"white-space:nowrap\">0123-25-2341</span> 确认",
        "<b>Airbnb 入住信息</b>：地址・入住方式・退房时间都不知道 → Airbnb App 里取",
        "<b>12/25 羽田国际转国内</b>：转机时间够不够，确认一下",
        "<b>12/29 19:00 到羽田后</b>：回中国怎么接（未定）",
    ]
    pending_sec = f"""
  <section class="section">
    <div class="card"><ol class="pendlist">{''.join(f'<li>{x}</li>' for x in pend_items)}</ol></div>
  </section>
  <div class="footnote">待确认的 5 项在落实之前都不是事实；确认后可在滴答或备忘里处理。</div>"""

    tr = [
        ("新千歳空港 → 札幌", "JR 快速エアポート", "约 40 分", "1,230 円／人", "12/25 14:00 ・ 每 12–15 分一班，自由席"),
        ("札幌 → 小樽", "JR 快速列车", "32–40 分", "800 円／人", "12/26 09:30 ・ 坐右侧靠海"),
        ("札幌 → 千歳", "JR 快速列车", "约 31 分", "1,040 円／人", "12/28 13:00"),
        ("千歳駅前 → 支笏湖", "北海道中央バス 3 号站台", "44 分", "1,140 円／人", "12/28 14:43 発 → 15:27 着 ・ 一天 4 班：8:38／11:48／14:43／16:45"),
        ("支笏湖 → 丸駒温泉", "旅馆免费送迎", "20 分", "免费", "仅 15:27／17:30 ・ 需 WEB 事前预约（待确认）"),
        ("支笏湖 → 新千歳空港", "北海道中央バス", "约 49 分", "1,260 円／人", "12/29 12:50 発 → 13:39 着"),
    ]
    rows_html = "".join(
        f'<div class="trrow"><div class="trr">{esc(a)}</div>'
        f'<div class="trm"><span class="trt">{esc(b)}</span><span class="trd">{esc(c)}</span><span class="trd">{esc(d)}</span></div>'
        f'<div class="trn">{esc(e)}</div></div>'
        for a, b, c, d, e in tr
    )
    lgroups = "".join(
        f'<details><summary>{esc(name)} <span class="cnt">{len(items)}</span>{CHEV}</summary><div class="items" style="padding:0 16px 8px">'
        + "".join(link_html(x) for x in items) + "</div></details>"
        for name, items in LINK_GROUPS
    )
    transit_sec = f"""
  <section class="section">
    <div class="sechead"><h2>交通</h2><span class="cap">TRANSIT</span></div>
    <div class="card trlist">{rows_html}</div>
  </section>
  <section class="section">
    <div class="sechead"><h2>链接</h2><span class="cap">LINKS</span></div>
    <div class="card lgroups">{lgroups}</div>
  </section>"""

    icons = {
        "itinerary": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="4.5"/><path d="M8 9h8M8 12.5h8M8 16h5"/></svg>',
        "book": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="5" width="16" height="15" rx="4.5"/><path d="M8 3.5v3M16 3.5v3M4 10h16M9.3 14.6l2 2 3.6-4.1"/></svg>',
        "todo": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.8v5"/><circle cx="12" cy="16.2" r=".7" fill="currentColor" stroke="none"/></svg>',
        "quick": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M15.4 8.6l-2.1 5.4-5.4 2.1 2.1-5.4z"/></svg>',
    }

    footer = f"""
<footer>
  北海道 · 2026 冬 · 12月25日 – 29日<br>
  资料来源：Obsidian《202612🎯爸妈日本旅游》＋ v3 实际预订版。已订金额・航班号・预约号照抄原始记录；标「待确认」的条目尚未确认，不是事实。<br>
  图片：Wikimedia Commons（CC）／旅馆官网；封面与支笏湖图为 AI 原创。
  <div class="ver">v12 · 2026-12-14 23:05</div>
</footer>"""

    js = r"""
(function(){
  var $=function(s,r){return (r||document).querySelector(s)};
  var $$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var topbar=$('#topbar'), navTitle=$('#navTitle'), navSub=$('#navSub');
  var backdrop=$('#backdrop');
  var openSheetEl=null;

  /* ---------- 勾选状态 ---------- */
  var KEY='trip-dec2026-v7-done';
  var done={}; try{done=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
  function dayStats(n){
    var lis=$$('.tl li[data-k^="d'+n+'-"]');
    var d=0; lis.forEach(function(li){ if(li.classList.contains('done')) d++; });
    return {done:d,total:lis.length};
  }
  function refreshProgress(n){
    var s=dayStats(n);
    var prog=$('[data-prog="'+n+'"]'); if(prog) prog.textContent=s.done+'/'+s.total;
    var pnum=$('[data-pnum="'+n+'"]'); if(pnum) pnum.textContent=s.done+'/'+s.total;
    var fill=$('[data-fill="'+n+'"]'); if(fill) fill.style.width=(s.total? (s.done/s.total*100):0)+'%';
  }
  $$('.tl li').forEach(function(li){
    var k=li.dataset.k; if(done[k]) li.classList.add('done');
    li.addEventListener('click',function(){
      li.classList.toggle('done'); done[k]=li.classList.contains('done');
      try{localStorage.setItem(KEY,JSON.stringify(done))}catch(e){}
      refreshProgress(+k.split('-')[0].slice(1));
    });
  });
  [1,2,3,4,5].forEach(refreshProgress);

  /* ---------- 倒数环 ---------- */
  (function(){
    var start=Date.UTC(2026,11,24,15,0,0); /* 12/25 00:00 JST */
    var end=Date.UTC(2026,11,29,14,59,0);   /* 12/29 23:59 JST */
    var dayMs=86400000, now=Date.now();
    var num=$('#cdNum'), unit=$('#cdUnit'), title=$('#cdTitle'), sub=$('#cdSub');
    var C=2*Math.PI*52, ring=$('#ringFg');
    if(!ring) return;
    ring.style.strokeDasharray=C.toFixed(1);
    var n, frac, t, u, s;
    if(now<start){
      n=Math.ceil((start-now)/dayMs);
      frac=Math.max(.06,Math.min(1,1-n/60));
      t='距出发'; u='天'; s='2026年12月25日 · 羽田 11:30 起飞';
    }else if(now<=end){
      n=Math.floor((now-start)/dayMs)+1;
      frac=Math.min(1,n/5);
      t='行程进行中'; u='/ 5 天'; s='第 '+n+' 天 · 12月'+(24+n)+'日';
    }else{
      n=5; frac=1; t='行程已结束'; u='天'; s='2026年12月25日 – 29日';
    }
    num.textContent=n; unit.textContent=u; title.textContent=t; sub.textContent=s;
    ring.style.strokeDashoffset=(C*(1-frac)).toFixed(1);
  })();

  /* ---------- Tab 切换 ---------- */
  var TABMETA={
    itinerary:{t:'北海道',s:'2026 冬 · 12.25 – 12.29'},
    book:{t:'预订',s:'2 处住宿 · 2 段航班'},
    todo:{t:'待确认',s:'5 项'},
    quick:{t:'速查',s:'交通 · 链接'}
  };
  var tabs=$$('.tabbtn'), pages=$$('.tabpage');
  function switchTab(name,animate){
    tabs.forEach(function(t){
      var on=t.dataset.tab===name;
      t.classList.toggle('on',on); t.setAttribute('aria-selected',on?'true':'false');
    });
    pages.forEach(function(p){ p.classList.toggle('on',p.id==='tab-'+name); });
    var m=TABMETA[name]||TABMETA.itinerary;
    navTitle.textContent=m.t; navSub.textContent=m.s;
    if(animate){ window.scrollTo({top:0,behavior:'instant'}); }
    updateBar();
  }
  tabs.forEach(function(t){ t.addEventListener('click',function(){ switchTab(t.dataset.tab,true); }); });

  /* ---------- 顶部折叠材质 ---------- */
  var ticking=false;
  function updateBar(){
    var page=$('.tabpage.on'); if(!page) return;
    var head=page.querySelector('.hero, .largehead');
    var th=head&&head.classList.contains('hero')?120:60;
    var sc=!!(head && head.getBoundingClientRect().bottom<=th);
    topbar.classList.toggle('scrolled',sc);
  }
  window.addEventListener('scroll',function(){
    if(ticking) return; ticking=true;
    requestAnimationFrame(function(){ ticking=false; updateBar(); });
  },{passive:true});
  window.addEventListener('resize',updateBar);

  /* ---------- Sheets ---------- */
  function openSheet(n){
    var s=$('#sheet-'+n); if(!s) return;
    closeSheet(true);
    openSheetEl=s;
    s.style.transition=''; s.style.transform=''; s.style.visibility='';
    s.scrollTop=0;
    var sc=s.querySelector('.sscroll'); if(sc) sc.scrollTop=0;
    backdrop.classList.add('show');
    requestAnimationFrame(function(){ s.classList.add('open'); });
    document.body.classList.add('sheet-open');
  }
  function closeSheet(instant){
    if(!openSheetEl) return;
    var s=openSheetEl; openSheetEl=null;
    if(instant){
      s.style.transition='none'; s.classList.remove('open');
      s.style.visibility=''; s.style.transform='';
      requestAnimationFrame(function(){ s.style.transition=''; });
    }else{
      s.style.transition=''; s.style.transform=''; s.classList.remove('open');
    }
    backdrop.classList.remove('show');
    document.body.classList.remove('sheet-open');
  }
  $$('.dayrow').forEach(function(b){ b.addEventListener('click',function(){ openSheet(b.dataset.day); }); });
  $$('[data-close]').forEach(function(b){ b.addEventListener('click',function(){ closeSheet(); }); });
  backdrop.addEventListener('click',function(){ closeSheet(); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape') closeSheet(); });

  /* 下拉关闭（1:1 跟随 + 速度判定 + 弹性回位） */
  $$('[data-drag]').forEach(function(zone){
    var sheet=zone.closest('.sheet'); var startY=0,lastY=0,lastT=0,vel=0,dragging=false,dy=0;
    zone.addEventListener('pointerdown',function(e){
      if(e.target.closest('[data-close]')) return;
      if(!sheet.classList.contains('open')) return;
      dragging=true; startY=e.clientY; lastY=e.clientY; lastT=performance.now(); vel=0; dy=0;
      sheet.classList.add('dragging');
      try{ zone.setPointerCapture(e.pointerId); }catch(err){}
    });
    zone.addEventListener('pointermove',function(e){
      if(!dragging) return;
      dy=Math.max(0,e.clientY-startY);
      var now=performance.now();
      if(now-lastT>0){ vel=(e.clientY-lastY)/(now-lastT); lastY=e.clientY; lastT=now; }
      sheet.style.transform='translateY('+dy+'px)';
      backdrop.style.opacity=String(Math.max(0,1-dy/500));
    });
    function endDrag(e){
      if(!dragging) return; dragging=false;
      sheet.classList.remove('dragging');
      backdrop.style.opacity='';
      if(dy>120 || vel>0.55){
        sheet.style.transition='transform .5s cubic-bezier(.16,1,.3,1)';
        sheet.style.transform='translateY(100%)';
        setTimeout(function(){
          if(openSheetEl===sheet){
            openSheetEl=null;
            sheet.classList.remove('open');
            sheet.style.transition=''; sheet.style.transform='';
            backdrop.classList.remove('show');
            document.body.classList.remove('sheet-open');
          }
        },500);
      }else{
        sheet.style.transform='';
      }
    }
    zone.addEventListener('pointerup',endDrag);
    zone.addEventListener('pointercancel',endDrag);
  });

  /* 回到顶部/滚到卡片 */
  $$('[data-jump]').forEach(function(b){
    b.addEventListener('click',function(){
      var t=document.getElementById(b.dataset.jump);
      var sc=openSheetEl&&openSheetEl.querySelector('.sscroll');
      if(t && sc){
        var top=t.offsetTop-(openSheetEl.querySelector('.shead').offsetHeight||0)-56;
        sc.scrollTo({top:Math.max(0,top),behavior:reduce?'auto':'smooth'});
      }
    });
  });

  /* 一键复制预约号 */
  $$('[data-copy]').forEach(function(b){
    var lab=b.querySelector('.clabel'), orig=lab?lab.textContent:'复制';
    b.addEventListener('click',function(){
      var text=b.dataset.copy;
      function ok(){
        b.classList.add('copied'); if(lab) lab.textContent='已复制';
        setTimeout(function(){ b.classList.remove('copied'); if(lab) lab.textContent=orig; },1600);
      }
      if(navigator.clipboard && navigator.clipboard.writeText){
        navigator.clipboard.writeText(text).then(ok,fallback);
      }else{ fallback(); }
      function fallback(){
        try{
          var ta=document.createElement('textarea'); ta.value=text; ta.style.position='fixed'; ta.style.opacity='0';
          document.body.appendChild(ta); ta.select(); document.execCommand('copy'); document.body.removeChild(ta); ok();
        }catch(e){}
      }
    });
  });

  /* 初始 tab */
  var hash=(location.hash||'').replace('#','');
  if(['itinerary','book','todo','quick'].indexOf(hash)<0) hash='itinerary';
  switchTab(hash,false);
  window.addEventListener('load',updateBar);

  /* PWA */
  if('serviceWorker' in navigator){
    window.addEventListener('load',function(){
      navigator.serviceWorker.register('./sw.js').catch(function(){});
    });
  }
})();
"""

    manifest = """{
  "name": "北海道 · 2026 冬",
  "short_name": "北海道",
  "description": "2026年12月25–29日 和爸妈的北海道行程：札幌 3 晚 + 支笏湖丸駒温泉 1 晚。",
  "lang": "zh-CN",
  "start_url": "./",
  "scope": "./",
  "display": "standalone",
  "orientation": "portrait",
  "background_color": "#FBFAF4",
  "theme_color": "#FBFAF4",
  "icons": [
    {"src": "assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
    {"src": "assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}
  ]
}
"""
    sw = """/* 北海道 · 2026 冬 — v12 service worker
   navigation & index.html: network-first (2.5s timeout) -> cache
   static assets: stale-while-revalidate
*/
const CACHE = 'trip-dec2026-v12';
const SHELL = [
  './', './index.html', './manifest.webmanifest',
  './assets/img/hero_app.jpg',
  './assets/img/d1_station.jpg', './assets/img/d2_otaru.jpg', './assets/img/d3_clock.jpg',
  './assets/img/d4_winter.jpg', './assets/img/d5_jal.jpg',
  './assets/icon-192.png', './assets/icon-512.png', './assets/apple-touch-icon.png'
];
self.addEventListener('install', function(event){
  event.waitUntil(
    caches.open(CACHE).then(function(c){ return c.addAll(SHELL); }).then(function(){ return self.skipWaiting(); })
  );
});
self.addEventListener('activate', function(event){
  event.waitUntil(
    caches.keys().then(function(keys){
      return Promise.all(keys.filter(function(k){ return k !== CACHE; }).map(function(k){ return caches.delete(k); }));
    }).then(function(){ return self.clients.claim(); })
  );
});
function isNavigation(req, url){
  return req.mode === 'navigate' || url.pathname.endsWith('/') || url.pathname.endsWith('/index.html');
}
function networkFirst(req){
  return new Promise(function(resolve){
    var settled = false;
    function finish(res, fromCache){
      if(settled || !res) return false;
      settled = true;
      clearTimeout(timer);
      resolve(res);
      return true;
    }
    function fallback(){
      return caches.match(req, {ignoreSearch: true}).then(function(hit){
        return hit || caches.match('./index.html');
      }).then(function(res){ finish(res, true); });
    }
    var timer = setTimeout(fallback, 2500);
    fetch(new Request(req, {cache: 'no-store'})).then(function(res){
      if(res && res.status === 200){
        var copy = res.clone();
        caches.open(CACHE).then(function(c){ c.put(req, copy); });
      }
      finish(res, false);
    }).catch(function(){
      if(!settled) fallback();
    });
  });
}
function staleWhileRevalidate(req){
  return caches.match(req, {ignoreSearch: true}).then(function(cached){
    var network = fetch(req).then(function(res){
      if(res && res.status === 200 && res.type === 'basic'){
        var copy = res.clone();
        caches.open(CACHE).then(function(c){ c.put(req, copy); });
      }
      return res;
    }).catch(function(){ return null; });
    if(cached) return cached;
    return network.then(function(res){ return res || caches.match('./index.html'); });
  });
}
self.addEventListener('fetch', function(event){
  var req = event.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (isNavigation(req, url)) {
    event.respondWith(networkFirst(req));
  } else {
    event.respondWith(staleWhileRevalidate(req));
  }
});
"""

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#FBFAF4" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0B0E11" media="(prefers-color-scheme: dark)">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="北海道">
<meta name="format-detection" content="telephone=no">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" type="image/png" href="assets/icon-192.png">
<title>北海道 · 2026 冬</title>
<meta name="description" content="2026年12月25–29日 和爸妈的北海道行程：札幌 3 晚 + 支笏湖丸駒温泉 1 晚。已订住宿与航班、每天时间轴、交通速查、待确认清单。">
<style>{CSS}</style>
</head>
<body>
<div class="topbar" id="topbar">
  <div class="inner"><span class="nt" id="navTitle">北海道</span><span class="ns" id="navSub">2026 冬 · 12.25 – 12.29</span></div>
</div>

<div class="wrap">
  <!-- TAB 1 · 行程 -->
  <section class="tabpage on" id="tab-itinerary">
    <header class="hero" id="hero">
      <div class="ht"><span class="cursor" aria-hidden="true"></span>HOKKAIDO · 2026 WINTER</div>
      <h1>北海道</h1>
      <p class="hsub">和爸妈的 5 天 4 晚<span class="sep">·</span>12.25 — 12.29</p>
    </header>

    <div class="countdown card">
      <div class="ringwrap">
        <svg viewBox="0 0 120 120" aria-hidden="true"><circle class="ring-bg" cx="60" cy="60" r="52"/><circle class="ring-fg" id="ringFg" cx="60" cy="60" r="52"/></svg>
        <div class="ring-num"><b id="cdNum">--</b><span id="cdUnit">天</span></div>
      </div>
      <div class="cd-info">
        <div class="cd-title" id="cdTitle">距出发</div>
        <div class="cd-sub" id="cdSub">2026年12月25日 · 羽田 11:30 起飞</div>
      </div>
    </div>

    <section class="section">
      <div class="sechead"><h2>行程</h2><span class="cap">5 DAYS</span></div>
      <div class="card daylist">{dayrows}</div>
    </section>
    <div class="footnote">点一天看详情 · 地名后的小数字=地图出处 · 时间轴勾选存在本机</div>
  </section>

  <!-- TAB 2 · 预订 -->
  <section class="tabpage" id="tab-book">
    <header class="largehead">
      <div class="eyebrow">BOOKED</div>
      <h1>预订</h1>
      <p class="sub">2 处住宿 · 2 段航班 · 3 人</p>
    </header>
    {stays}
  </section>

  <!-- TAB 3 · 待确认 -->
  <section class="tabpage" id="tab-todo">
    <header class="largehead">
      <div class="eyebrow">OPEN · 5</div>
      <h1>待确认</h1>
      <p class="sub">出发前要落实的 5 件事</p>
    </header>
    {pending_sec}
  </section>

  <!-- TAB 4 · 速查 -->
  <section class="tabpage" id="tab-quick">
    <header class="largehead">
      <div class="eyebrow">ESSENTIALS</div>
      <h1>速查</h1>
      <p class="sub">交通 · 链接 · 电话</p>
    </header>
    {transit_sec}
    {footer}
  </section>
</div>

<nav class="tabbar" aria-label="主导航">
  <div class="inner" role="tablist">
    <button class="tab tabbtn on" type="button" role="tab" data-tab="itinerary" aria-selected="true">{icons["itinerary"]}<span class="tl">行程</span></button>
    <button class="tab tabbtn" type="button" role="tab" data-tab="book" aria-selected="false">{icons["book"]}<span class="tl">预订</span></button>
    <button class="tab tabbtn" type="button" role="tab" data-tab="todo" aria-selected="false">{icons["todo"]}<span class="tl">待确认</span><span class="tbadge">5</span></button>
    <button class="tab tabbtn" type="button" role="tab" data-tab="quick" aria-selected="false">{icons["quick"]}<span class="tl">速查</span></button>
  </div>
</nav>

<div class="backdrop" id="backdrop"></div>
{''.join(sheets)}
<script>{js}</script>
</body>
</html>
"""
    html_doc = linkify_body(html_doc)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_doc)
    with open(os.path.join(OUT, "manifest.webmanifest"), "w", encoding="utf-8") as f:
        f.write(manifest)
    with open(os.path.join(OUT, "sw.js"), "w", encoding="utf-8") as f:
        f.write(sw)
    shutil.copy(os.path.join(OUT, "assets", "apple-touch-icon.png"), os.path.join(OUT, "apple-touch-icon.png"))
    print("wrote index.html", len(html_doc), "bytes; manifest + sw")


if __name__ == "__main__":
    build()
