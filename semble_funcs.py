"""مولّد تلقائياً — مكتبة semble لـ APL.

مكتبة semble للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية semble، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEMBLE_FUNCS = {
    "سيمبل_أنواع_استدعاء_نوع": "semble.types.CallType",
    "سيمبل_أنواع_سيرتش_نتيجة": "semble.types.SearchResult",
    "سيمبل_أنواع_فهرس_إحصاءات": "semble.types.IndexStats",
    "سيمبل_أنواع_كونتينت_نوع": "semble.types.ContentType",
    "سيمبل_أنواع_مقطع": "semble.types.Chunk",
    "سيمبل_أنواع_مقطع_إلى_قاموس": "semble.types.Chunk.to_dict",
    "سيمبل_أنواع_مقطع_فروم_قاموس": "semble.types.Chunk.from_dict",
    "سيمبل_إحصاءات_بوكيت_إحصاءات": "semble.stats.BucketStats",
    "سيمبل_إحصاءات_بوكيت_إحصاءات_أضف": "semble.stats.BucketStats.add",
    "سيمبل_إحصاءات_بويلد_سافينجس_سوماري": "semble.stats.build_savings_summary",
    "سيمبل_إحصاءات_ساف_سيرتش_إحصاءات": "semble.stats.save_search_stats",
    "سيمبل_إحصاءات_سافينجس_سوماري": "semble.stats.SavingsSummary",
    "سيمبل_إحصاءات_فورمات_سافينجس_ريبورت": "semble.stats.format_savings_report",
    "سيمبل_تشونكينج_تشونكينج_مقطع_ساورك": "semble.chunking.chunking.chunk_source",
    "سيمبل_تشونكينج_كور_مقطع": "semble.chunking.core.chunk",
    "سيمبل_تشونكينج_كور_مقطع_أسطر": "semble.chunking.core.chunk_lines",
    "سيمبل_تشونكينج_كور_مقطع_باونداري": "semble.chunking.core.ChunkBoundary",
    "سيمبل_توكينس_قسّم_يدينتيفير": "semble.tokens.split_identifier",
    "سيمبل_ذاكرة_مؤقتة_جد_فهرس_فروم_ذاكرة_مؤقتة_فولدير": "semble.cache.find_index_from_cache_folder",
    "سيمبل_ذاكرة_مؤقتة_جلب_فاليداتيد_ذاكرة_مؤقتة": "semble.cache.get_validated_cache",
    "سيمبل_ذاكرة_مؤقتة_حمّل_بريفياوس_فور_ينكريمينتال": "semble.cache.load_previous_for_incremental",
    "سيمبل_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مفتاح": "semble.cache.cache_key",
    "سيمبل_ذاكرة_مؤقتة_ريسولف_ذاكرة_مؤقتة_فولدير": "semble.cache.resolve_cache_folder",
    "سيمبل_ذاكرة_مؤقتة_ساف_فهرس_إلى_ذاكرة_مؤقتة": "semble.cache.save_index_to_cache",
    "سيمبل_رانكينج_بوستينج_ابلي_كويري_بوست": "semble.ranking.boosting.apply_query_boost",
    "سيمبل_رانكينج_بوستينج_بوست_مولتي_مقطع_فيليس": "semble.ranking.boosting.boost_multi_chunk_files",
    "سيمبل_رانكينج_بوستينج_ريسولف_الفا": "semble.ranking.boosting.resolve_alpha",
    "سيمبل_رانكينج_بوستينج_هل_سيمبول_كويري": "semble.ranking.boosting.is_symbol_query",
    "سيمبل_رانكينج_بينالتيس_ريرانك_توبك": "semble.ranking.penalties.rerank_topk",
    "سيمبل_سيرتش_سيرتش": "semble.search.search",
    "سيمبل_فهرس_أنواع_بريفياوس_فهرس": "semble.index.types.PreviousIndex",
    "سيمبل_فهرس_أنواع_بيرسيستينك_مسار": "semble.index.types.PersistencePath",
    "سيمبل_فهرس_أنواع_بيرسيستينك_مسار_فروم_مسار": "semble.index.types.PersistencePath.from_path",
    "سيمبل_فهرس_أنواع_بيرسيستينك_مسار_نون_يكسيستينج": "semble.index.types.PersistencePath.non_existing",
    "سيمبل_فهرس_أنواع_ماك_مقطع_يد": "semble.index.types.make_chunk_id",
    "سيمبل_فهرس_أنواع_ملف_مانيفيست_ينتري": "semble.index.types.FileManifestEntry",
    "سيمبل_فهرس_إنشاء_إنشاء_فهرس_فروم_مسار": "semble.index.create.create_index_from_path",
    "سيمبل_فهرس_دينس_حمّل_موديل": "semble.index.dense.load_model",
    "سيمبل_فهرس_دينس_سيليكتابل_باسيك_باكيند": "semble.index.dense.SelectableBasicBackend",
    "سيمبل_فهرس_دينس_سيليكتابل_باسيك_باكيند_حمّل": "semble.index.dense.SelectableBasicBackend.load",
    "سيمبل_فهرس_دينس_سيليكتابل_باسيك_باكيند_ساف": "semble.index.dense.SelectableBasicBackend.save",
    "سيمبل_فهرس_دينس_سيليكتابل_باسيك_باكيند_كويري": "semble.index.dense.SelectableBasicBackend.query",
    "سيمبل_فهرس_دينس_يمبيد_تشونكس": "semble.index.dense.embed_chunks",
    "سيمبل_فهرس_سبارس_سيليكتور_إلى_ماسك": "semble.index.sparse.selector_to_mask",
    "سيمبل_فهرس_سبارس_فهرس_حمّل_سبارس_موديل": "semble.index.sparse_index.load_sparse_model",
    "سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس": "semble.index.sparse_index.SparseIndex",
    "سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_أضف_دوكومينت": "semble.index.sparse_index.SparseIndex.add_document",
    "سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_احذف_دوكومينت": "semble.index.sparse_index.SparseIndex.remove_document",
    "سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_جلب_سكوريس": "semble.index.sparse_index.SparseIndex.get_scores",
    "سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_حمّل": "semble.index.sparse_index.SparseIndex.load",
    "سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_ساف": "semble.index.sparse_index.SparseIndex.save",
    "سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_ضبط_دوك_وردير": "semble.index.sparse_index.SparseIndex.set_doc_order",
    "سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_ميرج": "semble.index.sparse_index.SparseIndex.merge",
    "سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_يمبتي": "semble.index.sparse_index.SparseIndex.empty",
    "سيمبل_فهرس_سبارس_ينريتش_فور_سبارس": "semble.index.sparse.enrich_for_sparse",
    "سيمبل_فهرس_فهرس_سيمبل_فهرس": "semble.index.index.SembleIndex",
    "سيمبل_فهرس_فهرس_سيمبل_فهرس_جد_ريلاتيد": "semble.index.index.SembleIndex.find_related",
    "سيمبل_فهرس_فهرس_سيمبل_فهرس_حمّل_فروم_ديسك": "semble.index.index.SembleIndex.load_from_disk",
    "سيمبل_فهرس_فهرس_سيمبل_فهرس_ساف": "semble.index.index.SembleIndex.save",
    "سيمبل_فهرس_فهرس_سيمبل_فهرس_سيرتش": "semble.index.index.SembleIndex.search",
    "سيمبل_فهرس_فهرس_سيمبل_فهرس_فروم_جيت": "semble.index.index.SembleIndex.from_git",
    "سيمبل_فهرس_فهرس_سيمبل_فهرس_فروم_مسار": "semble.index.index.SembleIndex.from_path",
    "سيمبل_فهرس_فهرس_سيمبل_فهرس_ميرج": "semble.index.index.SembleIndex.merge",
    "سيمبل_فهرس_فيليس_اقرأ_ملف_نص": "semble.index.files.read_file_text",
    "سيمبل_فهرس_فيليس_جلب_ملف_ستاتوس": "semble.index.files.get_file_status",
    "سيمبل_فهرس_فيليس_جلب_يكستينسيونس": "semble.index.files.get_extensions",
    "سيمبل_فهرس_فيليس_ديتيكت_لانجواج": "semble.index.files.detect_language",
    "سيمبل_فهرس_فيليس_ملف_ستاتوس": "semble.index.files.FileStatus",
    "سيمبل_فهرس_ملف_والكير_والك_فيليس": "semble.index.file_walker.walk_files",
    "سيمبل_فهرس_ملف_والكير_يجنور_سبيك": "semble.index.file_walker.IgnoreSpec",
    "سيمبل_كلي_مين": "semble.cli.main",
    "سيمبل_وتيلس_ريسولف_سبارس_موديل_اسم": "semble.utils.resolve_sparse_model_name",
    "سيمبل_وتيلس_ريسولف_مقطع": "semble.utils.resolve_chunk",
    "سيمبل_وتيلس_ريسولف_موديل_اسم": "semble.utils.resolve_model_name",
    "سيمبل_وتيلس_فورمات_ريسولتس": "semble.utils.format_results",
    "سيمبل_وتيلس_هل_جيت_ورل": "semble.utils.is_git_url",
    "سيمبل_ينستالير_إعداد_احذف_تومل_بلوك": "semble.installer.config.remove_toml_block",
    "سيمبل_ينستالير_إعداد_احذف_جسون_ميمبير": "semble.installer.config.remove_json_member",
    "سيمبل_ينستالير_إعداد_احذف_ماركيد": "semble.installer.config.remove_marked",
    "سيمبل_ينستالير_إعداد_ريبلاك_ور_ألحق_ماركيد": "semble.installer.config.replace_or_append_marked",
    "سيمبل_ينستالير_إعداد_ميرج_تومل_بلوك": "semble.installer.config.merge_toml_block",
    "سيمبل_ينستالير_إعداد_ميرج_جسون_ميمبير": "semble.installer.config.merge_json_member",
    "سيمبل_ينستالير_اجينتس_اجينت_تارجيت": "semble.installer.agents.AgentTarget",
    "سيمبل_ينستالير_اجينتس_اكتب_نتيجة": "semble.installer.agents.WriteResult",
    "سيمبل_ينستالير_اجينتس_سيمبل_بين": "semble.installer.agents.semble_pin",
    "سيمبل_ينستالير_اجينتس_مكب_إعداد": "semble.installer.agents.McpConfig",
    "سيمبل_ينستالير_اجينتس_هل_ديتيكتيد": "semble.installer.agents.is_detected",
    "سيمبل_ينستالير_اجينتس_ينتيجراتيون_نوع": "semble.installer.agents.IntegrationType",
    "سيمبل_ينستالير_ينستالير_احذف_مكب": "semble.installer.installer.remove_mcp",
    "سيمبل_ينستالير_ينستالير_شغّل": "semble.installer.installer.run",
    "سيمبل_ينستالير_ينستالير_ميرج_مكب": "semble.installer.installer.merge_mcp",
}

SEMBLE_CONSTS = {
    "سيمبل_أنواع_استدعاء_نوع_FIND_ريلاتيد": "semble.types.CallType.FIND_RELATED",
    "سيمبل_أنواع_استدعاء_نوع_سيرتش": "semble.types.CallType.SEARCH",
    "سيمبل_أنواع_كونتينت_نوع_CODE": "semble.types.ContentType.CODE",
    "سيمبل_أنواع_كونتينت_نوع_DOCS": "semble.types.ContentType.DOCS",
    "سيمبل_أنواع_كونتينت_نوع_إعداد": "semble.types.ContentType.CONFIG",
    "سيمبل_ذاكرة_مؤقتة_CACHE_فورمات_فيرسيون": "semble.cache.CACHE_FORMAT_VERSION",
    "سيمبل_ذاكرة_مؤقتة_TYPE_تشيكينج": "semble.cache.TYPE_CHECKING",
    "سيمبل_فهرس_أنواع_CACHE_فورمات_فيرسيون": "semble.index.types.CACHE_FORMAT_VERSION",
    "سيمبل_فهرس_إنشاء_MAX_FILE_BYTES": "semble.index.create.MAX_FILE_BYTES",
    "سيمبل_فهرس_فهرس_CACHE_فورمات_فيرسيون": "semble.index.index.CACHE_FORMAT_VERSION",
    "سيمبل_فهرس_فيليس_MAX_FILE_BYTES": "semble.index.files.MAX_FILE_BYTES",
    "سيمبل_فهرس_فيليس_ملف_ستاتوس_EMPTY": "semble.index.files.FileStatus.EMPTY",
    "سيمبل_فهرس_فيليس_ملف_ستاتوس_TOO_LARGE": "semble.index.files.FileStatus.TOO_LARGE",
    "سيمبل_فهرس_فيليس_ملف_ستاتوس_VALID": "semble.index.files.FileStatus.VALID",
    "سيمبل_وتيلس_افتراضي_MODEL_NAME": "semble.utils.DEFAULT_MODEL_NAME",
    "سيمبل_وتيلس_افتراضي_سبارس_MODEL_NAME": "semble.utils.DEFAULT_SPARSE_MODEL_NAME",
    "سيمبل_ينستالير_إعداد_سيمبل_END": "semble.installer.config.SEMBLE_END",
    "سيمبل_ينستالير_إعداد_سيمبل_PIN": "semble.installer.config.SEMBLE_PIN",
    "سيمبل_ينستالير_إعداد_سيمبل_START": "semble.installer.config.SEMBLE_START",
    "سيمبل_ينستالير_اجينتس_SKILL_بوينتير": "semble.installer.agents.SKILL_POINTER",
    "سيمبل_ينستالير_اجينتس_سيمبل_END": "semble.installer.agents.SEMBLE_END",
    "سيمبل_ينستالير_اجينتس_سيمبل_PIN": "semble.installer.agents.SEMBLE_PIN",
    "سيمبل_ينستالير_اجينتس_سيمبل_START": "semble.installer.agents.SEMBLE_START",
    "سيمبل_ينستالير_اجينتس_ينتيجراتيون_نوع_MCP": "semble.installer.agents.IntegrationType.MCP",
    "سيمبل_ينستالير_اجينتس_ينتيجراتيون_نوع_SKILL": "semble.installer.agents.IntegrationType.SKILL",
    "سيمبل_ينستالير_اجينتس_ينتيجراتيون_نوع_سوباجينت": "semble.installer.agents.IntegrationType.SUBAGENT",
    "سيمبل_ينستالير_اجينتس_ينتيجراتيون_نوع_ينستروكتيونس": "semble.installer.agents.IntegrationType.INSTRUCTIONS",
    "سيمبل_ينستالير_اجينتس_ينستروكتيونس": "semble.installer.agents.INSTRUCTIONS",
    "سيمبل_ينستالير_ينستالير_SKILL_بوينتير": "semble.installer.installer.SKILL_POINTER",
    "سيمبل_ينستالير_ينستالير_سيمبل_PIN": "semble.installer.installer.SEMBLE_PIN",
    "سيمبل_ينستالير_ينستالير_ينستروكتيونس": "semble.installer.installer.INSTRUCTIONS",
}

IMPORT_MODULES = ['semble', 'semble.cache', 'semble.chunking.chunking', 'semble.chunking.core', 'semble.cli', 'semble.index.create', 'semble.index.dense', 'semble.index.file_walker', 'semble.index.files', 'semble.index.index', 'semble.index.sparse', 'semble.index.sparse_index', 'semble.index.types', 'semble.installer.agents', 'semble.installer.config', 'semble.installer.installer', 'semble.ranking.boosting', 'semble.ranking.penalties', 'semble.search', 'semble.stats', 'semble.tokens', 'semble.types', 'semble.utils']
IMPORT_CHECK = r"(?<![\w.])(?:semble)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEMBLE_HELP = [
    "# semble - مكتبة semble للغة APL",
]

_SEMBLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _semble_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEMBLE_CONSTS:
        return SEMBLE_CONSTS[word]
    if word in SEMBLE_FUNCS:
        return SEMBLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEMBLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEMBLE_TOKEN.sub(_semble_replace, text)
