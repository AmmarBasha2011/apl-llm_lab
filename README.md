Last updated: 2026-12-08

# مكتبة llm_lab للغة APL

مكتبة llm_lab للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `llm_lab`.

## التثبيت

```
عمار مكتبة تحميل llm_lab
```

أو من داخل مشروعك:

```apl
استورد llm_lab
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `llm_lab`، فلازم تكون متسطبة:

```
pip install llm-lab
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لم_لاب_اناليسيس_بلوت_موديل_متري` | `llm_lab.analysis.plot_model_metric` | دالة |
| `لم_لاب_اناليسيس_سوماريز_شغّل` | `llm_lab.analysis.summarize_run` | دالة |
| `لم_لاب_اناليسيس_شو_ليديربورد` | `llm_lab.analysis.show_leaderboard` | دالة |
| `لم_لاب_اناليسيس_كومبار_موديلس` | `llm_lab.analysis.compare_models` | دالة |
| `لم_لاب_ستوراج_ستوراج` | `llm_lab.storage.Storage` | دالة |
| `لم_لاب_ستوراج_ستوراج_أغلق` | `llm_lab.storage.Storage.close` | دالة |
| `لم_لاب_ستوراج_ستوراج_إنشاء_شغّل` | `llm_lab.storage.Storage.create_run` | دالة |
| `لم_لاب_ستوراج_ستوراج_جلب_ور_إنشاء_يكسبيريمينت` | `llm_lab.storage.Storage.get_or_create_experiment` | دالة |
| `لم_لاب_ستوراج_ستوراج_حدّث_شغّل_سوماري` | `llm_lab.storage.Storage.update_run_summary` | دالة |
| `لم_لاب_ستوراج_ستوراج_سجل_تريال` | `llm_lab.storage.Storage.log_trial` | دالة |
| `لم_لاب_ستوراج_ستوراج_فيتش_تريالس` | `llm_lab.storage.Storage.fetch_trials` | دالة |
| `لم_لاب_ستوراج_ستوراج_فيتش_رونس` | `llm_lab.storage.Storage.fetch_runs` | دالة |
| `لم_لاب_ستوراج_ستوراج_فيتش_شغّل` | `llm_lab.storage.Storage.fetch_run` | دالة |
| `لم_لاب_موديل_كلينت_أساس_موديل_كلينت` | `llm_lab.model_client.BaseModelClient` | دالة |
| `لم_لاب_موديل_كلينت_أساس_موديل_كلينت_جينيرات` | `llm_lab.model_client.BaseModelClient.generate` | دالة |
| `لم_لاب_موديل_كلينت_افتح_AI_كلينت` | `llm_lab.model_client.OpenAIClient` | دالة |
| `لم_لاب_موديل_كلينت_افتح_AI_كلينت_جينيرات` | `llm_lab.model_client.OpenAIClient.generate` | دالة |
| `لم_لاب_ميتريكس_ريجيستير_متري` | `llm_lab.metrics.register_metric` | دالة |
| `لم_لاب_ميتريكس_ريسولف_ميتريكس` | `llm_lab.metrics.resolve_metrics` | دالة |
| `لم_لاب_ميتريكس_يكساكت_طابق` | `llm_lab.metrics.exact_match` | دالة |
| `لم_لاب_وتيلس_بريبار_كسف_فور_لم_لاب` | `llm_lab.utils.prepare_csv_for_llm_lab` | دالة |
| `لم_لاب_يكسبيريمينت_شغّل_نتيجة` | `llm_lab.experiment.RunResult` | دالة |
| `لم_لاب_يكسبيريمينت_شغّل_يكسبيريمينت` | `llm_lab.experiment.run_experiment` | دالة |
| `لم_لاب_يكسبيريمينت_يكسبيريمينت` | `llm_lab.experiment.Experiment` | دالة |
| `لم_لاب_يكسبيريمينت_يكسبيريمينت_إلى_إعداد` | `llm_lab.experiment.Experiment.to_config` | دالة |
