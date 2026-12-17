"""مولّد تلقائياً — مكتبة pymessenger لـ APL.

مكتبة pymessenger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymessenger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMESSENGER_FUNCS = {
    "باي_ماسنجر_بوت_بوت": "pymessenger.bot.Bot",
    "باي_ماسنجر_بوت_بوت_سيند_اكتيون": "pymessenger.bot.Bot.send_action",
    "باي_ماسنجر_بوت_بوت_سيند_اوديو": "pymessenger.bot.Bot.send_audio",
    "باي_ماسنجر_بوت_بوت_سيند_اوديو_ورل": "pymessenger.bot.Bot.send_audio_url",
    "باي_ماسنجر_بوت_بوت_سيند_بوتون_ميساج": "pymessenger.bot.Bot.send_button_message",
    "باي_ماسنجر_بوت_بوت_سيند_جينيريك_ميساج": "pymessenger.bot.Bot.send_generic_message",
    "باي_ماسنجر_بوت_بوت_سيند_راو": "pymessenger.bot.Bot.send_raw",
    "باي_ماسنجر_بوت_بوت_سيند_فيديو": "pymessenger.bot.Bot.send_video",
    "باي_ماسنجر_بوت_بوت_سيند_فيديو_ورل": "pymessenger.bot.Bot.send_video_url",
    "باي_ماسنجر_بوت_بوت_سيند_ملف": "pymessenger.bot.Bot.send_file",
    "باي_ماسنجر_بوت_بوت_سيند_ملف_ورل": "pymessenger.bot.Bot.send_file_url",
    "باي_ماسنجر_بوت_بوت_سيند_ميساج": "pymessenger.bot.Bot.send_message",
    "باي_ماسنجر_بوت_بوت_سيند_نص_ميساج": "pymessenger.bot.Bot.send_text_message",
    "باي_ماسنجر_بوت_بوت_سيند_يماج": "pymessenger.bot.Bot.send_image",
    "باي_ماسنجر_بوت_بوت_سيند_يماج_ورل": "pymessenger.bot.Bot.send_image_url",
    "باي_ماسنجر_بوتون": "pymessenger.Button",
    "باي_ماسنجر_جراف_ابي_فاسيبوك_جراف_ابي": "pymessenger.graph_api.FacebookGraphApi",
    "باي_ماسنجر_ريسيبت_ريسيبت": "pymessenger.receipt.Receipt",
    "باي_ماسنجر_وتيلس_جينيرات_ابسيكريت_بروف": "pymessenger.utils.generate_appsecret_proof",
    "باي_ماسنجر_وتيلس_فاليدات_هوب_سيجناتور": "pymessenger.utils.validate_hub_signature",
    "باي_ماسنجر_وسير_بروفيل_وسير_بروفيل_ابي": "pymessenger.user_profile.UserProfileApi",
    "باي_ماسنجر_وسير_بروفيل_وسير_بروفيل_ابي_جلب": "pymessenger.user_profile.UserProfileApi.get",
    "باي_ماسنجر_يليمينت": "pymessenger.Element",
    "باي_ماسنجر_يليمينت_إلى_جسون": "pymessenger.Element.to_json",
}

PYMESSENGER_CONSTS = {
    "باي_ماسنجر_جراف_ابي_افتراضي_API_فيرسيون": "pymessenger.graph_api.DEFAULT_API_VERSION",
}

IMPORT_MODULES = ['pymessenger', 'pymessenger.bot', 'pymessenger.graph_api', 'pymessenger.receipt', 'pymessenger.user_profile', 'pymessenger.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pymessenger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMESSENGER_HELP = [
    "# pymessenger - مكتبة pymessenger للغة APL",
]

_PYMESSENGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymessenger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMESSENGER_CONSTS:
        return PYMESSENGER_CONSTS[word]
    if word in PYMESSENGER_FUNCS:
        return PYMESSENGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMESSENGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMESSENGER_TOKEN.sub(_pymessenger_replace, text)
