# مكتبة dfcode_remote للغة APL

مكتبة dfcode_remote للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dfcode_remote`.

## التثبيت

```
عمار مكتبة تحميل dfcode_remote
```

أو من داخل مشروعك:

```apl
استورد dfcode_remote
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dfcode_remote`، فلازم تكون متسطبة:

```
pip install dfcode-remote
```

## الكلمات اللي بتضيفها

**95 عنصراً عربياً** (الدوال: 77، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_دفكود_كلينت_أنواع_SSE_يفينت` | `dfcode_remote.dfcode_client.types.SSEEvent` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_SSE_يفينت_فروم_قاموس` | `dfcode_remote.dfcode_client.types.SSEEvent.from_dict` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_اكتيف_سيسيون_معلومات` | `dfcode_remote.dfcode_client.types.ActiveSessionInfo` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_اكتيف_سيسيون_معلومات_فروم_قاموس` | `dfcode_remote.dfcode_client.types.ActiveSessionInfo.from_dict` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_بيرميسيون_ريكويست` | `dfcode_remote.dfcode_client.types.PermissionRequest` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_بيرميسيون_ريكويست_فروم_قاموس` | `dfcode_remote.dfcode_client.types.PermissionRequest.from_dict` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_جزء_معلومات` | `dfcode_remote.dfcode_client.types.PartInfo` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_جزء_معلومات_فروم_قاموس` | `dfcode_remote.dfcode_client.types.PartInfo.from_dict` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_سيسيون_ستاتوس` | `dfcode_remote.dfcode_client.types.SessionStatus` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_سيسيون_ستاتوس_فروم_قاموس` | `dfcode_remote.dfcode_client.types.SessionStatus.from_dict` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_سيسيون_معلومات` | `dfcode_remote.dfcode_client.types.SessionInfo` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_سيسيون_معلومات_فروم_قاموس` | `dfcode_remote.dfcode_client.types.SessionInfo.from_dict` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_كويستيون_ريكويست` | `dfcode_remote.dfcode_client.types.QuestionRequest` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_كويستيون_ريكويست_فروم_قاموس` | `dfcode_remote.dfcode_client.types.QuestionRequest.from_dict` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_ميساج_معلومات` | `dfcode_remote.dfcode_client.types.MessageInfo` | دالة |
| `مكتبة_دفكود_كلينت_أنواع_ميساج_معلومات_فروم_قاموس` | `dfcode_remote.dfcode_client.types.MessageInfo.from_dict` | دالة |
| `مكتبة_دفكود_كلينت_س_س_تدفق` | `dfcode_remote.dfcode_client.sse.sse_stream` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_API_خطأ` | `dfcode_remote.dfcode_client.client.DfcodeAPIError` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت` | `dfcode_remote.dfcode_client.client.DfcodeClient` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_أغلق` | `dfcode_remote.dfcode_client.client.DfcodeClient.close` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_إنشاء_سيسيون` | `dfcode_remote.dfcode_client.client.DfcodeClient.create_session` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_ابورت` | `dfcode_remote.dfcode_client.client.DfcodeClient.abort` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_احذف_سيسيون` | `dfcode_remote.dfcode_client.client.DfcodeClient.delete_session` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_برومبت_اسينك` | `dfcode_remote.dfcode_client.client.DfcodeClient.prompt_async` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_برومبت_اسينك_ين_بروجيكت` | `dfcode_remote.dfcode_client.client.DfcodeClient.prompt_async_in_project` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_برومبت_اكتيف_اسينك` | `dfcode_remote.dfcode_client.client.DfcodeClient.prompt_active_async` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_جلب_اكتيف_سيسيون` | `dfcode_remote.dfcode_client.client.DfcodeClient.get_active_session` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_جلب_ستاتوس` | `dfcode_remote.dfcode_client.client.DfcodeClient.get_status` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_جلب_سيسيون` | `dfcode_remote.dfcode_client.client.DfcodeClient.get_session` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_جلب_ميساجيس` | `dfcode_remote.dfcode_client.client.DfcodeClient.get_messages` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_ريبلي_بيرميسيون` | `dfcode_remote.dfcode_client.client.DfcodeClient.reply_permission` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_ريبلي_كويستيون` | `dfcode_remote.dfcode_client.client.DfcodeClient.reply_question` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_ريجيكت_كويستيون` | `dfcode_remote.dfcode_client.client.DfcodeClient.reject_question` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_قائمة_اكتيف_سيسيونس` | `dfcode_remote.dfcode_client.client.DfcodeClient.list_active_sessions` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_قائمة_بيرميسيونس` | `dfcode_remote.dfcode_client.client.DfcodeClient.list_permissions` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_قائمة_سيسيونس` | `dfcode_remote.dfcode_client.client.DfcodeClient.list_sessions` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_قائمة_كويستيونس` | `dfcode_remote.dfcode_client.client.DfcodeClient.list_questions` | دالة |
| `مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_هيلث` | `dfcode_remote.dfcode_client.client.DfcodeClient.health` | دالة |
| `مكتبة_كلي_مين` | `dfcode_remote.cli.main` | دالة |
| `مكتبة_لارك_كلينت_بوت_بدء_بوت_اسينك` | `dfcode_remote.lark_client.bot.start_bot_async` | دالة |
| `مكتبة_لارك_كلينت_كارد_بويلدير_بويلد_انسويريد_كارد` | `dfcode_remote.lark_client.card_builder.build_answered_card` | دالة |
| `مكتبة_لارك_كلينت_كارد_بويلدير_بويلد_ستريمينج_كارد` | `dfcode_remote.lark_client.card_builder.build_streaming_card` | دالة |
| `مكتبة_لارك_كلينت_كارد_بويلدير_بويلد_فروزين_كارد` | `dfcode_remote.lark_client.card_builder.build_frozen_card` | دالة |
| `مكتبة_لارك_كلينت_كارد_بويلدير_بويلد_كوماند_ريسبونس_كارد` | `dfcode_remote.lark_client.card_builder.build_command_response_card` | دالة |
| `مكتبة_لارك_كلينت_كارد_بويلدير_بويلد_مينو_كارد` | `dfcode_remote.lark_client.card_builder.build_menu_card` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك` | `dfcode_remote.lark_client.card_service.CardService` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_أغلق` | `dfcode_remote.lark_client.card_service.CardService.close` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_إنشاء_كارد` | `dfcode_remote.lark_client.card_service.CardService.create_card` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_باتش_ميساج_كارد` | `dfcode_remote.lark_client.card_service.CardService.patch_message_card` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_حدّث_كارد` | `dfcode_remote.lark_client.card_service.CardService.update_card` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_خطأ` | `dfcode_remote.lark_client.card_service.CardServiceError` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_سيند_كارد` | `dfcode_remote.lark_client.card_service.CardService.send_card` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_سيند_كارد_ديريكت` | `dfcode_remote.lark_client.card_service.CardService.send_card_direct` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_سيند_نص` | `dfcode_remote.lark_client.card_service.CardService.send_text` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_سيند_ورجينت` | `dfcode_remote.lark_client.card_service.CardService.send_urgent` | دالة |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_كانسيل_ورجينت` | `dfcode_remote.lark_client.card_service.CardService.cancel_urgent` | دالة |
| `مكتبة_لارك_كلينت_هاندلير_هاندلير` | `dfcode_remote.lark_client.handler.Handler` | دالة |
| `مكتبة_لارك_كلينت_هاندلير_هاندلير_هاندل_كارد_اكتيون` | `dfcode_remote.lark_client.handler.Handler.handle_card_action` | دالة |
| `مكتبة_لارك_كلينت_هاندلير_هاندلير_هاندل_ميساج` | `dfcode_remote.lark_client.handler.Handler.handle_message` | دالة |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_تشات_حالة` | `dfcode_remote.lark_client.event_listener.ChatState` | دالة |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_تشات_حالة_امسح_ديرتي` | `dfcode_remote.lark_client.event_listener.ChatState.clear_dirty` | دالة |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_تشات_حالة_كونتينت_بلوك_عدد` | `dfcode_remote.lark_client.event_listener.ChatState.content_block_count` | دالة |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_تشات_حالة_مارك_ديرتي` | `dfcode_remote.lark_client.event_listener.ChatState.mark_dirty` | دالة |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_تشات_حالة_وبسيرت_جزء` | `dfcode_remote.lark_client.event_listener.ChatState.upsert_part` | دالة |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_يفينت_ليستينير` | `dfcode_remote.lark_client.event_listener.EventListener` | دالة |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_يفينت_ليستينير_شغّل` | `dfcode_remote.lark_client.event_listener.EventListener.run` | دالة |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_يفينت_ليستينير_فريز_ينتيراكتيون_كارد` | `dfcode_remote.lark_client.event_listener.EventListener.freeze_interaction_card` | دالة |
| `مكتبة_وتيلس_إعداد_إعداد` | `dfcode_remote.utils.config.Config` | دالة |
| `مكتبة_وتيلس_إعداد_إعداد_حمّل` | `dfcode_remote.utils.config.Config.load` | دالة |
| `مكتبة_وتيلس_بيرسيستينك_بيرسيستينك` | `dfcode_remote.utils.persistence.Persistence` | دالة |
| `مكتبة_وتيلس_بيرسيستينك_بيرسيستينك_احذف_بيندينج` | `dfcode_remote.utils.persistence.Persistence.remove_binding` | دالة |
| `مكتبة_وتيلس_بيرسيستينك_بيرسيستينك_جلب_بيندينج` | `dfcode_remote.utils.persistence.Persistence.get_binding` | دالة |
| `مكتبة_وتيلس_بيرسيستينك_بيرسيستينك_ضبط_بيندينج` | `dfcode_remote.utils.persistence.Persistence.set_binding` | دالة |
| `مكتبة_وتيلس_بيرسيستينك_بيرسيستينك_قائمة_بيندينجس` | `dfcode_remote.utils.persistence.Persistence.list_bindings` | دالة |
| `مكتبة_وتيلس_ماركدون_ترونكات_اوتبوت` | `dfcode_remote.utils.markdown.truncate_output` | دالة |
| `مكتبة_وتيلس_ماركدون_فورمات_تول_اوتبوت` | `dfcode_remote.utils.markdown.format_tool_output` | دالة |
| `مكتبة_وتيلس_ماركدون_ماركدون_إلى_لارك` | `dfcode_remote.utils.markdown.markdown_to_lark` | دالة |
| `مكتبة_دفكود_كلينت_س_MAX_باكوف` | `dfcode_remote.dfcode_client.sse._MAX_BACKOFF` | ثابت |
| `مكتبة_دفكود_كلينت_س_هيرتبيت_مهلة` | `dfcode_remote.dfcode_client.sse._HEARTBEAT_TIMEOUT` | ثابت |
| `مكتبة_دفكود_كلينت_س_ينيتيال_باكوف` | `dfcode_remote.dfcode_client.sse._INITIAL_BACKOFF` | ثابت |
| `مكتبة_لارك_كلينت_كارد_بويلدير_MAX_CARD_بلوكس` | `dfcode_remote.lark_client.card_builder.MAX_CARD_BLOCKS` | ثابت |
| `مكتبة_لارك_كلينت_كارد_بويلدير_اكتيون_TYPE_ABORT` | `dfcode_remote.lark_client.card_builder.ACTION_TYPE_ABORT` | ثابت |
| `مكتبة_لارك_كلينت_كارد_بويلدير_اكتيون_TYPE_MENU` | `dfcode_remote.lark_client.card_builder.ACTION_TYPE_MENU` | ثابت |
| `مكتبة_لارك_كلينت_كارد_بويلدير_اكتيون_TYPE_بيرميسيون` | `dfcode_remote.lark_client.card_builder.ACTION_TYPE_PERMISSION` | ثابت |
| `مكتبة_لارك_كلينت_كارد_بويلدير_اكتيون_TYPE_كويستيون` | `dfcode_remote.lark_client.card_builder.ACTION_TYPE_QUESTION` | ثابت |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_TOKEN_مارجين` | `dfcode_remote.lark_client.card_service._TOKEN_MARGIN` | ثابت |
| `مكتبة_لارك_كلينت_كارد_سيرفيك_فيشو_BASE` | `dfcode_remote.lark_client.card_service._FEISHU_BASE` | ثابت |
| `مكتبة_لارك_كلينت_هاندلير_TYPE_تشيكينج` | `dfcode_remote.lark_client.handler.TYPE_CHECKING` | ثابت |
| `مكتبة_لارك_كلينت_هاندلير_اكتيون_TYPE_ABORT` | `dfcode_remote.lark_client.handler.ACTION_TYPE_ABORT` | ثابت |
| `مكتبة_لارك_كلينت_هاندلير_اكتيون_TYPE_بيرميسيون` | `dfcode_remote.lark_client.handler.ACTION_TYPE_PERMISSION` | ثابت |
| `مكتبة_لارك_كلينت_هاندلير_اكتيون_TYPE_كويستيون` | `dfcode_remote.lark_client.handler.ACTION_TYPE_QUESTION` | ثابت |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_MAX_CARD_بلوكس` | `dfcode_remote.lark_client.event_listener.MAX_CARD_BLOCKS` | ثابت |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_ديباونك_SECS` | `dfcode_remote.lark_client.event_listener._DEBOUNCE_SECS` | ثابت |
| `مكتبة_لارك_كلينت_يفينت_ليستينير_ديريكت_MIN_ينتيرفال_SECS` | `dfcode_remote.lark_client.event_listener._DIRECT_MIN_INTERVAL_SECS` | ثابت |
| `مكتبة_وتيلس_ماركدون_MAX_CARD_CHARS` | `dfcode_remote.utils.markdown._MAX_CARD_CHARS` | ثابت |
