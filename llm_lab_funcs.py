"""مولّد تلقائياً — مكتبة llm_lab لـ APL.

مكتبة llm_lab للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llm_lab، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLM_LAB_FUNCS = {
    "لم_لاب_اناليسيس_بلوت_موديل_متري": "llm_lab.analysis.plot_model_metric",
    "لم_لاب_اناليسيس_سوماريز_شغّل": "llm_lab.analysis.summarize_run",
    "لم_لاب_اناليسيس_شو_ليديربورد": "llm_lab.analysis.show_leaderboard",
    "لم_لاب_اناليسيس_كومبار_موديلس": "llm_lab.analysis.compare_models",
    "لم_لاب_ستوراج_ستوراج": "llm_lab.storage.Storage",
    "لم_لاب_ستوراج_ستوراج_أغلق": "llm_lab.storage.Storage.close",
    "لم_لاب_ستوراج_ستوراج_إنشاء_شغّل": "llm_lab.storage.Storage.create_run",
    "لم_لاب_ستوراج_ستوراج_جلب_ور_إنشاء_يكسبيريمينت": "llm_lab.storage.Storage.get_or_create_experiment",
    "لم_لاب_ستوراج_ستوراج_حدّث_شغّل_سوماري": "llm_lab.storage.Storage.update_run_summary",
    "لم_لاب_ستوراج_ستوراج_سجل_تريال": "llm_lab.storage.Storage.log_trial",
    "لم_لاب_ستوراج_ستوراج_فيتش_تريالس": "llm_lab.storage.Storage.fetch_trials",
    "لم_لاب_ستوراج_ستوراج_فيتش_رونس": "llm_lab.storage.Storage.fetch_runs",
    "لم_لاب_ستوراج_ستوراج_فيتش_شغّل": "llm_lab.storage.Storage.fetch_run",
    "لم_لاب_موديل_كلينت_أساس_موديل_كلينت": "llm_lab.model_client.BaseModelClient",
    "لم_لاب_موديل_كلينت_أساس_موديل_كلينت_جينيرات": "llm_lab.model_client.BaseModelClient.generate",
    "لم_لاب_موديل_كلينت_افتح_AI_كلينت": "llm_lab.model_client.OpenAIClient",
    "لم_لاب_موديل_كلينت_افتح_AI_كلينت_جينيرات": "llm_lab.model_client.OpenAIClient.generate",
    "لم_لاب_ميتريكس_ريجيستير_متري": "llm_lab.metrics.register_metric",
    "لم_لاب_ميتريكس_ريسولف_ميتريكس": "llm_lab.metrics.resolve_metrics",
    "لم_لاب_ميتريكس_يكساكت_طابق": "llm_lab.metrics.exact_match",
    "لم_لاب_وتيلس_بريبار_كسف_فور_لم_لاب": "llm_lab.utils.prepare_csv_for_llm_lab",
    "لم_لاب_يكسبيريمينت_شغّل_نتيجة": "llm_lab.experiment.RunResult",
    "لم_لاب_يكسبيريمينت_شغّل_يكسبيريمينت": "llm_lab.experiment.run_experiment",
    "لم_لاب_يكسبيريمينت_يكسبيريمينت": "llm_lab.experiment.Experiment",
    "لم_لاب_يكسبيريمينت_يكسبيريمينت_إلى_إعداد": "llm_lab.experiment.Experiment.to_config",
}

LLM_LAB_CONSTS = {
}

IMPORT_MODULES = ['llm_lab', 'llm_lab.analysis', 'llm_lab.experiment', 'llm_lab.metrics', 'llm_lab.model_client', 'llm_lab.storage', 'llm_lab.utils']
IMPORT_CHECK = r"(?<![\w.])(?:llm_lab)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLM_LAB_HELP = [
    "# llm_lab - مكتبة llm_lab للغة APL",
]

_LLM_LAB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llm_lab_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLM_LAB_CONSTS:
        return LLM_LAB_CONSTS[word]
    if word in LLM_LAB_FUNCS:
        return LLM_LAB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLM_LAB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLM_LAB_TOKEN.sub(_llm_lab_replace, text)
