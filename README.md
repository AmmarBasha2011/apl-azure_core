# مكتبة azure_core للغة APL

أساسيات Azure. كلمات عربية للغة APL تلف حزمة Python الحقيقية `azure.core`.

## التثبيت

```
عمار مكتبة تحميل azure_core
```

أو من داخل مشروعك:

```apl
استورد azure.core
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `azure.core`، فلازم تكون متسطبة:

```
pip install azure-core
```

## الكلمات اللي بتضيفها

**153 عنصراً عربياً** (الدوال: 137، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ازور_كور_اسينك_باجينج_اسينك_باج_مكرر` | `azure.core.async_paging.AsyncPageIterator` | دالة |
| `ازور_كور_اسينك_باجينج_اسينك_عنصر_باجيد` | `azure.core.async_paging.AsyncItemPaged` | دالة |
| `ازور_كور_اسينك_باجينج_اسينك_عنصر_باجيد_حسب_باج` | `azure.core.async_paging.AsyncItemPaged.by_page` | دالة |
| `ازور_كور_اسينك_باجينج_اسينك_قائمة` | `azure.core.async_paging.AsyncList` | دالة |
| `ازور_كور_باجينج_باج_مكرر` | `azure.core.paging.PageIterator` | دالة |
| `ازور_كور_باجينج_باج_مكرر_التالي` | `azure.core.paging.PageIterator.next` | دالة |
| `ازور_كور_باجينج_عنصر_باجيد` | `azure.core.paging.ItemPaged` | دالة |
| `ازور_كور_باجينج_عنصر_باجيد_التالي` | `azure.core.paging.ItemPaged.next` | دالة |
| `ازور_كور_باجينج_عنصر_باجيد_حسب_باج` | `azure.core.paging.ItemPaged.by_page` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_LRO_أساس_بولينج` | `azure.core.polling.base_polling.LROBasePolling` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_LRO_أساس_بولينج_حدّث_ستاتوس` | `azure.core.polling.base_polling.LROBasePolling.update_status` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_LRO_أساس_بولينج_ريكويست_ستاتوس` | `azure.core.polling.base_polling.LROBasePolling.request_status` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_LRO_أساس_بولينج_شغّل` | `azure.core.polling.base_polling.LROBasePolling.run` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_باد_ريسبونس` | `azure.core.polling.base_polling.BadResponse` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_باد_ستاتوس` | `azure.core.polling.base_polling.BadStatus` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج` | `azure.core.polling.base_polling.StatusCheckPolling` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج_جلب_بولينج_ورل` | `azure.core.polling.base_polling.StatusCheckPolling.get_polling_url` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج_جلب_ستاتوس` | `azure.core.polling.base_polling.StatusCheckPolling.get_status` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج_جلب_فينال_جلب_ورل` | `azure.core.polling.base_polling.StatusCheckPolling.get_final_get_url` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج_ضبط_ينيتيال_ستاتوس` | `azure.core.polling.base_polling.StatusCheckPolling.set_initial_status` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج_كان_بول` | `azure.core.polling.base_polling.StatusCheckPolling.can_poll` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج` | `azure.core.polling.base_polling.LocationPolling` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج_جلب_بولينج_ورل` | `azure.core.polling.base_polling.LocationPolling.get_polling_url` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج_جلب_ستاتوس` | `azure.core.polling.base_polling.LocationPolling.get_status` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج_جلب_فينال_جلب_ورل` | `azure.core.polling.base_polling.LocationPolling.get_final_get_url` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج_ضبط_ينيتيال_ستاتوس` | `azure.core.polling.base_polling.LocationPolling.set_initial_status` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج_كان_بول` | `azure.core.polling.base_polling.LocationPolling.can_poll` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون` | `azure.core.polling.base_polling.LongRunningOperation` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون_جلب_بولينج_ورل` | `azure.core.polling.base_polling.LongRunningOperation.get_polling_url` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون_جلب_ستاتوس` | `azure.core.polling.base_polling.LongRunningOperation.get_status` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون_جلب_فينال_جلب_ورل` | `azure.core.polling.base_polling.LongRunningOperation.get_final_get_url` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون_ضبط_ينيتيال_ستاتوس` | `azure.core.polling.base_polling.LongRunningOperation.set_initial_status` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون_كان_بول` | `azure.core.polling.base_polling.LongRunningOperation.can_poll` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج` | `azure.core.polling.base_polling.OperationResourcePolling` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج_جلب_بولينج_ورل` | `azure.core.polling.base_polling.OperationResourcePolling.get_polling_url` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج_جلب_ستاتوس` | `azure.core.polling.base_polling.OperationResourcePolling.get_status` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج_جلب_فينال_جلب_ورل` | `azure.core.polling.base_polling.OperationResourcePolling.get_final_get_url` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج_ضبط_ينيتيال_ستاتوس` | `azure.core.polling.base_polling.OperationResourcePolling.set_initial_status` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج_كان_بول` | `azure.core.polling.base_polling.OperationResourcePolling.can_poll` | دالة |
| `ازور_كور_بولينج_أساس_بولينج_وبيراتيون_فيليد` | `azure.core.polling.base_polling.OperationFailed` | دالة |
| `ازور_كور_بولينج_اسينك_أساس_بولينج_اسينك_LRO_أساس_بولينج` | `azure.core.polling.async_base_polling.AsyncLROBasePolling` | دالة |
| `ازور_كور_بولينج_اسينك_أساس_بولينج_اسينك_LRO_أساس_بولينج_حدّث_ستاتوس` | `azure.core.polling.async_base_polling.AsyncLROBasePolling.update_status` | دالة |
| `ازور_كور_بولينج_اسينك_أساس_بولينج_اسينك_LRO_أساس_بولينج_ريكويست_ستاتوس` | `azure.core.polling.async_base_polling.AsyncLROBasePolling.request_status` | دالة |
| `ازور_كور_بولينج_اسينك_أساس_بولينج_اسينك_LRO_أساس_بولينج_شغّل` | `azure.core.polling.async_base_polling.AsyncLROBasePolling.run` | دالة |
| `ازور_كور_بيبيلين_بيبيلين_ريسبونس` | `azure.core.pipeline.PipelineResponse` | دالة |
| `ازور_كور_بيبيلين_بيبيلين_ريكويست` | `azure.core.pipeline.PipelineRequest` | دالة |
| `ازور_كور_بيبيلين_بيبيلين_كونتيكست` | `azure.core.pipeline.PipelineContext` | دالة |
| `ازور_كور_بيبيلين_بيبيلين_كونتيكست_اسحب` | `azure.core.pipeline.PipelineContext.pop` | دالة |
| `ازور_كور_بيبيلين_بيبيلين_كونتيكست_امسح` | `azure.core.pipeline.PipelineContext.clear` | دالة |
| `ازور_كور_بيبيلين_بيبيلين_كونتيكست_حدّث` | `azure.core.pipeline.PipelineContext.update` | دالة |
| `ازور_كور_تراسينج_كومون_تشانج_كونتيكست` | `azure.core.tracing.common.change_context` | دالة |
| `ازور_كور_تراسينج_كومون_جلب_فونكتيون_اند_كلاس_اسم` | `azure.core.tracing.common.get_function_and_class_name` | دالة |
| `ازور_كور_تراسينج_كومون_ويث_كورينت_كونتيكست` | `azure.core.tracing.common.with_current_context` | دالة |
| `ازور_كور_تراسينج_مزخرف_اسينك_ديستريبوتيد_تراك_اسينك` | `azure.core.tracing.decorator_async.distributed_trace_async` | دالة |
| `ازور_كور_تراسينج_مزخرف_ديستريبوتيد_تراك` | `azure.core.tracing.decorator.distributed_trace` | دالة |
| `ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير` | `azure.core.tracing.opentelemetry.OpenTelemetryTracer` | دالة |
| `ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_بدء_اس_كورينت_سبان` | `azure.core.tracing.opentelemetry.OpenTelemetryTracer.start_as_current_span` | دالة |
| `ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_بدء_سبان` | `azure.core.tracing.opentelemetry.OpenTelemetryTracer.start_span` | دالة |
| `ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_جلب_تراك_كونتيكست` | `azure.core.tracing.opentelemetry.OpenTelemetryTracer.get_trace_context` | دالة |
| `ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_جلب_كورينت_سبان` | `azure.core.tracing.opentelemetry.OpenTelemetryTracer.get_current_span` | دالة |
| `ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_ضبط_سبان_خطأ_ستاتوس` | `azure.core.tracing.opentelemetry.OpenTelemetryTracer.set_span_error_status` | دالة |
| `ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_وس_سبان` | `azure.core.tracing.opentelemetry.OpenTelemetryTracer.use_span` | دالة |
| `ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_ويث_كورينت_كونتيكست` | `azure.core.tracing.opentelemetry.OpenTelemetryTracer.with_current_context` | دالة |
| `ازور_كور_سيتينجس_بريوريتيزيد_سيتينج` | `azure.core.settings.PrioritizedSetting` | دالة |
| `ازور_كور_سيتينجس_بريوريتيزيد_سيتينج_ضبط_قيمة` | `azure.core.settings.PrioritizedSetting.set_value` | دالة |
| `ازور_كور_سيتينجس_بريوريتيزيد_سيتينج_ونسيت_قيمة` | `azure.core.settings.PrioritizedSetting.unset_value` | دالة |
| `ازور_كور_سيتينجس_سيتينجس` | `azure.core.settings.Settings` | دالة |
| `ازور_كور_سيتينجس_سيتينجس_إعداد` | `azure.core.settings.Settings.config` | دالة |
| `ازور_كور_سيتينجس_كونفيرت_ازور_كلاود` | `azure.core.settings.convert_azure_cloud` | دالة |
| `ازور_كور_سيتينجس_كونفيرت_تراسينج_ينابليد` | `azure.core.settings.convert_tracing_enabled` | دالة |
| `ازور_كور_سيتينجس_كونفيرت_تسجيل` | `azure.core.settings.convert_logging` | دالة |
| `ازور_كور_سيتينجس_كونفيرت_منطقي` | `azure.core.settings.convert_bool` | دالة |
| `ازور_كور_سيرياليزاتيون_اتريبوت_قائمة` | `azure.core.serialization.attribute_list` | دالة |
| `ازور_كور_سيرياليزاتيون_ازور_JSON_ينكودير` | `azure.core.serialization.AzureJSONEncoder` | دالة |
| `ازور_كور_سيرياليزاتيون_ازور_JSON_ينكودير_افتراضي` | `azure.core.serialization.AzureJSONEncoder.default` | دالة |
| `ازور_كور_سيرياليزاتيون_اس_اتريبوت_قاموس` | `azure.core.serialization.as_attribute_dict` | دالة |
| `ازور_كور_سيرياليزاتيون_جلب_باكومبات_اتر_اسم` | `azure.core.serialization.get_backcompat_attr_name` | دالة |
| `ازور_كور_سيرياليزاتيون_نوع_هاندلير_ريجيستري` | `azure.core.serialization.TypeHandlerRegistry` | دالة |
| `ازور_كور_سيرياليزاتيون_نوع_هاندلير_ريجيستري_جلب_ديسيرياليزير` | `azure.core.serialization.TypeHandlerRegistry.get_deserializer` | دالة |
| `ازور_كور_سيرياليزاتيون_نوع_هاندلير_ريجيستري_جلب_سيرياليزير` | `azure.core.serialization.TypeHandlerRegistry.get_serializer` | دالة |
| `ازور_كور_سيرياليزاتيون_نوع_هاندلير_ريجيستري_ريجيستير_ديسيرياليزير` | `azure.core.serialization.TypeHandlerRegistry.register_deserializer` | دالة |
| `ازور_كور_سيرياليزاتيون_نوع_هاندلير_ريجيستري_ريجيستير_سيرياليزير` | `azure.core.serialization.TypeHandlerRegistry.register_serializer` | دالة |
| `ازور_كور_سيرياليزاتيون_هل_جينيراتيد_موديل` | `azure.core.serialization.is_generated_model` | دالة |
| `ازور_كور_كريدينتيالس_ازور_ساس_كريدينتيال` | `azure.core.credentials.AzureSasCredential` | دالة |
| `ازور_كور_كريدينتيالس_ازور_ساس_كريدينتيال_حدّث` | `azure.core.credentials.AzureSasCredential.update` | دالة |
| `ازور_كور_كريدينتيالس_ازور_مفتاح_كريدينتيال` | `azure.core.credentials.AzureKeyCredential` | دالة |
| `ازور_كور_كريدينتيالس_ازور_مفتاح_كريدينتيال_حدّث` | `azure.core.credentials.AzureKeyCredential.update` | دالة |
| `ازور_كور_كريدينتيالس_ازور_ناميد_مفتاح` | `azure.core.credentials.AzureNamedKey` | دالة |
| `ازور_كور_كريدينتيالس_ازور_ناميد_مفتاح_كريدينتيال` | `azure.core.credentials.AzureNamedKeyCredential` | دالة |
| `ازور_كور_كريدينتيالس_ازور_ناميد_مفتاح_كريدينتيال_حدّث` | `azure.core.credentials.AzureNamedKeyCredential.update` | دالة |
| `ازور_كور_كريدينتيالس_اسينك_اسينك_توكين_كريدينتيال` | `azure.core.credentials_async.AsyncTokenCredential` | دالة |
| `ازور_كور_كريدينتيالس_اسينك_اسينك_توكين_كريدينتيال_أغلق` | `azure.core.credentials_async.AsyncTokenCredential.close` | دالة |
| `ازور_كور_كريدينتيالس_اسينك_اسينك_توكين_كريدينتيال_جلب_توكين` | `azure.core.credentials_async.AsyncTokenCredential.get_token` | دالة |
| `ازور_كور_كريدينتيالس_اسينك_اسينك_سوبورتس_توكين_معلومات` | `azure.core.credentials_async.AsyncSupportsTokenInfo` | دالة |
| `ازور_كور_كريدينتيالس_اسينك_اسينك_سوبورتس_توكين_معلومات_أغلق` | `azure.core.credentials_async.AsyncSupportsTokenInfo.close` | دالة |
| `ازور_كور_كريدينتيالس_اسينك_اسينك_سوبورتس_توكين_معلومات_جلب_توكين_معلومات` | `azure.core.credentials_async.AsyncSupportsTokenInfo.get_token_info` | دالة |
| `ازور_كور_كريدينتيالس_اكسيس_توكين` | `azure.core.credentials.AccessToken` | دالة |
| `ازور_كور_كريدينتيالس_اكسيس_توكين_معلومات` | `azure.core.credentials.AccessTokenInfo` | دالة |
| `ازور_كور_كريدينتيالس_توكين_ريكويست_خيارات` | `azure.core.credentials.TokenRequestOptions` | دالة |
| `ازور_كور_كريدينتيالس_توكين_كريدينتيال` | `azure.core.credentials.TokenCredential` | دالة |
| `ازور_كور_كريدينتيالس_توكين_كريدينتيال_جلب_توكين` | `azure.core.credentials.TokenCredential.get_token` | دالة |
| `ازور_كور_كريدينتيالس_سوبورتس_توكين_معلومات` | `azure.core.credentials.SupportsTokenInfo` | دالة |
| `ازور_كور_كريدينتيالس_سوبورتس_توكين_معلومات_أغلق` | `azure.core.credentials.SupportsTokenInfo.close` | دالة |
| `ازور_كور_كريدينتيالس_سوبورتس_توكين_معلومات_جلب_توكين_معلومات` | `azure.core.credentials.SupportsTokenInfo.get_token_info` | دالة |
| `ازور_كور_كونفيجوراتيون_كونفيجوراتيون` | `azure.core.configuration.Configuration` | دالة |
| `ازور_كور_كونفيجوراتيون_كونيكتيون_كونفيجوراتيون` | `azure.core.configuration.ConnectionConfiguration` | دالة |
| `ازور_كور_ميساجينج_كلاود_يفينت` | `azure.core.messaging.CloudEvent` | دالة |
| `ازور_كور_ميساجينج_كلاود_يفينت_فروم_جسون` | `azure.core.messaging.CloudEvent.from_json` | دالة |
| `ازور_كور_ميساجينج_كلاود_يفينت_فروم_قاموس` | `azure.core.messaging.CloudEvent.from_dict` | دالة |
| `ازور_كور_يكسيبتيونس_O_بيانات_V_4_خطأ` | `azure.core.exceptions.ODataV4Error` | دالة |
| `ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات` | `azure.core.exceptions.ODataV4Format` | دالة |
| `ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_ميساج_ديتيلس` | `azure.core.exceptions.ODataV4Format.message_details` | دالة |
| `ازور_كور_يكسيبتيونس_ازور_خطأ` | `azure.core.exceptions.AzureError` | دالة |
| `ازور_كور_يكسيبتيونس_ازور_خطأ_ريس_ويث_تراسيباك` | `azure.core.exceptions.AzureError.raise_with_traceback` | دالة |
| `ازور_كور_يكسيبتيونس_تدفق_كلوسيد_خطأ` | `azure.core.exceptions.StreamClosedError` | دالة |
| `ازور_كور_يكسيبتيونس_تدفق_كونسوميد_خطأ` | `azure.core.exceptions.StreamConsumedError` | دالة |
| `ازور_كور_يكسيبتيونس_تو_كثير_ريديريكتس_خطأ` | `azure.core.exceptions.TooManyRedirectsError` | دالة |
| `ازور_كور_يكسيبتيونس_خطأ_طبّق` | `azure.core.exceptions.ErrorMap` | دالة |
| `ازور_كور_يكسيبتيونس_خطأ_طبّق_جلب` | `azure.core.exceptions.ErrorMap.get` | دالة |
| `ازور_كور_يكسيبتيونس_ديسيرياليزاتيون_خطأ` | `azure.core.exceptions.DeserializationError` | دالة |
| `ازور_كور_يكسيبتيونس_ديكود_خطأ` | `azure.core.exceptions.DecodeError` | دالة |
| `ازور_كور_يكسيبتيونس_ريس_ويث_تراسيباك` | `azure.core.exceptions.raise_with_traceback` | دالة |
| `ازور_كور_يكسيبتيونس_ريساورك_موديفيد_خطأ` | `azure.core.exceptions.ResourceModifiedError` | دالة |
| `ازور_كور_يكسيبتيونس_ريساورك_نوت_فاوند_خطأ` | `azure.core.exceptions.ResourceNotFoundError` | دالة |
| `ازور_كور_يكسيبتيونس_ريساورك_نوت_موديفيد_خطأ` | `azure.core.exceptions.ResourceNotModifiedError` | دالة |
| `ازور_كور_يكسيبتيونس_ريساورك_يكسيستس_خطأ` | `azure.core.exceptions.ResourceExistsError` | دالة |
| `ازور_كور_يكسيبتيونس_ريسبونس_نوت_اقرأ_خطأ` | `azure.core.exceptions.ResponseNotReadError` | دالة |
| `ازور_كور_يكسيبتيونس_سيرفيك_ريسبونس_خطأ` | `azure.core.exceptions.ServiceResponseError` | دالة |
| `ازور_كور_يكسيبتيونس_سيرفيك_ريسبونس_مهلة_خطأ` | `azure.core.exceptions.ServiceResponseTimeoutError` | دالة |
| `ازور_كور_يكسيبتيونس_سيرفيك_ريكويست_خطأ` | `azure.core.exceptions.ServiceRequestError` | دالة |
| `ازور_كور_يكسيبتيونس_سيرفيك_ريكويست_مهلة_خطأ` | `azure.core.exceptions.ServiceRequestTimeoutError` | دالة |
| `ازور_كور_يكسيبتيونس_سيرياليزاتيون_خطأ` | `azure.core.exceptions.SerializationError` | دالة |
| `ازور_كور_يكسيبتيونس_طبّق_خطأ` | `azure.core.exceptions.map_error` | دالة |
| `ازور_كور_يكسيبتيونس_كلينت_اوثينتيكاتيون_خطأ` | `azure.core.exceptions.ClientAuthenticationError` | دالة |
| `ازور_كور_يكسيبتيونس_هتب_ريسبونس_خطأ` | `azure.core.exceptions.HttpResponseError` | دالة |
| `ازور_كور_يكسيبتيونس_ينكومبليت_اقرأ_خطأ` | `azure.core.exceptions.IncompleteReadError` | دالة |
| `ازور_كور_ينسترومينتاتيون_جلب_تراسير` | `azure.core.instrumentation.get_tracer` | دالة |
| `ازور_كور_بيبيلين_TYPE_تشيكينج` | `azure.core.pipeline.TYPE_CHECKING` | ثابت |
| `ازور_كور_تراسينج_مزخرف_TYPE_تشيكينج` | `azure.core.tracing.decorator.TYPE_CHECKING` | ثابت |
| `ازور_كور_تراسينج_مزخرف_اسينك_TYPE_تشيكينج` | `azure.core.tracing.decorator_async.TYPE_CHECKING` | ثابت |
| `ازور_كور_تراسينج_وبينتيليميتري_TYPE_تشيكينج` | `azure.core.tracing.opentelemetry.TYPE_CHECKING` | ثابت |
| `ازور_كور_تراسينج_وبينتيليميتري_فيرسيون` | `azure.core.tracing.opentelemetry.VERSION` | ثابت |
| `ازور_كور_سيتينجس_TYPE_تشيكينج` | `azure.core.settings.TYPE_CHECKING` | ثابت |
| `ازور_كور_فيرسيون` | `azure.core.VERSION` | ثابت |
| `ازور_كور_كريدينتيالس_اسينك_TYPE_تشيكينج` | `azure.core.credentials_async.TYPE_CHECKING` | ثابت |
| `ازور_كور_كونفيجوراتيون_TYPE_تشيكينج` | `azure.core.configuration.TYPE_CHECKING` | ثابت |
| `ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_CODE_LABEL` | `azure.core.exceptions.ODataV4Format.CODE_LABEL` | ثابت |
| `ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_تارجيت_LABEL` | `azure.core.exceptions.ODataV4Format.TARGET_LABEL` | ثابت |
| `ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_ديتيلس_LABEL` | `azure.core.exceptions.ODataV4Format.DETAILS_LABEL` | ثابت |
| `ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_ميساج_LABEL` | `azure.core.exceptions.ODataV4Format.MESSAGE_LABEL` | ثابت |
| `ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_ينيريرور_LABEL` | `azure.core.exceptions.ODataV4Format.INNERERROR_LABEL` | ثابت |
| `ازور_كور_يكسيبتيونس_TYPE_تشيكينج` | `azure.core.exceptions.TYPE_CHECKING` | ثابت |
| `ازور_كور_ينسترومينتاتيون_TYPE_تشيكينج` | `azure.core.instrumentation.TYPE_CHECKING` | ثابت |
