"""مولّد تلقائياً — مكتبة telus_nfv_taranis لـ APL.

مكتبة TELUS_NFV_Taranis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية TELUS_NFV_Taranis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TELUS_NFV_TARANIS_FUNCS = {
    "TELUS_NFV_تارانيس_ديسباتشير_ديسباتشير": "TELUS_NFV_Taranis.dispatcher.Dispatcher",
    "TELUS_NFV_تارانيس_ديسباتشير_ديسباتشير_ريجيستير_هاندلير": "TELUS_NFV_Taranis.dispatcher.Dispatcher.register_handler",
    "TELUS_NFV_تارانيس_ديسباتشير_ديسباتشير_شغّل": "TELUS_NFV_Taranis.dispatcher.Dispatcher.run",
    "TELUS_NFV_تارانيس_ديسباتشير_ديسباتشير_فاليدات_ميساج": "TELUS_NFV_Taranis.dispatcher.Dispatcher.validate_message",
    "TELUS_NFV_تارانيس_ديسباتشير_ديسباتشير_ميساج_راوتير": "TELUS_NFV_Taranis.dispatcher.Dispatcher.message_router",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_E_2_E_إنشاء_ريسبونس_سوكسيس": "TELUS_NFV_Taranis.message_schemas.E2ECreateResponseSuccess",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_E_2_E_إنشاء_ريسبونس_فيلور": "TELUS_NFV_Taranis.message_schemas.E2ECreateResponseFailure",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_E_2_E_إنشاء_ريكويست": "TELUS_NFV_Taranis.message_schemas.E2ECreateRequest",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_L_2_VN_إنشاء_ريسبونس_سوكسيس": "TELUS_NFV_Taranis.message_schemas.L2VNCreateResponseSuccess",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_L_2_VN_إنشاء_ريسبونس_فيلور": "TELUS_NFV_Taranis.message_schemas.L2VNCreateResponseFailure",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_L_2_VN_إنشاء_ريكويست": "TELUS_NFV_Taranis.message_schemas.L2VNCreateRequest",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_L_2_VN_لوجيكال": "TELUS_NFV_Taranis.message_schemas.L2VNLogical",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_L_3_VN_إنشاء_ريسبونس_سوكسيس": "TELUS_NFV_Taranis.message_schemas.L3VNCreateResponseSuccess",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_L_3_VN_إنشاء_ريسبونس_فيلور": "TELUS_NFV_Taranis.message_schemas.L3VNCreateResponseFailure",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_L_3_VN_إنشاء_ريكويست": "TELUS_NFV_Taranis.message_schemas.L3VNCreateRequest",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_بروفيل": "TELUS_NFV_Taranis.message_schemas.Profile",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_فلان_نوع": "TELUS_NFV_Taranis.message_schemas.VlanType",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_فيرسيون": "TELUS_NFV_Taranis.message_schemas.Version",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_كلوستير_إنشاء_ريسبونس_سوكسيس": "TELUS_NFV_Taranis.message_schemas.ClusterCreateResponseSuccess",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_كلوستير_إنشاء_ريسبونس_فيلور": "TELUS_NFV_Taranis.message_schemas.ClusterCreateResponseFailure",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_كومونيتي": "TELUS_NFV_Taranis.message_schemas.Community",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_نوع": "TELUS_NFV_Taranis.message_schemas.Type",
    "TELUS_NFV_تارانيس_ميساج_ستشيماس_ينفيرونمينت": "TELUS_NFV_Taranis.message_schemas.Environment",
}

TELUS_NFV_TARANIS_CONSTS = {
}

IMPORT_MODULES = ['TELUS_NFV_Taranis', 'TELUS_NFV_Taranis.dispatcher', 'TELUS_NFV_Taranis.message_schemas']
IMPORT_CHECK = r"(?<![\w.])(?:TELUS_NFV_Taranis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TELUS_NFV_TARANIS_HELP = [
    "# telus_nfv_taranis - مكتبة TELUS_NFV_Taranis للغة APL",
]

_TELUS_NFV_TARANIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _telus_nfv_taranis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TELUS_NFV_TARANIS_CONSTS:
        return TELUS_NFV_TARANIS_CONSTS[word]
    if word in TELUS_NFV_TARANIS_FUNCS:
        return TELUS_NFV_TARANIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TELUS_NFV_TARANIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TELUS_NFV_TARANIS_TOKEN.sub(_telus_nfv_taranis_replace, text)
