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
:root{
  --bg:#f2f2f7; --card:#ffffff; --ink:#1c1c1e; --muted:#6c6c70; --line:rgba(60,60,67,.16); --sep:rgba(60,60,67,.11);
  --navy:#007aff; --navySoft:rgba(0,122,255,.10); --accent:#007aff;
  --amber:#b25000; --amberSoft:rgba(255,149,0,.12); --amberLine:rgba(255,149,0,.32);
  --ok:#248a3d; --okSoft:rgba(52,199,89,.14); --done:#aeaeb2; --tap:rgba(0,0,0,.045);
  --track:#e3e3e8; --pill:#ffffff; --shadow:0 1px 3px rgba(0,0,0,.06),0 8px 24px rgba(0,0,0,.04);
  --ease:cubic-bezier(.32,.72,0,1);
}
@media (prefers-color-scheme: dark){
  :root{
    --bg:#000000; --card:#1c1c1e; --ink:#f5f5f7; --muted:#98989d; --line:rgba(255,255,255,.15); --sep:rgba(255,255,255,.11);
    --navy:#0a84ff; --navySoft:rgba(10,132,255,.20); --accent:#0a84ff;
    --amber:#ff9f0a; --amberSoft:rgba(255,159,10,.15); --amberLine:rgba(255,159,10,.35);
    --ok:#30d158; --okSoft:rgba(48,209,88,.15); --done:#6c6c70; --tap:rgba(255,255,255,.06);
    --track:#2c2c2e; --pill:#636366; --shadow:none;
  }
}
*{box-sizing:border-box;-webkit-text-size-adjust:100%;-webkit-tap-highlight-color:transparent}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-size:1.0625rem;line-height:1.47;
  font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","SF Pro Display","PingFang SC","Hiragino Sans",system-ui,sans-serif;
  -webkit-font-smoothing:antialiased;letter-spacing:-.005em;
  transition:background-color .3s var(--ease),color .3s var(--ease);
  padding-bottom:calc(28px + env(safe-area-inset-bottom))}
.wrap{max-width:640px;margin:0 auto}
a{color:var(--accent);text-decoration:none}
a.pl{color:var(--accent);text-decoration:underline;text-decoration-color:rgba(0,122,255,.38);text-underline-offset:2px;
  padding:4px 2px;margin:-4px -2px;border-radius:6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
@media (prefers-color-scheme: dark){a.pl{text-decoration-color:rgba(10,132,255,.45)}}
a.pl::after{content:"↗";font-size:.66em;opacity:.6;margin-left:1px;vertical-align:.16em;text-decoration:none;display:inline-block}
a.pl:active{background:var(--navySoft)}
.legend{font-size:.75rem;color:var(--muted);padding:8px 18px 6px;letter-spacing:.01em}
/* 头图 */
.hero{position:relative;height:min(44vh,330px);min-height:232px;overflow:hidden;background:#0d1b2a}
.hero img{width:100%;height:100%;object-fit:cover;display:block}
.hero .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.08) 0%,rgba(0,0,0,.18) 42%,rgba(0,0,0,.82) 100%)}
.hero .txt{position:absolute;left:20px;right:20px;bottom:18px;color:#fff}
.hero .eye{font-size:.72rem;letter-spacing:.16em;opacity:.82;font-weight:600}
.hero h1{font-size:clamp(1.75rem,7.2vw,2.5rem);line-height:1.08;margin:8px 0 6px;font-weight:700;letter-spacing:-.03em}
.hero .sub{font-size:.875rem;opacity:.9;letter-spacing:0;line-height:1.4}
.hero .stamp{position:absolute;top:calc(14px + env(safe-area-inset-top));right:16px;
  background:rgba(255,255,255,.72);backdrop-filter:blur(18px) saturate(180%);-webkit-backdrop-filter:blur(18px) saturate(180%);
  color:#111;font-size:.72rem;font-weight:650;padding:6px 11px;border-radius:999px;letter-spacing:.01em;
  box-shadow:0 1px 4px rgba(0,0,0,.12);border:1px solid rgba(255,255,255,.55)}
/* 已订摘要：iOS inset grouped */
.facts{background:var(--card);margin:14px 16px 0;border-radius:18px;padding:0 14px;box-shadow:var(--shadow)}
.fact{display:flex;gap:12px;align-items:baseline;padding:10px 0;border-top:1px solid var(--sep)}
.fact:first-child{border-top:0}
.fact .k{font-size:.75rem;color:var(--muted);width:44px;flex:none;font-weight:600;letter-spacing:.02em}
.fact .v{font-size:.9375rem;line-height:1.45}
.fact .v b{font-weight:650;letter-spacing:-.01em}
/* 吸顶日期条：毛玻璃材质 */
.daynav{position:sticky;top:0;z-index:30;padding:8px 16px 10px;padding-top:calc(8px + env(safe-area-inset-top));
  background:rgba(242,242,247,.72);backdrop-filter:blur(20px) saturate(180%);-webkit-backdrop-filter:blur(20px) saturate(180%);
  box-shadow:0 0.5px 0 var(--line)}
@media (prefers-color-scheme: dark){.daynav{background:rgba(0,0,0,.68)}}
.daynav .row{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;
  background:var(--track);border-radius:13px;padding:3px}
.daynav .row::-webkit-scrollbar{display:none}
.dtab{flex:1 0 auto;min-width:58px;border:0;background:transparent;color:var(--ink);border-radius:10px;
  padding:6px 6px 5px;text-align:center;font:inherit;line-height:1.22;cursor:pointer;position:relative;
  transition:background-color .25s var(--ease),color .2s var(--ease),transform .12s ease-out,box-shadow .25s var(--ease)}
.dtab .d{display:block;font-weight:650;font-size:.9375rem;font-variant-numeric:tabular-nums;letter-spacing:-.01em}
.dtab .w{display:block;font-size:.6875rem;color:var(--muted);letter-spacing:.02em;transition:color .2s}
.dtab .dot{position:absolute;top:5px;right:7px;width:6px;height:6px;border-radius:50%;background:#ff9500}
.dtab.on{background:var(--pill);box-shadow:0 1px 4px rgba(0,0,0,.12),0 0 0 0.5px rgba(0,0,0,.04)}
.dtab.on .w{color:var(--muted)}
.dtab:active{transform:scale(.96)}
.dtab.hide,.panel.hide{display:none}
/* 当天卡片 */
.panel{padding:14px 16px 0}
.panel:not(.hide){animation:panelIn .3s var(--ease) both}
@keyframes panelIn{from{opacity:0;transform:translateY(8px) scale(.99)}to{opacity:1;transform:none}}
.daycard{background:var(--card);border-radius:22px;overflow:hidden;box-shadow:var(--shadow)}
.daycard .pic{position:relative;height:136px;background:var(--track)}
.daycard .pic img{width:100%;height:100%;object-fit:cover;display:block}
.daycard .pic .cap{position:absolute;right:10px;bottom:10px;background:rgba(0,0,0,.5);
  backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);color:#fff;font-size:.66rem;padding:3px 8px;border-radius:8px}
.dayhead{display:flex;align-items:flex-end;gap:12px;padding:14px 16px 4px}
.dayhead .big{font-size:2.25rem;font-weight:700;line-height:.95;letter-spacing:-.04em;font-variant-numeric:tabular-nums}
.dayhead .meta{padding-bottom:2px}
.dayhead .wd{font-size:.75rem;color:var(--muted);font-weight:600;letter-spacing:.03em;text-transform:uppercase}
.dayhead .ti{font-size:1.1875rem;font-weight:650;line-height:1.25;letter-spacing:-.015em}
.tagline{display:flex;flex-wrap:wrap;gap:6px;padding:4px 16px 10px}
.chip{font-size:.72rem;background:var(--navySoft);color:var(--accent);padding:4px 10px;border-radius:999px;font-weight:600;letter-spacing:.01em}
.chip.amber{background:var(--amberSoft);color:var(--amber);border:1px solid var(--amberLine)}
.keybox{margin:0 16px 10px;background:var(--navySoft);border-radius:14px;padding:10px 13px;
  font-size:.9375rem;font-weight:600;color:var(--accent);line-height:1.42;letter-spacing:-.01em}
.keybox .lab{display:block;font-size:.66rem;letter-spacing:.08em;font-weight:650;opacity:.72;margin-bottom:2px}
/* 时间轴 */
.tl{list-style:none;margin:0;padding:2px 10px 6px}
.tl li{display:flex;gap:12px;padding:10px 6px;border-radius:12px;position:relative;cursor:pointer;
  transition:background-color .12s ease-out,transform .12s ease-out}
.tl li + li::before{content:"";position:absolute;left:70px;right:6px;top:0;height:0.5px;background:var(--sep)}
.tl li:active{background:var(--tap);transform:scale(.995)}
.tl .tm{flex:none;width:52px;font-weight:650;font-size:.9375rem;color:var(--accent);font-variant-numeric:tabular-nums;letter-spacing:-.01em;padding-top:1px}
.tl .bd{flex:1;min-width:0}
.tl .t1{font-size:1rem;font-weight:550;line-height:1.42;letter-spacing:-.008em}
.tl .t2{font-size:.8125rem;color:var(--muted);line-height:1.45;margin-top:2px}
.tl li.done .t1,.tl li.done .tm{color:var(--done);text-decoration:line-through;text-decoration-thickness:1px}
.tl li.done .t1::after{content:" ✓";color:var(--ok);text-decoration:none;font-weight:700}
/* 待确认 */
.pend{margin:0 16px 10px;background:var(--amberSoft);border:0.5px solid var(--amberLine);border-radius:14px;padding:10px 13px}
.pend .h{font-size:.75rem;font-weight:650;color:var(--amber);letter-spacing:.02em;margin-bottom:3px}
.pend ul{margin:0;padding-left:18px;font-size:.875rem;line-height:1.5;color:var(--ink)}
details.more{margin:0 16px 4px}
details.more summary{font-size:.8125rem;color:var(--accent);font-weight:600;padding:10px 0;cursor:pointer;list-style:none;min-height:40px;display:flex;align-items:center;gap:6px}
details.more summary::-webkit-details-marker{display:none}
details.more summary::before{content:"›";display:inline-block;font-size:1.1em;color:var(--muted);transition:transform .25s var(--ease);transform-origin:50% 50%}
details.more[open] summary::before{transform:rotate(90deg)}
details.more ul{margin:0 0 8px;padding-left:20px;font-size:.875rem;line-height:1.55;color:var(--ink)}
.taxi{margin:0 16px 10px;background:var(--bg);border-radius:12px;padding:9px 12px;text-align:center}
.taxi .l{font-size:.6875rem;color:var(--muted);letter-spacing:.02em}
.taxi .jp{font-size:1rem;font-weight:650;letter-spacing:.01em}
.maprow{display:flex;flex-wrap:wrap;gap:6px;padding:2px 16px 10px}
.mbtn{display:inline-flex;align-items:center;gap:4px;background:var(--bg);border-radius:999px;
  padding:7px 12px;font-size:.8125rem;color:var(--ink);min-height:36px;
  transition:transform .12s ease-out,background-color .12s}
.mbtn:active{transform:scale(.95);background:var(--track)}
.daylinks{margin:0 16px 4px;padding:0}
.daylinks .grid{display:grid;grid-template-columns:1fr;gap:0;margin-bottom:4px}
.daylinks a{font-size:.875rem;padding:9px 2px;display:block;color:var(--accent)}
.daylinks a + a{border-top:0.5px solid var(--sep)}
.pager{display:flex;gap:8px;padding:10px 16px 14px;margin-top:2px;border-top:0.5px solid var(--sep)}
.pager button{flex:1;min-height:46px;border-radius:14px;border:0;background:var(--bg);font:inherit;font-size:.9rem;font-weight:600;color:var(--accent);cursor:pointer;
  transition:transform .12s ease-out,opacity .2s}
.pager button:active{transform:scale(.96);opacity:.75}
.pager button.primary{background:var(--accent);color:#fff}
.pager button:disabled{opacity:.3;color:var(--muted)}
.note{font-size:.75rem;color:var(--muted);padding:8px 16px 14px;line-height:1.5}
/* 下方区段 */
.sec{padding:22px 16px 0}
.sec h2{font-size:1.375rem;margin:0 2px 10px;letter-spacing:-.025em;font-weight:700;display:flex;align-items:baseline;gap:8px}
.sec h2 .num{font-size:.6875rem;font-weight:600;color:var(--muted);letter-spacing:.09em}
.block{background:var(--card);border-radius:18px;padding:13px 15px;margin-bottom:10px;box-shadow:var(--shadow)}
.block h3{font-size:.9375rem;margin:0 0 4px;display:flex;justify-content:space-between;gap:8px;align-items:baseline;letter-spacing:-.01em}
.block h3 .price{font-size:.9375rem;font-weight:700;white-space:nowrap;font-variant-numeric:tabular-nums}
.bsub{font-size:.8125rem;color:var(--muted);line-height:1.5}
.metaGrid{display:grid;grid-template-columns:auto 1fr;gap:5px 12px;font-size:.8125rem;margin-top:8px}
.metaGrid dt{color:var(--muted)}
.metaGrid dd{margin:0}
.badge{font-size:.6875rem;font-weight:650;padding:3px 8px;border-radius:999px;background:var(--okSoft);color:var(--ok);white-space:nowrap;letter-spacing:.01em}
.badge.amber{background:var(--amberSoft);color:var(--amber)}
.flight{display:flex;align-items:center;gap:10px;font-size:.875rem;flex-wrap:wrap}
.flight .no{font-weight:700;font-size:.9375rem;color:var(--accent);font-variant-numeric:tabular-nums;letter-spacing:-.01em}
.flight .ar{color:var(--muted)}
.pendlist{background:var(--card);border-radius:18px;padding:4px 15px;box-shadow:var(--shadow)}
.pendlist ol{margin:0;padding:10px 0 10px 22px}
.pendlist li{font-size:.9rem;line-height:1.5;padding:7px 0;border-bottom:0.5px solid var(--sep);letter-spacing:-.005em}
.pendlist li:last-child{border-bottom:0}
.pendlist li b{color:var(--amber);font-weight:650}
.tablewrap{overflow-x:auto;-webkit-overflow-scrolling:touch;background:var(--card);border-radius:18px;box-shadow:var(--shadow)}
table{border-collapse:collapse;width:100%;min-width:560px;font-size:.8125rem}
th,td{padding:10px 10px;border-bottom:0.5px solid var(--sep);text-align:left;white-space:nowrap}
th{font-size:.6875rem;color:var(--muted);font-weight:600;background:var(--bg);letter-spacing:.03em}
td.num{font-variant-numeric:tabular-nums}
tr:last-child td{border-bottom:0}
.swipe{font-size:.72rem;color:var(--muted);margin:7px 2px 0;letter-spacing:.01em}
.lgroups{padding:0;overflow:hidden}
.lgroups details + details{border-top:0.5px solid var(--sep)}
.lgroups summary{font-size:.9375rem;font-weight:600;padding:13px 15px 13px 36px;cursor:pointer;position:relative;list-style:none;min-height:46px;letter-spacing:-.01em}
.lgroups summary::-webkit-details-marker{display:none}
.lgroups summary::before{content:"›";position:absolute;left:16px;top:50%;transform:translateY(-50%) rotate(0deg);color:var(--muted);transition:transform .25s var(--ease)}
.lgroups details[open] summary::before{transform:translateY(-50%) rotate(90deg)}
.lgroups .items{padding:0 15px 10px}
.lgroups a{display:flex;align-items:center;gap:8px;font-size:.875rem;padding:10px 0;color:var(--accent)}
.lgroups a + a{border-top:0.5px solid var(--sep)}
footer{font-size:.6875rem;color:var(--muted);line-height:1.65;padding:22px 20px 12px;text-align:center;letter-spacing:.01em}
@media (min-width:600px){
  .hero h1{font-size:2.75rem}
  .daynav .row{justify-content:center}
}
/* 无障碍：减弱动态 / 降低透明度 / 高对比度 */
@media (prefers-reduced-motion: reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation:none !important;transition:none !important}
  .tl li:active,.mbtn:active,.pager button:active,.dtab:active{transform:none}
}
@media (prefers-reduced-transparency: reduce){
  .daynav{background:var(--bg);backdrop-filter:none;-webkit-backdrop-filter:none;box-shadow:0 1px 0 var(--line)}
  .hero .stamp{background:#fff;backdrop-filter:none;-webkit-backdrop-filter:none}
  .daycard .pic .cap{background:rgba(0,0,0,.8);backdrop-filter:none;-webkit-backdrop-filter:none}
}
@media (prefers-contrast: more){
  :root{--line:rgba(60,60,67,.5);--sep:rgba(60,60,67,.4);--muted:var(--ink)}
  .block,.daycard,.facts,.pendlist,.tablewrap{box-shadow:none;border:1px solid var(--line)}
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
    hero = f"""
<header class="hero">
  <img src="assets/img/hero_shikotsu.jpg" alt="支笏湖冬景" width="1200" height="800">
  <div class="shade"></div>
  <div class="stamp">住宿已订 ✓</div>
  <div class="txt">
    <div class="eye">2026 WINTER · HOKKAIDO</div>
    <h1>和爸妈的北海道<br>5 天 4 晚</h1>
    <div class="sub">12.25 周五 — 12.29 周二 · 札幌 3 晚 + 支笏湖温泉 1 晚 · 3 人</div>
  </div>
</header>
<div class="facts">
  <div class="fact"><span class="k">去程</span><span class="v"><b>JL513</b>　12/25 羽田 11:30 → 新千歳 13:10</span></div>
  <div class="fact"><span class="k">回程</span><span class="v"><b>JL518</b>　12/29 新千歳 17:10 → 羽田 19:00</span></div>
  <div class="fact"><span class="k">住宿</span><span class="v">Airbnb 札幌市中央区 3 晚（已付）＋ 丸駒温泉旅館 1 晚（現地決済）</span></div>
</div>
<div class="legend">📍 蓝色带下划线的地名都能点，直接打开谷歌地图</div>
"""
    DOT = '<span class="dot"></span>'
    tabs = "".join(
        '<button class="dtab' + (' on' if d["n"] == 1 else '') + f'" data-d="{d["n"]}" type="button">'
        f'<span class="d">{d["date"]}</span><span class="w">{d["wd"]}</span>'
        + (DOT if d["pending"] else '') + '</button>'
        for d in DAYS
    )
    nav = f"""
<nav class="daynav" aria-label="日期切换">
  <div class="row">{tabs}</div>
</nav>
"""
    panels = []
    for i, d in enumerate(DAYS):
        img, cap = d["img"]
        rows = "".join(
            f'<li data-k="d{d["n"]}-{j}"><div class="tm">{esc(t)}</div>'
            f'<div class="bd"><div class="t1">{t1}</div>'
            + (f'<div class="t2">{t2}</div>' if t2 else '')
            + '</div></li>'
            for j, (t, t1, t2) in enumerate(d["rows"])
        )
        tips = "".join(f"<li>{esc(x)}</li>" for x in d["tips"])
        pend = ""
        if d["pending"]:
            pend = ('<div class="pend"><div class="h">⚠ 待确认（还没定的事实，别当已定）</div><ul>'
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
        prev_btn = (f'<button type="button" data-go="{d["n"]-1}">← 前一天</button>' if i > 0
                    else '<button type="button" disabled>← 前一天</button>')
        next_btn = (f'<button type="button" class="primary" data-go="{d["n"]+1}">后一天 →</button>' if i < len(DAYS)-1
                    else '<button type="button" disabled>后一天 →</button>')
        panels.append(f"""
<section class="panel{" hide" if i>0 else ""}" id="day-{d['n']}">
  <article class="daycard">
    <div class="pic"><img src="{esc(img)}" alt="{esc(cap)}" loading="lazy" decoding="async" width="900" height="600"><span class="cap">{esc(cap)}</span></div>
    <div class="dayhead">
      <div class="big">{esc(d["date"])}</div>
      <div class="meta"><div class="wd">{esc(d["wd"])} · DAY {d["n"]}/5</div><div class="ti">{esc(d["title"])}</div></div>
    </div>
    <div class="tagline"><span class="chip">{esc(d["tag"])}</span>{'<span class="chip amber">有 ' + str(len(d["pending"])) + ' 项待确认</span>' if d["pending"] else ''}</div>
    <div class="keybox"><span class="lab">今天的关键</span>{esc(d["key"])}</div>
    <ul class="tl">{rows}</ul>
    {pend}
    <details class="more"><summary>这天要注意（{len(d["tips"])} 条）</summary><ul>{tips}</ul></details>
    {taxi}
    <div class="maprow">{maps}</div>
    <details class="more daylinks"><summary>这一天的链接（地图・路线・官网）</summary><div class="grid">{dlinks}</div></details>
    <div class="note">点时间轴可打勾，记录存在本机；{esc(d["next_hint"])}</div>
    <div class="pager">{prev_btn}{next_btn}</div>
  </article>
</section>""")

    # 住宿・航班
    stays = """
<section class="sec" id="stay">
  <h2>已订好的 <span class="num">BOOKED</span></h2>
  <div class="block">
    <h3><span>① Airbnb 札幌市中央区 <span class="badge">已付</span></span><span class="price">149,230 円</span></h3>
    <div class="bsub">12/25 – 12/28 ・ 3 晚 ・ 3 人 ・ 12/9 三菱UFJ-JCB デビット 海外利用分</div>
    <dl class="metaGrid">
      <dt>状态</dt><dd><span class="badge amber">地址・入住方式・退房时间待确认</span></dd>
      <dt>入口</dt><dd><a href="https://www.airbnb.jp/trips/v2/upcoming" target="_blank" rel="noopener">Airbnb App「我的行程」</a></dd>
    </dl>
  </div>
  <div class="block">
    <h3><span>② 湖畔の宿 支笏湖 丸駒温泉旅館 <span class="badge amber">現地決済</span></span><span class="price">92,850 円</span></h3>
    <div class="bsub">12/28 – 12/29 ・ 1 晚 ・ 男 2・女 1 ・ 湖側和室・朝夕食付 ・ 予約番号 <b>9661</b></div>
    <dl class="metaGrid">
      <dt>入住／退房</dt><dd>15:00 入 ・ 10:00 出</dd>
      <dt>付款</dt><dd>現地決済 ＋ 宿泊税</dd>
      <dt>禁煙</dt><dd><span class="badge amber">未写明 → 电话确认</span></dd>
      <dt>前台</dt><dd><a href="tel:0123252341">0123-25-2341</a> ／ <a href="https://www.marukoma.co.jp/" target="_blank" rel="noopener">官网</a> ／ <a href="https://inquiry2.talkappi.com/inquiry/input?id=93fb704f932f99b3&amp;member_id=ffbcf4c4-0e92-c303-5cc7-6efac4ece858&amp;facility_cd=marukoma-hp&amp;lang_cd=ja&amp;channel=wb&amp;line_id=" target="_blank" rel="noopener">送迎 WEB 预约</a></dd>
    </dl>
  </div>
  <div class="block">
    <h3><span>✈️ 机票（JAL 订单）<span class="badge">已订</span></span><span class="price">7,017 円</span></h3>
    <div class="flight"><span class="no">JL513</span> 12/25 羽田 11:30 <span class="ar">→</span> 新千歳 13:10</div>
    <div class="flight" style="margin-top:4px"><span class="no">JL518</span> 12/29 新千歳 17:10 <span class="ar">→</span> 羽田 19:00</div>
    <div class="bsub" style="margin-top:6px">没有确认邮件在邮箱里（8 个账号都查过）；以 JAL 订单为准</div>
  </div>
  <div class="block">
    <h3><span>💰 住宿合计</span><span class="price">242,080 円</span></h3>
    <div class="bsub">149,230（已付）＋ 92,850（現地決済＋宿泊税）</div>
  </div>
</section>"""

    pend_items = [
        "<b>丸駒送迎 WEB 事前预约</b>：12/28 15:27 去程 ／ 回程约 10:00 —— 表单已在上方住宿卡，还没提交",
        "<b>丸駒「湖側和室」禁煙</b>未写明 → 打 0123-25-2341 确认",
        "<b>Airbnb 入住信息</b>：地址・入住方式・退房时间都不知道 → Airbnb App 里取",
        "<b>12/25 羽田国际转国内</b>：转机时间够不够，确认一下",
        "<b>12/29 19:00 到羽田后</b>：回中国怎么接（未定）",
    ]
    pending_sec = f"""
<section class="sec" id="todo">
  <h2>待确认 <span class="num">{len(pend_items)} 项 · OPEN</span></h2>
  <div class="pendlist"><ol>{''.join(f'<li>{x}</li>' for x in pend_items)}</ol></div>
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
  <h2>交通速查 <span class="num">MOVE</span></h2>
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
<section class="sec" id="links">
  <h2>链接总表 <span class="num">LINKS</span></h2>
  <div class="block lgroups" style="padding:0">{lgroups}</div>
</section>"""

    footer = f"""
<footer>
  <div class="src">资料来源：Obsidian 项目笔记《202612🎯爸妈日本旅游》＋ v3 实际预订版。<br>
  已订金额・航班号・预约号照抄原始记录；标 ⚠ 的条目尚未确认，不是事实。<br>
  图片：Wikimedia Commons（CC）／旅馆官网，仅供参考。<br>
  更新 {UPDATED}</div>
</footer>"""

    js = r"""
(function(){
  var tabs=[].slice.call(document.querySelectorAll('.dtab'));
  var panels=[].slice.call(document.querySelectorAll('.panel'));
  var KEY='trip-dec2026-v4-done';
  var done={}; try{done=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
  function show(n,scroll){
    n=Math.max(1,Math.min(5,n));
    tabs.forEach(function(t){t.classList.toggle('on',+t.dataset.d===n)});
    panels.forEach(function(p){p.classList.toggle('hide',p.id!=='day-'+n)});
    try{history.replaceState(null,'','#day-'+n)}catch(e){}
    if(scroll){var nav=document.querySelector('.daynav');var y=nav?nav.getBoundingClientRect().bottom+window.scrollY-1:0;
      if(window.scrollY>y)window.scrollTo({top:y,behavior:'smooth'});}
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
})();
"""

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#f2f2f7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1c1c1e" media="(prefers-color-scheme: dark)">
<title>和爸妈的北海道 5 天 4 晚 · 2026.12.25–12.29</title>
<meta name="description" content="2026年12月25–29日 和爸妈的北海道行程：札幌 3 晚 + 支笏湖丸駒温泉 1 晚。已订住宿与航班、每天时间轴、交通速查、待确认清单。">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
{hero}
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
