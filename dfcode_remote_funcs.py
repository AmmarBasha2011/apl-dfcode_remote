"""مولّد تلقائياً — مكتبة dfcode_remote لـ APL.

مكتبة dfcode_remote للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dfcode_remote، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DFCODE_REMOTE_FUNCS = {
    "مكتبة_دفكود_كلينت_أنواع_SSE_يفينت": "dfcode_remote.dfcode_client.types.SSEEvent",
    "مكتبة_دفكود_كلينت_أنواع_SSE_يفينت_فروم_قاموس": "dfcode_remote.dfcode_client.types.SSEEvent.from_dict",
    "مكتبة_دفكود_كلينت_أنواع_اكتيف_سيسيون_معلومات": "dfcode_remote.dfcode_client.types.ActiveSessionInfo",
    "مكتبة_دفكود_كلينت_أنواع_اكتيف_سيسيون_معلومات_فروم_قاموس": "dfcode_remote.dfcode_client.types.ActiveSessionInfo.from_dict",
    "مكتبة_دفكود_كلينت_أنواع_بيرميسيون_ريكويست": "dfcode_remote.dfcode_client.types.PermissionRequest",
    "مكتبة_دفكود_كلينت_أنواع_بيرميسيون_ريكويست_فروم_قاموس": "dfcode_remote.dfcode_client.types.PermissionRequest.from_dict",
    "مكتبة_دفكود_كلينت_أنواع_جزء_معلومات": "dfcode_remote.dfcode_client.types.PartInfo",
    "مكتبة_دفكود_كلينت_أنواع_جزء_معلومات_فروم_قاموس": "dfcode_remote.dfcode_client.types.PartInfo.from_dict",
    "مكتبة_دفكود_كلينت_أنواع_سيسيون_ستاتوس": "dfcode_remote.dfcode_client.types.SessionStatus",
    "مكتبة_دفكود_كلينت_أنواع_سيسيون_ستاتوس_فروم_قاموس": "dfcode_remote.dfcode_client.types.SessionStatus.from_dict",
    "مكتبة_دفكود_كلينت_أنواع_سيسيون_معلومات": "dfcode_remote.dfcode_client.types.SessionInfo",
    "مكتبة_دفكود_كلينت_أنواع_سيسيون_معلومات_فروم_قاموس": "dfcode_remote.dfcode_client.types.SessionInfo.from_dict",
    "مكتبة_دفكود_كلينت_أنواع_كويستيون_ريكويست": "dfcode_remote.dfcode_client.types.QuestionRequest",
    "مكتبة_دفكود_كلينت_أنواع_كويستيون_ريكويست_فروم_قاموس": "dfcode_remote.dfcode_client.types.QuestionRequest.from_dict",
    "مكتبة_دفكود_كلينت_أنواع_ميساج_معلومات": "dfcode_remote.dfcode_client.types.MessageInfo",
    "مكتبة_دفكود_كلينت_أنواع_ميساج_معلومات_فروم_قاموس": "dfcode_remote.dfcode_client.types.MessageInfo.from_dict",
    "مكتبة_دفكود_كلينت_س_س_تدفق": "dfcode_remote.dfcode_client.sse.sse_stream",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_API_خطأ": "dfcode_remote.dfcode_client.client.DfcodeAPIError",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت": "dfcode_remote.dfcode_client.client.DfcodeClient",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_أغلق": "dfcode_remote.dfcode_client.client.DfcodeClient.close",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_إنشاء_سيسيون": "dfcode_remote.dfcode_client.client.DfcodeClient.create_session",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_ابورت": "dfcode_remote.dfcode_client.client.DfcodeClient.abort",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_احذف_سيسيون": "dfcode_remote.dfcode_client.client.DfcodeClient.delete_session",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_برومبت_اسينك": "dfcode_remote.dfcode_client.client.DfcodeClient.prompt_async",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_برومبت_اسينك_ين_بروجيكت": "dfcode_remote.dfcode_client.client.DfcodeClient.prompt_async_in_project",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_برومبت_اكتيف_اسينك": "dfcode_remote.dfcode_client.client.DfcodeClient.prompt_active_async",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_جلب_اكتيف_سيسيون": "dfcode_remote.dfcode_client.client.DfcodeClient.get_active_session",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_جلب_ستاتوس": "dfcode_remote.dfcode_client.client.DfcodeClient.get_status",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_جلب_سيسيون": "dfcode_remote.dfcode_client.client.DfcodeClient.get_session",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_جلب_ميساجيس": "dfcode_remote.dfcode_client.client.DfcodeClient.get_messages",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_ريبلي_بيرميسيون": "dfcode_remote.dfcode_client.client.DfcodeClient.reply_permission",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_ريبلي_كويستيون": "dfcode_remote.dfcode_client.client.DfcodeClient.reply_question",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_ريجيكت_كويستيون": "dfcode_remote.dfcode_client.client.DfcodeClient.reject_question",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_قائمة_اكتيف_سيسيونس": "dfcode_remote.dfcode_client.client.DfcodeClient.list_active_sessions",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_قائمة_بيرميسيونس": "dfcode_remote.dfcode_client.client.DfcodeClient.list_permissions",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_قائمة_سيسيونس": "dfcode_remote.dfcode_client.client.DfcodeClient.list_sessions",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_قائمة_كويستيونس": "dfcode_remote.dfcode_client.client.DfcodeClient.list_questions",
    "مكتبة_دفكود_كلينت_كلينت_دفكود_كلينت_هيلث": "dfcode_remote.dfcode_client.client.DfcodeClient.health",
    "مكتبة_كلي_مين": "dfcode_remote.cli.main",
    "مكتبة_لارك_كلينت_بوت_بدء_بوت_اسينك": "dfcode_remote.lark_client.bot.start_bot_async",
    "مكتبة_لارك_كلينت_كارد_بويلدير_بويلد_انسويريد_كارد": "dfcode_remote.lark_client.card_builder.build_answered_card",
    "مكتبة_لارك_كلينت_كارد_بويلدير_بويلد_ستريمينج_كارد": "dfcode_remote.lark_client.card_builder.build_streaming_card",
    "مكتبة_لارك_كلينت_كارد_بويلدير_بويلد_فروزين_كارد": "dfcode_remote.lark_client.card_builder.build_frozen_card",
    "مكتبة_لارك_كلينت_كارد_بويلدير_بويلد_كوماند_ريسبونس_كارد": "dfcode_remote.lark_client.card_builder.build_command_response_card",
    "مكتبة_لارك_كلينت_كارد_بويلدير_بويلد_مينو_كارد": "dfcode_remote.lark_client.card_builder.build_menu_card",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك": "dfcode_remote.lark_client.card_service.CardService",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_أغلق": "dfcode_remote.lark_client.card_service.CardService.close",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_إنشاء_كارد": "dfcode_remote.lark_client.card_service.CardService.create_card",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_باتش_ميساج_كارد": "dfcode_remote.lark_client.card_service.CardService.patch_message_card",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_حدّث_كارد": "dfcode_remote.lark_client.card_service.CardService.update_card",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_خطأ": "dfcode_remote.lark_client.card_service.CardServiceError",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_سيند_كارد": "dfcode_remote.lark_client.card_service.CardService.send_card",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_سيند_كارد_ديريكت": "dfcode_remote.lark_client.card_service.CardService.send_card_direct",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_سيند_نص": "dfcode_remote.lark_client.card_service.CardService.send_text",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_سيند_ورجينت": "dfcode_remote.lark_client.card_service.CardService.send_urgent",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_كارد_سيرفيك_كانسيل_ورجينت": "dfcode_remote.lark_client.card_service.CardService.cancel_urgent",
    "مكتبة_لارك_كلينت_هاندلير_هاندلير": "dfcode_remote.lark_client.handler.Handler",
    "مكتبة_لارك_كلينت_هاندلير_هاندلير_هاندل_كارد_اكتيون": "dfcode_remote.lark_client.handler.Handler.handle_card_action",
    "مكتبة_لارك_كلينت_هاندلير_هاندلير_هاندل_ميساج": "dfcode_remote.lark_client.handler.Handler.handle_message",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_تشات_حالة": "dfcode_remote.lark_client.event_listener.ChatState",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_تشات_حالة_امسح_ديرتي": "dfcode_remote.lark_client.event_listener.ChatState.clear_dirty",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_تشات_حالة_كونتينت_بلوك_عدد": "dfcode_remote.lark_client.event_listener.ChatState.content_block_count",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_تشات_حالة_مارك_ديرتي": "dfcode_remote.lark_client.event_listener.ChatState.mark_dirty",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_تشات_حالة_وبسيرت_جزء": "dfcode_remote.lark_client.event_listener.ChatState.upsert_part",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_يفينت_ليستينير": "dfcode_remote.lark_client.event_listener.EventListener",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_يفينت_ليستينير_شغّل": "dfcode_remote.lark_client.event_listener.EventListener.run",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_يفينت_ليستينير_فريز_ينتيراكتيون_كارد": "dfcode_remote.lark_client.event_listener.EventListener.freeze_interaction_card",
    "مكتبة_وتيلس_إعداد_إعداد": "dfcode_remote.utils.config.Config",
    "مكتبة_وتيلس_إعداد_إعداد_حمّل": "dfcode_remote.utils.config.Config.load",
    "مكتبة_وتيلس_بيرسيستينك_بيرسيستينك": "dfcode_remote.utils.persistence.Persistence",
    "مكتبة_وتيلس_بيرسيستينك_بيرسيستينك_احذف_بيندينج": "dfcode_remote.utils.persistence.Persistence.remove_binding",
    "مكتبة_وتيلس_بيرسيستينك_بيرسيستينك_جلب_بيندينج": "dfcode_remote.utils.persistence.Persistence.get_binding",
    "مكتبة_وتيلس_بيرسيستينك_بيرسيستينك_ضبط_بيندينج": "dfcode_remote.utils.persistence.Persistence.set_binding",
    "مكتبة_وتيلس_بيرسيستينك_بيرسيستينك_قائمة_بيندينجس": "dfcode_remote.utils.persistence.Persistence.list_bindings",
    "مكتبة_وتيلس_ماركدون_ترونكات_اوتبوت": "dfcode_remote.utils.markdown.truncate_output",
    "مكتبة_وتيلس_ماركدون_فورمات_تول_اوتبوت": "dfcode_remote.utils.markdown.format_tool_output",
    "مكتبة_وتيلس_ماركدون_ماركدون_إلى_لارك": "dfcode_remote.utils.markdown.markdown_to_lark",
}

DFCODE_REMOTE_CONSTS = {
    "مكتبة_دفكود_كلينت_س_MAX_باكوف": "dfcode_remote.dfcode_client.sse._MAX_BACKOFF",
    "مكتبة_دفكود_كلينت_س_هيرتبيت_مهلة": "dfcode_remote.dfcode_client.sse._HEARTBEAT_TIMEOUT",
    "مكتبة_دفكود_كلينت_س_ينيتيال_باكوف": "dfcode_remote.dfcode_client.sse._INITIAL_BACKOFF",
    "مكتبة_لارك_كلينت_كارد_بويلدير_MAX_CARD_بلوكس": "dfcode_remote.lark_client.card_builder.MAX_CARD_BLOCKS",
    "مكتبة_لارك_كلينت_كارد_بويلدير_اكتيون_TYPE_ABORT": "dfcode_remote.lark_client.card_builder.ACTION_TYPE_ABORT",
    "مكتبة_لارك_كلينت_كارد_بويلدير_اكتيون_TYPE_MENU": "dfcode_remote.lark_client.card_builder.ACTION_TYPE_MENU",
    "مكتبة_لارك_كلينت_كارد_بويلدير_اكتيون_TYPE_بيرميسيون": "dfcode_remote.lark_client.card_builder.ACTION_TYPE_PERMISSION",
    "مكتبة_لارك_كلينت_كارد_بويلدير_اكتيون_TYPE_كويستيون": "dfcode_remote.lark_client.card_builder.ACTION_TYPE_QUESTION",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_TOKEN_مارجين": "dfcode_remote.lark_client.card_service._TOKEN_MARGIN",
    "مكتبة_لارك_كلينت_كارد_سيرفيك_فيشو_BASE": "dfcode_remote.lark_client.card_service._FEISHU_BASE",
    "مكتبة_لارك_كلينت_هاندلير_TYPE_تشيكينج": "dfcode_remote.lark_client.handler.TYPE_CHECKING",
    "مكتبة_لارك_كلينت_هاندلير_اكتيون_TYPE_ABORT": "dfcode_remote.lark_client.handler.ACTION_TYPE_ABORT",
    "مكتبة_لارك_كلينت_هاندلير_اكتيون_TYPE_بيرميسيون": "dfcode_remote.lark_client.handler.ACTION_TYPE_PERMISSION",
    "مكتبة_لارك_كلينت_هاندلير_اكتيون_TYPE_كويستيون": "dfcode_remote.lark_client.handler.ACTION_TYPE_QUESTION",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_MAX_CARD_بلوكس": "dfcode_remote.lark_client.event_listener.MAX_CARD_BLOCKS",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_ديباونك_SECS": "dfcode_remote.lark_client.event_listener._DEBOUNCE_SECS",
    "مكتبة_لارك_كلينت_يفينت_ليستينير_ديريكت_MIN_ينتيرفال_SECS": "dfcode_remote.lark_client.event_listener._DIRECT_MIN_INTERVAL_SECS",
    "مكتبة_وتيلس_ماركدون_MAX_CARD_CHARS": "dfcode_remote.utils.markdown._MAX_CARD_CHARS",
}

IMPORT_MODULES = ['dfcode_remote', 'dfcode_remote.cli', 'dfcode_remote.dfcode_client.client', 'dfcode_remote.dfcode_client.sse', 'dfcode_remote.dfcode_client.types', 'dfcode_remote.lark_client.bot', 'dfcode_remote.lark_client.card_builder', 'dfcode_remote.lark_client.card_service', 'dfcode_remote.lark_client.event_listener', 'dfcode_remote.lark_client.handler', 'dfcode_remote.utils.config', 'dfcode_remote.utils.markdown', 'dfcode_remote.utils.persistence']
IMPORT_CHECK = r"(?<![\w.])(?:dfcode_remote)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DFCODE_REMOTE_HELP = [
    "# dfcode_remote - مكتبة dfcode_remote للغة APL",
]

_DFCODE_REMOTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dfcode_remote_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DFCODE_REMOTE_CONSTS:
        return DFCODE_REMOTE_CONSTS[word]
    if word in DFCODE_REMOTE_FUNCS:
        return DFCODE_REMOTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DFCODE_REMOTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DFCODE_REMOTE_TOKEN.sub(_dfcode_remote_replace, text)
