"""مولّد تلقائياً — مكتبة ovh لـ APL.

مكتبة ovh للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ovh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OVH_FUNCS = {
    "وفه_إعداد_كونفيجوراتيون_ماناجير": "ovh.config.ConfigurationManager",
    "وفه_إعداد_كونفيجوراتيون_ماناجير_اقرأ": "ovh.config.ConfigurationManager.read",
    "وفه_إعداد_كونفيجوراتيون_ماناجير_جلب": "ovh.config.ConfigurationManager.get",
    "وفه_كلينت_كلينت": "ovh.client.Client",
    "وفه_كلينت_كلينت_احذف": "ovh.client.Client.delete",
    "وفه_كلينت_كلينت_استدعاء": "ovh.client.Client.call",
    "وفه_كلينت_كلينت_بوت": "ovh.client.Client.put",
    "وفه_كلينت_كلينت_بوست": "ovh.client.Client.post",
    "وفه_كلينت_كلينت_جديد_كونسومير_مفتاح_ريكويست": "ovh.client.Client.new_consumer_key_request",
    "وفه_كلينت_كلينت_جلب": "ovh.client.Client.get",
    "وفه_كلينت_كلينت_راو_استدعاء": "ovh.client.Client.raw_call",
    "وفه_كلينت_كلينت_ريكويست_كونسوميركي": "ovh.client.Client.request_consumerkey",
    "وفه_كونسومير_مفتاح_كونسومير_مفتاح_ريكويست": "ovh.consumer_key.ConsumerKeyRequest",
    "وفه_كونسومير_مفتاح_كونسومير_مفتاح_ريكويست_أضف_رول": "ovh.consumer_key.ConsumerKeyRequest.add_rule",
    "وفه_كونسومير_مفتاح_كونسومير_مفتاح_ريكويست_أضف_روليس": "ovh.consumer_key.ConsumerKeyRequest.add_rules",
    "وفه_كونسومير_مفتاح_كونسومير_مفتاح_ريكويست_أضف_ريكورسيف_روليس": "ovh.consumer_key.ConsumerKeyRequest.add_recursive_rules",
    "وفه_كونسومير_مفتاح_كونسومير_مفتاح_ريكويست_ريكويست": "ovh.consumer_key.ConsumerKeyRequest.request",
    "وفه_وث_2_O_اوث_2": "ovh.oauth2.OAuth2",
    "وفه_وث_2_O_اوث_2_توكين_وبداتير": "ovh.oauth2.OAuth2.token_updater",
    "وفه_وث_2_ريفريش_O_اوث_2_سيسيون": "ovh.oauth2.RefreshOAuth2Session",
    "وفه_وث_2_ريفريش_O_اوث_2_سيسيون_ريكويست": "ovh.oauth2.RefreshOAuth2Session.request",
    "وفه_وث_2_ريفريش_O_اوث_2_سيسيون_ساف_خطأ": "ovh.oauth2.RefreshOAuth2Session.save_error",
    "وفه_وث_2_ريفريش_O_اوث_2_سيسيون_فيتش_توكين": "ovh.oauth2.RefreshOAuth2Session.fetch_token",
    "وفه_يكسيبتيونس_API_خطأ": "ovh.exceptions.APIError",
    "وفه_يكسيبتيونس_HTTP_خطأ": "ovh.exceptions.HTTPError",
    "وفه_يكسيبتيونس_O_اوث_2_فيلور_خطأ": "ovh.exceptions.OAuth2FailureError",
    "وفه_يكسيبتيونس_اقرأ_فقط_خطأ": "ovh.exceptions.ReadOnlyError",
    "وفه_يكسيبتيونس_باد_باراميتيرس_خطأ": "ovh.exceptions.BadParametersError",
    "وفه_يكسيبتيونس_ريساورك_كونفليكت_خطأ": "ovh.exceptions.ResourceConflictError",
    "وفه_يكسيبتيونس_ريساورك_منتهي_خطأ": "ovh.exceptions.ResourceExpiredError",
    "وفه_يكسيبتيونس_ريساورك_نوت_فاوند_خطأ": "ovh.exceptions.ResourceNotFoundError",
    "وفه_يكسيبتيونس_فوربيدين": "ovh.exceptions.Forbidden",
    "وفه_يكسيبتيونس_نوت_جرانتيد_استدعاء": "ovh.exceptions.NotGrantedCall",
    "وفه_يكسيبتيونس_نوت_كريدينتيال": "ovh.exceptions.NotCredential",
    "وفه_يكسيبتيونس_نيتورك_خطأ": "ovh.exceptions.NetworkError",
    "وفه_يكسيبتيونس_ينفاليد_ريجيون": "ovh.exceptions.InvalidRegion",
    "وفه_يكسيبتيونس_ينفاليد_ريسبونس": "ovh.exceptions.InvalidResponse",
    "وفه_يكسيبتيونس_ينفاليد_كريدينتيال": "ovh.exceptions.InvalidCredential",
    "وفه_يكسيبتيونس_ينفاليد_كونفيجوراتيون": "ovh.exceptions.InvalidConfiguration",
    "وفه_يكسيبتيونس_ينفاليد_مفتاح": "ovh.exceptions.InvalidKey",
}

OVH_CONSTS = {
    "وفه_كلينت_مهلة": "ovh.client.TIMEOUT",
}

IMPORT_MODULES = ['ovh', 'ovh.client', 'ovh.config', 'ovh.consumer_key', 'ovh.exceptions', 'ovh.oauth2']
IMPORT_CHECK = r"(?<![\w.])(?:ovh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OVH_HELP = [
    "# ovh - مكتبة ovh للغة APL",
]

_OVH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ovh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OVH_CONSTS:
        return OVH_CONSTS[word]
    if word in OVH_FUNCS:
        return OVH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OVH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OVH_TOKEN.sub(_ovh_replace, text)
