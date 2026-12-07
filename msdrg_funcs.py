"""مولّد تلقائياً — مكتبة msdrg لـ APL.

مكتبة msdrg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية msdrg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MSDRG_FUNCS = {
    "مسدرج_جراوبير_إنشاء_كليم": "msdrg.grouper.create_claim",
    "مسدرج_جراوبير_ادميت_دكس_جراوبير_علم": "msdrg.grouper.AdmitDxGrouperFlag",
    "مسدرج_جراوبير_بروسيدور_اوتبوت": "msdrg.grouper.ProcedureOutput",
    "مسدرج_جراوبير_بروسيدور_ينبوت": "msdrg.grouper.ProcedureInput",
    "مسدرج_جراوبير_جراوبير_أعلام_اوتبوت": "msdrg.grouper.GrouperFlagsOutput",
    "مسدرج_جراوبير_جمّع_نتيجة": "msdrg.grouper.GroupResult",
    "مسدرج_جراوبير_دياجنوسيس_اوتبوت": "msdrg.grouper.DiagnosisOutput",
    "مسدرج_جراوبير_دياجنوسيس_ينبوت": "msdrg.grouper.DiagnosisInput",
    "مسدرج_جراوبير_سيفيريتي": "msdrg.grouper.Severity",
    "مسدرج_جراوبير_كليم_ينبوت": "msdrg.grouper.ClaimInput",
    "مسدرج_جراوبير_كود_كونفيرسيون": "msdrg.grouper.CodeConversion",
    "مسدرج_جراوبير_مسدرج_جراوبير": "msdrg.grouper.MsdrgGrouper",
    "مسدرج_جراوبير_مسدرج_جراوبير_أغلق": "msdrg.grouper.MsdrgGrouper.close",
    "مسدرج_جراوبير_مسدرج_جراوبير_افيلابل_فيرسيونس": "msdrg.grouper.MsdrgGrouper.available_versions",
    "مسدرج_جراوبير_مسدرج_جراوبير_جمّع": "msdrg.grouper.MsdrgGrouper.group",
    "مسدرج_جراوبير_هاك_اوتبوتس": "msdrg.grouper.HacOutputs",
    "مسدرج_جراوبير_هاك_ستاتوس": "msdrg.grouper.HacStatus",
    "مسدرج_كونفيرتير_كونفيرسيون_نتيجة": "msdrg.converter.ConversionResult",
    "مسدرج_كونفيرتير_يكد_كونفيرتير": "msdrg.converter.IcdConverter",
    "مسدرج_كونفيرتير_يكد_كونفيرتير_أغلق": "msdrg.converter.IcdConverter.close",
    "مسدرج_كونفيرتير_يكد_كونفيرتير_سنة_إلى_فيرسيون": "msdrg.converter.IcdConverter.year_to_version",
    "مسدرج_كونفيرتير_يكد_كونفيرتير_فيرسيون_إلى_سنة": "msdrg.converter.IcdConverter.version_to_year",
    "مسدرج_كونفيرتير_يكد_كونفيرتير_كونفيرت_بر": "msdrg.converter.IcdConverter.convert_pr",
    "مسدرج_كونفيرتير_يكد_كونفيرتير_كونفيرت_بر_باتش": "msdrg.converter.IcdConverter.convert_pr_batch",
    "مسدرج_كونفيرتير_يكد_كونفيرتير_كونفيرت_دكس": "msdrg.converter.IcdConverter.convert_dx",
    "مسدرج_كونفيرتير_يكد_كونفيرتير_كونفيرت_دكس_باتش": "msdrg.converter.IcdConverter.convert_dx_batch",
    "مسدرج_مك_إنشاء_مك_ينبوت": "msdrg.mce.create_mce_input",
    "مسدرج_مك_مك_بروسيدور_ينبوت": "msdrg.mce.MceProcedureInput",
    "مسدرج_مك_مك_دياجنوسيس_ينبوت": "msdrg.mce.MceDiagnosisInput",
    "مسدرج_مك_مك_نتيجة": "msdrg.mce.MceResult",
    "مسدرج_مك_مك_يديت_ديتيل": "msdrg.mce.MceEditDetail",
    "مسدرج_مك_مك_يديتور": "msdrg.mce.MceEditor",
    "مسدرج_مك_مك_يديتور_أغلق": "msdrg.mce.MceEditor.close",
    "مسدرج_مك_مك_يديتور_يديت": "msdrg.mce.MceEditor.edit",
    "مسدرج_مك_مك_ينبوت": "msdrg.mce.MceInput",
}

MSDRG_CONSTS = {
    "مسدرج_جراوبير_ادميت_دكس_جراوبير_علم_DX_NOT_GIVEN": "msdrg.grouper.AdmitDxGrouperFlag.DX_NOT_GIVEN",
    "مسدرج_جراوبير_ادميت_دكس_جراوبير_علم_DX_VALID": "msdrg.grouper.AdmitDxGrouperFlag.DX_VALID",
    "مسدرج_جراوبير_ادميت_دكس_جراوبير_علم_DX_ينفاليد": "msdrg.grouper.AdmitDxGrouperFlag.DX_INVALID",
    "مسدرج_جراوبير_سيفيريتي_CC": "msdrg.grouper.Severity.CC",
    "مسدرج_جراوبير_سيفيريتي_MCC": "msdrg.grouper.Severity.MCC",
    "مسدرج_جراوبير_سيفيريتي_NONE": "msdrg.grouper.Severity.NONE",
    "مسدرج_جراوبير_هاك_ستاتوس_FINAL_DRG_NO_تشانج": "msdrg.grouper.HacStatus.FINAL_DRG_NO_CHANGE",
    "مسدرج_جراوبير_هاك_ستاتوس_FINAL_DRG_تشانجيس": "msdrg.grouper.HacStatus.FINAL_DRG_CHANGES",
    "مسدرج_جراوبير_هاك_ستاتوس_FINAL_DRG_ونجراوبابل": "msdrg.grouper.HacStatus.FINAL_DRG_UNGROUPABLE",
    "مسدرج_جراوبير_هاك_ستاتوس_NOT_ابليكابل": "msdrg.grouper.HacStatus.NOT_APPLICABLE",
}

IMPORT_MODULES = ['msdrg', 'msdrg.converter', 'msdrg.grouper', 'msdrg.mce']
IMPORT_CHECK = r"(?<![\w.])(?:msdrg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MSDRG_HELP = [
    "# msdrg - مكتبة msdrg للغة APL",
]

_MSDRG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _msdrg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MSDRG_CONSTS:
        return MSDRG_CONSTS[word]
    if word in MSDRG_FUNCS:
        return MSDRG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MSDRG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MSDRG_TOKEN.sub(_msdrg_replace, text)
