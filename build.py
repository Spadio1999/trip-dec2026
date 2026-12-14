#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""爸妈北海道行程站 · 2026-12 v4 重设计（单页 · 手机优先）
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
   v7 — 「Instrument」: an Apple Design Award-grade travel app shell.
   8px grid, anodized panels (hairline + inner highlight),
   SF type with optical tracking, tabular numerals, one accent blue,
   spring-settled motion, real iOS patterns: tab bar, large-title
   collapse onto a frosted bar, bottom sheets with drag-to-dismiss.
   ============================================================ */
:root{
  --bg:#f2f2f7; --card:#ffffff; --cardGrad:linear-gradient(180deg,#ffffff 0%,#fbfbfd 100%);
  --ink:#1d1d1f; --ink2:#6e6e73; --ink3:#86868b;
  --hair:rgba(0,0,0,.13); --hair2:rgba(0,0,0,.08);
  --edge:rgba(0,0,0,.12); --hi:rgba(255,255,255,.95);
  --accent:#0071e3; --accentSoft:rgba(0,113,227,.10);
  --orange:#c2410c; --orangeSoft:rgba(255,149,0,.13);
  --green:#248a3d; --greenSoft:rgba(52,199,89,.14);
  --bar:rgba(249,249,251,.72); --sheet:#f2f2f7;
  --ease:cubic-bezier(.2,0,0,1); --spring:cubic-bezier(.32,1.28,.46,1); --sheetEase:cubic-bezier(.32,.72,0,1);
}
@media (prefers-color-scheme: dark){
  :root{
    --bg:#000000; --card:#1c1c1e; --cardGrad:linear-gradient(180deg,#202022 0%,#19191b 100%);
    --ink:#f5f5f7; --ink2:#a1a1a6; --ink3:#8e8e93;
    --hair:rgba(255,255,255,.15); --hair2:rgba(255,255,255,.09);
    --edge:rgba(255,255,255,.13); --hi:rgba(255,255,255,.08);
    --accent:#2997ff; --accentSoft:rgba(41,151,255,.17);
    --orange:#ff9f0a; --orangeSoft:rgba(255,159,10,.17);
    --green:#30d158; --greenSoft:rgba(48,209,88,.16);
    --bar:rgba(24,24,26,.76); --sheet:#1c1c1e;
  }
}
*{box-sizing:border-box;-webkit-text-size-adjust:100%;-webkit-tap-highlight-color:transparent}
html{background:var(--bg);scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","SF Pro Display","Helvetica Neue","PingFang SC",system-ui,sans-serif;
  font-size:17px;line-height:1.47;letter-spacing:-.022em;-webkit-font-smoothing:antialiased;
  overscroll-behavior-y:none}
body.sheet-open{overflow:hidden}
button{font:inherit;color:inherit}
a{color:var(--accent);text-decoration:none}
a.pl{color:var(--accent);text-decoration:underline;text-decoration-thickness:.5px;text-underline-offset:2.5px;
  text-decoration-color:color-mix(in srgb,var(--accent) 50%,transparent);
  padding:4px 1px;margin:-4px -1px;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:4px}
a.pl::after{content:"↗";font-size:.62em;opacity:.6;margin-left:1px;vertical-align:.35em;text-decoration:none;display:inline-block}
a.pl:active{background:var(--accentSoft)}
svg.ic{width:1em;height:1em;display:inline-block;vertical-align:-.14em;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex:none}
.wrap{max-width:600px;margin:0 auto;min-height:100vh;position:relative;padding-bottom:calc(96px + env(safe-area-inset-bottom))}
.pad{padding-left:16px;padding-right:16px}

/* ---------- 毛玻璃折叠导航 ---------- */
.topbar{position:fixed;top:0;left:0;right:0;z-index:60;padding-top:env(safe-area-inset-top);
  background:transparent;-webkit-backdrop-filter:blur(0) saturate(100%);backdrop-filter:blur(0) saturate(100%);
  transition:background-color .28s var(--ease),box-shadow .28s var(--ease)}
.topbar.scrolled{background:var(--bar);box-shadow:0 .5px 0 var(--hair);
  -webkit-backdrop-filter:blur(22px) saturate(180%);backdrop-filter:blur(22px) saturate(180%)}
.topbar .inner{max-width:600px;margin:0 auto;height:44px;display:flex;align-items:center;justify-content:center;gap:6px;padding:0 16px;
  opacity:0;transform:translateY(6px);transition:opacity .2s var(--ease),transform .3s var(--spring)}
.topbar.scrolled .inner{opacity:1;transform:none}
.topbar .nt{font-size:17px;font-weight:600;letter-spacing:-.022em}
.topbar .ns{font-size:12px;color:var(--ink3);letter-spacing:.02em;font-variant-numeric:tabular-nums}

/* ---------- 通用：大标题页头 ---------- */
.largehead{padding:calc(56px + env(safe-area-inset-top)) 16px 20px}
.largehead .eyebrow{font-size:12px;font-weight:600;letter-spacing:.12em;color:var(--ink3)}
.largehead h1{font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text",sans-serif;
  font-size:clamp(2.5rem,11.5vw,3rem);font-weight:700;letter-spacing:-.04em;line-height:1.04;margin:8px 0 6px}
.largehead .sub{font-size:17px;font-weight:500;letter-spacing:-.02em;color:var(--ink2);line-height:1.35}

/* ---------- 卡片材质 ---------- */
.card{background:var(--cardGrad);border-radius:16px;
  box-shadow:inset 0 1px 0 var(--hi),0 0 0 .5px var(--edge),0 1px 2px rgba(0,0,0,.04),0 8px 24px -12px rgba(0,0,0,.10);
  overflow:hidden;margin:0 0 16px}
.glass{background:color-mix(in srgb,var(--card) 74%,transparent);
  -webkit-backdrop-filter:blur(24px) saturate(180%);backdrop-filter:blur(24px) saturate(180%)}
.cardpad{padding:14px 16px}
.rowline{display:flex;gap:12px;padding:12px 16px;position:relative}
.rowline + .rowline::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.cardfoot{padding:8px 16px 11px;font-size:12px;color:var(--ink3);letter-spacing:-.005em;line-height:1.45;position:relative}
.cardfoot::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair2)}

/* ---------- Tab 页 ---------- */
.tabpage{display:none}
.tabpage.on{display:block;animation:tabIn .36s var(--sheetEase)}
@keyframes tabIn{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}

/* ---------- 行程 Hero ---------- */
.hero{position:relative;height:286px;overflow:hidden;background:#1d1d1f}
.hero img{width:100%;height:100%;object-fit:cover;object-position:36% 50%;display:block;filter:saturate(.82) contrast(1.04)}
.hero .scrim{position:absolute;inset:0;background:
  linear-gradient(180deg,rgba(0,0,0,.34) 0%,rgba(0,0,0,.04) 32%,rgba(0,0,0,.08) 55%,rgba(0,0,0,.8) 100%)}
.hero .ht{position:absolute;left:20px;right:20px;top:calc(20px + env(safe-area-inset-top));
  font-size:11px;font-weight:600;letter-spacing:.14em;color:rgba(255,255,255,.85)}
.hero .hf{position:absolute;left:20px;right:20px;bottom:44px;color:#fff}
.hero h1{font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text",sans-serif;
  font-size:clamp(2.6rem,12vw,3.2rem);font-weight:700;letter-spacing:-.045em;line-height:1.02;margin:0 0 6px}
.hero .hsub{font-size:15px;font-weight:500;letter-spacing:-.015em;color:rgba(255,255,255,.86)}

/* ---------- 签名体验：时间刻度尺 Time Ruler ---------- */
.instr{margin:-22px 12px 20px;padding:0;border-radius:22px;position:relative;z-index:2;overflow:hidden}
.instr .ihead{display:flex;align-items:center;justify-content:space-between;padding:13px 16px 2px}
.cdline{font-size:13px;font-weight:600;letter-spacing:-.01em;color:var(--ink2);font-variant-numeric:tabular-nums}
.cdline b{color:var(--ink);font-weight:700;font-size:15px}
.instr .range{font-size:11px;color:var(--ink3);letter-spacing:.04em;font-variant-numeric:tabular-nums}
.livetime{font-size:11px;font-weight:700;color:var(--accent);font-variant-numeric:tabular-nums;opacity:0;transition:opacity .15s;letter-spacing:.01em}
.livetime.on{opacity:1}
.ruler{position:relative;height:104px;overflow:hidden;touch-action:pan-y;cursor:grab;user-select:none;-webkit-user-select:none;outline:none;
  -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 13%,#000 87%,transparent 100%);
  mask-image:linear-gradient(90deg,transparent 0,#000 13%,#000 87%,transparent 100%)}
.ruler.grabbing{cursor:grabbing}
.ruler:focus-visible{box-shadow:inset 0 0 0 2px var(--accent)}
.rtrack{position:absolute;left:0;top:0;height:100%;will-change:transform}
.rtrack .base{position:absolute;left:0;top:58px;height:.5px;background:var(--hair)}
.tick{position:absolute;top:58px;width:.5px;background:var(--ink3);opacity:.3}
.tick.t15{height:4px;margin-top:-4px;opacity:.22}
.tick.hour{height:8px;margin-top:-8px;opacity:.45}
.tick.h6{height:14px;margin-top:-14px;opacity:.75}
.tick.h0{height:24px;margin-top:-24px;width:1px;opacity:.92;background:var(--ink2)}
.h6lab{position:absolute;top:65px;transform:translateX(-50%);font-size:9px;font-weight:600;color:var(--ink3);font-variant-numeric:tabular-nums;letter-spacing:.02em}
.rday{position:absolute;left:14px;top:11px;font-size:11px;font-weight:700;letter-spacing:.04em;color:var(--ink2);font-variant-numeric:tabular-nums;z-index:4;pointer-events:none}
.rhint{position:absolute;left:50%;bottom:2px;transform:translateX(-50%);font-size:9.5px;font-weight:600;color:var(--ink3);letter-spacing:.08em;opacity:.85;pointer-events:none;transition:opacity .3s}
.rhint.hide{opacity:0}
.daylab{position:absolute;top:13px;font-size:11px;font-weight:650;letter-spacing:.04em;color:var(--ink2);font-variant-numeric:tabular-nums;white-space:nowrap}
.daylab small{font-weight:500;color:var(--ink3);margin-left:4px;letter-spacing:.02em}
.evdot{position:absolute;top:58px;width:44px;height:44px;margin:-22px 0 0 -22px;border:0;background:transparent;padding:0;cursor:pointer;z-index:2}
.evdot i{position:absolute;left:50%;top:50%;width:7px;height:7px;margin:-3.5px 0 0 -3.5px;border-radius:50%;background:var(--ink3);opacity:.85;
  transition:transform .32s var(--spring),background-color .2s,opacity .2s}
.evdot.on i{background:var(--accent);opacity:1;transform:scale(1.7)}
.evdot .evt{position:absolute;left:50%;top:2px;transform:translate(-50%,0) scale(.7);opacity:0;font-size:10px;font-weight:700;font-variant-numeric:tabular-nums;
  color:var(--accent);white-space:nowrap;pointer-events:none;transition:opacity .18s,transform .32s var(--spring)}
.evdot.on .evt{opacity:1;transform:translate(-50%,0) scale(1)}
.playhead{position:absolute;left:50%;top:36px;bottom:14px;width:1px;background:var(--accent);transform:translateX(-.5px);pointer-events:none;z-index:3}
.playhead::before{content:"";position:absolute;left:50%;top:-7px;width:9px;height:9px;margin-left:-4.5px;background:var(--accent);border-radius:2px;transform:rotate(45deg)}
.readout{position:relative;padding:2px 16px 2px;min-height:88px}
.readout .evcard{display:none}
.readout .evcard.on{display:block;animation:evIn .26s var(--ease)}
@keyframes evIn{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
.evcard .emeta{font-size:11px;font-weight:650;letter-spacing:.08em;color:var(--ink3);font-variant-numeric:tabular-nums}
.evcard .etitle{font-size:17px;font-weight:600;letter-spacing:-.022em;line-height:1.32;margin-top:3px}
.evcard .esub{font-size:13px;color:var(--ink2);line-height:1.45;margin-top:2px}
.iactions{display:flex;gap:8px;padding:10px 16px 14px}
.iactions .ibtn{flex:1;min-height:44px;border-radius:12px;border:0;display:flex;align-items:center;justify-content:center;gap:6px;
  font-size:14px;font-weight:600;letter-spacing:-.015em;cursor:pointer;transition:transform .12s ease-out,opacity .12s}
.iactions .ibtn.primary{background:var(--accent);color:#fff}
.iactions .ibtn.tinted{background:var(--accentSoft);color:var(--accent)}
.iactions .ibtn:active{transform:scale(.97);opacity:.85}
.iactions .ibtn svg{width:15px;height:15px;stroke-width:2}

/* ---------- 章节 ---------- */
.section{padding:0 16px}
.sechead{display:flex;align-items:baseline;justify-content:space-between;padding:0 4px 8px}
.sechead h2{font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text",sans-serif;
  font-size:22px;font-weight:700;letter-spacing:-.028em;margin:0;line-height:1.2}
.sechead .cap{font-size:11px;font-weight:600;letter-spacing:.1em;color:var(--ink3)}

/* ---------- 行程列表 ---------- */
.daylist{padding:0}
.dayrow{display:flex;align-items:center;gap:14px;width:100%;padding:12px 16px;border:0;background:transparent;text-align:left;
  cursor:pointer;position:relative;min-height:60px;transition:background-color .12s linear}
.dayrow + .dayrow::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.dayrow:active{background:var(--accentSoft)}
.dayrow .dnum{flex:none;width:38px;font-size:22px;font-weight:700;letter-spacing:-.04em;font-variant-numeric:tabular-nums;color:var(--ink3);line-height:1}
.dayrow.cur .dnum{color:var(--accent)}
.dayrow .dmid{flex:1;min-width:0}
.dayrow .ddate,.dayrow .dtitle,.dayrow .dsub{display:block}
.dayrow .ddate{font-size:12px;font-weight:600;letter-spacing:.04em;color:var(--ink3);font-variant-numeric:tabular-nums}
.dayrow .dtitle{font-size:17px;font-weight:600;letter-spacing:-.022em;line-height:1.3;margin-top:1px}
.dayrow .dsub{font-size:13px;color:var(--ink2);letter-spacing:-.005em;margin-top:1px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;line-height:1.4}
.dayrow .dtitle a.pl{color:inherit;text-decoration:none;pointer-events:none}
.dayrow .dtitle a.pl::after{content:""}
.dayrow .dsub a.pl{color:var(--ink2);text-decoration:none}
.dayrow .dsub a.pl::after{content:""}
.dayrow .dright{flex:none;display:flex;align-items:center;gap:6px;color:var(--ink3)}
.dayrow .dprog{font-size:12px;font-weight:600;font-variant-numeric:tabular-nums;letter-spacing:0}
.dayrow .chev{width:16px;height:16px;stroke-width:2}
.footnote{font-size:12px;color:var(--ink3);padding:4px 20px 20px;line-height:1.55;letter-spacing:-.005em}

/* ---------- 预订卡片 ---------- */
.brow{display:flex;align-items:baseline;justify-content:space-between;gap:10px;padding:14px 16px 2px}
.brow .bt{font-size:17px;font-weight:600;letter-spacing:-.022em;line-height:1.3}
.brow .bt a.pl{white-space:nowrap}
.brow .price{font-size:18px;font-weight:600;letter-spacing:-.015em;font-variant-numeric:tabular-nums;white-space:nowrap}
.bsub{font-size:13px;color:var(--ink2);letter-spacing:-.005em;padding:3px 16px 8px;line-height:1.45}
.chips{display:flex;flex-wrap:wrap;gap:6px;padding:2px 16px 6px}
.badge{font-size:10.5px;font-weight:600;letter-spacing:.02em;padding:3px 8px;border-radius:999px;background:var(--accentSoft);color:var(--accent);white-space:nowrap}
.badge.warn{background:var(--orangeSoft);color:var(--orange)}
.badge.gray{background:var(--hair2);color:var(--ink2)}
.badge.ok{background:var(--greenSoft);color:var(--green)}
.meta{display:grid;grid-template-columns:auto 1fr;gap:0 12px;font-size:14px;padding:2px 0 6px;margin:0}
.meta dt{font-size:12px;color:var(--ink3);padding:7px 0 7px 16px;letter-spacing:-.005em}
.meta dd{margin:0;padding:7px 16px 7px 0;min-width:0;letter-spacing:-.01em;line-height:1.4}
.meta dt,.meta dd{position:relative}
.meta dt::before,.meta dd::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair2)}
.meta dt:first-of-type::before,.meta dd:first-of-type::before{display:none}
.flight{display:flex;align-items:center;gap:10px;padding:11px 16px;position:relative;font-size:14px;letter-spacing:-.01em}
.flight + .flight::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.flight .fn{font-weight:700;font-size:15px;letter-spacing:-.01em;font-variant-numeric:tabular-nums;min-width:46px}
.flight .rt{font-size:13px;color:var(--ink2);min-width:0}
.flight .tm{font-variant-numeric:tabular-nums;letter-spacing:0;color:var(--ink2);margin-left:auto;white-space:nowrap}
.acopy{display:inline-flex;align-items:center;gap:6px;border:0;background:var(--accentSoft);color:var(--accent);border-radius:999px;
  min-height:34px;padding:7px 12px;font-size:12px;font-weight:600;cursor:pointer;margin-left:6px;vertical-align:1px;
  transition:transform .12s ease-out,background-color .2s}
.acopy:active{transform:scale(.94)}
.acopy.copied{background:var(--greenSoft);color:var(--green)}
.btnrows{padding:10px 16px 12px;display:flex;flex-direction:column;gap:8px}
.bigbtn{display:flex;align-items:center;justify-content:center;gap:8px;min-height:48px;border-radius:12px;font-size:15px;font-weight:600;
  letter-spacing:-.015em;cursor:pointer;border:0;width:100%;transition:transform .12s ease-out,opacity .12s;text-decoration:none}
.bigbtn svg{width:17px;height:17px;stroke-width:2}
.bigbtn.primary{background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center;gap:8px;min-height:48px;border-radius:12px;font-size:15px;font-weight:600;letter-spacing:-.015em;cursor:pointer;border:0;width:100%}
.bigbtn.tinted{background:var(--accentSoft);color:var(--accent)}
.bigbtn.gray{background:var(--hair2);color:var(--ink)}
.bigbtn:active{transform:scale(.975);opacity:.85}
.btnrow2{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:10px 16px 14px}
.btnrows .btnrow2{padding:0}

/* ---------- 待确认 ---------- */
.pendlist{list-style:none;margin:0;padding:0;counter-reset:q}
.pendlist li{counter-increment:q;position:relative;padding:13px 16px 13px 46px;font-size:15px;line-height:1.45;letter-spacing:-.015em}
.pendlist li + li{box-shadow:0 -.5px 0 var(--hair)}
.pendlist li::before{content:"0" counter(q);position:absolute;left:16px;top:14px;font-size:12px;font-weight:700;
  color:var(--orange);font-variant-numeric:tabular-nums;letter-spacing:0}
.pendlist li b{font-weight:600;color:var(--orange)}

/* ---------- 速查 ---------- */
.tablewrap{overflow-x:auto;-webkit-overflow-scrolling:touch}
table{border-collapse:collapse;width:100%;min-width:440px;font-size:12.5px;letter-spacing:-.005em}
th,td{padding:10px 8px 10px 0;border-bottom:.5px solid var(--hair);text-align:left;white-space:nowrap;vertical-align:top}
th:first-child,td:first-child{padding-left:16px}
th:last-child,td:last-child{white-space:normal;min-width:132px;line-height:1.4}
th{font-size:11px;font-weight:600;letter-spacing:.08em;color:var(--ink3);text-transform:uppercase;background:var(--hair2)}
td:first-child{font-weight:600}
td.num{font-variant-numeric:tabular-nums;letter-spacing:0}
tr:last-child td{border-bottom:0}
.swipe{font-size:11px;color:var(--ink3);padding:8px 16px 10px;letter-spacing:.01em}
details.disc{position:relative}
details.disc + details.disc::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
details.disc summary{display:flex;align-items:center;gap:10px;padding:12px 16px;min-height:48px;cursor:pointer;list-style:none;
  font-size:15px;font-weight:500;letter-spacing:-.015em}
details.disc summary::-webkit-details-marker{display:none}
details.disc summary .chev{margin-left:auto;color:var(--ink3);transition:transform .3s var(--spring)}
details.disc summary .cnt{font-size:12px;color:var(--ink3);font-variant-numeric:tabular-nums}
details.disc[open] summary .chev{transform:rotate(90deg)}
details.disc .body{padding:0 16px 10px;position:relative}
details.disc .body::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair2)}
details.disc .body ul{margin:0;padding:8px 0 0 18px;font-size:14px;line-height:1.5;color:var(--ink2)}
details.disc .body a.linkrow{display:flex;align-items:center;gap:8px;padding:10px 0;font-size:14px;color:var(--accent);letter-spacing:-.01em}
details.disc .body a.linkrow + a.linkrow{box-shadow:0 -.5px 0 var(--hair2)}

/* ---------- Tab bar ---------- */
.tabbar{position:fixed;left:0;right:0;bottom:0;z-index:70;display:flex;justify-content:center;
  background:var(--bar);box-shadow:0 -.5px 0 var(--hair);
  -webkit-backdrop-filter:blur(22px) saturate(180%);backdrop-filter:blur(22px) saturate(180%);
  padding-bottom:env(safe-area-inset-bottom)}
.tabbar .inner{display:grid;grid-template-columns:repeat(4,1fr);width:100%;max-width:600px;height:54px}
.tab{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;border:0;background:transparent;
  color:var(--ink3);cursor:pointer;padding:4px 0 2px;position:relative;-webkit-appearance:none;min-width:0}
.tab svg{width:24px;height:24px;stroke-width:1.7;transition:transform .34s var(--spring)}
.tab .tl{font-size:10px;font-weight:600;letter-spacing:.01em;transition:color .2s}
.tab.on{color:var(--accent)}
.tab.on svg{transform:translateY(-1px) scale(1.06)}
.tab.on .tl{font-weight:650}
.tab:active svg{transform:scale(.88)}
.lgroups .items a{display:flex;align-items:center;gap:8px;padding:10px 0;font-size:14px;color:var(--accent);letter-spacing:-.01em}
.lgroups .items a + a::before{content:"";}
.lgroups .items a + a{margin-top:0;box-shadow:0 -.5px 0 var(--hair2)}
.tab .tbadge{position:absolute;top:5px;left:calc(50% + 9px);min-width:15px;height:15px;border-radius:8px;background:var(--orange);
  color:#fff;font-size:9px;font-weight:700;display:grid;place-items:center;padding:0 3px;line-height:1}

/* ---------- Sheets ---------- */
.backdrop{position:fixed;inset:0;z-index:80;background:rgba(0,0,0,.42);opacity:0;pointer-events:none;transition:opacity .32s var(--ease);
  -webkit-backdrop-filter:blur(0);backdrop-filter:blur(0)}
.backdrop.show{opacity:1;pointer-events:auto}
.sheet{position:fixed;left:0;right:0;bottom:0;z-index:90;max-width:600px;margin:0 auto;height:min(92vh,780px);
  background:var(--sheet);border-radius:20px 20px 0 0;box-shadow:0 -8px 40px rgba(0,0,0,.22),0 0 0 .5px var(--edge);
  transform:translateY(100%);transition:transform .52s var(--sheetEase);display:flex;flex-direction:column;
  padding-bottom:env(safe-area-inset-bottom);will-change:transform;visibility:hidden}
.sheet.open{transform:translateY(0);visibility:visible}
.sheet.dragging{transition:none}
.sheet .grabzone{flex:none;padding:8px 0 4px;display:flex;justify-content:center;cursor:grab;touch-action:none}
.sheet .grab{width:36px;height:5px;border-radius:3px;background:var(--ink3);opacity:.4}
.sheet .shead{flex:none;position:relative;padding:2px 60px 10px 20px;box-shadow:0 .5px 0 var(--hair2)}
.sheet .seyebrow{font-size:11px;font-weight:600;letter-spacing:.1em;color:var(--ink3);font-variant-numeric:tabular-nums}
.sheet h2{font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text",sans-serif;
  font-size:26px;font-weight:700;letter-spacing:-.03em;line-height:1.12;margin:3px 0 0}
.sheet .sclose{position:absolute;right:14px;top:0;width:36px;height:36px;border-radius:50%;border:0;background:var(--hair2);
  color:var(--ink2);display:grid;place-items:center;cursor:pointer;transition:transform .12s ease-out,background-color .15s}
.sheet .sclose:active{transform:scale(.9);background:var(--hair)}
.sheet .sclose svg{width:15px;height:15px;stroke-width:2.2}
.sheet .sscroll{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:0 16px 24px;overscroll-behavior:contain}
.quickacts{display:flex;gap:8px;padding:0 0 12px}
.qbtn{flex:1;display:flex;align-items:center;justify-content:center;gap:6px;min-height:42px;border-radius:12px;border:0;background:var(--accentSoft);
  color:var(--accent);font-size:13px;font-weight:600;letter-spacing:-.01em;cursor:pointer;transition:transform .12s ease-out}
.qbtn:active{transform:scale(.96)}
.qbtn svg{width:15px;height:15px;stroke-width:2}
.shot{position:relative;border-radius:16px;overflow:hidden;margin:0 0 14px;box-shadow:0 0 0 .5px var(--edge)}
.shot img{width:100%;height:150px;object-fit:cover;display:block}
.shot .cap{position:absolute;right:10px;bottom:10px;font-size:11px;color:#fff;background:rgba(0,0,0,.45);
  -webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);padding:3px 8px;border-radius:6px}
.shot .cap a.pl{color:#fff;text-decoration-color:rgba(255,255,255,.55)}
.keycard{display:flex;align-items:center;gap:12px;padding:14px 16px;margin:0 0 14px}
.keycard .badgeicon{flex:none;width:34px;height:34px;border-radius:10px;background:var(--accentSoft);color:var(--accent);display:grid;place-items:center}
.keycard .badgeicon svg{width:17px;height:17px;stroke-width:2}
.keycard .lt{font-size:11px;font-weight:600;letter-spacing:.1em;color:var(--ink3);text-transform:uppercase}
.keycard .tx{font-size:15px;font-weight:600;letter-spacing:-.02em;line-height:1.35;margin-top:1px;text-wrap:balance}
.progressrow{display:flex;align-items:center;gap:10px;padding:11px 16px;position:relative}
.progressrow::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.progressrow .plabel{font-size:12px;font-weight:600;color:var(--ink2);letter-spacing:-.005em;white-space:nowrap}
.progressrow .pbar{flex:1;height:4px;border-radius:2px;background:var(--hair);overflow:hidden}
.progressrow .pfill{height:100%;width:0%;border-radius:2px;background:var(--accent);transition:width .45s var(--spring)}
.progressrow .pnum{font-size:12px;font-weight:600;font-variant-numeric:tabular-nums;color:var(--ink2);min-width:28px;text-align:right}
.tl{list-style:none;margin:0;padding:0}
.tl li{display:flex;align-items:flex-start;gap:12px;padding:12px 16px;position:relative;cursor:pointer;min-height:56px;
  transition:background-color .12s linear}
.tl li + li::before{content:"";position:absolute;left:78px;right:0;top:0;height:.5px;background:var(--hair)}
.tl li:active{background:var(--accentSoft)}
.tl .tm{flex:none;width:48px;font-size:15px;font-weight:600;letter-spacing:-.01em;font-variant-numeric:tabular-nums;padding-top:1px}
.tl .bd{flex:1;min-width:0}
.tl .t1{font-size:15.5px;font-weight:500;letter-spacing:-.02em;line-height:1.4}
.tl .t2{font-size:12.5px;color:var(--ink2);letter-spacing:-.005em;line-height:1.45;margin-top:2px}
.tl .ck{flex:none;width:24px;height:24px;border-radius:50%;border:1.5px solid var(--hair);margin-top:1px;display:grid;place-items:center;color:#fff;
  transition:background-color .24s var(--ease),border-color .24s var(--ease),transform .34s var(--spring)}
.tl .ck svg{width:12px;height:12px;stroke-width:2.6;opacity:0;transform:scale(.4);transition:opacity .18s var(--ease),transform .34s var(--spring)}
.tl li.done .t1,.tl li.done .tm{color:var(--ink3)}
.tl li.done .ck{background:var(--accent);border-color:var(--accent)}
.tl li.done .ck svg{opacity:1;transform:none}
.tl li:active .ck{transform:scale(.9)}
.warncard{margin:0 0 14px}
.warncard .wh{display:flex;align-items:center;gap:8px;padding:12px 16px 4px;font-size:11px;font-weight:700;letter-spacing:.1em;color:var(--orange);text-transform:uppercase}
.warncard .wh svg{width:15px;height:15px;stroke-width:2.1}
.warncard ul{list-style:none;margin:0;padding:0 16px 6px}
.warncard li{position:relative;padding:7px 0 7px 14px;font-size:14px;line-height:1.45}
.warncard li::before{content:"";position:absolute;left:0;top:15px;width:5px;height:5px;border-radius:50%;background:var(--orange)}
.warncard li + li{box-shadow:0 -.5px 0 var(--hair2)}
.mapcard{margin:0 0 14px}
.maps{display:flex;flex-wrap:wrap;gap:8px;padding:12px 16px}
.mapbtn{display:inline-flex;align-items:center;gap:5px;padding:8px 12px;min-height:38px;border-radius:999px;
  background:var(--accentSoft);color:var(--accent);font-size:13px;font-weight:600;letter-spacing:-.01em;transition:transform .12s ease-out,opacity .12s}
.mapbtn svg{width:13px;height:13px;stroke-width:2}
.mapbtn:active{transform:scale(.96);opacity:.7}
.mapnote{font-size:11px;color:var(--ink3);padding:0 16px 12px;letter-spacing:.01em}
.taxi{padding:12px 16px;text-align:center;position:relative}
.taxi::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.taxi .l{font-size:11px;letter-spacing:.1em;color:var(--ink3);text-transform:uppercase;margin-bottom:2px}
.taxi .jp{font-size:15px;font-weight:600;letter-spacing:-.01em}
.sheet .note{font-size:12px;color:var(--ink3);padding:2px 4px 12px;letter-spacing:-.005em;line-height:1.45}

/* ---------- 页脚 ---------- */
footer{padding:16px 20px 12px;color:var(--ink3);font-size:11px;line-height:1.7;letter-spacing:-.002em}

/* ---------- 响应式 ---------- */
@media (min-width:600px){
  .hero{height:380px}
  .sheet{height:min(88vh,820px)}
}
/* ---------- 无障碍 ---------- */
@media (prefers-reduced-motion: reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation:none !important;transition:none !important}
  .tl li:active,.mapbtn:active,.qbtn:active,.bigbtn:active,.acopy:active,.tab:active svg{transform:none}
}
@media (prefers-reduced-transparency: reduce){
  .topbar.scrolled,.tabbar{background:var(--bg);-webkit-backdrop-filter:none;backdrop-filter:none}
  .glass{background:var(--card);-webkit-backdrop-filter:none;backdrop-filter:none}
  .shot .cap{background:rgba(0,0,0,.82);-webkit-backdrop-filter:none;backdrop-filter:none}
}
@media (prefers-contrast: more){
  :root{--hair:rgba(0,0,0,.55);--hair2:rgba(0,0,0,.35);--ink2:var(--ink);--ink3:#3a3a3c;--edge:rgba(0,0,0,.5)}
  .card,.shot{box-shadow:0 0 0 1px var(--edge)}
}
@media (prefers-color-scheme: dark) and (prefers-contrast: more){
  :root{--hair:rgba(255,255,255,.6);--hair2:rgba(255,255,255,.4);--ink2:var(--ink);--ink3:#c7c7cc;--edge:rgba(255,255,255,.5)}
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

    PPM = 1.25  # px per minute on the time ruler
    TOTAL_MIN = 4 * 1440 + 21 * 60  # 12/25 00:00 -> 12/29 21:00 JST
    TOTAL_PX = TOTAL_MIN * PPM
    EVENTS = []
    for d in DAYS:
        for j, (t, t1, t2) in enumerate(d["rows"]):
            hh, mm = map(int, t.split(":"))
            mins = (d["n"] - 1) * 1440 + hh * 60 + mm
            EVENTS.append(dict(i=len(EVENTS), n=d["n"], date=d["date"], wd=d["wd"], time=t,
                               mins=mins, px=mins * PPM, t1=t1, t2=t2))
    ticks_list = []
    for m in range(0, TOTAL_MIN + 1, 15):
        x = m * PPM
        if m % 1440 == 0:
            ticks_list.append(f'<span class="tick h0" style="left:{x:.1f}px"></span>')
        elif m % 360 == 0:
            ticks_list.append(f'<span class="tick h6" style="left:{x:.1f}px"></span>')
            hh6 = (m % 1440) // 60
            ticks_list.append(f'<span class="h6lab" style="left:{x:.1f}px">{hh6:02d}</span>')
        elif m % 60 == 0:
            ticks_list.append(f'<span class="tick hour" style="left:{x:.1f}px"></span>')
        else:
            ticks_list.append(f'<span class="tick t15" style="left:{x:.1f}px"></span>')
    ticks_html = "".join(ticks_list)
    daylabs_html = "".join(
        f'<span class="daylab" style="left:{(d["n"]-1)*1440*PPM:.1f}px">{esc(d["date"])}<small>{esc(d["wd"])}</small></span>'
        for d in DAYS
    )
    evdots_html = "".join(
        f'<button class="evdot" type="button" data-ev="{e["i"]}" style="left:{e["px"]:.1f}px" aria-label="{esc(e["date"])} {esc(e["time"])}">'
        f'<span class="evt">{esc(e["time"])}</span><i></i></button>'
        for e in EVENTS
    )
    evcards_html = "".join(
        f'<div class="evcard" data-evcard="{e["i"]}">'
        f'<div class="emeta">DAY 0{e["n"]} · {esc(e["date"])} {esc(e["wd"])} · {esc(e["time"])}</div>'
        f'<div class="etitle">{_linkify_text(e["t1"])}</div>'
        + (f'<div class="esub">{_linkify_text(e["t2"])}</div>' if e["t2"] else '')
        + '</div>'
        for e in EVENTS
    )
    ev_json = "[" + ",".join(
        '{"i":%d,"n":%d,"px":%.1f,"mins":%d,"date":"%s","wd":"%s"}' % (e["i"], e["n"], e["px"], e["mins"], e["date"], e["wd"]) for e in EVENTS
    ) + "]"
    dayrows = "".join(
        f'<button class="dayrow" type="button" data-day="{d["n"]}">'
        f'<span class="dnum">0{d["n"]}</span>'
        f'<span class="dmid"><span class="ddate">{esc(d["date"])} · {esc(d["wd"])}</span>'
        f'<span class="dtitle">{esc(d["title"])}</span></span>'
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
      <div class="chips"><span class="badge gray">現地決済</span><span class="badge warn">禁煙未写明</span></div>
      <div class="bsub">12/28 – 12/29 ・ 1 晚 ・ 男 2・女 1 ・ 湖側和室・朝夕食付<br>预约号 <b style="font-variant-numeric:tabular-nums">9661</b><button class="acopy" type="button" data-copy="9661"><span class="clabel">{COPYI}复制</span></button></div>
      <dl class="meta">
        <dt>入住／退房</dt><dd>15:00 入 ・ 10:00 出</dd>
        <dt>付款</dt><dd>現地決済 ＋ 宿泊税</dd>
        <dt>禁煙</dt><dd><span class="badge warn">未写明 → 电话确认</span></dd>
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
        f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class=num>{esc(c)}</td><td class=num>{esc(d)}</td><td>{esc(e)}</td></tr>"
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
    <div class="card">
      <div class="tablewrap"><table>
        <thead><tr><th>区间</th><th>方式</th><th>时间</th><th>费用</th><th>备注</th></tr></thead>
        <tbody>{rows_html}</tbody>
      </table></div>
      <div class="swipe">← 表格可左右滑动 →</div>
    </div>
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
  图片：Wikimedia Commons（CC）／旅馆官网；封面与支笏湖图为 AI 原创。更新 {UPDATED}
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

  /* ---------- 倒数（文字） ---------- */
  (function(){
    var start=Date.UTC(2026,11,24,15,0,0), end=Date.UTC(2026,11,29,14,59,0), dayMs=86400000, now=Date.now();
    var pre=$('#cdPre'), num=$('#cdNum'), unit=$('#cdUnit');
    if(!pre) return;
    if(now<start){ pre.textContent='距出发'; num.textContent=Math.ceil((start-now)/dayMs); unit.textContent='天'; }
    else if(now<=end){ var d=Math.floor((now-start)/dayMs)+1; pre.textContent='行程第'; num.textContent=d; unit.textContent='天 / 共 5 天'; }
    else { pre.textContent='行程已结束'; num.textContent='5'; unit.textContent='天'; }
  })();

  /* ---------- 签名体验：可拖拽的时间刻度尺（1:1 跟随 + 动量投影 + 可中断弹簧吸附） ---------- */
  (function(){
    var EVENTS=__EVENTS_JSON__;
    var ruler=$('#ruler'), rtrack=$('#rtrack'), live=$('#liveTime'), openBtn=$('#openDayBtn');
    if(!ruler) return;
    var PPM=1.25, TOTAL_PX=__TOTAL_PX__, N=EVENTS.length;
    var PAD=ruler.clientWidth/2;
    var s=EVENTS[0].px, v=0, active=0, dragging=false, anim=null;
    var startX=0, startS=0, lastX=0, lastT=0, vel=0;

    function clampIdx(px){ var best=0,bd=Infinity; for(var i=0;i<N;i++){var d=Math.abs(EVENTS[i].px-px); if(d<bd){bd=d;best=i;}} return best; }
    function setActive(i){
      active=i;
      $$('.evdot').forEach(function(d){ d.classList.toggle('on', +d.dataset.ev===i); });
      $$('.evcard').forEach(function(c){ c.classList.toggle('on', +c.dataset.evcard===i); });
      var e=EVENTS[i];
      if(openBtn) openBtn.textContent='打开 DAY 0'+e.n+' 详情';
      var rd=$('#rDay'); if(rd) rd.textContent=e.date+' '+e.wd;
      ruler.setAttribute('aria-valuenow', String(i));
      ruler.setAttribute('aria-valuetext', e.date+' '+e.time);
    }
    function render(){
      rtrack.style.transform='translate3d('+(PAD - s)+'px,0,0)';
      var idx=clampIdx(s);
      if(!dragging && idx!==active) setActive(idx);
      if(dragging){
        var mins=s/PPM; var day=Math.max(0,Math.min(4,Math.floor(mins/1440)));
        var rem=mins-day*1440; var hh=Math.floor(rem/60), mm=Math.floor(rem%60);
        var lab=EVENTS.filter(function(e){return e.n===day+1;})[0];
        var dlabels=['12/25','12/26','12/27','12/28','12/29'], wlabels=['周五','周六','周日','周一','周二'];
        live.textContent=dlabels[day]+' '+('0'+hh).slice(-2)+':'+('0'+mm).slice(-2);
        var rd=$('#rDay'); if(rd) rd.textContent=dlabels[day]+' '+wlabels[day];
      }
    }
    function project(vpx){ var d=0.998; return (vpx/1000)*d/(1-d); } /* Apple momentum projection, v px/ms */
    function stopAnim(){ if(anim){ cancelAnimationFrame(anim); anim=null; } }
    function springTo(t, v0){
      stopAnim();
      if(reduce){ s=t; v=0; render(); return; }
      var k=190, c=2*Math.sqrt(k), pos=s, vel=(v0||0)*1000, last=performance.now();
      function step(now){
        var dt=Math.min(0.032,(now-last)/1000); last=now;
        var a=-k*(pos-t)-c*vel; vel+=a*dt; pos+=vel*dt;
        s=pos; v=vel/1000; render();
        if(Math.abs(pos-t)>0.25 || Math.abs(vel)>6){ anim=requestAnimationFrame(step); }
        else { anim=null; s=t; v=0; render(); if(navigator.vibrate){ try{navigator.vibrate(6)}catch(err){} } }
      }
      anim=requestAnimationFrame(step);
    }
    function onDown(e){
      if(e.button!==undefined && e.button!==0) return;
      stopAnim(); dragging=true;
      try{ ruler.setPointerCapture(e.pointerId); }catch(err){}
      ruler.classList.add('grabbing'); live.classList.add('on');
      var rh=$('#rHint'); if(rh) rh.classList.add('hide');
      startX=e.clientX; startS=s; lastX=e.clientX; lastT=performance.now(); vel=0;
    }
    function onMove(e){
      if(!dragging) return;
      var dx=e.clientX-startX;
      var raw=startS - dx;
      if(raw<0) raw = -Math.min(56, -raw*0.35);
      else if(raw>TOTAL_PX) raw = TOTAL_PX + Math.min(56,(raw-TOTAL_PX)*0.35);
      s=raw;
      var now=performance.now();
      if(now-lastT>0){ vel=-(e.clientX-lastX)/(now-lastT); lastX=e.clientX; lastT=now; }
      render();
    }
    function onUp(){
      if(!dragging) return; dragging=false;
      ruler.classList.remove('grabbing'); live.classList.remove('on');
      if(!reduce){
        var projected=s+project(vel);
        projected=Math.max(0,Math.min(TOTAL_PX,projected));
        var idx=clampIdx(projected);
        setActive(idx);
        springTo(EVENTS[idx].px, vel);
      }else{
        var i2=clampIdx(s); setActive(i2); s=EVENTS[i2].px; render();
      }
    }
    function goTo(i){
      i=Math.max(0,Math.min(N-1,i));
      setActive(i); springTo(EVENTS[i].px,0);
    }
    ruler.addEventListener('pointerdown',onDown);
    ruler.addEventListener('pointermove',onMove);
    ruler.addEventListener('pointerup',onUp);
    ruler.addEventListener('pointercancel',onUp);
    ruler.addEventListener('keydown',function(e){
      if(e.key==='ArrowRight'||e.key==='ArrowLeft'){
        e.preventDefault(); goTo(active+(e.key==='ArrowLeft'?-1:1));
      }
    });
    $$('.evdot').forEach(function(b){
      b.addEventListener('click',function(ev){ ev.stopPropagation(); goTo(+b.dataset.ev); });
    });
    if(openBtn) openBtn.addEventListener('click',function(){ var e=EVENTS[active]; if(e) openSheet(e.n); });
    window.addEventListener('resize',function(){ PAD=ruler.clientWidth/2; render(); });
    setActive(0); render();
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
    var th=head&&head.classList.contains('hero')?130:48;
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
        sheet.style.transition='transform .26s cubic-bezier(.32,.72,0,1)';
        sheet.style.transform='translateY(100%)';
        setTimeout(function(){
          if(openSheetEl===sheet){
            openSheetEl=null;
            sheet.classList.remove('open');
            sheet.style.transition=''; sheet.style.transform='';
            backdrop.classList.remove('show');
            document.body.classList.remove('sheet-open');
          }
        },260);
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
  "background_color": "#f2f2f7",
  "theme_color": "#f2f2f7",
  "icons": [
    {"src": "assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
    {"src": "assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}
  ]
}
"""
    sw = """/* 北海道 · 2026 冬 — offline-first service worker */
const CACHE = 'trip-dec2026-v7';
const ASSETS = [
  './', './index.html', './manifest.webmanifest',
  './assets/img/hero_app.jpg',
  './assets/img/d1_station.jpg', './assets/img/d2_otaru.jpg', './assets/img/d3_clock.jpg',
  './assets/img/d4_winter.jpg', './assets/img/d5_jal.jpg',
  './assets/icon-192.png', './assets/icon-512.png', './assets/apple-touch-icon.png'
];
self.addEventListener('install', function(event){
  event.waitUntil(
    caches.open(CACHE).then(function(c){ return c.addAll(ASSETS); }).then(function(){ return self.skipWaiting(); })
  );
});
self.addEventListener('activate', function(event){
  event.waitUntil(
    caches.keys().then(function(keys){
      return Promise.all(keys.filter(function(k){ return k !== CACHE; }).map(function(k){ return caches.delete(k); }));
    }).then(function(){ return self.clients.claim(); })
  );
});
self.addEventListener('fetch', function(event){
  var req = event.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  event.respondWith(
    caches.match(req, {ignoreSearch: true}).then(function(hit){
      if (hit) return hit;
      return fetch(req).then(function(res){
        if (res && res.status === 200 && res.type === 'basic') {
          var copy = res.clone();
          caches.open(CACHE).then(function(c){ c.put(req, copy); });
        }
        return res;
      }).catch(function(){
        if (req.mode === 'navigate') return caches.match('./index.html');
        return caches.match('./index.html');
      });
    })
  );
});
"""

    js = js.replace("__EVENTS_JSON__", ev_json).replace("__TOTAL_PX__", "%.1f" % TOTAL_PX)
    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#f2f2f7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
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
      <img src="assets/img/hero_app.jpg" alt="雪中的北海道湖面与白桦" width="1400" height="788">
      <div class="scrim"></div>
      <div class="ht">2026 WINTER · HOKKAIDO</div>
      <div class="hf">
        <h1>北海道</h1>
        <div class="hsub">12.25 – 12.29 · 和爸妈的 5 天 4 晚</div>
      </div>
    </header>

    <div class="instr card glass" id="instr">
      <div class="ihead">
        <span class="cdline"><span id="cdPre">距出发</span> <b id="cdNum">--</b> <span id="cdUnit">天</span></span>
        <span class="livetime" id="liveTime">12/25 11:30</span>
        <span class="range">12.25 – 12.29</span>
      </div>
      <div class="ruler" id="ruler" tabindex="0" role="slider" aria-label="五日行程时间刻度尺" aria-valuemin="0" aria-valuemax="1" aria-valuenow="0">
        <div class="rtrack" id="rtrack">
          <span class="base" style="width:{TOTAL_PX:.1f}px"></span>
          {ticks_html}
          {evdots_html}
        </div>
        <div class="playhead" aria-hidden="true"></div>
        <span class="rday" id="rDay">12/25 周五</span>
        <span class="rhint" id="rHint">← 拖动 →</span>
      </div>
      <div class="readout" id="readout">{evcards_html}</div>
      <div class="iactions">
        <button class="ibtn primary" type="button" id="openDayBtn">打开 DAY 01 详情</button>
      </div>
    </div>

    <section class="section">
      <div class="sechead"><h2>行程</h2><span class="cap">5 DAYS</span></div>
      <div class="card daylist">{dayrows}</div>
    </section>
    <div class="footnote">左右拖动刻度尺：松手会惯性滑到最近的时间点；点「打开详情」看整天行程、地图与链接，勾选保存在本机。</div>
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
