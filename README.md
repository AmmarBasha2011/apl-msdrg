Last updated: 2026-12-07

# مكتبة msdrg للغة APL

مكتبة msdrg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `msdrg`.

## التثبيت

```
عمار مكتبة تحميل msdrg
```

أو من داخل مشروعك:

```apl
استورد msdrg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `msdrg`، فلازم تكون متسطبة:

```
pip install msdrg
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 35، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مسدرج_جراوبير_إنشاء_كليم` | `msdrg.grouper.create_claim` | دالة |
| `مسدرج_جراوبير_ادميت_دكس_جراوبير_علم` | `msdrg.grouper.AdmitDxGrouperFlag` | دالة |
| `مسدرج_جراوبير_بروسيدور_اوتبوت` | `msdrg.grouper.ProcedureOutput` | دالة |
| `مسدرج_جراوبير_بروسيدور_ينبوت` | `msdrg.grouper.ProcedureInput` | دالة |
| `مسدرج_جراوبير_جراوبير_أعلام_اوتبوت` | `msdrg.grouper.GrouperFlagsOutput` | دالة |
| `مسدرج_جراوبير_جمّع_نتيجة` | `msdrg.grouper.GroupResult` | دالة |
| `مسدرج_جراوبير_دياجنوسيس_اوتبوت` | `msdrg.grouper.DiagnosisOutput` | دالة |
| `مسدرج_جراوبير_دياجنوسيس_ينبوت` | `msdrg.grouper.DiagnosisInput` | دالة |
| `مسدرج_جراوبير_سيفيريتي` | `msdrg.grouper.Severity` | دالة |
| `مسدرج_جراوبير_كليم_ينبوت` | `msdrg.grouper.ClaimInput` | دالة |
| `مسدرج_جراوبير_كود_كونفيرسيون` | `msdrg.grouper.CodeConversion` | دالة |
| `مسدرج_جراوبير_مسدرج_جراوبير` | `msdrg.grouper.MsdrgGrouper` | دالة |
| `مسدرج_جراوبير_مسدرج_جراوبير_أغلق` | `msdrg.grouper.MsdrgGrouper.close` | دالة |
| `مسدرج_جراوبير_مسدرج_جراوبير_افيلابل_فيرسيونس` | `msdrg.grouper.MsdrgGrouper.available_versions` | دالة |
| `مسدرج_جراوبير_مسدرج_جراوبير_جمّع` | `msdrg.grouper.MsdrgGrouper.group` | دالة |
| `مسدرج_جراوبير_هاك_اوتبوتس` | `msdrg.grouper.HacOutputs` | دالة |
| `مسدرج_جراوبير_هاك_ستاتوس` | `msdrg.grouper.HacStatus` | دالة |
| `مسدرج_كونفيرتير_كونفيرسيون_نتيجة` | `msdrg.converter.ConversionResult` | دالة |
| `مسدرج_كونفيرتير_يكد_كونفيرتير` | `msdrg.converter.IcdConverter` | دالة |
| `مسدرج_كونفيرتير_يكد_كونفيرتير_أغلق` | `msdrg.converter.IcdConverter.close` | دالة |
| `مسدرج_كونفيرتير_يكد_كونفيرتير_سنة_إلى_فيرسيون` | `msdrg.converter.IcdConverter.year_to_version` | دالة |
| `مسدرج_كونفيرتير_يكد_كونفيرتير_فيرسيون_إلى_سنة` | `msdrg.converter.IcdConverter.version_to_year` | دالة |
| `مسدرج_كونفيرتير_يكد_كونفيرتير_كونفيرت_بر` | `msdrg.converter.IcdConverter.convert_pr` | دالة |
| `مسدرج_كونفيرتير_يكد_كونفيرتير_كونفيرت_بر_باتش` | `msdrg.converter.IcdConverter.convert_pr_batch` | دالة |
| `مسدرج_كونفيرتير_يكد_كونفيرتير_كونفيرت_دكس` | `msdrg.converter.IcdConverter.convert_dx` | دالة |
| `مسدرج_كونفيرتير_يكد_كونفيرتير_كونفيرت_دكس_باتش` | `msdrg.converter.IcdConverter.convert_dx_batch` | دالة |
| `مسدرج_مك_إنشاء_مك_ينبوت` | `msdrg.mce.create_mce_input` | دالة |
| `مسدرج_مك_مك_بروسيدور_ينبوت` | `msdrg.mce.MceProcedureInput` | دالة |
| `مسدرج_مك_مك_دياجنوسيس_ينبوت` | `msdrg.mce.MceDiagnosisInput` | دالة |
| `مسدرج_مك_مك_نتيجة` | `msdrg.mce.MceResult` | دالة |
| `مسدرج_مك_مك_يديت_ديتيل` | `msdrg.mce.MceEditDetail` | دالة |
| `مسدرج_مك_مك_يديتور` | `msdrg.mce.MceEditor` | دالة |
| `مسدرج_مك_مك_يديتور_أغلق` | `msdrg.mce.MceEditor.close` | دالة |
| `مسدرج_مك_مك_يديتور_يديت` | `msdrg.mce.MceEditor.edit` | دالة |
| `مسدرج_مك_مك_ينبوت` | `msdrg.mce.MceInput` | دالة |
| `مسدرج_جراوبير_ادميت_دكس_جراوبير_علم_DX_NOT_GIVEN` | `msdrg.grouper.AdmitDxGrouperFlag.DX_NOT_GIVEN` | ثابت |
| `مسدرج_جراوبير_ادميت_دكس_جراوبير_علم_DX_VALID` | `msdrg.grouper.AdmitDxGrouperFlag.DX_VALID` | ثابت |
| `مسدرج_جراوبير_ادميت_دكس_جراوبير_علم_DX_ينفاليد` | `msdrg.grouper.AdmitDxGrouperFlag.DX_INVALID` | ثابت |
| `مسدرج_جراوبير_سيفيريتي_CC` | `msdrg.grouper.Severity.CC` | ثابت |
| `مسدرج_جراوبير_سيفيريتي_MCC` | `msdrg.grouper.Severity.MCC` | ثابت |
| `مسدرج_جراوبير_سيفيريتي_NONE` | `msdrg.grouper.Severity.NONE` | ثابت |
| `مسدرج_جراوبير_هاك_ستاتوس_FINAL_DRG_NO_تشانج` | `msdrg.grouper.HacStatus.FINAL_DRG_NO_CHANGE` | ثابت |
| `مسدرج_جراوبير_هاك_ستاتوس_FINAL_DRG_تشانجيس` | `msdrg.grouper.HacStatus.FINAL_DRG_CHANGES` | ثابت |
| `مسدرج_جراوبير_هاك_ستاتوس_FINAL_DRG_ونجراوبابل` | `msdrg.grouper.HacStatus.FINAL_DRG_UNGROUPABLE` | ثابت |
| `مسدرج_جراوبير_هاك_ستاتوس_NOT_ابليكابل` | `msdrg.grouper.HacStatus.NOT_APPLICABLE` | ثابت |
