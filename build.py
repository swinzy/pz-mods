#!/usr/bin/env python3
"""Writes the three language versions of the page into docs/. Needs only Python 3.

  python3 build.py

To add a mod or a tool: put its logo in docs/logos/ and its small icon in docs/logos/small/, add an entry to a floor in FLOORS, and run this again.
"""
import html
import pathlib
import re

HERE = pathlib.Path(__file__).parent
DOCS = HERE / "docs"
SITE = "https://swinzy.github.io/pz-mods/"
WORKSHOP = "https://steamcommunity.com/sharedfiles/filedetails/?id="
SOURCE = "https://github.com/swinzy/"
COPR = "https://copr.fedorainfracloud.org/coprs/m1nicrusher/pz-tools/"
AUTHOR = "Stephen W Zhang"

LANGS = {
    # code: (folder, name of the language, html lang)
    "en": ("", "English", "en"),
    "zh": ("zh/", "简体中文", "zh-Hans"),
    "uk": ("uk/", "Українська", "uk"),
}

T = {
    "title": {"en": "TeamBanana Mods for Project Zomboid", "zh": "TeamBanana 的 Project Zomboid 模组", "uk": "Моди TeamBanana для Project Zomboid"},
    "author": {"en": f"By {AUTHOR}", "zh": f"作者：{AUTHOR}", "uk": f"Автор: {AUTHOR}"},
    "intro": {
        "en": "Free mods for Build 42, with open source code. Everything is downstairs. Choose a floor.",
        "zh": "适用于 Build 42 的免费模组，代码全部开源。东西都在楼下，请选择楼层。",
        "uk": "Безкоштовні моди для Build 42 з відкритим кодом. Усе внизу. Виберіть поверх."},
    "directory": {"en": "Building directory", "zh": "楼层指南", "uk": "Покажчик поверхів"},
    "panel": {"en": "Elevator", "zh": "电梯", "uk": "Ліфт"},
    "lobby": {"en": "Lobby", "zh": "大堂", "uk": "Вестибюль"},
    "language": {"en": "Language", "zh": "语言", "uk": "Мова"},
    "workshop": {"en": "Get it on the Workshop", "zh": "去创意工坊订阅", "uk": "Підписатися в Workshop"},
    "copr": {"en": "Get it on COPR", "zh": "去 COPR 安装", "uk": "Встановити з COPR"},
    "source": {"en": "Source code", "zh": "源代码", "uk": "Вихідний код"},
    "both": {"en": "Single player and multiplayer", "zh": "单人和多人", "uk": "Одиночна гра й мультиплеєр"},
    "single": {"en": "Single player", "zh": "单人", "uk": "Одиночна гра"},
    "multi": {"en": "Multiplayer", "zh": "多人", "uk": "Мультиплеєр"},
    "dedicated": {"en": "Dedicated servers", "zh": "专用服务器", "uk": "Виділені сервери"},
    "needs": {"en": "Needs {}", "zh": "需要 {}", "uk": "Потребує {}"},
    "linux": {"en": "Linux", "zh": "Linux", "uk": "Linux"},
    "included": {"en": "Comes with {}", "zh": "{} 自带", "uk": "Входить до {}"},
    "help_title": {"en": "Something broken?", "zh": "出问题了？", "uk": "Щось не працює?"},
    "help": {
        "en": "Open an issue in the source code repository of the mod or tool. Say which version of the game you play and which other mods you use.",
        "zh": "请到对应模组或工具的源代码仓库里提交 issue，并写明游戏版本和你用的其他模组。",
        "uk": "Створіть issue в репозиторії коду цього мода чи інструмента. Напишіть, яка у вас версія гри та які ще моди ви використовуєте."},
    "legal": {
        "en": "Made by {me}. Not affiliated with The Indie Stone, the makers of Project Zomboid. Lettering: {font} by The Overpass Project Authors, SIL Open Font License. Icons: {icons}, MIT.",
        "zh": "由 {me} 制作。与 Project Zomboid 的开发商 The Indie Stone 无关。字体：{font}，作者 The Overpass Project Authors，SIL Open Font License。图标：{icons}，MIT。",
        "uk": "Автор: {me}. Не пов'язано з The Indie Stone, розробниками Project Zomboid. Шрифт: {font}, автори The Overpass Project Authors, SIL Open Font License. Значки: {icons}, MIT."},
}

# play: both, single, multi, dedicated or linux. name: only where a language has its own.
# A mod has its Workshop ID. A tool has copr if it has a package there; included names the tool that it comes with.
FLOORS = [
    {
        "level": "B1",
        "icon": "heart-pulse-fill",
        "name": {"en": "Everyday survival", "zh": "日常生存", "uk": "Щоденне виживання"},
        "about": {"en": "Things you will use every day.", "zh": "每天都用得上的东西。", "uk": "Те, що знадобиться щодня."},
        "mods": [
            {"id": "healthaware", "workshop": 3863184945, "repo": "pz-healthaware", "play": "both",
             "name": {"en": "HealthAware™", "zh": "心里有数™", "uk": "ЗдоровоЗнати™"},
             "text": {
                 "en": "Shows your injuries as percentages in the Health panel, and whether they are getting better or worse.",
                 "zh": "在健康面板上用百分比显示伤势，并告诉你是在好转还是恶化。",
                 "uk": "Показує ваші травми у відсотках на панелі здоров'я, а також те, краще вам стає чи гірше."}},
            {"id": "last-words-tech", "workshop": 3863370431, "repo": "pz-last-words-tech", "play": "both",
             "name": {"en": "LastWordsTech™", "zh": "遗言科技™", "uk": "ОстанніСловаТех™"},
             "text": {
                 "en": "Retrieve up to 85% of your dead mate's knowledge and see why they died.",
                 "zh": "继承已故队友最多 85% 的经验，并查明他们的死因。",
                 "uk": "Отримайте до 85% знань загиблого товариша та дізнайтеся причину його смерті."}},
            {"id": "lift-inc", "workshop": 3865687849, "repo": "pz-lift-inc", "play": "both",
             "name": {"en": "Lift Inc.", "zh": "僵尸电梯有限公司", "uk": "ТОВ «Зомбі-ліфт»"},
             "text": {
                 "en": "Makes the elevators on the map work. The one on this page already did.",
                 "zh": "让地图上的电梯真正能用。这一部除外，它本来就能用。",
                 "uk": "Ліфти на мапі нарешті працюють. Крім цього, він і так працює."}},
            {"id": "magic-vhs", "workshop": 3867880678, "repo": "pz-magic-vhs", "play": "both",
             "name": {"en": "MagicVHS™", "zh": "魔法录像带™", "uk": "ЧарКасета™"},
             "text": {
                 "en": "Puts your own videos on VHS tapes and plays them on the televisions in the game, with picture and sound.",
                 "zh": "把你自己的视频做成录像带，在游戏里的电视上播放，有画面也有声音。",
                 "uk": "Записує ваші власні відео на касети VHS і показує їх на телевізорах у грі, із зображенням і звуком."}},
        ],
    },
    {
        "level": "B2",
        "icon": "book-fill",
        "name": {"en": "Lore", "zh": "故事", "uk": "Історії"},
        "about": {"en": "Kentucky goes on without you.", "zh": "没有你，肯塔基的故事也在继续。", "uk": "Кентуккі живе далі й без вас."},
        "mods": [
            {"id": "state-emergency-network", "workshop": 3863207125, "repo": "pz-state-emergency-network", "play": "both",
             "name": {"en": "State Emergency Network", "zh": "州紧急广播网", "uk": "Мережа екстреного мовлення штату"},
             "text": {
                 "en": "A radio and TV station with a daily countdown to the power and water shut-off, weather forecasts and a story of its own.",
                 "zh": "一个电台兼电视台：每天播报停电停水倒计时和天气预报，还有一个原创故事。",
                 "uk": "Радіо- й телестанція: щоденний відлік до вимкнення світла й води, прогноз погоди та власна історія."}},
            {"id": "supplies4us", "workshop": 3864607331, "repo": "pz-supplies4us", "play": "both", "needs": "open-supplies",
             "name": {"en": "Supplies4Us", "zh": "物资归我", "uk": "Supplies4Us"},
             "text": {
                 "en": "Planes crash, survivors crash, and everything they carried is yours, if you reach it before the dead do.",
                 "zh": "飞机会坠毁，幸存者会出车祸，他们带的东西都归你，前提是你赶在僵尸前面。",
                 "uk": "Літаки падають, вцілілі розбиваються на дорогах, а все, що вони везли, ваше. Якщо встигнете раніше за мерців."}},
        ],
    },
    {
        "level": "B3",
        "icon": "people-fill",
        "name": {"en": "Multiplayer and server", "zh": "多人与服务器", "uk": "Мультиплеєр і сервер"},
        "about": {"en": "For people who run a server for their friends.", "zh": "给开服和朋友一起玩的人。", "uk": "Для тих, хто тримає сервер для друзів."},
        "mods": [
            {"id": "complete-fairness-time-machine", "workshop": 3865636190, "repo": "pz-complete-fairness-time-machine", "play": "multi",
             "name": {"en": "Complete Fairness Time Machine", "zh": "绝对公平时光机", "uk": "Машина часу повної справедливості"},
             "text": {
                 "en": "The fewer players are online, the slower the in-game time passes.",
                 "zh": "在线的人越少，游戏里的时间过得越慢。",
                 "uk": "Що менше гравців онлайн, то повільніше минає час у грі."}},
            {"id": "server-status-api", "workshop": 3863465058, "repo": "pz-server-status-api", "play": "dedicated",
             "name": {"en": "Server Status API", "zh": "服务器状态 API", "uk": "API стану сервера"},
             "text": {
                 "en": "Show your dedicated server's status on your own website, bot or other program.",
                 "zh": "把专用服务器的状态，显示在你自己的网站、机器人或其他程序里。",
                 "uk": "Показуйте стан свого виділеного сервера на власному сайті, у боті чи іншій програмі."}},
        ],
    },
    {
        "level": "B4",
        "icon": "bug-fill",
        "name": {"en": "Bug fixes", "zh": "修 bug", "uk": "Виправлення помилок"},
        "about": {
            "en": "Each mod works around one bug of the game. Once the game fixes it, you can remove the mod.",
            "zh": "每个模组只绕过游戏的一个 bug。等官方修好，就可以卸载。",
            "uk": "Кожен мод обходить одну помилку гри. Коли гра її виправить, мод можна прибрати."},
        "mods": [
            {"id": "driver-take-on-me", "workshop": 3866263836, "repo": "pz-driver-take-on-me", "play": "multi",
             "name": {"en": "Driver, Take On Me"},
             "text": {
                 "en": "Cars driven by others no longer stand still or jump.",
                 "zh": "别人开的车不再站住不动或乱跳。",
                 "uk": "Машини, якими керують інші, більше не завмирають і не стрибають."}},
            {"id": "animals-dont-you-remember", "workshop": 3866271131, "repo": "pz-animals-dont-you-remember", "play": "multi",
             "name": {"en": "Animals, Don't You Remember"},
             "text": {
                 "en": "Your animals keep trusting you after you rejoin or the server restarts.",
                 "zh": "重进游戏或重启服务器后，动物依然信任你。",
                 "uk": "Тварини й далі довіряють вам після повторного входу або перезапуску сервера."}},
            {"id": "stop-the-blinding-lights", "workshop": 3866308334, "repo": "pz-stop-the-blinding-lights", "play": "multi",
             "name": {"en": "Stop the Blinding Lights"},
             "text": {
                 "en": "Fires no longer break your picture when another player is sneaking.",
                 "zh": "别的玩家潜行时，火不再弄坏你的画面。",
                 "uk": "Вогонь більше не псує вам картинку, коли інший гравець крадеться."}},
            {"id": "wake-me-up-before-you-go-go", "workshop": 3866887239, "repo": "pz-wake-me-up-before-you-go-go", "play": "multi",
             "name": {"en": "Wake Me Up Before You Go-Go"},
             "text": {
                 "en": "Your animals are no longer frozen and invisible after the server starts.",
                 "zh": "服务器启动后，动物不再冻住和隐形。",
                 "uk": "Після запуску сервера ваші тварини більше не завмирають і не стають невидимими."}},
        ],
    },
    {
        "level": "B5",
        "icon": "rulers",
        "name": {"en": "Blueprint library", "zh": "蓝图库", "uk": "Бібліотека креслень"},
        "about": {"en": "For people who make mods.", "zh": "给做模组的人。", "uk": "Для тих, хто робить моди."},
        "mods": [
            {"id": "open-supplies", "workshop": 3864604039, "repo": "pz-open-supplies", "play": "both",
             "name": {"en": "OpenSupplies"},
             "text": {
                 "en": "An event engine for story mods. Alone it does nothing.",
                 "zh": "给故事模组用的事件引擎，单独安装什么也不会发生。",
                 "uk": "Рушій подій для сюжетних модів. Сам по собі не робить нічого."}},
            {"id": "mod-dev-toolkit", "workshop": 3866962024, "repo": "pz-mod-dev-toolkit", "play": "single",
             "name": {"en": "TeamBanana Mod Dev Toolkit", "zh": "TeamBanana 模组开发工具箱", "uk": "Набір інструментів для розробки модів TeamBanana"},
             "text": {
                 "en": "One click from the main menu into a new test world. In the game, a window moves the time forward.",
                 "zh": "从主菜单点一下，直接进新的测试世界。进游戏后，还有一个窗口可以把时间往后调。",
                 "uk": "Один клік у головному меню — і ви в новому тестовому світі. А вікно в самій грі переводить час уперед."}},
        ],
    },
    {
        "level": "B6",
        "icon": "gear-wide-connected",
        "name": {"en": "Machine room", "zh": "机房", "uk": "Машинне відділення"},
        "about": {
            "en": "Command line tools for people who run servers or make mods.",
            "zh": "给开服和做模组的人用的命令行工具。",
            "uk": "Інструменти командного рядка для тих, хто тримає сервер або робить моди."},
        "mods": [
            {"id": "pz-server", "copr": True, "repo": "pzserver-cli", "play": "linux",
             "name": {"en": "pz-server"},
             "text": {
                 "en": "Start and stop your dedicated server, change its settings and mods, read its logs and make backups, also over SSH.",
                 "zh": "管理专用服务器：启动和停止、改设置和模组、看日志、做备份，也能通过 SSH 远程操作。",
                 "uk": "Запускайте й зупиняйте свій виділений сервер, змінюйте налаштування та моди, читайте журнали й робіть резервні копії, також через SSH."}},
            {"id": "pz-dev", "copr": True, "repo": "pzdev-cli", "play": "linux", "needs": "pz-server",
             "name": {"en": "pz-dev"},
             "text": {
                 "en": "Try your mods with several game clients and servers side by side, and let automated tests play for you.",
                 "zh": "同时开好几个客户端和服务器来试你的模组，还能让自动测试替你玩。",
                 "uk": "Перевіряйте свої моди з кількома клієнтами й серверами одночасно, а автоматичні тести пограють за вас."}},
            {"id": "pzdev-bridge", "included": "pz-dev", "repo": "pzdev-bridge", "play": "linux",
             "name": {"en": "pzdev-bridge"},
             "text": {
                 "en": "The mod that carries out the tests of pz-dev inside the game. You don't install it yourself.",
                 "zh": "在游戏里替 pz-dev 执行测试的模组，不用自己安装。",
                 "uk": "Мод, який виконує тести pz-dev усередині гри. Встановлювати його самостійно не потрібно."}},
        ],
    },
]

ALL = {mod["id"]: mod for floor in FLOORS for mod in floor["mods"]}
e = html.escape


def icon(file):
    """An icon from icons/ (Bootstrap Icons), written into the page so that it takes the colour of the text."""
    svg = re.sub(r"\s+", " ", (HERE / "icons" / f"{file}.svg").read_text(encoding="utf-8").strip())
    return re.sub(r' (xmlns|class)="[^"]*"', "", svg).replace("<svg", '<svg aria-hidden="true"', 1)


def name(mod, lang):
    return mod["name"].get(lang, mod["name"]["en"])


def link(url, text, css=""):
    return f'<a{css} href="{e(url)}">{e(text)}</a>'


def mod_html(mod, lang, root):
    own, english = name(mod, lang), mod["name"]["en"]
    second = f'\n            <p class="original" lang="en">{e(english)}</p>' if own != english else ""
    facts = [T[mod["play"]][lang]]
    for relation in ("needs", "included"):
        if relation in mod:
            other = ALL[mod[relation]]
            facts.append(T[relation][lang].format(f'<a href="#{other["id"]}">{e(name(other, lang))}</a>'))
    facts = "".join(f"<li>{fact}</li>" for fact in facts)
    get = ""
    if "workshop" in mod:
        get = link(WORKSHOP + str(mod["workshop"]), T["workshop"][lang], ' class="button"') + "\n              "
    elif "copr" in mod:
        get = link(COPR, T["copr"][lang], ' class="button"') + "\n              "
    return f"""
        <article class="mod" id="{mod['id']}">
          <img src="{root}logos/{mod['id']}.png" width="256" height="256" alt="" loading="lazy">
          <div>
            <h3>{e(own)}</h3>{second}
            <p>{e(mod['text'][lang])}</p>
            <ul class="facts">{facts}</ul>
            <p class="links">{get}{link(SOURCE + mod['repo'], T['source'][lang])}</p>
          </div>
        </article>"""


def page(lang):
    folder, _, code = LANGS[lang]
    root = "../" if folder else ""
    t = {key: value[lang] for key, value in T.items()}
    alternates = "\n".join(f'  <link rel="alternate" hreflang="{c}" href="{SITE}{f}">' for f, _, c in LANGS.values())
    languages = "".join(
        f'<li><a href="{root}{f or "./"}" lang="{c}"{" aria-current=page" if key == lang else ""}>{n}</a></li>'
        for key, (f, n, c) in LANGS.items())
    rows = "".join(f"""
          <li><a class="floor" href="#{f['level']}"><b>{f['level']}</b>{icon(f['icon'])}{e(f['name'][lang])}</a>
            <ul>{"".join(f'<li><a href="#{m["id"]}"><img src="{root}logos/small/{m["id"]}.png" width="32" height="32" alt="">{e(name(m, lang))}</a></li>' for m in f['mods'])}</ul></li>""" for f in FLOORS)
    buttons = f'<li><a href="#L" title="{e(t["lobby"])}" aria-current="true">L</a></li>' + "".join(
        f'<li><a href="#{f["level"]}" title="{e(f["name"][lang])}">{f["level"]}</a></li>' for f in FLOORS)
    floors = "".join(f"""
    <section class="level" id="{f['level']}" aria-labelledby="{f['level']}-name">
      <header>
        <span class="number" aria-hidden="true">{f['level']}</span>
        <div><h2 id="{f['level']}-name">{e(f['name'][lang])}</h2>
        <p>{e(f['about'][lang])}</p></div>
      </header>
      <div class="mods">{"".join(mod_html(m, lang, root) for m in f['mods'])}
      </div>
    </section>""" for f in FLOORS)
    legal = e(t["legal"]).format(me=e(AUTHOR),
                                 font=link("https://github.com/RedHatOfficial/Overpass", "Overpass"),
                                 icons=link("https://icons.getbootstrap.com/", "Bootstrap Icons"))
    return f"""<!DOCTYPE html>
<html lang="{code}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(t['title'])}</title>
  <meta name="description" content="{e(t['intro'])}">
  <meta property="og:title" content="{e(t['title'])}">
  <meta property="og:description" content="{e(t['intro'])}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{SITE}{folder}">
  <meta property="og:image" content="{SITE}covers/{lang}.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(t['title'])}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="canonical" href="{SITE}{folder}">
{alternates}
  <link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
  <link rel="preload" href="{root}fonts/overpass.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{root}style.css">
</head>
<body>
  <nav class="panel" aria-label="{e(t['panel'])}">
    <div class="plate">
      <p class="display" aria-hidden="true"><span>L</span></p>
      <ol>{buttons}</ol>
    </div>
  </nav>
  <main>
    <section class="lobby" id="L">
      <ul class="languages" aria-label="{e(t['language'])}">{languages}</ul>
      <h1>{e(t['title']).replace('Project Zomboid', 'Project&nbsp;Zomboid')}</h1>
      <p class="author">{e(t['author'])}</p>
      <p class="intro">{e(t['intro'])}</p>
      <nav class="board" aria-label="{e(t['directory'])}">
        <ol>{rows}
        </ol>
      </nav>
    </section>{floors}
  </main>
  <footer>
    <h2>{e(t['help_title'])}</h2>
    <p>{e(t['help'])}</p>
    <p class="profile"><a href="{SOURCE.rstrip('/')}" title="GitHub">{icon('github')}@swinzy</a></p>
    <p class="legal">{legal}</p>
  </footer>
  <script src="{root}elevator.js"></script>
</body>
</html>
"""


def main():
    for lang, (folder, _, _) in LANGS.items():
        (DOCS / folder).mkdir(parents=True, exist_ok=True)
        (DOCS / folder / "index.html").write_text(page(lang), encoding="utf-8")
    print(f"{len(ALL)} mods and tools, {len(LANGS)} languages")


if __name__ == "__main__":
    main()
