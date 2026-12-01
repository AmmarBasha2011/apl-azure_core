"""مولّد تلقائياً — مكتبة azure_core لـ APL.

أساسيات Azure.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية azure.core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AZURE_CORE_FUNCS = {
    "ازور_كور_اسينك_باجينج_اسينك_باج_مكرر": "azure.core.async_paging.AsyncPageIterator",
    "ازور_كور_اسينك_باجينج_اسينك_عنصر_باجيد": "azure.core.async_paging.AsyncItemPaged",
    "ازور_كور_اسينك_باجينج_اسينك_عنصر_باجيد_حسب_باج": "azure.core.async_paging.AsyncItemPaged.by_page",
    "ازور_كور_اسينك_باجينج_اسينك_قائمة": "azure.core.async_paging.AsyncList",
    "ازور_كور_باجينج_باج_مكرر": "azure.core.paging.PageIterator",
    "ازور_كور_باجينج_باج_مكرر_التالي": "azure.core.paging.PageIterator.next",
    "ازور_كور_باجينج_عنصر_باجيد": "azure.core.paging.ItemPaged",
    "ازور_كور_باجينج_عنصر_باجيد_التالي": "azure.core.paging.ItemPaged.next",
    "ازور_كور_باجينج_عنصر_باجيد_حسب_باج": "azure.core.paging.ItemPaged.by_page",
    "ازور_كور_بولينج_أساس_بولينج_LRO_أساس_بولينج": "azure.core.polling.base_polling.LROBasePolling",
    "ازور_كور_بولينج_أساس_بولينج_LRO_أساس_بولينج_حدّث_ستاتوس": "azure.core.polling.base_polling.LROBasePolling.update_status",
    "ازور_كور_بولينج_أساس_بولينج_LRO_أساس_بولينج_ريكويست_ستاتوس": "azure.core.polling.base_polling.LROBasePolling.request_status",
    "ازور_كور_بولينج_أساس_بولينج_LRO_أساس_بولينج_شغّل": "azure.core.polling.base_polling.LROBasePolling.run",
    "ازور_كور_بولينج_أساس_بولينج_باد_ريسبونس": "azure.core.polling.base_polling.BadResponse",
    "ازور_كور_بولينج_أساس_بولينج_باد_ستاتوس": "azure.core.polling.base_polling.BadStatus",
    "ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج": "azure.core.polling.base_polling.StatusCheckPolling",
    "ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج_جلب_بولينج_ورل": "azure.core.polling.base_polling.StatusCheckPolling.get_polling_url",
    "ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج_جلب_ستاتوس": "azure.core.polling.base_polling.StatusCheckPolling.get_status",
    "ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج_جلب_فينال_جلب_ورل": "azure.core.polling.base_polling.StatusCheckPolling.get_final_get_url",
    "ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج_ضبط_ينيتيال_ستاتوس": "azure.core.polling.base_polling.StatusCheckPolling.set_initial_status",
    "ازور_كور_بولينج_أساس_بولينج_ستاتوس_تشيك_بولينج_كان_بول": "azure.core.polling.base_polling.StatusCheckPolling.can_poll",
    "ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج": "azure.core.polling.base_polling.LocationPolling",
    "ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج_جلب_بولينج_ورل": "azure.core.polling.base_polling.LocationPolling.get_polling_url",
    "ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج_جلب_ستاتوس": "azure.core.polling.base_polling.LocationPolling.get_status",
    "ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج_جلب_فينال_جلب_ورل": "azure.core.polling.base_polling.LocationPolling.get_final_get_url",
    "ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج_ضبط_ينيتيال_ستاتوس": "azure.core.polling.base_polling.LocationPolling.set_initial_status",
    "ازور_كور_بولينج_أساس_بولينج_لوكاتيون_بولينج_كان_بول": "azure.core.polling.base_polling.LocationPolling.can_poll",
    "ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون": "azure.core.polling.base_polling.LongRunningOperation",
    "ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون_جلب_بولينج_ورل": "azure.core.polling.base_polling.LongRunningOperation.get_polling_url",
    "ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون_جلب_ستاتوس": "azure.core.polling.base_polling.LongRunningOperation.get_status",
    "ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون_جلب_فينال_جلب_ورل": "azure.core.polling.base_polling.LongRunningOperation.get_final_get_url",
    "ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون_ضبط_ينيتيال_ستاتوس": "azure.core.polling.base_polling.LongRunningOperation.set_initial_status",
    "ازور_كور_بولينج_أساس_بولينج_لونج_رونينج_وبيراتيون_كان_بول": "azure.core.polling.base_polling.LongRunningOperation.can_poll",
    "ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج": "azure.core.polling.base_polling.OperationResourcePolling",
    "ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج_جلب_بولينج_ورل": "azure.core.polling.base_polling.OperationResourcePolling.get_polling_url",
    "ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج_جلب_ستاتوس": "azure.core.polling.base_polling.OperationResourcePolling.get_status",
    "ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج_جلب_فينال_جلب_ورل": "azure.core.polling.base_polling.OperationResourcePolling.get_final_get_url",
    "ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج_ضبط_ينيتيال_ستاتوس": "azure.core.polling.base_polling.OperationResourcePolling.set_initial_status",
    "ازور_كور_بولينج_أساس_بولينج_وبيراتيون_ريساورك_بولينج_كان_بول": "azure.core.polling.base_polling.OperationResourcePolling.can_poll",
    "ازور_كور_بولينج_أساس_بولينج_وبيراتيون_فيليد": "azure.core.polling.base_polling.OperationFailed",
    "ازور_كور_بولينج_اسينك_أساس_بولينج_اسينك_LRO_أساس_بولينج": "azure.core.polling.async_base_polling.AsyncLROBasePolling",
    "ازور_كور_بولينج_اسينك_أساس_بولينج_اسينك_LRO_أساس_بولينج_حدّث_ستاتوس": "azure.core.polling.async_base_polling.AsyncLROBasePolling.update_status",
    "ازور_كور_بولينج_اسينك_أساس_بولينج_اسينك_LRO_أساس_بولينج_ريكويست_ستاتوس": "azure.core.polling.async_base_polling.AsyncLROBasePolling.request_status",
    "ازور_كور_بولينج_اسينك_أساس_بولينج_اسينك_LRO_أساس_بولينج_شغّل": "azure.core.polling.async_base_polling.AsyncLROBasePolling.run",
    "ازور_كور_بيبيلين_بيبيلين_ريسبونس": "azure.core.pipeline.PipelineResponse",
    "ازور_كور_بيبيلين_بيبيلين_ريكويست": "azure.core.pipeline.PipelineRequest",
    "ازور_كور_بيبيلين_بيبيلين_كونتيكست": "azure.core.pipeline.PipelineContext",
    "ازور_كور_بيبيلين_بيبيلين_كونتيكست_اسحب": "azure.core.pipeline.PipelineContext.pop",
    "ازور_كور_بيبيلين_بيبيلين_كونتيكست_امسح": "azure.core.pipeline.PipelineContext.clear",
    "ازور_كور_بيبيلين_بيبيلين_كونتيكست_حدّث": "azure.core.pipeline.PipelineContext.update",
    "ازور_كور_تراسينج_كومون_تشانج_كونتيكست": "azure.core.tracing.common.change_context",
    "ازور_كور_تراسينج_كومون_جلب_فونكتيون_اند_كلاس_اسم": "azure.core.tracing.common.get_function_and_class_name",
    "ازور_كور_تراسينج_كومون_ويث_كورينت_كونتيكست": "azure.core.tracing.common.with_current_context",
    "ازور_كور_تراسينج_مزخرف_اسينك_ديستريبوتيد_تراك_اسينك": "azure.core.tracing.decorator_async.distributed_trace_async",
    "ازور_كور_تراسينج_مزخرف_ديستريبوتيد_تراك": "azure.core.tracing.decorator.distributed_trace",
    "ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير": "azure.core.tracing.opentelemetry.OpenTelemetryTracer",
    "ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_بدء_اس_كورينت_سبان": "azure.core.tracing.opentelemetry.OpenTelemetryTracer.start_as_current_span",
    "ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_بدء_سبان": "azure.core.tracing.opentelemetry.OpenTelemetryTracer.start_span",
    "ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_جلب_تراك_كونتيكست": "azure.core.tracing.opentelemetry.OpenTelemetryTracer.get_trace_context",
    "ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_جلب_كورينت_سبان": "azure.core.tracing.opentelemetry.OpenTelemetryTracer.get_current_span",
    "ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_ضبط_سبان_خطأ_ستاتوس": "azure.core.tracing.opentelemetry.OpenTelemetryTracer.set_span_error_status",
    "ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_وس_سبان": "azure.core.tracing.opentelemetry.OpenTelemetryTracer.use_span",
    "ازور_كور_تراسينج_وبينتيليميتري_افتح_تيليميتري_تراسير_ويث_كورينت_كونتيكست": "azure.core.tracing.opentelemetry.OpenTelemetryTracer.with_current_context",
    "ازور_كور_سيتينجس_بريوريتيزيد_سيتينج": "azure.core.settings.PrioritizedSetting",
    "ازور_كور_سيتينجس_بريوريتيزيد_سيتينج_ضبط_قيمة": "azure.core.settings.PrioritizedSetting.set_value",
    "ازور_كور_سيتينجس_بريوريتيزيد_سيتينج_ونسيت_قيمة": "azure.core.settings.PrioritizedSetting.unset_value",
    "ازور_كور_سيتينجس_سيتينجس": "azure.core.settings.Settings",
    "ازور_كور_سيتينجس_سيتينجس_إعداد": "azure.core.settings.Settings.config",
    "ازور_كور_سيتينجس_كونفيرت_ازور_كلاود": "azure.core.settings.convert_azure_cloud",
    "ازور_كور_سيتينجس_كونفيرت_تراسينج_ينابليد": "azure.core.settings.convert_tracing_enabled",
    "ازور_كور_سيتينجس_كونفيرت_تسجيل": "azure.core.settings.convert_logging",
    "ازور_كور_سيتينجس_كونفيرت_منطقي": "azure.core.settings.convert_bool",
    "ازور_كور_سيرياليزاتيون_اتريبوت_قائمة": "azure.core.serialization.attribute_list",
    "ازور_كور_سيرياليزاتيون_ازور_JSON_ينكودير": "azure.core.serialization.AzureJSONEncoder",
    "ازور_كور_سيرياليزاتيون_ازور_JSON_ينكودير_افتراضي": "azure.core.serialization.AzureJSONEncoder.default",
    "ازور_كور_سيرياليزاتيون_اس_اتريبوت_قاموس": "azure.core.serialization.as_attribute_dict",
    "ازور_كور_سيرياليزاتيون_جلب_باكومبات_اتر_اسم": "azure.core.serialization.get_backcompat_attr_name",
    "ازور_كور_سيرياليزاتيون_نوع_هاندلير_ريجيستري": "azure.core.serialization.TypeHandlerRegistry",
    "ازور_كور_سيرياليزاتيون_نوع_هاندلير_ريجيستري_جلب_ديسيرياليزير": "azure.core.serialization.TypeHandlerRegistry.get_deserializer",
    "ازور_كور_سيرياليزاتيون_نوع_هاندلير_ريجيستري_جلب_سيرياليزير": "azure.core.serialization.TypeHandlerRegistry.get_serializer",
    "ازور_كور_سيرياليزاتيون_نوع_هاندلير_ريجيستري_ريجيستير_ديسيرياليزير": "azure.core.serialization.TypeHandlerRegistry.register_deserializer",
    "ازور_كور_سيرياليزاتيون_نوع_هاندلير_ريجيستري_ريجيستير_سيرياليزير": "azure.core.serialization.TypeHandlerRegistry.register_serializer",
    "ازور_كور_سيرياليزاتيون_هل_جينيراتيد_موديل": "azure.core.serialization.is_generated_model",
    "ازور_كور_كريدينتيالس_ازور_ساس_كريدينتيال": "azure.core.credentials.AzureSasCredential",
    "ازور_كور_كريدينتيالس_ازور_ساس_كريدينتيال_حدّث": "azure.core.credentials.AzureSasCredential.update",
    "ازور_كور_كريدينتيالس_ازور_مفتاح_كريدينتيال": "azure.core.credentials.AzureKeyCredential",
    "ازور_كور_كريدينتيالس_ازور_مفتاح_كريدينتيال_حدّث": "azure.core.credentials.AzureKeyCredential.update",
    "ازور_كور_كريدينتيالس_ازور_ناميد_مفتاح": "azure.core.credentials.AzureNamedKey",
    "ازور_كور_كريدينتيالس_ازور_ناميد_مفتاح_كريدينتيال": "azure.core.credentials.AzureNamedKeyCredential",
    "ازور_كور_كريدينتيالس_ازور_ناميد_مفتاح_كريدينتيال_حدّث": "azure.core.credentials.AzureNamedKeyCredential.update",
    "ازور_كور_كريدينتيالس_اسينك_اسينك_توكين_كريدينتيال": "azure.core.credentials_async.AsyncTokenCredential",
    "ازور_كور_كريدينتيالس_اسينك_اسينك_توكين_كريدينتيال_أغلق": "azure.core.credentials_async.AsyncTokenCredential.close",
    "ازور_كور_كريدينتيالس_اسينك_اسينك_توكين_كريدينتيال_جلب_توكين": "azure.core.credentials_async.AsyncTokenCredential.get_token",
    "ازور_كور_كريدينتيالس_اسينك_اسينك_سوبورتس_توكين_معلومات": "azure.core.credentials_async.AsyncSupportsTokenInfo",
    "ازور_كور_كريدينتيالس_اسينك_اسينك_سوبورتس_توكين_معلومات_أغلق": "azure.core.credentials_async.AsyncSupportsTokenInfo.close",
    "ازور_كور_كريدينتيالس_اسينك_اسينك_سوبورتس_توكين_معلومات_جلب_توكين_معلومات": "azure.core.credentials_async.AsyncSupportsTokenInfo.get_token_info",
    "ازور_كور_كريدينتيالس_اكسيس_توكين": "azure.core.credentials.AccessToken",
    "ازور_كور_كريدينتيالس_اكسيس_توكين_معلومات": "azure.core.credentials.AccessTokenInfo",
    "ازور_كور_كريدينتيالس_توكين_ريكويست_خيارات": "azure.core.credentials.TokenRequestOptions",
    "ازور_كور_كريدينتيالس_توكين_كريدينتيال": "azure.core.credentials.TokenCredential",
    "ازور_كور_كريدينتيالس_توكين_كريدينتيال_جلب_توكين": "azure.core.credentials.TokenCredential.get_token",
    "ازور_كور_كريدينتيالس_سوبورتس_توكين_معلومات": "azure.core.credentials.SupportsTokenInfo",
    "ازور_كور_كريدينتيالس_سوبورتس_توكين_معلومات_أغلق": "azure.core.credentials.SupportsTokenInfo.close",
    "ازور_كور_كريدينتيالس_سوبورتس_توكين_معلومات_جلب_توكين_معلومات": "azure.core.credentials.SupportsTokenInfo.get_token_info",
    "ازور_كور_كونفيجوراتيون_كونفيجوراتيون": "azure.core.configuration.Configuration",
    "ازور_كور_كونفيجوراتيون_كونيكتيون_كونفيجوراتيون": "azure.core.configuration.ConnectionConfiguration",
    "ازور_كور_ميساجينج_كلاود_يفينت": "azure.core.messaging.CloudEvent",
    "ازور_كور_ميساجينج_كلاود_يفينت_فروم_جسون": "azure.core.messaging.CloudEvent.from_json",
    "ازور_كور_ميساجينج_كلاود_يفينت_فروم_قاموس": "azure.core.messaging.CloudEvent.from_dict",
    "ازور_كور_يكسيبتيونس_O_بيانات_V_4_خطأ": "azure.core.exceptions.ODataV4Error",
    "ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات": "azure.core.exceptions.ODataV4Format",
    "ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_ميساج_ديتيلس": "azure.core.exceptions.ODataV4Format.message_details",
    "ازور_كور_يكسيبتيونس_ازور_خطأ": "azure.core.exceptions.AzureError",
    "ازور_كور_يكسيبتيونس_ازور_خطأ_ريس_ويث_تراسيباك": "azure.core.exceptions.AzureError.raise_with_traceback",
    "ازور_كور_يكسيبتيونس_تدفق_كلوسيد_خطأ": "azure.core.exceptions.StreamClosedError",
    "ازور_كور_يكسيبتيونس_تدفق_كونسوميد_خطأ": "azure.core.exceptions.StreamConsumedError",
    "ازور_كور_يكسيبتيونس_تو_كثير_ريديريكتس_خطأ": "azure.core.exceptions.TooManyRedirectsError",
    "ازور_كور_يكسيبتيونس_خطأ_طبّق": "azure.core.exceptions.ErrorMap",
    "ازور_كور_يكسيبتيونس_خطأ_طبّق_جلب": "azure.core.exceptions.ErrorMap.get",
    "ازور_كور_يكسيبتيونس_ديسيرياليزاتيون_خطأ": "azure.core.exceptions.DeserializationError",
    "ازور_كور_يكسيبتيونس_ديكود_خطأ": "azure.core.exceptions.DecodeError",
    "ازور_كور_يكسيبتيونس_ريس_ويث_تراسيباك": "azure.core.exceptions.raise_with_traceback",
    "ازور_كور_يكسيبتيونس_ريساورك_موديفيد_خطأ": "azure.core.exceptions.ResourceModifiedError",
    "ازور_كور_يكسيبتيونس_ريساورك_نوت_فاوند_خطأ": "azure.core.exceptions.ResourceNotFoundError",
    "ازور_كور_يكسيبتيونس_ريساورك_نوت_موديفيد_خطأ": "azure.core.exceptions.ResourceNotModifiedError",
    "ازور_كور_يكسيبتيونس_ريساورك_يكسيستس_خطأ": "azure.core.exceptions.ResourceExistsError",
    "ازور_كور_يكسيبتيونس_ريسبونس_نوت_اقرأ_خطأ": "azure.core.exceptions.ResponseNotReadError",
    "ازور_كور_يكسيبتيونس_سيرفيك_ريسبونس_خطأ": "azure.core.exceptions.ServiceResponseError",
    "ازور_كور_يكسيبتيونس_سيرفيك_ريسبونس_مهلة_خطأ": "azure.core.exceptions.ServiceResponseTimeoutError",
    "ازور_كور_يكسيبتيونس_سيرفيك_ريكويست_خطأ": "azure.core.exceptions.ServiceRequestError",
    "ازور_كور_يكسيبتيونس_سيرفيك_ريكويست_مهلة_خطأ": "azure.core.exceptions.ServiceRequestTimeoutError",
    "ازور_كور_يكسيبتيونس_سيرياليزاتيون_خطأ": "azure.core.exceptions.SerializationError",
    "ازور_كور_يكسيبتيونس_طبّق_خطأ": "azure.core.exceptions.map_error",
    "ازور_كور_يكسيبتيونس_كلينت_اوثينتيكاتيون_خطأ": "azure.core.exceptions.ClientAuthenticationError",
    "ازور_كور_يكسيبتيونس_هتب_ريسبونس_خطأ": "azure.core.exceptions.HttpResponseError",
    "ازور_كور_يكسيبتيونس_ينكومبليت_اقرأ_خطأ": "azure.core.exceptions.IncompleteReadError",
    "ازور_كور_ينسترومينتاتيون_جلب_تراسير": "azure.core.instrumentation.get_tracer",
}

AZURE_CORE_CONSTS = {
    "ازور_كور_بيبيلين_TYPE_تشيكينج": "azure.core.pipeline.TYPE_CHECKING",
    "ازور_كور_تراسينج_مزخرف_TYPE_تشيكينج": "azure.core.tracing.decorator.TYPE_CHECKING",
    "ازور_كور_تراسينج_مزخرف_اسينك_TYPE_تشيكينج": "azure.core.tracing.decorator_async.TYPE_CHECKING",
    "ازور_كور_تراسينج_وبينتيليميتري_TYPE_تشيكينج": "azure.core.tracing.opentelemetry.TYPE_CHECKING",
    "ازور_كور_تراسينج_وبينتيليميتري_فيرسيون": "azure.core.tracing.opentelemetry.VERSION",
    "ازور_كور_سيتينجس_TYPE_تشيكينج": "azure.core.settings.TYPE_CHECKING",
    "ازور_كور_فيرسيون": "azure.core.VERSION",
    "ازور_كور_كريدينتيالس_اسينك_TYPE_تشيكينج": "azure.core.credentials_async.TYPE_CHECKING",
    "ازور_كور_كونفيجوراتيون_TYPE_تشيكينج": "azure.core.configuration.TYPE_CHECKING",
    "ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_CODE_LABEL": "azure.core.exceptions.ODataV4Format.CODE_LABEL",
    "ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_تارجيت_LABEL": "azure.core.exceptions.ODataV4Format.TARGET_LABEL",
    "ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_ديتيلس_LABEL": "azure.core.exceptions.ODataV4Format.DETAILS_LABEL",
    "ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_ميساج_LABEL": "azure.core.exceptions.ODataV4Format.MESSAGE_LABEL",
    "ازور_كور_يكسيبتيونس_O_بيانات_V_4_فورمات_ينيريرور_LABEL": "azure.core.exceptions.ODataV4Format.INNERERROR_LABEL",
    "ازور_كور_يكسيبتيونس_TYPE_تشيكينج": "azure.core.exceptions.TYPE_CHECKING",
    "ازور_كور_ينسترومينتاتيون_TYPE_تشيكينج": "azure.core.instrumentation.TYPE_CHECKING",
}

IMPORT_MODULES = ['azure.core', 'azure.core.async_paging', 'azure.core.configuration', 'azure.core.credentials', 'azure.core.credentials_async', 'azure.core.exceptions', 'azure.core.instrumentation', 'azure.core.messaging', 'azure.core.paging', 'azure.core.pipeline', 'azure.core.polling.async_base_polling', 'azure.core.polling.base_polling', 'azure.core.serialization', 'azure.core.settings', 'azure.core.tracing.common', 'azure.core.tracing.decorator', 'azure.core.tracing.decorator_async', 'azure.core.tracing.opentelemetry']
IMPORT_CHECK = r"(?<![\w.])(?:azure.core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AZURE_CORE_HELP = [
    "# azure_core - أساسيات Azure",
]

_AZURE_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _azure_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AZURE_CORE_CONSTS:
        return AZURE_CORE_CONSTS[word]
    if word in AZURE_CORE_FUNCS:
        return AZURE_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AZURE_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AZURE_CORE_TOKEN.sub(_azure_core_replace, text)
