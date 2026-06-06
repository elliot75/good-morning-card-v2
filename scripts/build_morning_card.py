#!/usr/bin/env python3
import argparse
import datetime as dt
import json
import random
from dataclasses import dataclass

WEEKDAYS_ZH = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]

VN_HOLIDAYS = {
    "01-01": "元旦",
    "04-30": "越南解放日",
    "05-01": "國際勞動節",
    "09-02": "越南國慶日",
}

TW_HOLIDAYS = {
    "01-01": "元旦",
    "02-28": "和平紀念日",
    "04-04": "兒童節",
    "04-05": "清明節",
    "05-01": "國際勞動節",
    "10-10": "國慶日",
}

SOLAR_TERMS_2026 = {
    "2026-01-05": "小寒",
    "2026-01-20": "大寒",
    "2026-02-04": "立春",
    "2026-02-19": "雨水",
    "2026-03-05": "驚蟄",
    "2026-03-20": "春分",
    "2026-04-04": "清明",
    "2026-04-20": "穀雨",
    "2026-05-05": "立夏",
    "2026-05-21": "小滿",
    "2026-06-05": "芒種",
    "2026-06-21": "夏至",
    "2026-07-07": "小暑",
    "2026-07-23": "大暑",
    "2026-08-07": "立秋",
    "2026-08-23": "處暑",
    "2026-09-07": "白露",
    "2026-09-23": "秋分",
    "2026-10-08": "寒露",
    "2026-10-23": "霜降",
    "2026-11-07": "立冬",
    "2026-11-22": "小雪",
    "2026-12-07": "大雪",
    "2026-12-21": "冬至",
}

LUNAR_FESTIVALS_2026 = {
    "2026-02-16": "除夕",
    "2026-02-17": "春節",
    "2026-02-18": "春節",
    "2026-02-19": "春節",
    "2026-03-03": "元宵節",
    "2026-06-19": "端午節",
    "2026-08-25": "七夕",
    "2026-09-25": "中秋節",
    "2026-10-25": "重陽節",
}

LANDMARK_BACKGROUNDS = [
    ("法國巴黎艾菲爾鐵塔", "the Eiffel Tower in Paris at soft golden morning light"),
    ("日本京都伏見稻荷大社", "the torii paths of Fushimi Inari Shrine in Kyoto at daybreak"),
    ("義大利威尼斯大運河", "the Grand Canal of Venice glowing in the early morning"),
    ("澳洲雪梨歌劇院", "the Sydney Opera House and harbour under a fresh sunrise"),
    ("土耳其卡帕多奇亞", "the hot-air-balloon skyline of Cappadocia at dawn"),
    ("瑞士策馬特馬特洪峰", "the Matterhorn above Zermatt with crisp sunrise light"),
    ("美國紐約布魯克林橋", "the Brooklyn Bridge and Lower Manhattan at sunrise"),
    ("祕魯馬丘比丘", "Machu Picchu emerging through clear early-morning mountain mist"),
    ("印度泰姬瑪哈陵", "the Taj Mahal in calm pastel morning light"),
    ("南非開普敦桌山", "Table Mountain above Cape Town in bright morning air"),
    ("巴西里約熱內盧基督像", "Christ the Redeemer overlooking Rio in warm sunrise light"),
    ("希臘聖托里尼伊亞", "the white cliffs of Oia, Santorini in luminous morning sun"),
]

SPECIAL_LANDMARKS = {
    "元旦": [
        ("英國倫敦大笨鐘", "Big Ben and the River Thames in a hopeful New Year sunrise"),
        ("美國紐約時報廣場", "Times Square after New Year celebrations in bright early light"),
    ],
    "越南解放日": [
        ("越南胡志明市統一宮", "Reunification Palace in Ho Chi Minh City under proud morning light"),
    ],
    "國際勞動節": [
        ("美國芝加哥雲門", "Cloud Gate in Chicago with an energetic city-morning atmosphere"),
        ("德國柏林布蘭登堡門", "the Brandenburg Gate in Berlin with bright civic morning light"),
    ],
    "越南國慶日": [
        ("越南河內巴亭廣場", "Ba Dinh Square in Hanoi with dignified national-day morning light"),
    ],
    "和平紀念日": [
        ("日本廣島和平紀念公園", "Hiroshima Peace Memorial Park in quiet reflective morning light"),
    ],
    "兒童節": [
        ("丹麥哥本哈根小美人魚", "the Little Mermaid in Copenhagen with playful family-travel morning light"),
        ("日本東京迪士尼度假區", "Tokyo Disney Resort in cheerful early-morning light"),
    ],
    "清明節": [
        ("中國杭州西湖", "West Lake in Hangzhou with willow-lined spring clarity"),
    ],
    "國慶日": [
        ("台北101", "Taipei 101 and the city skyline in festive clear morning light"),
    ],
    "除夕": [
        ("中國上海豫園", "Yuyuan in Shanghai with festive lanterns and Lunar New Year warmth"),
    ],
    "春節": [
        ("新加坡濱海灣", "Marina Bay in Singapore with Lunar New Year elegance and sunrise glow"),
    ],
    "元宵節": [
        ("台灣平溪天燈", "Pingxi sky lantern scenery in Taiwan with glowing festival warmth"),
    ],
    "端午節": [
        ("中國杭州西溪濕地", "Xixi Wetland in Hangzhou with Dragon Boat Festival atmosphere"),
    ],
    "七夕": [
        ("日本東京鐵塔", "Tokyo Tower with romantic summer-evening memories translated into soft morning light"),
    ],
    "中秋節": [
        ("中國蘇州拙政園", "the Humble Administrator's Garden in Suzhou with moon-festival elegance"),
    ],
    "重陽節": [
        ("中國黃山", "Huangshan mountain peaks in uplifting autumn morning light"),
    ],
}

SOLAR_TERM_LANDMARKS = {
    "小寒": {
        "preferred": [("中國哈爾濱中央大街", "Harbin Central Street in crisp minor-cold winter light")],
        "fallback": [("台灣九份山城", "Jiufen in Taiwan under cool misty winter light")],
    },
    "大寒": {
        "preferred": [("中國長白山天池", "Changbai Mountain in the deep cold of late winter")],
        "fallback": [("台灣太平山", "Taipingshan in Taiwan during the coldest days of winter")],
    },
    "立春": {
        "preferred": [("中國杭州西湖", "West Lake in Hangzhou as spring quietly begins")],
        "fallback": [("台灣陽明山花季", "Yangmingshan in Taiwan as spring begins with delicate blossoms")],
    },
    "雨水": {
        "preferred": [("中國桂林灕江", "the Li River in Guilin with fresh rain-washed karst scenery")],
        "fallback": [("台灣平溪山城", "Pingxi in Taiwan under soft drizzly early-spring air")],
    },
    "驚蟄": {
        "preferred": [("中國武漢東湖櫻園", "East Lake Cherry Garden in Wuhan with lively spring awakening")],
        "fallback": [("台灣阿里山森林", "Alishan Forest in Taiwan with lively early-spring awakening")],
    },
    "春分": {
        "preferred": [("中國婺源油菜花田", "Wuyuan rapeseed fields during the balanced light of spring equinox")],
        "fallback": [("台灣台南四草綠色隧道", "the Sicao Green Tunnel in Tainan during balanced spring light")],
    },
    "清明": {
        "preferred": [("中國杭州西湖", "West Lake in Hangzhou with willow-lined clear spring scenery")],
        "fallback": [("台灣阿里山神木步道", "Alishan sacred-tree trails in clear spring weather")],
    },
    "穀雨": {
        "preferred": [("中國杭州龍井茶園", "Longjing tea terraces in Hangzhou after nourishing spring rain")],
        "fallback": [("台灣坪林茶園", "Pinglin tea terraces in Taiwan after grain-rain showers")],
    },
    "立夏": {
        "preferred": [("中國西湖蘇堤", "Su Causeway at West Lake as early summer begins in sparkling light")],
        "fallback": [("台灣日月潭", "Sun Moon Lake in Taiwan as early summer begins in sparkling light")],
    },
    "小滿": {
        "preferred": [("中國桂林龍脊梯田", "Longji rice terraces growing lush and full in late spring")],
        "fallback": [("台灣池上稻田", "the Chishang rice fields in Taiwan turning lush and full")],
    },
    "芒種": {
        "preferred": [("中國雲南元陽梯田", "Yuanyang rice terraces during the grain-in-ear season")],
        "fallback": [("台灣伯朗大道稻田", "the rice fields by Brown Boulevard in Taiwan during grain season")],
    },
    "夏至": {
        "preferred": [("中國青海湖", "Qinghai Lake under radiant summer-solstice brightness")],
        "fallback": [("台灣花蓮金針山", "the sunlit mountain slopes of Hualien in radiant summer-solstice brightness")],
    },
    "小暑": {
        "preferred": [("中國青島海岸", "Qingdao's bright seaside in the first heat of midsummer")],
        "fallback": [("台灣澎湖玄武岩海岸", "the Penghu basalt coast in dry bright summer light")],
    },
    "大暑": {
        "preferred": [("中國新疆喀納斯草原", "the open summer landscape of Xinjiang under intense midsummer sunlight")],
        "fallback": [("台灣墾丁龍磐草原", "Longpan Park in Kenting beneath intense midsummer light")],
    },
    "立秋": {
        "preferred": [("中國北京頤和園", "the Summer Palace in Beijing as summer edges toward autumn")],
        "fallback": [("台灣福壽山農場", "Fushoushan Farm in Taiwan as summer edges toward autumn")],
    },
    "處暑": {
        "preferred": [("中國雲南香格里拉", "Shangri-La in Yunnan under clear late-summer highland light")],
        "fallback": [("台灣清境農場", "Cingjing Farm in Taiwan under clear late-summer highland light")],
    },
    "白露": {
        "preferred": [("中國九寨溝", "Jiuzhaigou in the first crisp light of autumn dew")],
        "fallback": [("台灣溪頭森林遊樂區", "Xitou Forest in Taiwan in the first crisp light of autumn dew")],
    },
    "秋分": {
        "preferred": [("中國長江三峽", "the Three Gorges under balanced early-autumn calm")],
        "fallback": [("台灣合歡山", "Hehuanshan in Taiwan with balanced early-autumn calm")],
    },
    "寒露": {
        "preferred": [("中國北京香山", "Fragrant Hills in Beijing with cool autumn-red leaves")],
        "fallback": [("台灣奧萬大森林遊樂區", "Aowanda in Taiwan with cool autumn foliage")],
    },
    "霜降": {
        "preferred": [("中國南京棲霞山", "Qixia Mountain in Nanjing with dramatic late-autumn foliage")],
        "fallback": [("台灣奧萬大森林遊樂區", "Aowanda Forest Recreation Area in Taiwan with dramatic late-autumn foliage")],
    },
    "立冬": {
        "preferred": [("中國黃山", "Huangshan as winter first settles over the granite peaks")],
        "fallback": [("台灣太平山", "Taipingshan in Taiwan as winter first settles in")],
    },
    "小雪": {
        "preferred": [("中國長白山", "Changbai Mountain with the first gentle snow of the season")],
        "fallback": [("台灣合歡山雪景", "Hehuanshan in Taiwan waiting for the first gentle snow")],
    },
    "大雪": {
        "preferred": [("中國哈爾濱松花江畔", "the Songhua riverside in Harbin under deep elegant winter snow")],
        "fallback": [("台灣太平山雪景", "Taipingshan in Taiwan under deep elegant winter mist and frost")],
    },
    "冬至": {
        "preferred": [("中國蘇州拙政園", "the Humble Administrator's Garden in Suzhou with quiet winter-solstice warmth")],
        "fallback": [("台灣九份山城", "Jiufen in Taiwan with warm winter-solstice wonder")],
    },
}

@dataclass
class CardData:
    date: str
    weekday: str
    labels: list[str]
    festival_name: str
    season_phrase: str
    life_quote: str
    image_quote: str
    image_prompt: str


def season_phrase(d: dt.date) -> str:
    m = d.month
    if m in (12, 1):
        return "歲末寒冬"
    if m == 2:
        return "早春微暖"
    if m == 3:
        return "仲春明媚"
    if m == 4:
        return "暮春清新"
    if m == 5:
        return "春末初夏"
    if m == 6:
        return "初夏晴朗"
    if m == 7:
        return "盛夏熱烈"
    if m == 8:
        return "夏末豐盛"
    if m == 9:
        return "初秋清朗"
    if m == 10:
        return "深秋溫潤"
    if m == 11:
        return "秋末微涼"
    return "四時安好"


def build_labels_and_festival(d: dt.date):
    labels = []
    names = []
    md = d.strftime('%m-%d')
    iso = d.isoformat()

    if md in VN_HOLIDAYS:
        labels.append("越南國定假日")
        names.append(VN_HOLIDAYS[md])
    if md in TW_HOLIDAYS:
        if md == "05-01":
            labels.append("台灣勞工放假日")
        else:
            labels.append("台灣國定假日")
        names.append(TW_HOLIDAYS[md])
    if iso in SOLAR_TERMS_2026:
        labels.append("節氣")
        names.append(SOLAR_TERMS_2026[iso])
    if iso in LUNAR_FESTIVALS_2026:
        labels.append("農曆假期")
        names.append(LUNAR_FESTIVALS_2026[iso])
    if not labels:
        labels.append("平日")

    seen = set()
    deduped_names = []
    for name in names:
        if name not in seen:
            seen.add(name)
            deduped_names.append(name)

    festival_name = "／".join(deduped_names) if deduped_names else "平日"
    return labels, festival_name


def build_life_quote(d: dt.date, weekday: str, festival_name: str, season: str) -> str:
    date_text = f"{d.month}月{d.day}日{weekday}"
    holiday_intro = f"今日{festival_name}。" if festival_name != "平日" else "願今天也是心情明亮的一天。"

    variants = [
        (
            f"早安，我的好朋友，今天是{date_text}，{holiday_intro}"
            f"{season}的晨光輕輕灑落，替新的一天添上溫柔而明亮的色彩。"
            "願你在忙碌與休息之間，找到最舒服的節奏；願你心有所安，行有所往，"
            "把生活過成自己喜歡的模樣，帶著希望與笑意，一起迎向更燦爛的明天！"
        ),
        (
            f"早安，我的好朋友，今天是{date_text}，{holiday_intro}"
            f"空氣裡帶著{season}的氣息，像是在提醒我們，無論昨日多忙，今天都值得好好感受。"
            "願你把疲憊輕輕放下，把好心情重新拾起；願所有努力都被珍惜，所有期待都有回音，"
            "讓我們迎著晨光出發，一起奔赴下一段溫暖而閃亮的時光！"
        ),
        (
            f"早安，我的好朋友，今天是{date_text}，{holiday_intro}"
            f"在這個{season}的早晨，陽光正好，微風也剛剛好。"
            "願你今天擁有從容的步調、安定的心情與真誠的笑容；願你所行皆順意，所遇皆美好，"
            "把每一個平凡片刻都過成值得珍藏的小幸福，一起走向更熱烈明亮的日子！"
        ),
    ]
    return variants[d.toordinal() % len(variants)]


def build_image_quote(d: dt.date, festival_name: str, season: str, labels: list[str]) -> str:
    festival_phrases = {
        "元旦": ["新年晨光迎好運", "把願望種進今天"],
        "越南解放日": ["晨光照亮新篇章"],
        "國際勞動節": ["努力的人自有光", "平凡日子也發亮"],
        "越南國慶日": ["晨光映照好山河"],
        "和平紀念日": ["願世界安穩明亮"],
        "兒童節": ["把笑容留在今天"],
        "清明節": ["春風清朗心自安"],
        "國慶日": ["心懷熱愛向前走"],
        "除夕": ["把團圓留在心上"],
        "春節": ["福氣輕輕落心上", "迎春納福好時光"],
        "元宵節": ["燈火溫柔照人間"],
        "端午節": ["把安康繫在心上"],
        "七夕": ["把溫柔說給晨光"],
        "中秋節": ["明月清光照心田"],
        "重陽節": ["秋高氣朗步步安"],
    }
    solar_term_phrases = {
        "小寒": ["靜守微寒等春來"],
        "大寒": ["寒盡之後見春光"],
        "立春": ["春風已在路上了"],
        "雨水": ["讓心田長出新綠"],
        "驚蟄": ["萬物醒來向光行"],
        "春分": ["把日子過得剛好"],
        "清明": ["清風明朗照歸心"],
        "穀雨": ["把希望種進春雨"],
        "立夏": ["迎著夏意慢慢好"],
        "小滿": ["小小圓滿在途中"],
        "芒種": ["辛勤終會結成穗"],
        "夏至": ["把光亮留在心底"],
        "小暑": ["在晴熱裡守清涼"],
        "大暑": ["盛夏也有好心情"],
        "立秋": ["把清朗收進眼底"],
        "處暑": ["暑氣漸退心更寬"],
        "白露": ["露白風清人安穩"],
        "秋分": ["把從容留給自己"],
        "寒露": ["秋深亦有溫柔光"],
        "霜降": ["把成熟寫進日常"],
        "立冬": ["冬意初來心仍暖"],
        "小雪": ["在微寒裡等暖光"],
        "大雪": ["深冬也要亮晶晶"],
        "冬至": ["長夜過後見晴光"],
    }
    season_phrases = {
        "歲末寒冬": ["冬日晴光暖心房", "把溫暖收進日常"],
        "早春微暖": ["把春意放進今天", "晨光輕輕喚醒心"],
        "仲春明媚": ["把明媚留給自己", "春光正好心也亮"],
        "暮春清新": ["把清新收進日常", "讓今天長出新綠"],
        "春末初夏": ["把日子過成小晴天", "迎著暖風慢慢好"],
        "初夏晴朗": ["迎著晨光慢慢變好", "把日子過成小晴天"],
        "盛夏熱烈": ["熱烈生活也溫柔", "盛夏晴光照心田"],
        "夏末豐盛": ["把豐盛留在今天", "讓努力慢慢開花"],
        "初秋清朗": ["把清朗收進心裡", "秋光正好向前走"],
        "深秋溫潤": ["把溫柔留給日常", "秋意正濃心仍暖"],
        "秋末微涼": ["微涼時光也明亮", "在秋風裡慢慢好"],
    }

    if "節氣" in labels and festival_name in solar_term_phrases:
        options = solar_term_phrases[festival_name]
    elif festival_name in festival_phrases:
        options = festival_phrases[festival_name]
    else:
        options = season_phrases.get(season, ["把今天過得閃亮"])

    rng = random.Random(f"{d.isoformat()}::{festival_name}::{season}::image-quote")
    return rng.choice(options)


def pick_landmark(d: dt.date, festival_name: str, labels: list[str]) -> tuple[str, str]:
    if "節氣" in labels and festival_name in SOLAR_TERMS_2026.values():
        term_options = SOLAR_TERM_LANDMARKS.get(festival_name, {})
        preferred = term_options.get("preferred", [])
        fallback = term_options.get("fallback", [])
        options = preferred or fallback
        rng = random.Random(f"{d.isoformat()}::{festival_name}::solar-term-landmark")
        return rng.choice(options)

    options = []
    for name in [part for part in festival_name.split("／") if part]:
        options.extend(SPECIAL_LANDMARKS.get(name, []))

    if not options:
        options = LANDMARK_BACKGROUNDS

    rng = random.Random(f"{d.isoformat()}::{festival_name}::landmark")
    return rng.choice(options)


def build_image_prompt(d: dt.date, season: str, festival_name: str, labels: list[str], image_quote: str) -> str:
    holiday_mood = "peaceful holiday mood" if any("假日" in label for label in labels) else "hopeful everyday morning mood"
    holiday_hint = "International Workers' Day atmosphere" if festival_name == "國際勞動節" else festival_name
    subject_options = [
        "a stylish young woman, semi-realistic portrait style",
        "a warm and cheerful young man, semi-realistic portrait style",
        "an elegant digital human woman, hyper-realistic style",
        "a friendly digital human man, hyper-realistic style",
        "a cute anime girl, refined illustration style",
        "a handsome anime boy, refined illustration style",
        "an original anime-style young woman, bright and delicate coloring",
        "an original anime-style young man, clean and uplifting composition",
    ]
    landmark_name, landmark_scene = pick_landmark(d, festival_name, labels)
    rng = random.Random(d.isoformat())
    subject = rng.choice(subject_options)

    return (
        f"Create a 3:4 vertical good-morning image with {subject} as the main subject, "
        f"set against {landmark_scene}. Natural body proportion, friendly expression, "
        "cinematic or beautifully illustrated lighting, highly shareable greeting-card composition. "
        f"Theme: {season}, {holiday_mood}, inspired by {holiday_hint}. "
        "The background should feature a globally famous landmark and feel travel-poster worthy, while still reading clearly as a warm morning greeting card. "
        "The protagonist should vary from day to day; do not always use the same type of person. "
        "Add only a small amount of greeting text such as '早安' or 'Good Morning'. "
        f"Add the Traditional Chinese short quote '{image_quote}' on the image in elegant artistic typography, medium size, visually secondary to the main greeting text. "
        f"Add a small Traditional Chinese location caption '{landmark_name}' in the bottom-right corner. "
        "The location caption must be subtle, elegant, and clearly smaller than the main greeting text. "
        "If any Chinese text appears in the image, it MUST be Traditional Chinese only, never Simplified Chinese. "
        "Use exactly the Traditional Chinese text '早安' when Chinese greeting text is shown, with elegant artistic typography. "
        "Positive and uplifting mood, high quality, artistic composition."
    )


def build_card(d: dt.date) -> CardData:
    weekday = WEEKDAYS_ZH[d.weekday()]
    labels, festival_name = build_labels_and_festival(d)
    season = season_phrase(d)
    life_quote = build_life_quote(d, weekday, festival_name, season)
    image_quote = build_image_quote(d, festival_name, season, labels)
    image_prompt = build_image_prompt(d, season, festival_name, labels, image_quote)
    return CardData(
        date=d.isoformat(),
        weekday=weekday,
        labels=labels,
        festival_name=festival_name,
        season_phrase=season,
        life_quote=life_quote,
        image_quote=image_quote,
        image_prompt=image_prompt,
    )


def main():
    parser = argparse.ArgumentParser(description="Build formatted good-morning card content from a date")
    parser.add_argument("date", help="Target date in YYYY-MM-DD")
    args = parser.parse_args()

    d = dt.date.fromisoformat(args.date)
    card = build_card(d)
    print(json.dumps(card.__dict__, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
