"""مولّد تلقائياً — مكتبة python_swiftclient لـ APL.

مكتبة swiftclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية swiftclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_SWIFTCLIENT_FUNCS = {
    "سويفتكلينت_اوثف_1_اكسيس_معلومات_V_1": "swiftclient.authv1.AccessInfoV1",
    "سويفتكلينت_اوثف_1_اكسيس_معلومات_V_1_جلب_حالة": "swiftclient.authv1.AccessInfoV1.get_state",
    "سويفتكلينت_اوثف_1_اكسيس_معلومات_V_1_فروم_حالة": "swiftclient.authv1.AccessInfoV1.from_state",
    "سويفتكلينت_اوثف_1_اكسيس_معلومات_V_1_ويل_انتهاء_سون": "swiftclient.authv1.AccessInfoV1.will_expire_soon",
    "سويفتكلينت_اوثف_1_باسورد_بلوجين": "swiftclient.authv1.PasswordPlugin",
    "سويفتكلينت_اوثف_1_باسورد_بلوجين_جلب_اوث_حالة": "swiftclient.authv1.PasswordPlugin.get_auth_state",
    "سويفتكلينت_اوثف_1_باسورد_بلوجين_جلب_اوث_ريف": "swiftclient.authv1.PasswordPlugin.get_auth_ref",
    "سويفتكلينت_اوثف_1_باسورد_بلوجين_جلب_ديسكوفيري": "swiftclient.authv1.PasswordPlugin.get_discovery",
    "سويفتكلينت_اوثف_1_باسورد_بلوجين_جلب_ذاكرة_مؤقتة_يد_يليمينتس": "swiftclient.authv1.PasswordPlugin.get_cache_id_elements",
    "سويفتكلينت_اوثف_1_باسورد_بلوجين_جلب_سب_اوث_ورل": "swiftclient.authv1.PasswordPlugin.get_sp_auth_url",
    "سويفتكلينت_اوثف_1_باسورد_بلوجين_جلب_سب_ورل": "swiftclient.authv1.PasswordPlugin.get_sp_url",
    "سويفتكلينت_اوثف_1_باسورد_بلوجين_جلب_يندبوينت": "swiftclient.authv1.PasswordPlugin.get_endpoint",
    "سويفتكلينت_اوثف_1_باسورد_بلوجين_ضبط_اوث_حالة": "swiftclient.authv1.PasswordPlugin.set_auth_state",
    "سويفتكلينت_اوثف_1_باسورد_لودير": "swiftclient.authv1.PasswordLoader",
    "سويفتكلينت_اوثف_1_باسورد_لودير_جلب_خيارات": "swiftclient.authv1.PasswordLoader.get_options",
    "سويفتكلينت_اوثف_1_سيرفيك_كاتالوج_V_1": "swiftclient.authv1.ServiceCatalogV1",
    "سويفتكلينت_اوثف_1_سيرفيك_كاتالوج_V_1_ورل_فور": "swiftclient.authv1.ServiceCatalogV1.url_for",
    "سويفتكلينت_اوثف_1_سيرفيك_كاتالوج_V_1_يندبوينت_بيانات_فور": "swiftclient.authv1.ServiceCatalogV1.endpoint_data_for",
    "سويفتكلينت_ريكويستس_كومبات_سويفت_كلينت_بريباريد_ريكويست": "swiftclient.requests_compat.SwiftClientPreparedRequest",
    "سويفتكلينت_ريكويستس_كومبات_سويفت_كلينت_بريباريد_ريكويست_بريبار_هيديرس": "swiftclient.requests_compat.SwiftClientPreparedRequest.prepare_headers",
    "سويفتكلينت_ريكويستس_كومبات_سويفت_كلينت_ريكويستس_سيسيون": "swiftclient.requests_compat.SwiftClientRequestsSession",
    "سويفتكلينت_ريكويستس_كومبات_سويفت_كلينت_ريكويستس_سيسيون_بريبار_ريكويست": "swiftclient.requests_compat.SwiftClientRequestsSession.prepare_request",
    "سويفتكلينت_سيرفيك_بروسيس_خيارات": "swiftclient.service.process_options",
    "سويفتكلينت_سيرفيك_جلب_فروم_كويوي": "swiftclient.service.get_from_queue",
    "سويفتكلينت_سيرفيك_جلب_فوتور_نتيجة": "swiftclient.service.get_future_result",
    "سويفتكلينت_سيرفيك_جلب_كون": "swiftclient.service.get_conn",
    "سويفتكلينت_سيرفيك_ريسولتس_مكرر": "swiftclient.service.ResultsIterator",
    "سويفتكلينت_سيرفيك_سويفت_احذف_وبجيكت": "swiftclient.service.SwiftDeleteObject",
    "سويفتكلينت_سيرفيك_سويفت_انسخ_وبجيكت": "swiftclient.service.SwiftCopyObject",
    "سويفتكلينت_سيرفيك_سويفت_بوست_وبجيكت": "swiftclient.service.SwiftPostObject",
    "سويفتكلينت_سيرفيك_سويفت_خطأ": "swiftclient.service.SwiftError",
    "سويفتكلينت_سيرفيك_سويفت_سيرفيك": "swiftclient.service.SwiftService",
    "سويفتكلينت_سيرفيك_سويفت_سيرفيك_احذف": "swiftclient.service.SwiftService.delete",
    "سويفتكلينت_سيرفيك_سويفت_سيرفيك_انسخ": "swiftclient.service.SwiftService.copy",
    "سويفتكلينت_سيرفيك_سويفت_سيرفيك_بوست": "swiftclient.service.SwiftService.post",
    "سويفتكلينت_سيرفيك_سويفت_سيرفيك_حالة": "swiftclient.service.SwiftService.stat",
    "سويفتكلينت_سيرفيك_سويفت_سيرفيك_دونلود": "swiftclient.service.SwiftService.download",
    "سويفتكلينت_سيرفيك_سويفت_سيرفيك_قائمة": "swiftclient.service.SwiftService.list",
    "سويفتكلينت_سيرفيك_سويفت_سيرفيك_كابابيليتيس": "swiftclient.service.SwiftService.capabilities",
    "سويفتكلينت_سيرفيك_سويفت_سيرفيك_وبلود": "swiftclient.service.SwiftService.upload",
    "سويفتكلينت_سيرفيك_سويفت_وبلود_وبجيكت": "swiftclient.service.SwiftUploadObject",
    "سويفتكلينت_سيرفيك_قسّم_هيديرس": "swiftclient.service.split_headers",
    "سويفتكلينت_سيرفيك_مكديرس": "swiftclient.service.mkdirs",
    "سويفتكلينت_سيرفيك_ينتيروبتابل_اس_كومبليتيد": "swiftclient.service.interruptable_as_completed",
    "سويفتكلينت_شيل_أضف_افتراضي_ارجس": "swiftclient.shell.add_default_args",
    "سويفتكلينت_شيل_بارس_ارجس": "swiftclient.shell.parse_args",
    "سويفتكلينت_شيل_برومبت_فور_باسورد": "swiftclient.shell.prompt_for_password",
    "سويفتكلينت_شيل_ست_احذف": "swiftclient.shell.st_delete",
    "سويفتكلينت_شيل_ست_انسخ": "swiftclient.shell.st_copy",
    "سويفتكلينت_شيل_ست_اوث": "swiftclient.shell.st_auth",
    "سويفتكلينت_شيل_ست_باش_كومبليتيون": "swiftclient.shell.st_bash_completion",
    "سويفتكلينت_شيل_ست_بوست": "swiftclient.shell.st_post",
    "سويفتكلينت_شيل_ست_تيمبورل": "swiftclient.shell.st_tempurl",
    "سويفتكلينت_شيل_ست_حالة": "swiftclient.shell.st_stat",
    "سويفتكلينت_شيل_ست_دونلود": "swiftclient.shell.st_download",
    "سويفتكلينت_شيل_ست_قائمة": "swiftclient.shell.st_list",
    "سويفتكلينت_شيل_ست_كابابيليتيس": "swiftclient.shell.st_capabilities",
    "سويفتكلينت_شيل_ست_وبلود": "swiftclient.shell.st_upload",
    "سويفتكلينت_شيل_مين": "swiftclient.shell.main",
    "سويفتكلينت_شيل_هيلب_فورماتير": "swiftclient.shell.HelpFormatter",
    "سويفتكلينت_شيل_يميديات_يكسيت": "swiftclient.shell.immediate_exit",
    "سويفتكلينت_كلينت_HTTP_كونيكتيون": "swiftclient.client.HTTPConnection",
    "سويفتكلينت_كلينت_HTTP_كونيكتيون_أغلق": "swiftclient.client.HTTPConnection.close",
    "سويفتكلينت_كلينت_HTTP_كونيكتيون_بوتريكويست": "swiftclient.client.HTTPConnection.putrequest",
    "سويفتكلينت_كلينت_HTTP_كونيكتيون_جيتريسبونس": "swiftclient.client.HTTPConnection.getresponse",
    "سويفتكلينت_كلينت_HTTP_كونيكتيون_ريكويست": "swiftclient.client.HTTPConnection.request",
    "سويفتكلينت_كلينت_احذف_كونتينير": "swiftclient.client.delete_container",
    "سويفتكلينت_كلينت_احذف_وبجيكت": "swiftclient.client.delete_object",
    "سويفتكلينت_كلينت_انسخ_وبجيكت": "swiftclient.client.copy_object",
    "سويفتكلينت_كلينت_بارس_هيدير_نص": "swiftclient.client.parse_header_string",
    "سويفتكلينت_كلينت_بوت_كونتينير": "swiftclient.client.put_container",
    "سويفتكلينت_كلينت_بوت_وبجيكت": "swiftclient.client.put_object",
    "سويفتكلينت_كلينت_بوست_اكاونت": "swiftclient.client.post_account",
    "سويفتكلينت_كلينت_بوست_كونتينير": "swiftclient.client.post_container",
    "سويفتكلينت_كلينت_بوست_وبجيكت": "swiftclient.client.post_object",
    "سويفتكلينت_كلينت_جلب_اكاونت": "swiftclient.client.get_account",
    "سويفتكلينت_كلينت_جلب_اوث": "swiftclient.client.get_auth",
    "سويفتكلينت_كلينت_جلب_اوث_1_0": "swiftclient.client.get_auth_1_0",
    "سويفتكلينت_كلينت_جلب_اوث_كيستون": "swiftclient.client.get_auth_keystone",
    "سويفتكلينت_كلينت_جلب_كابابيليتيس": "swiftclient.client.get_capabilities",
    "سويفتكلينت_كلينت_جلب_كونتينير": "swiftclient.client.get_container",
    "سويفتكلينت_كلينت_جلب_كيستونيكلينت_2_0": "swiftclient.client.get_keystoneclient_2_0",
    "سويفتكلينت_كلينت_جلب_وبجيكت": "swiftclient.client.get_object",
    "سويفتكلينت_كلينت_رأس_اكاونت": "swiftclient.client.head_account",
    "سويفتكلينت_كلينت_رأس_كونتينير": "swiftclient.client.head_container",
    "سويفتكلينت_كلينت_رأس_وبجيكت": "swiftclient.client.head_object",
    "سويفتكلينت_كلينت_ريسب_هيدير_قاموس": "swiftclient.client.resp_header_dict",
    "سويفتكلينت_كلينت_ساف_قيمة": "swiftclient.client.safe_value",
    "سويفتكلينت_كلينت_ستور_ريسبونس": "swiftclient.client.store_response",
    "سويفتكلينت_كلينت_سكروب_هيديرس": "swiftclient.client.scrub_headers",
    "سويفتكلينت_كلينت_كونيكتيون": "swiftclient.client.Connection",
    "سويفتكلينت_كلينت_كونيكتيون_أغلق": "swiftclient.client.Connection.close",
    "سويفتكلينت_كلينت_كونيكتيون_احذف_كونتينير": "swiftclient.client.Connection.delete_container",
    "سويفتكلينت_كلينت_كونيكتيون_احذف_وبجيكت": "swiftclient.client.Connection.delete_object",
    "سويفتكلينت_كلينت_كونيكتيون_انسخ_وبجيكت": "swiftclient.client.Connection.copy_object",
    "سويفتكلينت_كلينت_كونيكتيون_بوت_كونتينير": "swiftclient.client.Connection.put_container",
    "سويفتكلينت_كلينت_كونيكتيون_بوت_وبجيكت": "swiftclient.client.Connection.put_object",
    "سويفتكلينت_كلينت_كونيكتيون_بوست_اكاونت": "swiftclient.client.Connection.post_account",
    "سويفتكلينت_كلينت_كونيكتيون_بوست_كونتينير": "swiftclient.client.Connection.post_container",
    "سويفتكلينت_كلينت_كونيكتيون_بوست_وبجيكت": "swiftclient.client.Connection.post_object",
    "سويفتكلينت_كلينت_كونيكتيون_جلب_اكاونت": "swiftclient.client.Connection.get_account",
    "سويفتكلينت_كلينت_كونيكتيون_جلب_اوث": "swiftclient.client.Connection.get_auth",
    "سويفتكلينت_كلينت_كونيكتيون_جلب_سيرفيك_اوث": "swiftclient.client.Connection.get_service_auth",
    "سويفتكلينت_كلينت_كونيكتيون_جلب_كابابيليتيس": "swiftclient.client.Connection.get_capabilities",
    "سويفتكلينت_كلينت_كونيكتيون_جلب_كونتينير": "swiftclient.client.Connection.get_container",
    "سويفتكلينت_كلينت_كونيكتيون_جلب_وبجيكت": "swiftclient.client.Connection.get_object",
    "سويفتكلينت_كلينت_كونيكتيون_رأس_اكاونت": "swiftclient.client.Connection.head_account",
    "سويفتكلينت_كلينت_كونيكتيون_رأس_كونتينير": "swiftclient.client.Connection.head_container",
    "سويفتكلينت_كلينت_كونيكتيون_رأس_وبجيكت": "swiftclient.client.Connection.head_object",
    "سويفتكلينت_كلينت_كونيكتيون_هتب_كونيكتيون": "swiftclient.client.Connection.http_connection",
    "سويفتكلينت_كلينت_لوير_مفتاح_كاس_ينسينسيتيف_قاموس": "swiftclient.client.LowerKeyCaseInsensitiveDict",
    "سويفتكلينت_كلينت_هتب_سجل": "swiftclient.client.http_log",
    "سويفتكلينت_كلينت_هتب_كونيكتيون": "swiftclient.client.http_connection",
    "سويفتكلينت_كلينت_ينكود_ميتا_هيديرس": "swiftclient.client.encode_meta_headers",
    "سويفتكلينت_كلينت_ينكود_وتف_8": "swiftclient.client.encode_utf8",
    "سويفتكلينت_كوماند_هيلبيرس_برينت_اكاونت_إحصاءات": "swiftclient.command_helpers.print_account_stats",
    "سويفتكلينت_كوماند_هيلبيرس_برينت_كونتينير_إحصاءات": "swiftclient.command_helpers.print_container_stats",
    "سويفتكلينت_كوماند_هيلبيرس_برينت_وبجيكت_إحصاءات": "swiftclient.command_helpers.print_object_stats",
    "سويفتكلينت_كوماند_هيلبيرس_حالة_اكاونت": "swiftclient.command_helpers.stat_account",
    "سويفتكلينت_كوماند_هيلبيرس_حالة_كونتينير": "swiftclient.command_helpers.stat_container",
    "سويفتكلينت_كوماند_هيلبيرس_حالة_وبجيكت": "swiftclient.command_helpers.stat_object",
    "سويفتكلينت_كوماند_هيلبيرس_هيديرس_إلى_عناصر": "swiftclient.command_helpers.headers_to_items",
    "سويفتكلينت_مولتيثريدينج_اوتبوت_ماناجير": "swiftclient.multithreading.OutputManager",
    "سويفتكلينت_مولتيثريدينج_اوتبوت_ماناجير_برينت_راو": "swiftclient.multithreading.OutputManager.print_raw",
    "سويفتكلينت_مولتيثريدينج_اوتبوت_ماناجير_برينت_عناصر": "swiftclient.multithreading.OutputManager.print_items",
    "سويفتكلينت_مولتيثريدينج_اوتبوت_ماناجير_برينت_مسج": "swiftclient.multithreading.OutputManager.print_msg",
    "سويفتكلينت_مولتيثريدينج_اوتبوت_ماناجير_جلب_خطأ_عدد": "swiftclient.multithreading.OutputManager.get_error_count",
    "سويفتكلينت_مولتيثريدينج_اوتبوت_ماناجير_خطأ": "swiftclient.multithreading.OutputManager.error",
    "سويفتكلينت_مولتيثريدينج_اوتبوت_ماناجير_خطأ_ويث_تكسن_يد": "swiftclient.multithreading.OutputManager.error_with_txn_id",
    "سويفتكلينت_مولتيثريدينج_اوتبوت_ماناجير_وارنينج": "swiftclient.multithreading.OutputManager.warning",
    "سويفتكلينت_مولتيثريدينج_كونيكتيون_ثريد_بول_يكسيكوتور": "swiftclient.multithreading.ConnectionThreadPoolExecutor",
    "سويفتكلينت_مولتيثريدينج_كونيكتيون_ثريد_بول_يكسيكوتور_سوبميت": "swiftclient.multithreading.ConnectionThreadPoolExecutor.submit",
    "سويفتكلينت_مولتيثريدينج_مولتي_ثريدينج_ماناجير": "swiftclient.multithreading.MultiThreadingManager",
    "سويفتكلينت_وتيلس_JSO_نابل_يتيرابل": "swiftclient.utils.JSONableIterable",
    "سويفتكلينت_وتيلس_إعداد_صحيح_قيمة": "swiftclient.utils.config_true_value",
    "سويفتكلينت_وتيلس_بارس_ابي_ريسبونس": "swiftclient.utils.parse_api_response",
    "سويفتكلينت_وتيلس_بارس_تيميستامب": "swiftclient.utils.parse_timestamp",
    "سويفتكلينت_وتيلس_بارس_مهلة": "swiftclient.utils.parse_timeout",
    "سويفتكلينت_وتيلس_برت_بايتات": "swiftclient.utils.prt_bytes",
    "سويفتكلينت_وتيلس_تكرار_غلاف": "swiftclient.utils.iter_wrapper",
    "سويفتكلينت_وتيلس_جلب_بودي": "swiftclient.utils.get_body",
    "سويفتكلينت_وتيلس_جينيرات_تيمب_ورل": "swiftclient.utils.generate_temp_url",
    "سويفتكلينت_وتيلس_ريبورت_تراسيباك": "swiftclient.utils.report_traceback",
    "سويفتكلينت_وتيلس_ريدابل_إلى_يتيرابل": "swiftclient.utils.ReadableToIterable",
    "سويفتكلينت_وتيلس_ريدابل_إلى_يتيرابل_التالي": "swiftclient.utils.ReadableToIterable.next",
    "سويفتكلينت_وتيلس_ريدابل_إلى_يتيرابل_جلب_مد_5_مجموع": "swiftclient.utils.ReadableToIterable.get_md5sum",
    "سويفتكلينت_وتيلس_طول_غلاف": "swiftclient.utils.LengthWrapper",
    "سويفتكلينت_وتيلس_طول_غلاف_اقرأ": "swiftclient.utils.LengthWrapper.read",
    "سويفتكلينت_وتيلس_طول_غلاف_جلب_مد_5_مجموع": "swiftclient.utils.LengthWrapper.get_md5sum",
    "سويفتكلينت_وتيلس_قسّم_ريكويست_هيديرس": "swiftclient.utils.split_request_headers",
    "سويفتكلينت_وتيلس_ن_جراوبس": "swiftclient.utils.n_groups",
    "سويفتكلينت_وتيلس_ن_عند_ا_وقت": "swiftclient.utils.n_at_a_time",
    "سويفتكلينت_وتيلس_نوب_MD_5": "swiftclient.utils.NoopMD5",
    "سويفتكلينت_وتيلس_نوب_MD_5_حدّث": "swiftclient.utils.NoopMD5.update",
    "سويفتكلينت_وتيلس_نوب_MD_5_هيكسديجيست": "swiftclient.utils.NoopMD5.hexdigest",
    "سويفتكلينت_وتيلس_نورماليز_مانيفيست_مسار": "swiftclient.utils.normalize_manifest_path",
    "سويفتكلينت_يكسيبتيونس_كلينت_استثناء": "swiftclient.exceptions.ClientException",
    "سويفتكلينت_يكسيبتيونس_كلينت_استثناء_فروم_ريسبونس": "swiftclient.exceptions.ClientException.from_response",
}

PYTHON_SWIFTCLIENT_CONSTS = {
    "سويفتكلينت_سيرفيك_DISK_بوفير": "swiftclient.service.DISK_BUFFER",
    "سويفتكلينت_سيرفيك_EMPTY_ETAG": "swiftclient.service.EMPTY_ETAG",
    "سويفتكلينت_سيرفيك_بوليسي": "swiftclient.service.POLICY",
    "سويفتكلينت_سيرفيك_يكسيست": "swiftclient.service.EEXIST",
    "سويفتكلينت_سيرفيك_ينوينت": "swiftclient.service.ENOENT",
    "سويفتكلينت_شيل_باسينام": "swiftclient.shell.BASENAME",
    "سويفتكلينت_كوماند_هيلبيرس_PER_بوليسي_QUOTA_هيدير_بريفيكس": "swiftclient.command_helpers.PER_POLICY_QUOTA_HEADER_PREFIX",
    "سويفتكلينت_كوماند_هيلبيرس_بوليسي_هيدير_بريفيكس": "swiftclient.command_helpers.POLICY_HEADER_PREFIX",
    "سويفتكلينت_مولتيثريدينج_اوتبوت_ماناجير_افتراضي_وفسيت": "swiftclient.multithreading.OutputManager.DEFAULT_OFFSET",
    "سويفتكلينت_وتيلس_EMPTY_ETAG": "swiftclient.utils.EMPTY_ETAG",
    "سويفتكلينت_وتيلس_SHORT_ينتهي_يسو8601_فورمات": "swiftclient.utils.SHORT_EXPIRES_ISO8601_FORMAT",
    "سويفتكلينت_وتيلس_TIME_يرمسج": "swiftclient.utils.TIME_ERRMSG",
    "سويفتكلينت_وتيلس_ينتهي_يسو8601_فورمات": "swiftclient.utils.EXPIRES_ISO8601_FORMAT",
}

IMPORT_MODULES = ['swiftclient', 'swiftclient.authv1', 'swiftclient.client', 'swiftclient.command_helpers', 'swiftclient.exceptions', 'swiftclient.multithreading', 'swiftclient.requests_compat', 'swiftclient.service', 'swiftclient.shell', 'swiftclient.utils']
IMPORT_CHECK = r"(?<![\w.])(?:swiftclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_SWIFTCLIENT_HELP = [
    "# python_swiftclient - مكتبة swiftclient للغة APL",
]

_PYTHON_SWIFTCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_swiftclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_SWIFTCLIENT_CONSTS:
        return PYTHON_SWIFTCLIENT_CONSTS[word]
    if word in PYTHON_SWIFTCLIENT_FUNCS:
        return PYTHON_SWIFTCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_SWIFTCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_SWIFTCLIENT_TOKEN.sub(_python_swiftclient_replace, text)
