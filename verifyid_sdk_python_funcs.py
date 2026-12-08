"""مولّد تلقائياً — مكتبة verifyid_sdk_python لـ APL.

مكتبة verifyid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية verifyid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VERIFYID_SDK_PYTHON_FUNCS = {
    "فيريفيد_كلينت_فيريفي_ID": "verifyid.client.VerifyID",
    "فيريفيد_كلينت_فيريفي_ID_امل_بيب_كريم_تشيكير": "verifyid.client.VerifyID.aml_pep_crime_checker",
    "فيريفيد_كلينت_فيريفي_ID_باركود_ريدير": "verifyid.client.VerifyID.barcode_reader",
    "فيريفيد_كلينت_فيريفي_ID_دوكومينت_ريدير": "verifyid.client.VerifyID.document_reader",
    "فيريفيد_كلينت_فيريفي_ID_ديبفاك_ديتيكتيون": "verifyid.client.VerifyID.deepfake_detection",
    "فيريفيد_كلينت_فيريفي_ID_فاك_طابق": "verifyid.client.VerifyID.face_match",
    "فيريفيد_كلينت_فيريفي_ID_فول_كيك_فيريفيكاتيون": "verifyid.client.VerifyID.full_kyc_verification",
    "فيريفيد_كلينت_فيريفي_ID_كريديت_كارد_ريدير": "verifyid.client.VerifyID.credit_card_reader",
    "فيريفيد_كلينت_فيريفي_ID_ليفينيس_ديتيكتيون": "verifyid.client.VerifyID.liveness_detection",
}

VERIFYID_SDK_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['verifyid', 'verifyid.client']
IMPORT_CHECK = r"(?<![\w.])(?:verifyid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VERIFYID_SDK_PYTHON_HELP = [
    "# verifyid_sdk_python - مكتبة verifyid للغة APL",
]

_VERIFYID_SDK_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _verifyid_sdk_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VERIFYID_SDK_PYTHON_CONSTS:
        return VERIFYID_SDK_PYTHON_CONSTS[word]
    if word in VERIFYID_SDK_PYTHON_FUNCS:
        return VERIFYID_SDK_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VERIFYID_SDK_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VERIFYID_SDK_PYTHON_TOKEN.sub(_verifyid_sdk_python_replace, text)
