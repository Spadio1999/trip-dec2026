#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""爸妈北海道行程站 · 2026-12 v4 重设计（单页 · 手机优先）
数据源：Obsidian 项目笔记《202612🎯爸妈日本旅游.md》+ 旧版 v3 build.py
用法：python3 build.py 然后 git add -A && git commit && git push
"""
import os, html, re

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
   ART DIRECTION — 「雪国の余白」
   A Japanese winter travel notebook: washi paper, ink, a single
   vermilion seal, full-bleed woodblock cover art. Whitespace is
   the "ma" (間) that lets snow and silence breathe; each day
   reads as one magazine spread on a phone screen.
   ============================================================ */
:root{
  --paper:#f3efe6; --paper2:#eae4d7; --ink:#17191c; --ink2:#524f49; --ink3:#767268;
  --hair:rgba(23,25,28,.15); --hair2:rgba(23,25,28,.08);
  --vermillion:#b03a2e; --vermillionSoft:rgba(176,58,46,.08);
  --indigo:#1c3a57; --indigoSoft:rgba(28,58,87,.07);
  --link:#1b4c78; --ok:#2e6b45;
  --serif:"Hiragino Mincho ProN","Yu Mincho","Songti SC","Noto Serif CJK JP",serif;
  --sans:-apple-system,BlinkMacSystemFont,"SF Pro Text","Hiragino Sans","PingFang SC",system-ui,sans-serif;
  --ease:cubic-bezier(.22,.61,.36,1);
}
@media (prefers-color-scheme: dark){
  :root{
    --paper:#0e1114; --paper2:#161a1f; --ink:#ece8de; --ink2:#aba79d; --ink3:#8a867d;
    --hair:rgba(236,232,222,.18); --hair2:rgba(236,232,222,.09);
    --vermillion:#e0685b; --vermillionSoft:rgba(224,104,91,.12);
    --indigo:#9cb6cf; --indigoSoft:rgba(156,182,207,.09);
    --link:#9fc3e3; --ok:#6cc28c;
  }
}
*{box-sizing:border-box;-webkit-text-size-adjust:100%;-webkit-tap-highlight-color:transparent}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);
  font-size:1.0625rem;line-height:1.62;letter-spacing:-.004em;
  -webkit-font-smoothing:antialiased;
  padding-bottom:calc(30px + env(safe-area-inset-bottom));
  transition:background-color .4s ease,color .4s ease}
/* paper grain: a whisper, not a filter */
body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:90;opacity:.05;mix-blend-mode:multiply;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
@media (prefers-color-scheme: dark){body::after{mix-blend-mode:screen;opacity:.035}}
.wrap{max-width:620px;margin:0 auto;position:relative}
a{color:var(--link);text-decoration:none}
a.pl{color:var(--link);text-decoration:underline;text-decoration-color:color-mix(in srgb,var(--link) 45%,transparent);
  text-underline-offset:2.5px;text-decoration-thickness:.5px;padding:4px 2px;margin:-4px -2px;border-radius:6px;
  -webkit-box-decoration-break:clone;box-decoration-break:clone;transition:background-color .15s}
a.pl::after{content:"↗";font-size:.62em;opacity:.55;margin-left:1px;vertical-align:.35em;text-decoration:none;display:inline-block}
a.pl:active{background:var(--indigoSoft)}
.cover a.pl,.cover a.pl::after{color:#f4f7fa;text-decoration-color:rgba(244,247,250,.55)}
.cover a.pl:active{background:rgba(255,255,255,.16)}
.legend{font-size:.72rem;color:var(--ink3);letter-spacing:.02em;display:flex;gap:6px;align-items:center;justify-content:center;padding:14px 18px 0}

/* ---------- 表紙 Cover ---------- */
.cover{position:relative;height:min(76vh,620px);min-height:470px;overflow:hidden;background:#0b1a2b}
.cover .art{width:100%;height:100%;object-fit:cover;object-position:50% 42%;display:block;
  transform:scale(1.05);animation:coverSettle 2.8s var(--ease) forwards}
@keyframes coverSettle{to{transform:scale(1)}}
.cover .scrim{position:absolute;inset:0;background:
  linear-gradient(180deg,rgba(6,14,24,.22) 0%,rgba(6,14,24,0) 26%,rgba(6,14,24,.12) 55%,rgba(6,14,24,.88) 100%)}
.cover .masthead{position:absolute;left:22px;top:calc(20px + env(safe-area-inset-top));color:#fff;
  font-family:var(--serif);font-size:.82rem;letter-spacing:.32em;display:flex;align-items:center;gap:10px;
  text-shadow:0 1px 12px rgba(0,0,0,.35)}
.cover .masthead .en{font-family:var(--sans);font-size:.58rem;letter-spacing:.26em;opacity:.7}
.cover .vtitle{position:absolute;right:20px;top:calc(64px + env(safe-area-inset-top));writing-mode:vertical-rl;
  font-family:var(--serif);font-weight:600;color:#fff;font-size:clamp(3.1rem,15vw,4.7rem);line-height:1;
  letter-spacing:.14em;text-shadow:0 2px 30px rgba(0,0,0,.35);opacity:0;animation:rise 1.1s .25s var(--ease) forwards}
.cover .seal{position:absolute;right:26px;bottom:30px;width:42px;height:42px;border-radius:5px;background:var(--vermillion);
  color:#fff;font-family:var(--serif);font-size:1.25rem;font-weight:600;display:grid;place-items:center;
  box-shadow:inset 0 0 0 1px rgba(255,255,255,.35),0 2px 10px rgba(0,0,0,.25);opacity:0;animation:sealIn .8s .9s var(--ease) forwards}
@keyframes sealIn{from{opacity:0;transform:scale(1.3) rotate(-4deg)}to{opacity:1;transform:none}}
.cover .foot{position:absolute;left:22px;right:80px;bottom:26px;color:#fff}
.cover .kicker{font-size:.68rem;letter-spacing:.28em;opacity:.78;text-transform:uppercase}
.cover .sub{font-family:var(--serif);font-size:clamp(1.35rem,5.6vw,1.75rem);font-weight:600;letter-spacing:.04em;margin:7px 0 10px;line-height:1.25}
.cover .dates{font-family:var(--serif);font-size:.95rem;letter-spacing:.12em;opacity:.92;display:flex;align-items:center;gap:8px}
.cover .dates b{font-weight:600;font-size:1.05rem}
.cover .dates .bar{display:inline-block;width:22px;height:1px;background:rgba(255,255,255,.6)}
.cover .cue{position:absolute;left:50%;bottom:10px;width:1px;height:22px;background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.6));
  transform:translateX(-50%);animation:cue 2.4s ease-in-out infinite}
@keyframes cue{0%,100%{opacity:.3;transform:translateX(-50%) scaleY(.6)}50%{opacity:1;transform:translateX(-50%) scaleY(1)}}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}

/* ---------- 索引 (inset summary) ---------- */
.summary{margin:0;padding:6px 20px 4px}
.summary .frow{display:flex;gap:14px;align-items:baseline;padding:12px 0;border-top:1px solid var(--hair2)}
.summary .frow:last-child{border-bottom:1px solid var(--hair2)}
.summary .k{flex:none;width:40px;font-family:var(--serif);font-size:.78rem;color:var(--ink3);letter-spacing:.14em}
.summary .v{font-size:.9rem;line-height:1.5;letter-spacing:-.005em}
.summary .v b{font-weight:650}

/* ---------- 吸頂日期条 (frosted paper) ---------- */
.daynav{position:sticky;top:0;z-index:40;padding:8px 12px 8px;padding-top:calc(8px + env(safe-area-inset-top));
  background:color-mix(in srgb,var(--paper) 78%,transparent);
  backdrop-filter:blur(22px) saturate(160%);-webkit-backdrop-filter:blur(22px) saturate(160%);
  box-shadow:0 0.5px 0 var(--hair);margin-top:6px}
.daynav .row{display:flex;gap:0;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.daynav .row::-webkit-scrollbar{display:none}
.dtab{flex:1 0 auto;min-width:62px;min-height:50px;border:0;background:transparent;color:var(--ink2);
  padding:6px 8px 7px;text-align:center;font:inherit;line-height:1.15;cursor:pointer;position:relative;
  transition:color .25s var(--ease),transform .12s ease-out;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}
.dtab .no{font-family:var(--serif);font-size:.66rem;letter-spacing:.14em;color:var(--ink3)}
.dtab .d{font-weight:600;font-size:.92rem;font-variant-numeric:tabular-nums;letter-spacing:-.01em}
.dtab .w{font-size:.64rem;letter-spacing:.08em;opacity:.85}
.dtab::after{content:"";position:absolute;left:14px;right:14px;bottom:2px;height:2px;border-radius:2px;background:var(--vermillion);
  transform:scaleX(0);transition:transform .32s var(--ease)}
.dtab.on{color:var(--ink);background:var(--indigoSoft)}
.dtab.on .no{color:var(--vermillion)}
.dtab.on::after{transform:scaleX(1)}
.dtab:active{transform:scale(.95)}
.dtab .dot{position:absolute;top:5px;right:8px;width:5px;height:5px;border-radius:50%;background:var(--vermillion)}
.dtab.hide,.panel.hide{display:none}

/* ---------- 一日一頁 (daily spread) ---------- */
.panel{padding:0 0 8px}
.panel:not(.hide){animation:pageIn .5s var(--ease)}
@keyframes pageIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.sheet{margin:14px 14px 0;background:var(--paper);position:relative}
.banner{position:relative;margin:0;height:188px;overflow:hidden;border-radius:3px}
.banner img{width:100%;height:100%;object-fit:cover;display:block;animation:bannerScale 1.6s var(--ease)}
@keyframes bannerScale{from{transform:scale(1.06)}to{transform:scale(1)}}
.banner .bigno{position:absolute;left:10px;bottom:-14px;font-family:var(--serif);font-weight:600;
  font-size:5.6rem;line-height:1;color:#fff;letter-spacing:-.04em;text-shadow:0 4px 26px rgba(0,0,0,.45)}
.banner .cap{position:absolute;right:8px;bottom:8px;font-size:.6rem;color:rgba(255,255,255,.85);letter-spacing:.04em;
  background:rgba(10,16,22,.42);padding:3px 7px;border-radius:3px;backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.sheet-body{padding:22px 6px 0}
.daymeta{display:flex;align-items:center;gap:10px;font-size:.68rem;letter-spacing:.16em;color:var(--ink3);font-weight:600}
.daymeta .sep{width:18px;height:1px;background:var(--ink3)}
.daytitle{font-family:var(--serif);font-size:clamp(1.5rem,6vw,1.85rem);font-weight:600;letter-spacing:.02em;
  line-height:1.25;margin:8px 0 8px}
.tagline{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px}
.chip{font-size:.7rem;letter-spacing:.04em;color:var(--ink2);border:1px solid var(--hair);padding:3px 10px;border-radius:999px;background:transparent}
.chip.amber{color:var(--vermillion);border-color:color-mix(in srgb,var(--vermillion) 45%,transparent);background:var(--vermillionSoft)}
.keyline{margin:0 0 10px;padding:0 0 12px;border-bottom:1px solid var(--hair)}
.keyline .kl{display:block;font-size:.62rem;letter-spacing:.24em;color:var(--vermillion);font-weight:650;margin-bottom:5px}
.keyline p{margin:0;font-family:var(--serif);font-size:1.06rem;font-weight:600;line-height:1.55;letter-spacing:.015em;text-wrap:balance}

/* timeline */
.tl{list-style:none;margin:0;padding:2px 0 4px}
.tl li{display:flex;gap:14px;padding:12px 4px 12px 0;position:relative;cursor:pointer;min-height:52px;
  transition:background-color .14s ease-out,transform .14s ease-out;border-radius:4px}
.tl li + li{border-top:1px solid var(--hair2)}
.tl li:active{background:var(--indigoSoft);transform:scale(.995)}
.tl .tm{flex:none;width:54px;font-family:var(--serif);font-weight:600;font-size:1.02rem;color:var(--indigo);
  font-variant-numeric:tabular-nums;letter-spacing:.01em;padding-top:1px}
.tl .bd{flex:1;min-width:0}
.tl .t1{font-size:1rem;font-weight:560;line-height:1.45;letter-spacing:-.006em}
.tl .t2{font-size:.8rem;color:var(--ink2);line-height:1.55;margin-top:3px;letter-spacing:.004em}
.tl .ck{flex:none;width:22px;height:22px;border:1px solid var(--hair);border-radius:50%;margin-top:2px;
  display:grid;place-items:center;font-size:.7rem;color:transparent;transition:all .28s var(--ease);flex-shrink:0}
.tl li.done .t1,.tl li.done .tm{color:var(--ink3);text-decoration:line-through;text-decoration-thickness:.5px}
.tl li.done .ck{background:var(--vermillion);border-color:var(--vermillion);color:#fff}

/* pending (未定) */
.pend{margin:14px 0 4px;padding:12px 14px;border:1px solid color-mix(in srgb,var(--vermillion) 40%,transparent);
  border-radius:4px;background:var(--vermillionSoft)}
.pend .h{font-family:var(--serif);font-size:.78rem;font-weight:600;color:var(--vermillion);letter-spacing:.16em;margin-bottom:4px}
.pend ul{margin:0;padding-left:18px;font-size:.84rem;line-height:1.6;color:var(--ink)}
/* details / notes */
details.more{margin:2px 0 0}
details.more summary{font-family:var(--serif);font-size:.84rem;color:var(--ink2);font-weight:600;padding:13px 0;cursor:pointer;
  list-style:none;min-height:46px;display:flex;align-items:center;gap:8px;letter-spacing:.06em}
details.more summary::-webkit-details-marker{display:none}
details.more summary::before{content:"＋";font-family:var(--sans);font-size:.8rem;color:var(--ink3);transition:transform .3s var(--ease)}
details.more[open] summary::before{transform:rotate(45deg)}
details.more ul{margin:0 0 10px;padding-left:20px;font-size:.86rem;line-height:1.65;color:var(--ink2)}
.taxi{margin:4px 0 10px;padding:12px;border-top:1px solid var(--hair2);border-bottom:1px solid var(--hair2);text-align:center}
.taxi .l{font-size:.62rem;color:var(--ink3);letter-spacing:.2em;margin-bottom:2px}
.taxi .jp{font-family:var(--serif);font-size:1rem;font-weight:600;letter-spacing:.03em}
.maprow{display:flex;flex-wrap:wrap;gap:8px;padding:10px 0 4px}
.mbtn{display:inline-flex;align-items:center;gap:5px;background:transparent;border:1px solid var(--hair);
  border-radius:999px;padding:9px 13px;font-size:.78rem;color:var(--ink);min-height:40px;letter-spacing:.01em;
  transition:transform .12s ease-out,background-color .15s}
.mbtn:active{transform:scale(.95);background:var(--indigoSoft)}
.daylinks{padding:0}
.daylinks .grid{display:grid;grid-template-columns:1fr;gap:0;margin-bottom:4px}
.daylinks a{font-size:.84rem;padding:10px 2px;display:block;color:var(--link)}
.daylinks a + a{border-top:1px solid var(--hair2)}
.note{font-size:.7rem;color:var(--ink3);padding:10px 0 12px;line-height:1.6;letter-spacing:.02em}
.pager{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 0 16px;border-top:1px solid var(--hair)}
.pager button{flex:1;min-height:48px;border:0;background:transparent;font-family:var(--serif);font-size:.95rem;font-weight:600;
  color:var(--ink);cursor:pointer;letter-spacing:.06em;border-radius:4px;
  transition:transform .12s ease-out,background-color .15s}
.pager button:active{transform:scale(.97);background:var(--indigoSoft)}
.pager button.primary{color:var(--vermillion)}
.pager button:disabled{opacity:.28;color:var(--ink3)}

/* ---------- 章 ---------- */
.sec{padding:36px 20px 0}
.sechead{display:flex;align-items:baseline;gap:10px;padding-bottom:10px;border-bottom:1px solid var(--ink);margin-bottom:4px}
.sechead .kanji{font-family:var(--serif);font-size:.82rem;color:var(--vermillion);border:1px solid var(--vermillion);
  width:26px;height:26px;display:grid;place-items:center;border-radius:3px;flex:none;align-self:center}
.sechead h2{font-family:var(--serif);font-size:1.32rem;margin:0;font-weight:600;letter-spacing:.08em}
.sechead .en{margin-left:auto;font-size:.58rem;letter-spacing:.24em;color:var(--ink3);font-weight:600}
.entry{padding:16px 0 14px;border-bottom:1px solid var(--hair2)}
.entry:last-child{border-bottom:0}
.entry h3{font-size:.95rem;margin:0 0 4px;display:flex;justify-content:space-between;gap:10px;align-items:baseline;font-weight:600;letter-spacing:-.005em}
.entry h3 .price{font-family:var(--serif);font-size:1.08rem;font-weight:600;white-space:nowrap;font-variant-numeric:tabular-nums;letter-spacing:.01em}
.bsub{font-size:.8rem;color:var(--ink2);line-height:1.6}
.metaGrid{display:grid;grid-template-columns:auto 1fr;gap:5px 14px;font-size:.8rem;margin-top:9px}
.metaGrid dt{color:var(--ink3);letter-spacing:.06em;font-size:.72rem;padding-top:1px}
.metaGrid dd{margin:0;line-height:1.55}
.badge{font-size:.66rem;font-weight:600;padding:2px 8px;border-radius:999px;background:var(--indigoSoft);color:var(--indigo);white-space:nowrap;letter-spacing:.04em}
.badge.amber{background:var(--vermillionSoft);color:var(--vermillion)}
.flight{display:flex;align-items:center;gap:10px;font-size:.86rem;flex-wrap:wrap;margin-top:4px}
.flight .no{font-family:var(--serif);font-weight:600;font-size:1rem;color:var(--indigo);font-variant-numeric:tabular-nums;letter-spacing:.04em}
.flight .ar{color:var(--ink3)}
.pendlist{list-style:none;margin:0;padding:0;counter-reset:q}
.pendlist li{counter-increment:q;position:relative;padding:13px 0 13px 34px;border-bottom:1px solid var(--hair2);font-size:.88rem;line-height:1.6}
.pendlist li:last-child{border-bottom:0}
.pendlist li::before{content:"0" counter(q);position:absolute;left:0;top:13px;font-family:var(--serif);font-size:.74rem;
  color:var(--vermillion);letter-spacing:.06em;font-variant-numeric:tabular-nums}
.pendlist li b{font-weight:650;color:var(--vermillion)}
.tablewrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin-top:8px;border-top:1px solid var(--hair)}
table{border-collapse:collapse;width:100%;min-width:560px;font-size:.8rem}
th,td{padding:10px 10px 10px 0;border-bottom:1px solid var(--hair2);text-align:left;white-space:nowrap;vertical-align:top}
th{font-size:.64rem;color:var(--ink3);font-weight:600;letter-spacing:.14em;font-family:var(--serif)}
td:first-child{font-weight:560}
td.num{font-variant-numeric:tabular-nums}
.swipe{font-size:.68rem;color:var(--ink3);margin:8px 0 0;letter-spacing:.08em}
.lgroups{margin-top:6px}
.lgroups details{border-bottom:1px solid var(--hair2)}
.lgroups summary{font-family:var(--serif);font-size:.92rem;font-weight:600;padding:13px 0 13px 22px;cursor:pointer;position:relative;
  list-style:none;min-height:46px;letter-spacing:.05em}
.lgroups summary::-webkit-details-marker{display:none}
.lgroups summary::before{content:"＋";position:absolute;left:0;top:50%;transform:translateY(-50%);font-family:var(--sans);
  font-size:.78rem;color:var(--ink3);transition:transform .3s var(--ease)}
.lgroups details[open] summary::before{transform:translateY(-50%) rotate(45deg)}
.lgroups .items{padding:0 0 8px}
.lgroups a{display:flex;align-items:center;gap:8px;font-size:.85rem;padding:10px 0;color:var(--link)}
.lgroups a + a{border-top:1px solid var(--hair2)}
footer{padding:40px 22px 18px;text-align:center;color:var(--ink3);font-size:.68rem;line-height:1.8;letter-spacing:.03em}
footer .mark{font-family:var(--serif);font-size:.8rem;letter-spacing:.3em;color:var(--ink2);display:block;margin-bottom:8px}
/* scroll reveal */
.reveal{opacity:0;transform:translateY(16px);transition:opacity .7s var(--ease),transform .7s var(--ease)}
.reveal.in{opacity:1;transform:none}
@media (min-width:600px){
  .cover{height:min(72vh,660px)}
  .sheet{margin:18px 10px 0}
  .banner{height:230px}
}
/* accessibility */
@media (prefers-reduced-motion: reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation:none !important;transition:none !important}
  .cover .art{transform:none}
  .cover .vtitle,.cover .seal{opacity:1}
  .reveal{opacity:1;transform:none}
  .tl li:active,.mbtn:active,.pager button:active,.dtab:active{transform:none}
}
@media (prefers-reduced-transparency: reduce){
  .daynav{background:var(--paper);backdrop-filter:none;-webkit-backdrop-filter:none;box-shadow:0 1px 0 var(--hair)}
  .banner .cap{background:rgba(10,16,22,.82);backdrop-filter:none;-webkit-backdrop-filter:none}
}
@media (prefers-contrast: more){
  :root{--hair:rgba(23,25,28,.55);--hair2:rgba(23,25,28,.35);--ink2:var(--ink);--ink3:#444}
  body::after{display:none}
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
            elif low.startswith("<script") or low.startswith("<style") or low.startswith("<title"):
                skip = True
            elif low.startswith("</script") or low.startswith("</style") or low.startswith("</title"):
                skip = False
            out.append(p)
        else:
            out.append(p if (in_a or skip) else _linkify_text(p))
    return head + "".join(out)


def build():
    DAY_IMGS = {
        1: None, 2: None, 3: None,
        4: ("assets/img/d4_lake.jpg", "支笏湖 暮色（AI 原创图）"),
        5: None,
    }
    cover = """
<header class="cover">
  <img class="art" src="assets/img/cover_art.jpg" alt="雪夜湖畔的温泉小屋（原创版画风插图）" width="695" height="900">
  <div class="scrim"></div>
  <div class="masthead">旅のしおり <span class="en">TRAVEL NOTE</span></div>
  <div class="vtitle" aria-hidden="true">北海道</div>
  <div class="seal" aria-hidden="true">冬</div>
  <div class="foot">
    <div class="kicker">二〇二六 · 十二月</div>
    <div class="sub">和爸妈的五天四晚</div>
    <div class="dates"><b>12.25</b><span class="bar"></span><b>12.29</b><span style="opacity:.7;font-size:.78rem;letter-spacing:.18em">羽田 往返</span></div>
  </div>
  <div class="cue" aria-hidden="true"></div>
</header>
"""
    summary = """
<section class="summary">
  <div class="frow"><span class="k">去程</span><span class="v"><b>JL513</b>　12/25 羽田 11:30 → 新千歳 13:10</span></div>
  <div class="frow"><span class="k">回程</span><span class="v"><b>JL518</b>　12/29 新千歳 17:10 → 羽田 19:00</span></div>
  <div class="frow"><span class="k">宿</span><span class="v">Airbnb 札幌市中央区 3 晚（已付）<br>丸駒温泉旅館 1 晚（現地決済）</span></div>
</section>
<div class="legend">📍 蓝色带下划线的地名可点开谷歌地图　·　红点日有待确认项</div>
"""
    tabs = ''.join(
        '<button class="dtab' + (' on' if d["n"] == 1 else '') + f'" data-d="{d["n"]}" type="button">'
        + f'<span class="no">0{d["n"]}</span><span class="d">{d["date"]}</span><span class="w">{d["wd"]}</span>'
        + ('<span class="dot"></span>' if d["pending"] else '') + '</button>'
        for d in DAYS
    )
    nav = f'<nav class="daynav" aria-label="日期切换"><div class="row">{tabs}</div></nav>'

    panels = []
    for i, d in enumerate(DAYS):
        img, cap = DAY_IMGS.get(d["n"]) or d["img"]
        rows = "".join(
            f'<li data-k="d{d["n"]}-{j}"><div class="tm">{esc(t)}</div>'
            f'<div class="bd"><div class="t1">{t1}</div>'
            + (f'<div class="t2">{t2}</div>' if t2 else '')
            + '</div><span class="ck" aria-hidden="true">✓</span></li>'
            for j, (t, t1, t2) in enumerate(d["rows"])
        )
        tips = "".join(f"<li>{esc(x)}</li>" for x in d["tips"])
        pend = ""
        if d["pending"]:
            pend = ('<div class="pend"><div class="h">未定 · 待确认</div><ul>'
                    + "".join(f"<li>{esc(p)}</li>" for p in d["pending"]) + "</ul></div>")
        taxi = ""
        if d.get("taxi"):
            taxi = (f'<div class="taxi"><div class="l">给出租车司机看</div>'
                    f'<div class="jp">{esc(d["taxi"])}</div></div>')
        maps = "".join(
            f'<a class="mbtn" href="{esc(mp(q))}" target="_blank" rel="noopener">📍 {esc(lbl)}</a>'
            for lbl, q in d["maps"]
        )
        dlinks = "".join(link_html(x) for x in DAY_LINKS[d["n"]])
        prev_btn = (f'<button type="button" data-go="{d["n"]-1}">← 前日</button>' if i > 0
                    else '<button type="button" disabled>← 前日</button>')
        next_btn = (f'<button type="button" class="primary" data-go="{d["n"]+1}">翌日 →</button>' if i < len(DAYS)-1
                    else '<button type="button" disabled>翌日 →</button>')
        panels.append(f"""
<section class="panel{" hide" if i>0 else ""}" id="day-{d['n']}">
  <article class="sheet">
    <figure class="banner">
      <img src="{esc(img)}" alt="{esc(cap)}" loading="lazy" decoding="async" width="1100" height="720">
      <span class="bigno" aria-hidden="true">0{d["n"]}</span>
      <span class="cap">{esc(cap)}</span>
    </figure>
    <div class="sheet-body">
      <div class="daymeta">{esc(d["date"])}　{esc(d["wd"])}<span class="sep"></span>DAY 0{d["n"]} / 05</div>
      <h2 class="daytitle">{esc(d["title"])}</h2>
      <div class="tagline"><span class="chip">{esc(d["tag"])}</span>{('<span class="chip amber">' + str(len(d["pending"])) + ' 项待确认</span>') if d["pending"] else ''}</div>
      <div class="keyline"><span class="kl">本日の要</span><p>{esc(d["key"])}</p></div>
      <ol class="tl">{rows}</ol>
      {pend}
      <details class="more"><summary>覚え書き · 这天要注意（{len(d["tips"])}）</summary><ul>{tips}</ul></details>
      {taxi}
      <div class="maprow">{maps}</div>
      <details class="more daylinks"><summary>この日の栞 · 链接</summary><div class="grid">{dlinks}</div></details>
      <div class="note">点时间轴可打勾（存在本机）· {esc(d["next_hint"])}</div>
      <div class="pager">{prev_btn}{next_btn}</div>
    </div>
  </article>
</section>""")

    stays = """
<section class="sec reveal" id="stay">
  <div class="sechead"><span class="kanji">壱</span><h2>宿 · 飞行</h2><span class="en">STAY &amp; FLIGHT</span></div>
  <div class="entry">
    <h3><span>Airbnb 札幌市中央区 <span class="badge">已付</span></span><span class="price">149,230 円</span></h3>
    <div class="bsub">12/25 – 12/28 ・ 3 晚 ・ 3 人 ・ 12/9 三菱UFJ-JCB デビット 海外利用分</div>
    <dl class="metaGrid">
      <dt>状态</dt><dd><span class="badge amber">地址・入住方式・退房时间待确认</span></dd>
      <dt>入口</dt><dd><a href="https://www.airbnb.jp/trips/v2/upcoming" target="_blank" rel="noopener">Airbnb App「我的行程」</a></dd>
    </dl>
  </div>
  <div class="entry">
    <h3><span>湖畔の宿 支笏湖 丸駒温泉旅館 <span class="badge amber">現地決済</span></span><span class="price">92,850 円</span></h3>
    <div class="bsub">12/28 – 12/29 ・ 1 晚 ・ 男 2・女 1 ・ 湖側和室・朝夕食付 ・ 予約番号 <b>9661</b></div>
    <dl class="metaGrid">
      <dt>入住／退房</dt><dd>15:00 入 ・ 10:00 出</dd>
      <dt>付款</dt><dd>現地決済 ＋ 宿泊税</dd>
      <dt>禁煙</dt><dd><span class="badge amber">未写明 → 电话确认</span></dd>
      <dt>前台</dt><dd><a href="tel:0123252341">0123-25-2341</a> ／ <a href="https://www.marukoma.co.jp/" target="_blank" rel="noopener">官网</a> ／ <a href="https://inquiry2.talkappi.com/inquiry/input?id=93fb704f932f99b3&amp;member_id=ffbcf4c4-0e92-c303-5cc7-6efac4ece858&amp;facility_cd=marukoma-hp&amp;lang_cd=ja&amp;channel=wb&amp;line_id=" target="_blank" rel="noopener">送迎 WEB 预约</a></dd>
    </dl>
  </div>
  <div class="entry">
    <h3><span>机票（JAL 订单）<span class="badge">已订</span></span><span class="price">7,017 円</span></h3>
    <div class="flight"><span class="no">JL513</span> 12/25 羽田 11:30 <span class="ar">→</span> 新千歳 13:10</div>
    <div class="flight"><span class="no">JL518</span> 12/29 新千歳 17:10 <span class="ar">→</span> 羽田 19:00</div>
    <div class="bsub" style="margin-top:8px">没有确认邮件在邮箱里（8 个账号都查过）；以 JAL 订单为准</div>
  </div>
  <div class="entry">
    <h3><span>住宿合计</span><span class="price">242,080 円</span></h3>
    <div class="bsub">149,230（已付）＋ 92,850（現地決済＋宿泊税）</div>
  </div>
</section>"""

    pend_items = [
        "<b>丸駒送迎 WEB 事前预约</b>：12/28 15:27 去程 ／ 回程约 10:00 —— 表单在上方住宿卡，还没提交",
        "<b>丸駒「湖側和室」禁煙</b>未写明 → 打 0123-25-2341 确认",
        "<b>Airbnb 入住信息</b>：地址・入住方式・退房时间都不知道 → Airbnb App 里取",
        "<b>12/25 羽田国际转国内</b>：转机时间够不够，确认一下",
        "<b>12/29 19:00 到羽田后</b>：回中国怎么接（未定）",
    ]
    pending_sec = f"""
<section class="sec reveal" id="todo">
  <div class="sechead"><span class="kanji">弐</span><h2>未定</h2><span class="en">OPEN · {len(pend_items)}</span></div>
  <ul class="pendlist">{''.join(f'<li>{x}</li>' for x in pend_items)}</ul>
</section>"""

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
    transit = f"""
<section class="sec reveal" id="transit">
  <div class="sechead"><span class="kanji">参</span><h2>道 · 交通速查</h2><span class="en">TRANSIT</span></div>
  <div class="tablewrap"><table>
    <thead><tr><th>区间</th><th>方式</th><th>时间</th><th>费用</th><th>备注</th></tr></thead>
    <tbody>{rows_html}</tbody>
  </table></div>
  <div class="swipe">← 表格可左右滑动 →</div>
</section>"""

    lgroups = "".join(
        f'<details><summary>{esc(name)}（{len(items)}）</summary><div class="items">'
        + "".join(link_html(x) for x in items) + "</div></details>"
        for name, items in LINK_GROUPS
    )
    links_sec = f"""
<section class="sec reveal" id="links">
  <div class="sechead"><span class="kanji">肆</span><h2>栞 · 链接总表</h2><span class="en">LINKS</span></div>
  <div class="lgroups">{lgroups}</div>
</section>"""

    footer = f"""
<footer>
  <span class="mark">北海道 · 二〇二六</span>
  资料来源：Obsidian 项目笔记《202612🎯爸妈日本旅游》＋ v3 实际预订版。<br>
  已订金额・航班号・预约号照抄原始记录；标「未定」的条目尚未确认，不是事实。<br>
  封面《雪夜湖畔》与本页支笏湖暮色为 AI 原创插图；其余图：Wikimedia Commons（CC）／旅馆官网。<br>
  更新 {UPDATED}
</footer>"""

    js = r"""
(function(){
  var tabs=[].slice.call(document.querySelectorAll('.dtab'));
  var panels=[].slice.call(document.querySelectorAll('.panel'));
  var KEY='trip-dec2026-v5-done';
  var done={}; try{done=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
  function show(n,scroll){
    n=Math.max(1,Math.min(5,n));
    tabs.forEach(function(t){t.classList.toggle('on',+t.dataset.d===n)});
    panels.forEach(function(p){p.classList.toggle('hide',p.id!=='day-'+n)});
    try{history.replaceState(null,'','#day-'+n)}catch(e){}
    if(scroll){
      var el=document.getElementById('day-'+n);
      var y=el?el.getBoundingClientRect().top+window.scrollY-58:0;
      window.scrollTo({top:Math.max(0,y),behavior:'smooth'});
    }
  }
  tabs.forEach(function(t){t.addEventListener('click',function(){show(+t.dataset.d,true)})});
  [].slice.call(document.querySelectorAll('[data-go]')).forEach(function(b){
    b.addEventListener('click',function(){show(+b.dataset.go,true)});
  });
  [].slice.call(document.querySelectorAll('.tl li')).forEach(function(li){
    var k=li.dataset.k; if(done[k])li.classList.add('done');
    li.addEventListener('click',function(){
      li.classList.toggle('done'); done[k]=li.classList.contains('done');
      try{localStorage.setItem(KEY,JSON.stringify(done))}catch(e){}
    });
  });
  var m=location.hash.match(/day-(\d)/); show(m?+m[1]:1,false);

  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var revs=[].slice.call(document.querySelectorAll('.reveal'));
  if(!reduce&&'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){
      es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
    },{rootMargin:'0px 0px -8% 0px',threshold:0.06});
    revs.forEach(function(r){io.observe(r)});
  }else{ revs.forEach(function(r){r.classList.add('in')}); }
})();
"""

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#f3efe6" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0e1114" media="(prefers-color-scheme: dark)">
<title>北海道 · 旅のしおり ｜ 和爸妈的五天四晚 2026.12.25–12.29</title>
<meta name="description" content="2026年12月25–29日 和爸妈的北海道行程：札幌 3 晚 + 支笏湖丸駒温泉 1 晚。已订住宿与航班、每天时间轴、交通速查、待确认清单。">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
{cover}
{summary}
{nav}
{''.join(panels)}
{stays}
{pending_sec}
{transit}
{links_sec}
{footer}
</div>
<script>{js}</script>
</body>
</html>
"""
    html_doc = linkify_body(html_doc)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_doc)
    print("wrote index.html", len(html_doc), "bytes")


if __name__ == "__main__":
    build()
