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
   ART DIRECTION — 「精密」/ Machined minimal
   Apple hardware-page + Braun/Dieterms discipline: an 8px grid,
   anodized-aluminum card surfaces (hairline edge + faint inner
   highlight, never fat shadows), SF type with optical tracking,
   one accent blue, monospaced-feel tabular numerals, single-stroke
   geometric icons, and short spring-settled motion that reads like
   a detent click. No texture, no ornament, no decorative stroke.
   ============================================================ */
:root{
  --bg:#f2f2f7; --card:#ffffff; --cardGrad:linear-gradient(180deg,#ffffff 0%,#fafafc 100%);
  --ink:#1d1d1f; --ink2:#6e6e73; --ink3:#86868b;
  --hair:rgba(0,0,0,.12); --hair2:rgba(0,0,0,.07);
  --edge:rgba(0,0,0,.12); --hi:rgba(255,255,255,.95);
  --accent:#0071e3; --accentSoft:rgba(0,113,227,.10);
  --orange:#b25000; --orangeSoft:rgba(255,149,0,.12);
  --seg:rgba(118,118,128,.16); --thumb:#ffffff;
  --blur:rgba(251,251,253,.74);
  --ease:cubic-bezier(.2,0,0,1); --spring:cubic-bezier(.32,1.28,.46,1);
}
@media (prefers-color-scheme: dark){
  :root{
    --bg:#000000; --card:#1c1c1e; --cardGrad:linear-gradient(180deg,#202022 0%,#19191b 100%);
    --ink:#f5f5f7; --ink2:#a1a1a6; --ink3:#86868b;
    --hair:rgba(255,255,255,.15); --hair2:rgba(255,255,255,.09);
    --edge:rgba(255,255,255,.13); --hi:rgba(255,255,255,.08);
    --accent:#2997ff; --accentSoft:rgba(41,151,255,.16);
    --orange:#ff9f0a; --orangeSoft:rgba(255,159,10,.16);
    --seg:rgba(118,118,128,.24); --thumb:#636366;
    --blur:rgba(22,22,23,.72);
  }
}
*{box-sizing:border-box;-webkit-text-size-adjust:100%;-webkit-tap-highlight-color:transparent}
html{scroll-behavior:smooth;background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","SF Pro Display","Helvetica Neue","PingFang SC",system-ui,sans-serif;
  font-size:17px;line-height:1.47;letter-spacing:-.022em;
  -webkit-font-smoothing:antialiased;
  padding-bottom:calc(16px + env(safe-area-inset-bottom));}
.wrap{max-width:600px;margin:0 auto;padding:0 16px}
a{color:var(--accent);text-decoration:none}
a.pl{color:var(--accent);text-decoration:underline;text-decoration-thickness:.5px;text-underline-offset:2.5px;
  text-decoration-color:color-mix(in srgb,var(--accent) 50%,transparent);
  padding:4px 1px;margin:-4px -1px;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:4px}
a.pl::after{content:"↗";font-size:.62em;opacity:.6;margin-left:1px;vertical-align:.35em;text-decoration:none;display:inline-block}
a.pl:active{background:var(--accentSoft)}
.nolink{pointer-events:none}
svg.ic{width:1em;height:1em;display:inline-block;vertical-align:-.14em;stroke:currentColor;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;flex:none}

/* ---------- 页头：留白 + 精准排版 ---------- */
.hero{padding:calc(44px + env(safe-area-inset-top)) 0 24px}
.hero .meta{display:flex;align-items:center;gap:8px;font-size:12px;font-weight:600;letter-spacing:.12em;color:var(--ink3)}
.hero .meta .rule{width:24px;height:1px;background:var(--ink3);opacity:.5}
.hero h1{font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text",sans-serif;
  font-size:clamp(3rem,14vw,4rem);font-weight:700;letter-spacing:-.045em;line-height:1.02;margin:12px 0 10px}
.hero .sub{font-size:19px;font-weight:500;letter-spacing:-.02em;color:var(--ink2);line-height:1.35}
.hero .sub b{color:var(--ink);font-weight:600}
.hero .est{display:inline-flex;align-items:center;gap:6px;margin-top:16px;font-size:13px;letter-spacing:-.005em;color:var(--ink2)}
.hero .est .led{width:6px;height:6px;border-radius:50%;background:#30d158;box-shadow:0 0 0 3px rgba(48,209,88,.16)}

/* ---------- 卡片：铝合金面板质感 ---------- */
.card{background:var(--cardGrad);border-radius:16px;
  box-shadow:inset 0 1px 0 var(--hi),0 0 0 .5px var(--edge),0 1px 2px rgba(0,0,0,.04),0 8px 24px -12px rgba(0,0,0,.10);
  overflow:hidden;margin:0 0 16px}
.row{display:flex;align-items:flex-start;gap:12px;padding:12px 16px;position:relative}
.row + .row::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.row.inset + .row::before{left:72px}
.kv{display:flex;gap:14px;align-items:baseline;padding:10px 16px;position:relative;font-size:15px;line-height:1.4}
.kv + .kv::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.kv .k{flex:none;width:52px;font-size:11px;font-weight:600;letter-spacing:.08em;color:var(--ink3);text-transform:uppercase;padding-top:2px}
.kv .v{flex:1;min-width:0;letter-spacing:-.01em}
.kv .v b{font-weight:600}
.kv .v .tnum{font-variant-numeric:tabular-nums;letter-spacing:0}
.cardfoot{padding:8px 16px 10px;font-size:12px;color:var(--ink3);letter-spacing:-.005em;line-height:1.45;position:relative}
.cardfoot::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair2)}

/* ---------- 吸顶导航：毛玻璃 + 折叠标题 + 分段控件 ---------- */
.topbar{position:sticky;top:0;z-index:50;margin:0 -16px 16px;padding:0 16px;
  padding-top:env(safe-area-inset-top);
  background:transparent;transition:background-color .28s var(--ease),box-shadow .28s var(--ease);
  -webkit-backdrop-filter:blur(0px) saturate(100%);backdrop-filter:blur(0px) saturate(100%)}
.topbar.scrolled{background:var(--blur);box-shadow:0 .5px 0 var(--hair);
  -webkit-backdrop-filter:blur(20px) saturate(180%);backdrop-filter:blur(20px) saturate(180%)}
.navrow{display:flex;align-items:center;justify-content:space-between;height:0;opacity:0;overflow:hidden;
  transition:height .3s var(--ease),opacity .18s linear}
.topbar.scrolled .navrow{height:44px;opacity:1}
.navrow .nt{font-size:17px;font-weight:600;letter-spacing:-.022em}
.navrow .nm{font-size:12px;color:var(--ink3);letter-spacing:.04em;font-variant-numeric:tabular-nums}
.seg{position:relative;display:flex;background:var(--seg);border-radius:9px;padding:2px;height:36px;margin-bottom:8px}
.thumbbar{position:absolute;z-index:0;top:2px;bottom:2px;left:0;width:0;border-radius:7px;background:var(--thumb);
  box-shadow:0 3px 8px rgba(0,0,0,.12),0 3px 1px rgba(0,0,0,.04),0 0 0 .5px rgba(0,0,0,.04);
  transition:transform .42s var(--spring),width .42s var(--spring);will-change:transform,width;pointer-events:none}
@media (prefers-color-scheme: dark){.thumbbar{box-shadow:0 3px 8px rgba(0,0,0,.45),0 0 0 .5px rgba(255,255,255,.04)}}
.segbtn{z-index:1;flex:1;min-width:0;border:0;background:transparent;color:var(--ink2);font:inherit;cursor:pointer;position:relative;
  border-radius:7px;padding:0 2px;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.12;
  transition:color .2s var(--ease),transform .1s ease-out;-webkit-appearance:none}
.segbtn .sd{font-size:13px;font-weight:600;letter-spacing:-.01em;font-variant-numeric:tabular-nums}
.segbtn .sw{font-size:9.5px;font-weight:500;letter-spacing:.02em;opacity:.8}
.segbtn.on{color:var(--ink)}
.segbtn:active{transform:scale(.96)}
.segbtn .dot{position:absolute;top:4px;right:5px;width:5px;height:5px;border-radius:50%;background:var(--orange)}
.segbtn.hide,.panel.hide{display:none}

/* ---------- 每天面板 ---------- */
.panel{padding:4px 0 0}
.panel:not(.hide){animation:dayIn .34s var(--ease)}
@keyframes dayIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.dayhead{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;padding:0 4px 12px}
.dayhead .eyebrow{font-size:12px;font-weight:600;letter-spacing:.1em;color:var(--ink3);text-transform:uppercase;font-variant-numeric:tabular-nums}
.dayhead h2{font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text",sans-serif;
  font-size:28px;font-weight:700;letter-spacing:-.03em;line-height:1.12;margin:4px 0 0}
.dayhead .tag{font-size:13px;color:var(--ink3);letter-spacing:-.005em;margin-top:6px}
.dayhead .warn{flex:none;font-size:11px;font-weight:600;letter-spacing:.02em;color:var(--orange);
  background:var(--orangeSoft);padding:3px 8px;border-radius:999px;white-space:nowrap;margin-bottom:2px}

/* 图片卡 */
.shot{position:relative;border-radius:16px;overflow:hidden;margin:0 0 16px;
  box-shadow:0 0 0 .5px var(--edge),0 8px 24px -14px rgba(0,0,0,.22)}
.shot img{width:100%;height:176px;object-fit:cover;display:block;background:#d2d2d7}
.shot .cap a.pl{color:#fff;text-decoration-color:rgba(255,255,255,.55)}
.shot .cap{position:absolute;right:10px;bottom:10px;font-size:11px;color:#fff;letter-spacing:.01em;
  background:rgba(0,0,0,.42);-webkit-backdrop-filter:blur(14px) saturate(160%);backdrop-filter:blur(14px) saturate(160%);
  padding:3px 8px;border-radius:6px}
.shot .dayno{position:absolute;left:12px;top:10px;font-size:11px;font-weight:600;letter-spacing:.1em;color:#fff;
  background:rgba(0,0,0,.42);-webkit-backdrop-filter:blur(14px) saturate(160%);backdrop-filter:blur(14px) saturate(160%);
  padding:3px 8px;border-radius:6px;font-variant-numeric:tabular-nums}

/* 关键卡 */
.keycard{display:flex;align-items:center;gap:12px;padding:14px 16px;margin:0 0 16px}
.keycard .badge{flex:none;width:34px;height:34px;border-radius:10px;background:var(--accentSoft);color:var(--accent);
  display:grid;place-items:center;box-shadow:inset 0 1px 0 var(--hi)}
.keycard .badge svg{width:18px;height:18px;stroke-width:2}
.keycard .lt{font-size:11px;font-weight:600;letter-spacing:.1em;color:var(--ink3);text-transform:uppercase}
.keycard .tx{font-size:16px;font-weight:600;letter-spacing:-.02em;line-height:1.35;margin-top:1px;text-wrap:balance}

/* 时间轴卡 */
.tl{list-style:none;margin:0;padding:0;counter-reset:none}
.tl li{display:flex;align-items:flex-start;gap:12px;padding:12px 16px;position:relative;cursor:pointer;min-height:56px;
  transition:background-color .12s linear,transform .12s ease-out;scroll-margin-top:100px}
.tl li + li::before{content:"";position:absolute;left:78px;right:0;top:0;height:.5px;background:var(--hair)}
.tl li:active{background:var(--accentSoft)}
.tl .tm{flex:none;width:50px;font-size:15px;font-weight:600;letter-spacing:-.01em;color:var(--ink);
  font-variant-numeric:tabular-nums;padding-top:1px}
.tl .bd{flex:1;min-width:0}
.tl .t1{font-size:16px;font-weight:500;letter-spacing:-.02em;line-height:1.4}
.tl .t2{font-size:13px;color:var(--ink2);letter-spacing:-.005em;line-height:1.45;margin-top:2px}
.tl .ck{flex:none;width:24px;height:24px;border-radius:50%;border:1.5px solid var(--hair);margin-top:1px;
  display:grid;place-items:center;color:#fff;transition:background-color .24s var(--ease),border-color .24s var(--ease),transform .34s var(--spring)}
.tl .ck svg{width:12px;height:12px;stroke-width:2.6;opacity:0;transform:scale(.4);transition:opacity .18s var(--ease),transform .34s var(--spring)}
.tl li.done .t1,.tl li.done .tm{color:var(--ink3)}
.tl li.done .ck{background:var(--accent);border-color:var(--accent)}
.tl li.done .ck svg{opacity:1;transform:none}
.tl li:active .ck{transform:scale(.9)}

/* 待确认 */
.warncard{margin:0 0 16px}
.warncard .wh{display:flex;align-items:center;gap:8px;padding:12px 16px 4px;font-size:11px;font-weight:700;letter-spacing:.1em;color:var(--orange);text-transform:uppercase}
.warncard .wh svg{width:15px;height:15px;stroke-width:2.1}
.warncard ul{list-style:none;margin:0;padding:0 16px 4px}
.warncard li{position:relative;padding:7px 0 7px 14px;font-size:14px;line-height:1.45;color:var(--ink)}
.warncard li::before{content:"";position:absolute;left:0;top:15px;width:5px;height:5px;border-radius:50%;background:var(--orange)}
.warncard li + li{box-shadow:0 -.5px 0 var(--hair2)}

/* 折叠行 */
details.disc{margin:0 0 16px}
details.disc .card{margin:0}
details.disc summary{display:flex;align-items:center;gap:10px;padding:12px 16px;min-height:48px;cursor:pointer;list-style:none;
  font-size:15px;font-weight:500;letter-spacing:-.015em;color:var(--ink);position:relative}
details.disc summary::-webkit-details-marker{display:none}
details.disc summary .chev{margin-left:auto;color:var(--ink3);transition:transform .3s var(--spring)}
details.disc summary .cnt{font-size:12px;color:var(--ink3);font-variant-numeric:tabular-nums}
details.disc[open] summary .chev{transform:rotate(90deg)}
details.disc .body{padding:0 16px 10px;position:relative}
details.disc .body::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair2)}
details.disc .body ul{margin:0;padding:8px 0 0 18px;font-size:14px;line-height:1.5;color:var(--ink2)}
details.disc .body a{display:flex;align-items:center;gap:8px;padding:9px 0;font-size:14px;color:var(--accent);letter-spacing:-.01em}
details.disc .body a + a{box-shadow:0 -.5px 0 var(--hair2)}
details.disc .body .lrow{position:relative}

/* 地图按钮 */
.maps{display:flex;flex-wrap:wrap;gap:8px;padding:12px 16px}
.mapbtn{display:inline-flex;align-items:center;gap:5px;padding:8px 12px;min-height:36px;border-radius:999px;
  background:var(--accentSoft);color:var(--accent);font-size:13px;font-weight:600;letter-spacing:-.01em;
  transition:transform .12s ease-out,opacity .12s linear}
.mapbtn svg{width:13px;height:13px;stroke-width:2}
.mapbtn:active{transform:scale(.96);opacity:.7}
.taxi{padding:12px 16px;text-align:center;position:relative}
.taxi::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.taxi .l{font-size:11px;letter-spacing:.1em;color:var(--ink3);text-transform:uppercase;margin-bottom:2px}
.taxi .jp{font-size:15px;font-weight:600;letter-spacing:-.01em}
.note{font-size:12px;color:var(--ink3);padding:2px 4px 12px;letter-spacing:-.005em;line-height:1.4}

/* 前一天/后一天 */
.pager{margin:0 0 4px}
.pager button{display:flex;align-items:center;gap:8px;width:100%;min-height:48px;padding:12px 16px;border:0;background:transparent;
  font:inherit;font-size:15px;font-weight:500;letter-spacing:-.015em;color:var(--accent);cursor:pointer;position:relative;
  transition:background-color .12s linear,transform .12s ease-out;-webkit-appearance:none}
.pager button + button::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.pager button:active{background:var(--accentSoft);transform:scale(.995)}
.pager button:disabled{color:var(--ink3);opacity:.45}
.pager button.next{justify-content:flex-end}
.pager button svg{width:15px;height:15px;stroke-width:2.2}

/* ---------- 章节 ---------- */
.sec{margin:36px 0 0;scroll-margin-top:116px}
.sechead{display:flex;align-items:baseline;justify-content:space-between;padding:0 4px 8px}
.sechead h2{font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text",sans-serif;
  font-size:26px;font-weight:700;letter-spacing:-.03em;margin:0;line-height:1.15}
.sechead .cap{font-size:11px;font-weight:600;letter-spacing:.1em;color:var(--ink3);text-transform:uppercase}
.brow{display:flex;align-items:baseline;justify-content:space-between;gap:10px;padding:12px 16px 2px}
.brow .bt{font-size:16px;font-weight:600;letter-spacing:-.02em;line-height:1.3}
.brow .price{font-size:17px;font-weight:600;letter-spacing:-.01em;font-variant-numeric:tabular-nums;white-space:nowrap}
.bsub{font-size:13px;color:var(--ink2);letter-spacing:-.005em;padding:2px 16px 6px;line-height:1.45}
.chips{display:flex;flex-wrap:wrap;gap:6px;padding:0 16px 4px}
.badge{font-size:10.5px;font-weight:600;letter-spacing:.02em;padding:2px 7px;border-radius:999px;background:var(--accentSoft);color:var(--accent);white-space:nowrap}
.badge.warn{background:var(--orangeSoft);color:var(--orange)}
.badge.gray{background:var(--hair2);color:var(--ink2)}
.meta{display:grid;grid-template-columns:auto 1fr;gap:0 12px;font-size:14px;padding:4px 0 6px}
.meta dt{font-size:12px;color:var(--ink3);padding:6px 0 6px 16px;letter-spacing:-.005em}
.meta dd{margin:0;padding:6px 16px 6px 0;min-width:0;letter-spacing:-.01em;line-height:1.4}
.meta dd,.meta dt{position:relative}
.meta dd::before,.meta dt::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair2)}
.meta dt:first-of-type::before,.meta dd:first-of-type::before{display:none}
.flight{display:flex;align-items:center;gap:10px;padding:11px 16px;position:relative;font-size:14px;letter-spacing:-.01em}
.flight + .flight::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.flight .fn{font-weight:700;font-size:15px;letter-spacing:-.01em;font-variant-numeric:tabular-nums;min-width:46px}
.flight .tm{font-variant-numeric:tabular-nums;letter-spacing:0;color:var(--ink2);margin-left:auto;white-space:nowrap}
.flight .ar{color:var(--ink3)}
.flight .rt{font-size:13px;color:var(--ink2);min-width:0}

.pendlist{list-style:none;margin:0;padding:0;counter-reset:q}
.pendlist li{counter-increment:q;position:relative;padding:11px 16px 11px 44px;font-size:14px;line-height:1.45;letter-spacing:-.01em}
.pendlist li + li{box-shadow:0 -.5px 0 var(--hair)}
.pendlist li::before{content:"0" counter(q);position:absolute;left:16px;top:11px;font-size:12px;font-weight:600;
  color:var(--ink3);font-variant-numeric:tabular-nums;letter-spacing:0}
.pendlist li b{font-weight:600;color:var(--orange)}

.tablewrap{overflow-x:auto;-webkit-overflow-scrolling:touch}
table{border-collapse:collapse;width:100%;min-width:440px;font-size:12.5px;letter-spacing:-.005em}
th,td{padding:10px 8px 10px 0;border-bottom:.5px solid var(--hair);text-align:left;white-space:nowrap;vertical-align:top}
th:last-child,td:last-child{white-space:normal;min-width:132px;line-height:1.4}
th:first-child,td:first-child{padding-left:16px}
th{font-size:11px;font-weight:600;letter-spacing:.08em;color:var(--ink3);text-transform:uppercase;background:var(--hair2)}
td:first-child{font-weight:600}
td.num{font-variant-numeric:tabular-nums;letter-spacing:0}
tr:last-child td{border-bottom:0}
.swipe{font-size:11px;color:var(--ink3);padding:8px 16px 10px;letter-spacing:.01em}

.lgroups details{position:relative}
.lgroups details + details::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair)}
.lgroups summary{display:flex;align-items:center;gap:10px;padding:12px 16px;min-height:48px;cursor:pointer;list-style:none;
  font-size:15px;font-weight:500;letter-spacing:-.015em;color:var(--ink)}
.lgroups summary::-webkit-details-marker{display:none}
.lgroups summary .chev{margin-left:auto;color:var(--ink3);transition:transform .3s var(--spring)}
.lgroups summary .cnt{font-size:12px;color:var(--ink3);font-variant-numeric:tabular-nums}
.lgroups details[open] summary .chev{transform:rotate(90deg)}
.lgroups .items{padding:0 16px 6px;position:relative}
.lgroups .items::before{content:"";position:absolute;left:16px;right:0;top:0;height:.5px;background:var(--hair2)}
.lgroups .items a{display:flex;align-items:center;gap:8px;padding:10px 0;font-size:14px;color:var(--accent);letter-spacing:-.01em}
.lgroups .items a + a{box-shadow:0 -.5px 0 var(--hair2)}

footer{padding:32px 4px 24px;color:var(--ink3);font-size:11px;line-height:1.7;letter-spacing:-.002em}
footer .fl{margin-bottom:4px}
footer .rule{height:.5px;background:var(--hair);margin:16px 0}
@media (min-width:600px){
  .hero h1{font-size:4.25rem}
  .shot img{height:220px}
}
/* ---------- 可访问性 ---------- */
@media (prefers-reduced-motion: reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation:none !important;transition:none !important}
  .tl li:active,.mapbtn:active,.segbtn:active,.pager button:active{transform:none}
}
@media (prefers-reduced-transparency: reduce){
  .topbar.scrolled{background:var(--bg);-webkit-backdrop-filter:none;backdrop-filter:none}
  .shot .cap,.shot .dayno{background:rgba(0,0,0,.78);-webkit-backdrop-filter:none;backdrop-filter:none}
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
    DAY_IMGS = {
        1: ("assets/img/d1_station.jpg", "雪中的札幌站（资料图）"),
        2: ("assets/img/d2_otaru.jpg", "小樽運河（资料图）"),
        3: ("assets/img/d3_clock.jpg", "札幌市時計台"),
        4: ("assets/img/d4_winter.jpg", "支笏湖 露天風呂（AI 原创图）"),
        5: ("assets/img/d5_jal.jpg", "新千歳空港 JAL A350（资料图）"),
    }
    CHEV = '<svg class="ic chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
    CHEV_L = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'
    CHECK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
    PIN = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6.2 7-11.2A7 7 0 0 0 5 9.8C5 14.8 12 21 12 21z"/><circle cx="12" cy="10" r="2.4"/></svg>'
    BOLT = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2L4.5 13.5H11L10 22l9-12h-6.5L13 2z"/></svg>'
    WARN = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5L22 20H2L12 3.5z"/><path d="M12 10v4.5"/><circle cx="12" cy="17" r=".6"/></svg>'

    hero = """
<header class="hero" id="hero">
  <div class="meta">2026 WINTER <span class="rule"></span> HOKKAIDO</div>
  <h1>北海道</h1>
  <p class="sub">12月25日 – 29日 · <b>5 天 4 晚</b> · 和爸妈一起</p>
  <div class="est"><span class="led"></span>住宿已订 · 2 处</div>
</header>
"""
    summary = """
<div class="card" id="summary">
  <div class="kv"><span class="k">去程</span><span class="v"><b>JL513</b> <span class="tnum" style="color:var(--ink2)">12/25</span><br><span class="tnum">羽田 11:30 → 新千歳 13:10</span></span></div>
  <div class="kv"><span class="k">回程</span><span class="v"><b>JL518</b> <span class="tnum" style="color:var(--ink2)">12/29</span><br><span class="tnum">新千歳 17:10 → 羽田 19:00</span></span></div>
  <div class="kv"><span class="k">住宿</span><span class="v">Airbnb 札幌市中央区 3 晚（已付）<br>丸駒温泉旅館 1 晚（現地決済）</span></div>
  <div class="cardfoot">蓝字带下划线的地名可点开谷歌地图；带橙点的日期有待确认项。</div>
</div>
"""
    tabs = ''.join(
        '<button class="segbtn' + (' on' if d["n"] == 1 else '') + f'" data-d="{d["n"]}" type="button" role="tab" aria-selected="{"true" if d["n"]==1 else "false"}">'
        + f'<span class="sd">{d["date"]}</span><span class="sw">{d["wd"]}</span>'
        + ('<span class="dot"></span>' if d["pending"] else '') + '</button>'
        for d in DAYS
    )
    topbar = f"""
<div class="topbar" id="topbar">
  <div class="navrow"><span class="nt">北海道</span><span class="nm">2026 冬 · 12.25 – 12.29</span></div>
  <div class="seg" id="seg" role="tablist" aria-label="日期">{tabs}<span class="thumbbar" id="thumb" aria-hidden="true"></span></div>
</div>
"""

    panels = []
    for i, d in enumerate(DAYS):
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
        prev_btn = (f'<button type="button" data-go="{d["n"]-1}">{CHEV_L}前一天</button>' if i > 0
                    else f'<button type="button" disabled>{CHEV_L}前一天</button>')
        next_btn = (f'<button type="button" class="next" data-go="{d["n"]+1}">后一天{CHEV}</button>' if i < len(DAYS)-1
                    else f'<button type="button" class="next" disabled>后一天{CHEV}</button>')
        warn_badge = f'<span class="warn">{len(d["pending"])} 项待确认</span>' if d["pending"] else ''
        panels.append(f"""
<section class="panel{" hide" if i>0 else ""}" id="day-{d['n']}">
  <div class="dayhead">
    <div>
      <div class="eyebrow">DAY 0{d["n"]} · {esc(d["date"])} · {esc(d["wd"])}</div>
      <h2>{esc(d["title"])}</h2>
      <div class="tag">{esc(d["tag"])}</div>
    </div>
    {warn_badge}
  </div>
  <figure class="shot">
    <img src="{esc(img)}" alt="{esc(cap)}" loading="lazy" decoding="async" width="1100" height="620">
    <span class="dayno">DAY 0{d["n"]}</span>
    <span class="cap">{esc(cap)}</span>
  </figure>
  <div class="card keycard">
    <span class="badge">{BOLT}</span>
    <div><div class="lt">今日关键</div><div class="tx">{esc(d["key"])}</div></div>
  </div>
  <ul class="card tl">{rows}</ul>
  {pend}
  <div class="card">
    <details class="disc" style="margin:0">
      <summary>注意事项 <span class="cnt">{len(d["tips"])}</span>{CHEV}</summary>
      <div class="body"><ul>{tips}</ul></div>
    </details>
  </div>
  <div class="card" style="margin-top:16px">
    <div class="maps">{maps}</div>
    {taxi}
  </div>
  <div class="card">
    <details class="disc" style="margin:0">
      <summary>这一天的链接 <span class="cnt">{len(DAY_LINKS[d["n"]])}</span>{CHEV}</summary>
      <div class="body">{dlinks}</div>
    </details>
  </div>
  <div class="note">点时间轴可打勾（存在本机）· {esc(d["next_hint"])}</div>
  <div class="card pager">{prev_btn}{next_btn}</div>
</section>""")

    stays = f"""
<section class="sec" id="stay">
  <div class="sechead"><h2>已订</h2><span class="cap">BOOKED</span></div>
  <div class="card">
    <div class="brow"><span class="bt">Airbnb 札幌市中央区</span><span class="price">149,230 円</span></div>
    <div class="chips"><span class="badge">已付</span><span class="badge warn">入住信息待确认</span></div>
    <div class="bsub">12/25 – 12/28 ・ 3 晚 ・ 3 人 ・ 12/9 三菱UFJ-JCB デビット 海外利用分</div>
    <dl class="meta">
      <dt>入口</dt><dd><a href="https://www.airbnb.jp/trips/v2/upcoming" target="_blank" rel="noopener">Airbnb App「我的行程」</a></dd>
    </dl>
  </div>
  <div class="card">
    <div class="brow"><span class="bt">湖畔の宿 支笏湖 丸駒温泉旅館</span><span class="price">92,850 円</span></div>
    <div class="chips"><span class="badge gray">現地決済</span><span class="badge warn">禁煙未写明</span></div>
    <div class="bsub">12/28 – 12/29 ・ 1 晚 ・ 男 2・女 1 ・ 湖側和室・朝夕食付 ・ 预约号 9661</div>
    <dl class="meta">
      <dt>入住／退房</dt><dd>15:00 入 ・ 10:00 出</dd>
      <dt>付款</dt><dd>現地決済 ＋ 宿泊税</dd>
      <dt>前台</dt><dd><a href="tel:0123252341">0123-25-2341</a> ／ <a href="https://www.marukoma.co.jp/" target="_blank" rel="noopener">官网</a> ／ <a href="https://inquiry2.talkappi.com/inquiry/input?id=93fb704f932f99b3&amp;member_id=ffbcf4c4-0e92-c303-5cc7-6efac4ece858&amp;facility_cd=marukoma-hp&amp;lang_cd=ja&amp;channel=wb&amp;line_id=" target="_blank" rel="noopener">送迎 WEB 预约</a></dd>
    </dl>
  </div>
  <div class="card">
    <div class="brow"><span class="bt">机票 · JAL 订单</span><span class="price">7,017 円</span></div>
    <div class="chips"><span class="badge">已订</span></div>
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
        "<b>丸駒送迎 WEB 事前预约</b>：12/28 15:27 去程 ／ 回程约 10:00 —— 表单在上方住宿卡，还没提交",
        "<b>丸駒「湖側和室」禁煙</b>未写明 → 打 0123-25-2341 确认",
        "<b>Airbnb 入住信息</b>：地址・入住方式・退房时间都不知道 → Airbnb App 里取",
        "<b>12/25 羽田国际转国内</b>：转机时间够不够，确认一下",
        "<b>12/29 19:00 到羽田后</b>：回中国怎么接（未定）",
    ]
    pending_sec = f"""
<section class="sec" id="todo">
  <div class="sechead"><h2>待确认</h2><span class="cap">{len(pend_items)} OPEN</span></div>
  <div class="card"><ol class="pendlist">{''.join(f'<li>{x}</li>' for x in pend_items)}</ol></div>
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
<section class="sec" id="transit">
  <div class="sechead"><h2>交通速查</h2><span class="cap">TRANSIT</span></div>
  <div class="card">
    <div class="tablewrap"><table>
      <thead><tr><th>区间</th><th>方式</th><th>时间</th><th>费用</th><th>备注</th></tr></thead>
      <tbody>{rows_html}</tbody>
    </table></div>
    <div class="swipe">← 表格可左右滑动 →</div>
  </div>
</section>"""

    lgroups = "".join(
        f'<details><summary>{esc(name)} <span class="cnt">{len(items)}</span>{CHEV}</summary><div class="items">'
        + "".join(link_html(x) for x in items) + "</div></details>"
        for name, items in LINK_GROUPS
    )
    links_sec = f"""
<section class="sec" id="links">
  <div class="sechead"><h2>链接总表</h2><span class="cap">LINKS</span></div>
  <div class="card lgroups">{lgroups}</div>
</section>"""

    footer = f"""
<footer>
  <div class="fl">北海道 · 2026 冬 · 12月25日 – 29日</div>
  <div class="rule"></div>
  <div>资料来源：Obsidian《202612🎯爸妈日本旅游》＋ v3 实际预订版。已订金额・航班号・预约号照抄原始记录；标「待确认」的条目尚未确认，不是事实。</div>
  <div style="margin-top:6px">图片：Wikimedia Commons（CC）／旅馆官网；12/28 支笏湖图为 AI 原创。更新 {UPDATED}</div>
</footer>"""

    js = r"""
(function(){
  var tabs=[].slice.call(document.querySelectorAll('.segbtn'));
  var panels=[].slice.call(document.querySelectorAll('.panel'));
  var seg=document.getElementById('seg');
  var thumb=document.getElementById('thumb');
  var topbar=document.getElementById('topbar');
  var hero=document.getElementById('hero');
  var KEY='trip-dec2026-v6-done';
  var done={}; try{done=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function positionThumb(){
    var act=seg.querySelector('.segbtn.on'); if(!act) return;
    thumb.style.width=act.offsetWidth+'px';
    thumb.style.transform='translateX('+act.offsetLeft+'px)';
  }
  function show(n,scroll){
    n=Math.max(1,Math.min(5,n));
    tabs.forEach(function(t){
      var on=+t.dataset.d===n;
      t.classList.toggle('on',on); t.setAttribute('aria-selected',on?'true':'false');
    });
    panels.forEach(function(p){p.classList.toggle('hide',p.id!=='day-'+n)});
    try{history.replaceState(null,'','#day-'+n)}catch(e){}
    positionThumb();
    if(scroll){
      var el=document.getElementById('day-'+n);
      if(el){
        var off=(topbar.getBoundingClientRect().height||56)+8;
        window.scrollTo({top:el.getBoundingClientRect().top+window.scrollY-off,behavior:reduce?'auto':'smooth'});
      }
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

  var ticking=false;
  function onScroll(){
    if(ticking) return; ticking=true;
    requestAnimationFrame(function(){
      ticking=false;
      var thr=(hero.offsetTop+hero.offsetHeight)-48;
      topbar.classList.toggle('scrolled',window.scrollY>thr);
    });
  }
  window.addEventListener('scroll',onScroll,{passive:true});
  window.addEventListener('resize',positionThumb);
  var m=location.hash.match(/day-(\d)/);
  show(m?+m[1]:1,false);
  positionThumb();
  onScroll();
})();
"""

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#f2f2f7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<title>北海道 · 2026 冬 ｜ 和爸妈的 5 天 4 晚 2026.12.25–12.29</title>
<meta name="description" content="2026年12月25–29日 和爸妈的北海道行程：札幌 3 晚 + 支笏湖丸駒温泉 1 晚。已订住宿与航班、每天时间轴、交通速查、待确认清单。">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
{hero}
{summary}
{topbar}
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
