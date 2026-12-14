#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""爸妈北海道行程站 · 2026-12 v12 「Liquid Paper」Perplexity × Liquid Glass（单页 · 手机优先）
数据源：Obsidian 项目笔记《202612🎯爸妈日本旅游.md》+ 旧版 v3 build.py
用法：python3 build.py 然后 git add -A && git commit && git push
"""
import os, html, re, shutil, json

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
   v13 — 「A walkable itinerary / 一张能走路的行程表」
   Design thesis: open → see today → no scroll, no search, no tap.
   Time on the left, event on the right, the next thing always in
   front of you. Information first, decoration zero.
   Vocabulary: Linear restraint + Apple typographic order +
   a good watch dial.
   · White / #F5F5F7 surfaces, ink #111113, 3 grays, ONE signal
     colour (#0071E3 light / #2997FF dark) used only for the next
     event and tappable places.
   · SF / system sans only. 17px body, 30px tabular time, 2 weights
     (400 / 600), uppercase-tracked micro labels.
   · Lines, not cards: 0.5px hairlines, no shadows, no gradients,
     no texture. Only 2 rounded elements on the main screen:
     the 5-day segmented switch and the floating next-stop bar.
   · 8pt rhythm, one day per screen, breathe.
   ============================================================ */
:root{
  --bg:#FFFFFF; --bg2:#F5F5F7; --bar:#F5F5F7; --surface:#FFFFFF;
  --ink:#111113; --g1:#6E6E73; --g2:#86868B; --g3:#D2D2D7;
  --line:rgba(17,17,19,.14); --line2:rgba(17,17,19,.08);
  --signal:#0071E3; --signalSoft:rgba(0,113,227,.08);
  --ease:cubic-bezier(.22,1,.36,1);
  --sans:-apple-system,BlinkMacSystemFont,"SF Pro Text","SF Pro Display","Helvetica Neue","PingFang SC","Hiragino Sans GB",system-ui,sans-serif;
}
@media (prefers-color-scheme: dark){
  :root{
    --bg:#000000; --bg2:#111113; --bar:#1C1C1E; --surface:#1C1C1E;
    --ink:#F5F5F7; --g1:#98989D; --g2:#8E8E93; --g3:#3A3A3C;
    --line:rgba(255,255,255,.18); --line2:rgba(255,255,255,.10);
    --signal:#2997FF; --signalSoft:rgba(41,151,255,.14);
  }
}
*{box-sizing:border-box;-webkit-text-size-adjust:100%;-webkit-tap-highlight-color:transparent}
html{background:var(--bg);scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:var(--sans);font-size:17px;line-height:1.45;letter-spacing:-.01em;
  -webkit-font-smoothing:antialiased;overscroll-behavior-y:none}
button{font:inherit;color:inherit}
:focus-visible{outline:2px solid var(--signal);outline-offset:2px}
a{color:inherit;text-decoration:none}
::selection{background:var(--signalSoft)}

/* tabular numerals everywhere a number is read or compared */
.num,.ev-t,.seg,.price,.fn,.tm,.ver,.rp,.dt-time,.kicker{font-variant-numeric:tabular-nums;font-feature-settings:"tnum" 1}

/* ---------- shell ---------- */
.app{max-width:560px;margin:0 auto;min-height:100vh;
  padding:calc(20px + env(safe-area-inset-top)) 20px calc(116px + env(safe-area-inset-bottom));
  position:relative}

/* ---------- masthead ---------- */
.mast{padding:0 0 4px}
.toprow{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:44px}
.kicker{font-size:13px;font-weight:600;letter-spacing:.02em;color:var(--g1);line-height:1.35}
.kicker .cd{color:var(--ink)}
.morebtn{border:0;background:none;color:var(--ink);font-size:15px;font-weight:600;
  min-height:44px;padding:0 0 0 12px;cursor:pointer;flex:none}
.morebtn:active{opacity:.5}
.mast h1{font-size:40px;font-weight:600;letter-spacing:-.03em;line-height:1.08;margin:10px 0 6px;color:var(--ink)}
.daysub{font-size:15px;font-weight:400;color:var(--g1);line-height:1.5;margin:0 0 20px;letter-spacing:-.005em;

}
/* segmented day switch — rounded element #1 */
.segs{display:flex;gap:2px;padding:3px;border:.5px solid var(--line);border-radius:12px;background:var(--bg2);
  margin:0 0 8px}
.seg{flex:1;height:44px;border:0;border-radius:9px;background:transparent;color:var(--g1);
  font-size:16px;font-weight:600;letter-spacing:.01em;cursor:pointer;min-width:0;
  transition:background-color .25s var(--ease),color .25s var(--ease)}
.seg.on{background:var(--ink);color:var(--bg)}
.seg:active{opacity:.6}

/* ---------- day list ---------- */
.day{display:none}
.day.on{display:block;padding-top:16px}
.walk{list-style:none;margin:0;padding:0}
.ev{position:relative;display:grid;grid-template-columns:88px 1fr;gap:14px;
  padding:22px 0;border-top:.5px solid var(--line)}
.ev:last-child{border-bottom:.5px solid var(--line)}
.ev-t{font-size:30px;font-weight:600;letter-spacing:-.035em;line-height:1;color:var(--ink);padding-top:1px}
.ev-b{min-width:0}
.ev-title{font-size:17px;font-weight:600;line-height:1.4;letter-spacing:-.012em;color:var(--ink)}
.ev-title b{font-weight:600}
.ev-note{font-size:15px;color:var(--g1);line-height:1.5;margin-top:5px;letter-spacing:0}
.ev.past{opacity:.36}
.ev.past .ev-t{color:var(--g1)}
.ev.next::before{content:"";position:absolute;left:0;right:0;top:-1px;height:2px;background:var(--signal)}
.ev.next .ev-t{color:var(--signal)}
.dayhint{font-size:13px;color:var(--g2);line-height:1.5;margin:16px 0 0;letter-spacing:0}

/* tappable place names = the map links (whole name is the target) */
a.pl{color:var(--signal);text-decoration:none;
  border-bottom:.5px solid color-mix(in srgb,var(--signal) 35%,transparent);
  padding:3px 0;margin:-3px 0;-webkit-box-decoration-break:clone;box-decoration-break:clone}
a.pl:active{background:var(--signalSoft)}

/* ---------- floating next-stop bar — rounded element #2 ---------- */
.nextbar{position:fixed;left:14px;right:14px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:50;
  max-width:532px;margin:0 auto;height:68px;border-radius:18px;background:var(--bar);
  border:.5px solid var(--line);display:flex;align-items:stretch;overflow:hidden}
.nextbtn{flex:1;min-width:0;border:0;background:none;text-align:left;padding:10px 16px;cursor:pointer;
  display:flex;flex-direction:column;justify-content:center;gap:3px;min-height:68px}
.nextbtn:active{background:var(--signalSoft)}
.nl{font-size:11px;font-weight:600;letter-spacing:.12em;color:var(--g2);line-height:1}
.nv{font-size:15px;font-weight:600;color:var(--ink);line-height:1.3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
  letter-spacing:-.01em}
.nextbar.done .nv{color:var(--g1)}
.nmap{flex:none;width:68px;border:0;border-left:.5px solid var(--line);background:none;
  color:var(--signal);font-size:14px;font-weight:600;cursor:pointer;min-height:68px;padding:0}
.nmap:active{background:var(--signalSoft)}
.nextbar.done .nmap{display:none}

/* ---------- full pages (more / detail) — ordinary screens with a back button ---------- */
.page{position:fixed;inset:0;z-index:100;background:var(--bg2);overflow-y:auto;-webkit-overflow-scrolling:touch;
  display:none;overscroll-behavior:contain}
.page.open{display:block;animation:pageIn .28s var(--ease)}
@keyframes pageIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.pagehead{position:sticky;top:0;z-index:3;background:var(--bg2);
  padding-top:env(safe-area-inset-top);border-bottom:.5px solid var(--line)}
.pagehead .ph{max-width:560px;margin:0 auto;display:flex;align-items:center;gap:4px;min-height:52px;padding:0 16px 0 8px}
.back{border:0;background:none;color:var(--signal);font-size:17px;font-weight:400;
  min-height:44px;padding:0 10px 0 8px;cursor:pointer;display:inline-flex;align-items:center;gap:2px}
.back:active{opacity:.5}
.ptitle{font-size:17px;font-weight:600;letter-spacing:-.01em;color:var(--ink)}
.pagein{max-width:560px;margin:0 auto;padding:0 20px calc(44px + env(safe-area-inset-bottom))}

/* ---------- more page: flat hairline ledger ---------- */
.sec{padding:28px 0 4px}
.sec:first-child{padding-top:20px}
.sec h2{font-size:12px;font-weight:600;letter-spacing:.12em;color:var(--g2);margin:0 0 6px;line-height:1.4}
.bk{padding:0 0 6px}
.bk + .bk{border-top:.5px solid var(--line);padding-top:18px;margin-top:6px}
.bkt{display:flex;align-items:baseline;justify-content:space-between;gap:12px}
.rt{font-size:17px;font-weight:600;line-height:1.35;letter-spacing:-.012em}
.rp{font-size:17px;font-weight:600;white-space:nowrap;letter-spacing:-.01em;font-variant-numeric:tabular-nums}
.rs{font-size:15px;color:var(--g1);line-height:1.5;margin-top:5px;letter-spacing:0}
.rs b{font-weight:600;color:var(--ink)}
.linkrow{display:flex;align-items:center;gap:8px;min-height:44px;padding:11px 0;border-top:.5px solid var(--line2);
  color:var(--signal);font-size:15px;font-weight:400;line-height:1.4;letter-spacing:0}
.linkrow .ar{margin-left:auto;color:var(--g2);font-size:14px;flex:none}
.linkrow b{font-weight:600;color:var(--ink)}
.grplabel{font-size:15px;color:var(--g1);margin:14px 0 2px;line-height:1.4}
.copy{border:0;background:none;color:var(--signal);font-size:15px;font-weight:600;
  min-height:44px;padding:0 8px;cursor:pointer;vertical-align:middle}
.copy:active{opacity:.5}
.frow{display:flex;align-items:baseline;gap:10px;padding:13px 0;border-top:.5px solid var(--line2);font-size:15px;letter-spacing:0}
.frow .fn{font-weight:600;min-width:52px}
.frow .fr{color:var(--g1);flex:1;min-width:0}
.frow .ft{color:var(--g1);white-space:nowrap;font-variant-numeric:tabular-nums}
.metaline{display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-top:.5px solid var(--line2);font-size:15px}
.metaline .mk{color:var(--g1)}
.metaline .mv{text-align:right;line-height:1.4}
.urgent{color:var(--ink)!important;font-weight:600}
.pend{list-style:none;margin:0;padding:0;counter-reset:q}
.pend li{counter-increment:q;position:relative;padding:14px 0 14px 30px;border-top:.5px solid var(--line2);
  font-size:15px;line-height:1.55;letter-spacing:0}
.pend li:first-child{border-top:0;padding-top:6px}
.pend li::before{content:counter(q);position:absolute;left:0;top:15px;font-size:13px;font-weight:600;color:var(--signal);
  font-variant-numeric:tabular-nums;line-height:1.5}
.pend li:first-child::before{top:7px}
.pend li b{font-weight:600}
.trow{padding:15px 0;border-top:.5px solid var(--line2);letter-spacing:0}
.trow:first-child{border-top:0;padding-top:4px}
.tr-route{font-size:17px;font-weight:600;line-height:1.35;letter-spacing:-.012em}
.tr-line{font-size:15px;color:var(--g1);line-height:1.5;margin-top:4px}
.tr-line .td{color:var(--ink);font-variant-numeric:tabular-nums}
.tr-note{font-size:13px;color:var(--g2);line-height:1.5;margin-top:4px}
details.grp{border-top:.5px solid var(--line2)}
details.grp:first-of-type{border-top:0}
details.grp summary{display:flex;align-items:center;min-height:48px;padding:12px 0;cursor:pointer;list-style:none;
  font-size:15px;font-weight:600;color:var(--ink)}
details.grp summary::-webkit-details-marker{display:none}
details.grp summary .cnt{font-weight:400;color:var(--g2);font-size:13px;margin-left:8px}
details.grp summary .chev{margin-left:auto;color:var(--g2);font-size:14px;font-weight:400}
details.grp[open] summary .chev{transform:rotate(90deg)}
details.grp .gbody{padding:0 0 8px}
details.grp .gbody .linkrow{border-top:.5px solid var(--line2)}
.foot{padding:32px 0 8px;border-top:.5px solid var(--line);margin-top:28px;color:var(--g2);font-size:12px;line-height:1.7;letter-spacing:0}
.foot .vp{font-size:11px;letter-spacing:.06em;margin-top:10px;color:var(--g2)}

/* ---------- detail page ---------- */
.dt-day{font-size:13px;font-weight:600;letter-spacing:.02em;color:var(--g1);margin-top:24px}
.dt-time{font-size:60px;font-weight:600;letter-spacing:-.045em;line-height:1;margin:10px 0 10px;color:var(--ink)}
.dt-title{font-size:22px;font-weight:600;line-height:1.35;letter-spacing:-.02em}
.dt-note{font-size:17px;color:var(--g1);line-height:1.55;margin-top:10px;letter-spacing:0}
.dt-h{font-size:12px;font-weight:600;letter-spacing:.12em;color:var(--g2);margin:30px 0 4px}
.dmap{display:flex;align-items:center;gap:8px;min-height:48px;padding:12px 0;border-top:.5px solid var(--line2);
  color:var(--signal);font-size:16px;font-weight:400;letter-spacing:0}
.dmap .ar{margin-left:auto;color:var(--g2);font-size:14px}
.dt-tips{margin:0;padding:0 0 0 18px;font-size:15px;color:var(--g1);line-height:1.6}
.dt-tips li{padding:5px 0}

/* ---------- responsive / a11y ---------- */
@media (min-width:600px){
  .mast h1{font-size:48px}
  .app,.pagein,.pagehead .ph{max-width:600px}
  .nextbar{max-width:572px}
}
@media (prefers-reduced-motion: reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation:none !important;transition:none !important}
  .seg:active,.morebtn:active,.nextbtn:active,.nmap:active,.back:active,.copy:active{opacity:1}
}
@media (prefers-contrast: more){
  :root{--g1:#3A3A3C;--g2:#4A4A4E;--line:rgba(0,0,0,.45);--line2:rgba(0,0,0,.3)}
}
@media (prefers-color-scheme: dark) and (prefers-contrast: more){
  :root{--g1:#D1D1D6;--g2:#AEAEB2;--line:rgba(255,255,255,.5);--line2:rgba(255,255,255,.32)}
}
"""


def esc(s): return html.escape(str(s), quote=True)


def link_html(item):
    icon, label, url, kind = item
    if kind == "tel":
        return f'<a class="linkrow" href="{esc(url)}">{esc(icon)} <span>{label}</span><span class="ar">↗</span></a>'
    return f'<a class="linkrow" href="{esc(url)}" target="_blank" rel="noopener">{esc(icon)} <span>{label}</span><span class="ar">↗</span></a>'


# ---------------------------------------------------------------- 地点 → 谷歌地图
PLACES = {
 "新千歳机场": "新千歳空港", "新千歳空港": "新千歳空港", "新千歳": "新千歳空港", "空港": "新千歳空港",
 "羽田机场": "羽田空港 第1ターミナル", "羽田 T1": "羽田空港 第1ターミナル", "羽田": "羽田空港",
 "札幌站": "JR札幌駅", "札幌駅": "JR札幌駅", "札幌市中央区": "札幌市中央区",
 "大通公园": "大通公園", "大通公園": "大通公園", "大通": "大通公園", "すすきの": "すすきの 札幌",
 "小樽站": "JR小樽駅", "小樽駅": "JR小樽駅", "小樽运河": "小樽運河", "小樽運河": "小樽運河",
 "堺町通り": "小樽 堺町通り", "堺町通": "小樽 堺町通り", "堺町": "小樽 堺町通り", "寿司屋通り": "小樽 寿司屋通り",
 "LeTAO": "ルタオ 本店 小樽", "音乐盒堂": "小樽オルゴール堂 本館",
 "二条市場": "二条市場 札幌", "札幌市時計台": "札幌市時計台", "時計台": "札幌市時計台",
 "大丸": "大丸札幌店", "PARCO": "札幌PARCO", "狸小路": "狸小路商店街", "白い恋人パーク": "白い恋人パーク",
 "千歳駅前": "千歳駅前", "千歳駅": "JR千歳駅", "千歳站前": "千歳駅前", "千歳站": "JR千歳駅",
 "支笏湖バスターミナル": "支笏湖温泉バスターミナル", "支笏湖巴士站": "支笏湖温泉バスターミナル", "支笏湖站": "支笏湖温泉バスターミナル",
 "支笏湖温泉街": "支笏湖温泉街", "温泉街": "支笏湖温泉街",
 "丸駒温泉旅館": "丸駒温泉旅館", "丸駒温泉": "丸駒温泉旅館", "丸駒": "丸駒温泉旅館",
 "游客中心": "支笏湖ビジターセンター", "支笏湖温泉": "支笏湖温泉", "支笏湖": "支笏湖",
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
    """把正文文字节点里的地名变成谷歌地图链接；跳过已有 <a>、脚本、样式、head、h1/h2。"""
    i = doc.index("</head>")
    head, body = doc[:i], doc[i:]
    parts = re.split(r"(<[^>]+>)", body)
    out, in_a, skip = [], False, False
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


def plain(s):
    return re.sub(r"<[^>]+>", "", str(s))


def build():
    # ---------- per-day view ----------
    dayviews = []
    for d in DAYS:
        rows_html = ""
        for j, (t, t1, t2) in enumerate(d["rows"]):
            note = f'<div class="ev-note">{t2}</div>' if t2 else ""
            rows_html += (
                f'<li class="ev" data-day="{d["n"]}" data-idx="{j}" data-t="{esc(t)}">'
                f'<span class="ev-t">{esc(t)}</span>'
                f'<div class="ev-b"><div class="ev-title">{t1}</div>{note}</div></li>'
            )
        hint = f'<p class="dayhint">{esc(d["next_hint"])}</p>' if d.get("next_hint") else ""
        dayviews.append(
            f'<section class="day{" on" if d["n"] == 1 else ""}" id="day-{d["n"]}" data-day="{d["n"]}">'
            f'<ol class="walk">{rows_html}</ol>{hint}</section>'
        )
    dayviews = "\n".join(dayviews)

    # ---------- more page: booked / pending / transit / links ----------
    stays = f"""
    <div class="bk">
      <div class="bkt"><div class="rt">Airbnb 札幌市中央区</div><div class="rp">149,230 円</div></div>
      <div class="rs">已付 · 入住信息待确认</div>
      <div class="rs">12/25 – 12/28 · 3 晚 · 3 人 · 12/9 三菱UFJ-JCB デビット 海外利用分</div>
      <a class="linkrow" href="https://www.airbnb.jp/trips/v2/upcoming" target="_blank" rel="noopener">打开 Airbnb「我的行程」<span class="ar">↗</span></a>
    </div>
    <div class="bk">
      <div class="bkt"><div class="rt">湖畔の宿 支笏湖 丸駒温泉旅館</div><div class="rp">92,850 円</div></div>
      <div class="rs">現地決済</div>
      <div class="rs">12/28 – 12/29 · 1 晚 · 男 2・女 1 · 湖側和室・朝夕食付</div>
      <div class="rs">预约号 <b>9661</b><button class="copy" type="button" data-copy="9661">复制</button></div>
      <div class="metaline"><span class="mk">入住／退房</span><span class="mv">15:00 入 · 10:00 出</span></div>
      <div class="metaline"><span class="mk">付款</span><span class="mv">現地決済 ＋ 宿泊税</span></div>
      <div class="metaline"><span class="mk">禁煙</span><span class="mv urgent">未写明 → 电话确认</span></div>
      <a class="linkrow" href="tel:0123252341">📞 打电话 0123-25-2341<span class="ar">↗</span></a>
      <a class="linkrow" href="https://www.marukoma.co.jp/" target="_blank" rel="noopener">🌐 丸駒温泉 官网<span class="ar">↗</span></a>
      <a class="linkrow" href="https://inquiry2.talkappi.com/inquiry/input?id=93fb704f932f99b3&amp;member_id=ffbcf4c4-0e92-c303-5cc7-6efac4ece858&amp;facility_cd=marukoma-hp&amp;lang_cd=ja&amp;channel=wb&amp;line_id=" target="_blank" rel="noopener">🚐 送迎 WEB 预约<span class="ar">↗</span></a>
    </div>
    <div class="bk">
      <div class="bkt"><div class="rt">机票 · JAL 订单</div><div class="rp">7,017 円</div></div>
      <div class="rs">已订 · 没有确认邮件在邮箱里（8 个账号都查过）；以 JAL 订单为准</div>
      <div class="frow"><span class="fn">JL513</span><span class="fr">12/25 羽田 → 新千歳</span><span class="ft">11:30 → 13:10</span></div>
      <div class="frow"><span class="fn">JL518</span><span class="fr">12/29 新千歳 → 羽田</span><span class="ft">17:10 → 19:00</span></div>
    </div>
    <div class="bk">
      <div class="bkt"><div class="rt">住宿合计</div><div class="rp">242,080 円</div></div>
      <div class="rs">149,230（已付）＋ 92,850（現地決済＋宿泊税） · 机票 7,017 円</div>
    </div>"""

    pend_items = [
        "<b>丸駒送迎 WEB 事前预约</b>：12/28 15:27 去程 ／ 回程约 10:00 —— 表单在预订页住宿卡，还没提交",
        "<b>丸駒「湖側和室」禁煙</b>未写明 → 打 <span style=\"white-space:nowrap\">0123-25-2341</span> 确认",
        "<b>Airbnb 入住信息</b>：地址・入住方式・退房时间都不知道 → Airbnb App 里取",
        "<b>12/25 羽田国际转国内</b>：转机时间够不够，确认一下",
        "<b>12/29 19:00 到羽田后</b>：回中国怎么接（未定）",
    ]
    pend_html = "".join(f"<li>{x}</li>" for x in pend_items)

    tr = [
        ("新千歳空港 → 札幌", "JR 快速エアポート", "约 40 分", "1,230 円／人", "12/25 14:00 ・ 每 12–15 分一班，自由席"),
        ("札幌 → 小樽", "JR 快速列车", "32–40 分", "800 円／人", "12/26 09:30 ・ 坐右侧靠海"),
        ("札幌 → 千歳", "JR 快速列车", "约 31 分", "1,040 円／人", "12/28 13:00"),
        ("千歳駅前 → 支笏湖", "北海道中央バス 3 号站台", "44 分", "1,140 円／人", "12/28 14:43 発 → 15:27 着 ・ 一天 4 班：8:38／11:48／14:43／16:45"),
        ("支笏湖 → 丸駒温泉", "旅馆免费送迎", "20 分", "免费", "仅 15:27／17:30 ・ 需 WEB 事前预约（待确认）"),
        ("支笏湖 → 新千歳空港", "北海道中央バス", "约 49 分", "1,260 円／人", "12/29 12:50 発 → 13:39 着"),
    ]
    tr_html = "".join(
        f'<div class="trow"><div class="tr-route">{esc(a)}</div>'
        f'<div class="tr-line">{esc(b)} · <span class="td">{esc(c)}</span> · <span class="td">{esc(d)}</span></div>'
        f'<div class="tr-note">{esc(e)}</div></div>'
        for a, b, c, d, e in tr
    )

    lgroups = "".join(
        f'<details class="grp"><summary>{esc(name)}<span class="cnt">{len(items)}</span><span class="chev">›</span></summary>'
        f'<div class="gbody">' + "".join(link_html(x) for x in items) + "</div></details>"
        for name, items in LINK_GROUPS
    )

    footer = """
  <footer class="foot">
    北海道 · 2026 冬 · 12月25日 – 29日<br>
    资料来源：Obsidian《202612🎯爸妈日本旅游》＋ v3 实际预订版。已订金额・航班号・预约号照抄原始记录；标「待确认」的条目尚未确认，不是事实。<br>
    图片：Wikimedia Commons（CC）／旅馆官网；封面与支笏湖图为 AI 原创。
    <div class="vp">v13 · 2026-12-14 23:35</div>
  </footer>"""

    more_page = f"""
<section class="page" id="morePage" aria-label="预订与备忘">
  <header class="pagehead"><div class="ph"><button class="back" type="button" data-back>‹ 返回</button><span class="ptitle">预订与备忘</span></div></header>
  <div class="pagein">
    <div class="sec"><h2>已订</h2>{stays}</div>
    <div class="sec"><h2>待确认 · 5</h2><ol class="pend">{pend_html}</ol></div>
    <div class="sec"><h2>交通速查</h2>{tr_html}</div>
    <div class="sec"><h2>链接</h2>{lgroups}</div>
    {footer}
  </div>
</section>
<section class="page" id="detailPage" aria-label="事件详情">
  <header class="pagehead"><div class="ph"><button class="back" type="button" data-back>‹ 返回</button><span class="ptitle">下一件</span></div></header>
  <div class="pagein" id="detailBody"></div>
</section>"""

    # ---------- JS data ----------
    data = []
    for d in DAYS:
        dmap_list = [[lbl, mp(q)] for lbl, q in d["maps"]]
        evs = []
        for t, t1, t2 in d["rows"]:
            txt = plain(t1) + " " + plain(t2)
            m = _PLACE_RE.search(txt)
            if m:
                place = m.group(0)
                murl, mlab = map_url(place), place
            elif dmap_list:
                mlab, murl = dmap_list[0]
            else:
                murl, mlab = "", ""
            evs.append({"t": t, "title": plain(t1), "sub": plain(t2), "map": murl, "mapLabel": mlab})
        dlinks = [[it[0], plain(it[1]), it[2]] for it in DAY_LINKS[d["n"]]]
        month, dayn = d["date"].split("/")
        data.append({
            "n": d["n"], "date": d["date"], "dateFull": f"{int(month)}月{int(dayn)}日 {d['wd']}", "wd": d["wd"],
            "title": d["title"], "tag": d["tag"], "key": plain(d["key"]), "nextHint": d.get("next_hint", ""),
            "events": evs, "maps": dmap_list, "links": dlinks,
            "tips": d["tips"], "pending": d["pending"],
        })
    data_json = json.dumps(data, ensure_ascii=False)

    js = r"""
(function(){
  var DATA = __DATA__;
  var $ = function(s, r){ return (r || document).querySelector(s); };
  var $$ = function(s, r){ return [].slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var JST = 9 * 3600 * 1000, DAY = 86400000;
  /* 12/25 00:00 JST === 12/24 15:00 UTC */
  var START = Date.UTC(2026, 11, 24, 15, 0, 0);
  var END = Date.UTC(2026, 11, 29, 14, 59, 0);

  function jstParts(now){
    var d = new Date(now + JST);
    return { y: d.getUTCFullYear(), m: d.getUTCMonth() + 1, d: d.getUTCDate(), h: d.getUTCHours(), mi: d.getUTCMinutes() };
  }
  function toMin(t){
    var p = t.split(':');
    return (+p[0]) * 60 + (+p[1]);
  }
  function pad(n){ return (n < 10 ? '0' : '') + n; }
  function escH(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  function computeState(now){
    var p = jstParts(now);
    var nowMin = p.h * 60 + p.mi;
    if (now < START){
      var left = Math.ceil((START - now) / DAY);
      return { mode: 'before', daysLeft: left, todayDay: 1, nowMin: nowMin, defaultDay: 1, nextDay: 1, nextIdx: 0 };
    }
    if (now <= END){
      var day = Math.floor((now - START) / DAY) + 1;
      if (day < 1) day = 1; if (day > 5) day = 5;
      var evs = DATA[day - 1].events;
      var ni = -1;
      for (var i = 0; i < evs.length; i++){ if (toMin(evs[i].t) > nowMin){ ni = i; break; } }
      if (ni >= 0) return { mode: 'during', todayDay: day, nowMin: nowMin, defaultDay: day, nextDay: day, nextIdx: ni };
      if (day < 5) return { mode: 'during', todayDay: day, nowMin: nowMin, defaultDay: day, nextDay: day + 1, nextIdx: 0 };
      return { mode: 'during', todayDay: day, nowMin: nowMin, defaultDay: day, nextDay: -1, nextIdx: -1 };
    }
    return { mode: 'after', todayDay: 5, nowMin: nowMin, defaultDay: 5, nextDay: -1, nextIdx: -1 };
  }

  var state = computeState(Date.now());
  var viewDay = state.defaultDay;

  function renderHeader(n){
    var d = DATA[n - 1];
    var kicker = $('#kicker');
    var base = d.dateFull + ' · 第 ' + n + ' 天';
    if (state.mode === 'before'){
      kicker.innerHTML = '<span class="cd">距出发 ' + state.daysLeft + ' 天</span> · ' + escH(base);
    } else if (state.mode === 'after'){
      kicker.innerHTML = '<span class="cd">行程已结束</span> · ' + escH(base);
    } else {
      kicker.textContent = base;
    }
    $('#dayTitle').textContent = d.title;
    $('#daySub').textContent = d.tag;
  }

  function markDay(n){
    $$('.ev').forEach(function(li){
      li.classList.remove('past');
      li.classList.remove('next');
      if (state.mode === 'during' && +li.dataset.day === state.todayDay){
        var idx = +li.dataset.idx;
        var ev = DATA[n - 1].events[idx];
        if (toMin(ev.t) < state.nowMin) li.classList.add('past');
      }
    });
    if (state.nextDay === n && state.nextIdx >= 0){
      var row = $('.ev[data-day="' + n + '"][data-idx="' + state.nextIdx + '"]');
      if (row) row.classList.add('next');
    }
  }

  function setDay(n, smooth){
    n = Math.max(1, Math.min(5, n));
    viewDay = n;
    $$('.day').forEach(function(sec){ sec.classList.toggle('on', +sec.dataset.day === n); });
    $$('.seg').forEach(function(b){
      var on = +b.dataset.day === n;
      b.classList.toggle('on', on);
      b.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    renderHeader(n);
    markDay(n);
    if (smooth) window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
  }
  $$('.seg').forEach(function(b){
    b.addEventListener('click', function(){ setDay(+b.dataset.day, true); });
  });

  /* ---------- floating next-stop bar ---------- */
  var nextEvent = null;
  function updateNext(){
    var bar = $('#nextbar'), text = $('#nextText'), label = $('#nextLabel'), mapBtn = $('#nextMap');
    nextEvent = null;
    if (state.nextDay > 0 && state.nextIdx >= 0){
      var d = DATA[state.nextDay - 1];
      var ev = d.events[state.nextIdx];
      nextEvent = { day: state.nextDay, idx: state.nextIdx, ev: ev };
      label.textContent = '下一件';
      text.textContent = ev.t + ' · ' + ev.title;
      if (ev.map){ mapBtn.style.display = ''; mapBtn.dataset.url = ev.map; mapBtn.dataset.label = ev.mapLabel; }
      else { mapBtn.style.display = 'none'; }
      bar.classList.remove('done');
    } else {
      label.textContent = '行程';
      text.textContent = state.mode === 'after' ? '已结束 · 5 天 4 晚' : '当天行程已结束';
      mapBtn.style.display = 'none';
      bar.classList.add('done');
    }
  }
  $('#nextMap').addEventListener('click', function(){
    var u = this.dataset.url;
    if (u) window.open(u, '_blank', 'noopener');
  });
  $('#nextBtn').addEventListener('click', function(){
    if (nextEvent) openDetail(nextEvent.day, nextEvent.idx);
  });

  /* ---------- pages (ordinary full screens, back button) ---------- */
  function openPage(id){
    $$('.page').forEach(function(p){ p.classList.toggle('open', p.id === id); });
    document.body.style.overflow = 'hidden';
    try { history.pushState({ page: id }, '', '#' + id); } catch(e){}
  }
  function closePages(fromPop){
    if (!$$('.page.open').length) return;
    $$('.page.open').forEach(function(p){ p.classList.remove('open'); });
    document.body.style.overflow = '';
    if (!fromPop){
      if (history.state && history.state.page){ history.back(); }
      else { try { history.replaceState(null, '', location.pathname + location.search); } catch(e){} }
    }
  }
  window.addEventListener('popstate', function(){
    if (!history.state || !history.state.page) closePages(true);
  });
  $$('[data-back]').forEach(function(b){ b.addEventListener('click', function(){ closePages(false); }); });
  $('#openMore').addEventListener('click', function(){ openPage('morePage'); });

  function openDetail(dayN, idx){
    var d = DATA[dayN - 1], ev = d.events[idx];
    var html = '';
    html += '<div class="dt-day">' + escH(d.dateFull) + ' · 第 ' + dayN + ' 天</div>';
    html += '<div class="dt-time">' + escH(ev.t) + '</div>';
    html += '<div class="dt-title">' + escH(ev.title) + '</div>';
    if (ev.sub) html += '<div class="dt-note">' + escH(ev.sub) + '</div>';
    if (d.key) html += '<div class="dt-note">今日关键 · ' + escH(d.key) + '</div>';
    html += '<div class="dt-h">地点</div>';
    var maps = d.maps;
    maps.forEach(function(m){
      html += '<a class="dmap" href="' + escH(m[1]) + '" target="_blank" rel="noopener">📍 ' + escH(m[0]) + '<span class="ar">↗</span></a>';
    });
    if (d.pending && d.pending.length){
      html += '<div class="dt-h">当天待确认</div><ol class="pend">';
      d.pending.forEach(function(p){ html += '<li>' + escH(p) + '</li>'; });
      html += '</ol>';
    }
    if (d.tips && d.tips.length){
      html += '<div class="dt-h">注意事项</div><ul class="dt-tips">';
      d.tips.forEach(function(t){ html += '<li>' + escH(t) + '</li>'; });
      html += '</ul>';
    }
    if (d.links && d.links.length){
      html += '<div class="dt-h">这一天的链接</div>';
      d.links.forEach(function(l){
        html += '<a class="linkrow" href="' + escH(l[2]) + '" target="_blank" rel="noopener">' + escH(l[0]) + ' ' + escH(l[1]) + '<span class="ar">↗</span></a>';
      });
    }
    if (d.nextHint) html += '<p class="dayhint">' + escH(d.nextHint) + '</p>';
    $('#detailBody').innerHTML = html;
    openPage('detailPage');
    $('#detailPage').scrollTop = 0;
  }

  /* ---------- horizontal swipe to change day ---------- */
  var sx = 0, sy = 0, tracking = false;
  var mainEl = $('#main');
  mainEl.addEventListener('pointerdown', function(e){
    if (e.target.closest('a,button')) return;
    sx = e.clientX; sy = e.clientY; tracking = true;
  });
  mainEl.addEventListener('pointerup', function(e){
    if (!tracking) return; tracking = false;
    var dx = e.clientX - sx, dy = e.clientY - sy;
    if (Math.abs(dx) > 56 && Math.abs(dx) > Math.abs(dy) * 1.6){
      setDay(viewDay + (dx < 0 ? 1 : -1), false);
    }
  });
  mainEl.addEventListener('pointercancel', function(){ tracking = false; });

  /* ---------- copy reservation no. ---------- */
  $$('[data-copy]').forEach(function(b){
    var orig = b.textContent;
    b.addEventListener('click', function(){
      var text = b.dataset.copy;
      function ok(){
        b.textContent = '已复制';
        setTimeout(function(){ b.textContent = orig; }, 1400);
      }
      if (navigator.clipboard && navigator.clipboard.writeText){
        navigator.clipboard.writeText(text).then(ok, fallback);
      } else { fallback(); }
      function fallback(){
        try{
          var ta = document.createElement('textarea'); ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
          document.body.appendChild(ta); ta.select(); document.execCommand('copy'); document.body.removeChild(ta); ok();
        }catch(e){}
      }
    });
  });

  /* ---------- init ---------- */
  setDay(state.defaultDay, false);
  updateNext();

  /* PWA */
  if ('serviceWorker' in navigator){
    window.addEventListener('load', function(){
      navigator.serviceWorker.register('./sw.js').catch(function(){});
    });
  }
  /* keep state fresh if the app stays open across midnight */
  document.addEventListener('visibilitychange', function(){
    if (!document.hidden){
      var ns = computeState(Date.now());
      if (ns.mode !== state.mode || ns.todayDay !== state.todayDay || ns.nextIdx !== state.nextIdx){
        state = ns;
        if (state.mode === 'during' && viewDay === state.todayDay) setDay(state.todayDay, false);
        updateNext();
        renderHeader(viewDay);
      }
    }
  });
})();
""".replace("__DATA__", data_json)

    manifest = """{
  "name": "北海道 · 2026 冬",
  "short_name": "北海道",
  "description": "2026年12月25–29日 和爸妈的北海道行程：札幌 3 晚 + 支笏湖丸駒温泉 1 晚。",
  "lang": "zh-CN",
  "start_url": "./",
  "scope": "./",
  "display": "standalone",
  "orientation": "portrait",
  "background_color": "#FFFFFF",
  "theme_color": "#FFFFFF",
  "icons": [
    {"src": "assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
    {"src": "assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}
  ]
}
"""

    sw = """/* 北海道 · 2026 冬 — v13 service worker
   navigation & index.html: network-first (2.5s timeout) -> cache
   static assets: stale-while-revalidate
*/
const CACHE = 'trip-dec2026-v13';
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
    function finish(res){
      if(settled || !res) return false;
      settled = true;
      clearTimeout(timer);
      resolve(res);
      return true;
    }
    function fallback(){
      return caches.match(req, {ignoreSearch: true}).then(function(hit){
        return hit || caches.match('./index.html');
      }).then(function(res){ finish(res); });
    }
    var timer = setTimeout(fallback, 2500);
    fetch(new Request(req, {cache: 'no-store'})).then(function(res){
      if(res && res.status === 200){
        var copy = res.clone();
        caches.open(CACHE).then(function(c){ c.put(req, copy); });
      }
      finish(res);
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

    html_doc = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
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
<!--
  v13 — 「一张能走路的行程表 / A walkable itinerary」
  打开先看到今天：不用滑、不用找、不用点。时间在左，事在右，下一件事永远在眼前。
  信息优先，装饰归零。Line: white + #F5F5F7, ink #111113, one signal blue #0071E3.
-->
<style>__CSS__</style>
</head>
<body>
<div class="app" id="app">
  <header class="mast">
    <div class="toprow">
      <div class="kicker" id="kicker">12月25日 周五 · 第 1 天</div>
      <button class="morebtn" id="openMore" type="button">预订</button>
    </div>
    <h1 id="dayTitle">到札幌</h1>
    <p class="daysub" id="daySub">落地日，不赶</p>
    <div class="segs" id="segs" role="tablist" aria-label="选择日期">
      <button class="seg on" type="button" role="tab" aria-selected="true" data-day="1">25</button>
      <button class="seg" type="button" role="tab" aria-selected="false" data-day="2">26</button>
      <button class="seg" type="button" role="tab" aria-selected="false" data-day="3">27</button>
      <button class="seg" type="button" role="tab" aria-selected="false" data-day="4">28</button>
      <button class="seg" type="button" role="tab" aria-selected="false" data-day="5">29</button>
    </div>
  </header>
  <main id="main">
__DAYVIEWS__
  </main>
</div>

<div class="nextbar" id="nextbar" role="region" aria-label="下一件事">
  <button class="nextbtn" id="nextBtn" type="button">
    <span class="nl" id="nextLabel">下一件</span>
    <span class="nv" id="nextText">11:30 · 羽田机场起飞 JL513</span>
  </button>
  <button class="nmap" id="nextMap" type="button" aria-label="打开地图">地图</button>
</div>

__MORE__
<script>__JS__</script>
</body>
</html>
"""
    html_doc = (html_doc.replace("__CSS__", CSS)
                        .replace("__DAYVIEWS__", dayviews)
                        .replace("__MORE__", more_page)
                        .replace("__JS__", js))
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
