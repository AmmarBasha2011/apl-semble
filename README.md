Last updated: 2026-12-07

# مكتبة semble للغة APL

مكتبة semble للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `semble`.

## التثبيت

```
عمار مكتبة تحميل semble
```

أو من داخل مشروعك:

```apl
استورد semble
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `semble`، فلازم تكون متسطبة:

```
pip install semble
```

## الكلمات اللي بتضيفها

**122 عنصراً عربياً** (الدوال: 91، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمبل_أنواع_استدعاء_نوع` | `semble.types.CallType` | دالة |
| `سيمبل_أنواع_سيرتش_نتيجة` | `semble.types.SearchResult` | دالة |
| `سيمبل_أنواع_فهرس_إحصاءات` | `semble.types.IndexStats` | دالة |
| `سيمبل_أنواع_كونتينت_نوع` | `semble.types.ContentType` | دالة |
| `سيمبل_أنواع_مقطع` | `semble.types.Chunk` | دالة |
| `سيمبل_أنواع_مقطع_إلى_قاموس` | `semble.types.Chunk.to_dict` | دالة |
| `سيمبل_أنواع_مقطع_فروم_قاموس` | `semble.types.Chunk.from_dict` | دالة |
| `سيمبل_إحصاءات_بوكيت_إحصاءات` | `semble.stats.BucketStats` | دالة |
| `سيمبل_إحصاءات_بوكيت_إحصاءات_أضف` | `semble.stats.BucketStats.add` | دالة |
| `سيمبل_إحصاءات_بويلد_سافينجس_سوماري` | `semble.stats.build_savings_summary` | دالة |
| `سيمبل_إحصاءات_ساف_سيرتش_إحصاءات` | `semble.stats.save_search_stats` | دالة |
| `سيمبل_إحصاءات_سافينجس_سوماري` | `semble.stats.SavingsSummary` | دالة |
| `سيمبل_إحصاءات_فورمات_سافينجس_ريبورت` | `semble.stats.format_savings_report` | دالة |
| `سيمبل_تشونكينج_تشونكينج_مقطع_ساورك` | `semble.chunking.chunking.chunk_source` | دالة |
| `سيمبل_تشونكينج_كور_مقطع` | `semble.chunking.core.chunk` | دالة |
| `سيمبل_تشونكينج_كور_مقطع_أسطر` | `semble.chunking.core.chunk_lines` | دالة |
| `سيمبل_تشونكينج_كور_مقطع_باونداري` | `semble.chunking.core.ChunkBoundary` | دالة |
| `سيمبل_توكينس_قسّم_يدينتيفير` | `semble.tokens.split_identifier` | دالة |
| `سيمبل_ذاكرة_مؤقتة_جد_فهرس_فروم_ذاكرة_مؤقتة_فولدير` | `semble.cache.find_index_from_cache_folder` | دالة |
| `سيمبل_ذاكرة_مؤقتة_جلب_فاليداتيد_ذاكرة_مؤقتة` | `semble.cache.get_validated_cache` | دالة |
| `سيمبل_ذاكرة_مؤقتة_حمّل_بريفياوس_فور_ينكريمينتال` | `semble.cache.load_previous_for_incremental` | دالة |
| `سيمبل_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مفتاح` | `semble.cache.cache_key` | دالة |
| `سيمبل_ذاكرة_مؤقتة_ريسولف_ذاكرة_مؤقتة_فولدير` | `semble.cache.resolve_cache_folder` | دالة |
| `سيمبل_ذاكرة_مؤقتة_ساف_فهرس_إلى_ذاكرة_مؤقتة` | `semble.cache.save_index_to_cache` | دالة |
| `سيمبل_رانكينج_بوستينج_ابلي_كويري_بوست` | `semble.ranking.boosting.apply_query_boost` | دالة |
| `سيمبل_رانكينج_بوستينج_بوست_مولتي_مقطع_فيليس` | `semble.ranking.boosting.boost_multi_chunk_files` | دالة |
| `سيمبل_رانكينج_بوستينج_ريسولف_الفا` | `semble.ranking.boosting.resolve_alpha` | دالة |
| `سيمبل_رانكينج_بوستينج_هل_سيمبول_كويري` | `semble.ranking.boosting.is_symbol_query` | دالة |
| `سيمبل_رانكينج_بينالتيس_ريرانك_توبك` | `semble.ranking.penalties.rerank_topk` | دالة |
| `سيمبل_سيرتش_سيرتش` | `semble.search.search` | دالة |
| `سيمبل_فهرس_أنواع_بريفياوس_فهرس` | `semble.index.types.PreviousIndex` | دالة |
| `سيمبل_فهرس_أنواع_بيرسيستينك_مسار` | `semble.index.types.PersistencePath` | دالة |
| `سيمبل_فهرس_أنواع_بيرسيستينك_مسار_فروم_مسار` | `semble.index.types.PersistencePath.from_path` | دالة |
| `سيمبل_فهرس_أنواع_بيرسيستينك_مسار_نون_يكسيستينج` | `semble.index.types.PersistencePath.non_existing` | دالة |
| `سيمبل_فهرس_أنواع_ماك_مقطع_يد` | `semble.index.types.make_chunk_id` | دالة |
| `سيمبل_فهرس_أنواع_ملف_مانيفيست_ينتري` | `semble.index.types.FileManifestEntry` | دالة |
| `سيمبل_فهرس_إنشاء_إنشاء_فهرس_فروم_مسار` | `semble.index.create.create_index_from_path` | دالة |
| `سيمبل_فهرس_دينس_حمّل_موديل` | `semble.index.dense.load_model` | دالة |
| `سيمبل_فهرس_دينس_سيليكتابل_باسيك_باكيند` | `semble.index.dense.SelectableBasicBackend` | دالة |
| `سيمبل_فهرس_دينس_سيليكتابل_باسيك_باكيند_حمّل` | `semble.index.dense.SelectableBasicBackend.load` | دالة |
| `سيمبل_فهرس_دينس_سيليكتابل_باسيك_باكيند_ساف` | `semble.index.dense.SelectableBasicBackend.save` | دالة |
| `سيمبل_فهرس_دينس_سيليكتابل_باسيك_باكيند_كويري` | `semble.index.dense.SelectableBasicBackend.query` | دالة |
| `سيمبل_فهرس_دينس_يمبيد_تشونكس` | `semble.index.dense.embed_chunks` | دالة |
| `سيمبل_فهرس_سبارس_سيليكتور_إلى_ماسك` | `semble.index.sparse.selector_to_mask` | دالة |
| `سيمبل_فهرس_سبارس_فهرس_حمّل_سبارس_موديل` | `semble.index.sparse_index.load_sparse_model` | دالة |
| `سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس` | `semble.index.sparse_index.SparseIndex` | دالة |
| `سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_أضف_دوكومينت` | `semble.index.sparse_index.SparseIndex.add_document` | دالة |
| `سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_احذف_دوكومينت` | `semble.index.sparse_index.SparseIndex.remove_document` | دالة |
| `سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_جلب_سكوريس` | `semble.index.sparse_index.SparseIndex.get_scores` | دالة |
| `سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_حمّل` | `semble.index.sparse_index.SparseIndex.load` | دالة |
| `سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_ساف` | `semble.index.sparse_index.SparseIndex.save` | دالة |
| `سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_ضبط_دوك_وردير` | `semble.index.sparse_index.SparseIndex.set_doc_order` | دالة |
| `سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_ميرج` | `semble.index.sparse_index.SparseIndex.merge` | دالة |
| `سيمبل_فهرس_سبارس_فهرس_سبارس_فهرس_يمبتي` | `semble.index.sparse_index.SparseIndex.empty` | دالة |
| `سيمبل_فهرس_سبارس_ينريتش_فور_سبارس` | `semble.index.sparse.enrich_for_sparse` | دالة |
| `سيمبل_فهرس_فهرس_سيمبل_فهرس` | `semble.index.index.SembleIndex` | دالة |
| `سيمبل_فهرس_فهرس_سيمبل_فهرس_جد_ريلاتيد` | `semble.index.index.SembleIndex.find_related` | دالة |
| `سيمبل_فهرس_فهرس_سيمبل_فهرس_حمّل_فروم_ديسك` | `semble.index.index.SembleIndex.load_from_disk` | دالة |
| `سيمبل_فهرس_فهرس_سيمبل_فهرس_ساف` | `semble.index.index.SembleIndex.save` | دالة |
| `سيمبل_فهرس_فهرس_سيمبل_فهرس_سيرتش` | `semble.index.index.SembleIndex.search` | دالة |
| `سيمبل_فهرس_فهرس_سيمبل_فهرس_فروم_جيت` | `semble.index.index.SembleIndex.from_git` | دالة |
| `سيمبل_فهرس_فهرس_سيمبل_فهرس_فروم_مسار` | `semble.index.index.SembleIndex.from_path` | دالة |
| `سيمبل_فهرس_فهرس_سيمبل_فهرس_ميرج` | `semble.index.index.SembleIndex.merge` | دالة |
| `سيمبل_فهرس_فيليس_اقرأ_ملف_نص` | `semble.index.files.read_file_text` | دالة |
| `سيمبل_فهرس_فيليس_جلب_ملف_ستاتوس` | `semble.index.files.get_file_status` | دالة |
| `سيمبل_فهرس_فيليس_جلب_يكستينسيونس` | `semble.index.files.get_extensions` | دالة |
| `سيمبل_فهرس_فيليس_ديتيكت_لانجواج` | `semble.index.files.detect_language` | دالة |
| `سيمبل_فهرس_فيليس_ملف_ستاتوس` | `semble.index.files.FileStatus` | دالة |
| `سيمبل_فهرس_ملف_والكير_والك_فيليس` | `semble.index.file_walker.walk_files` | دالة |
| `سيمبل_فهرس_ملف_والكير_يجنور_سبيك` | `semble.index.file_walker.IgnoreSpec` | دالة |
| `سيمبل_كلي_مين` | `semble.cli.main` | دالة |
| `سيمبل_وتيلس_ريسولف_سبارس_موديل_اسم` | `semble.utils.resolve_sparse_model_name` | دالة |
| `سيمبل_وتيلس_ريسولف_مقطع` | `semble.utils.resolve_chunk` | دالة |
| `سيمبل_وتيلس_ريسولف_موديل_اسم` | `semble.utils.resolve_model_name` | دالة |
| `سيمبل_وتيلس_فورمات_ريسولتس` | `semble.utils.format_results` | دالة |
| `سيمبل_وتيلس_هل_جيت_ورل` | `semble.utils.is_git_url` | دالة |
| `سيمبل_ينستالير_إعداد_احذف_تومل_بلوك` | `semble.installer.config.remove_toml_block` | دالة |
| `سيمبل_ينستالير_إعداد_احذف_جسون_ميمبير` | `semble.installer.config.remove_json_member` | دالة |
| `سيمبل_ينستالير_إعداد_احذف_ماركيد` | `semble.installer.config.remove_marked` | دالة |
| `سيمبل_ينستالير_إعداد_ريبلاك_ور_ألحق_ماركيد` | `semble.installer.config.replace_or_append_marked` | دالة |
| `سيمبل_ينستالير_إعداد_ميرج_تومل_بلوك` | `semble.installer.config.merge_toml_block` | دالة |
| `سيمبل_ينستالير_إعداد_ميرج_جسون_ميمبير` | `semble.installer.config.merge_json_member` | دالة |
| `سيمبل_ينستالير_اجينتس_اجينت_تارجيت` | `semble.installer.agents.AgentTarget` | دالة |
| `سيمبل_ينستالير_اجينتس_اكتب_نتيجة` | `semble.installer.agents.WriteResult` | دالة |
| `سيمبل_ينستالير_اجينتس_سيمبل_بين` | `semble.installer.agents.semble_pin` | دالة |
| `سيمبل_ينستالير_اجينتس_مكب_إعداد` | `semble.installer.agents.McpConfig` | دالة |
| `سيمبل_ينستالير_اجينتس_هل_ديتيكتيد` | `semble.installer.agents.is_detected` | دالة |
| `سيمبل_ينستالير_اجينتس_ينتيجراتيون_نوع` | `semble.installer.agents.IntegrationType` | دالة |
| `سيمبل_ينستالير_ينستالير_احذف_مكب` | `semble.installer.installer.remove_mcp` | دالة |
| `سيمبل_ينستالير_ينستالير_شغّل` | `semble.installer.installer.run` | دالة |
| `سيمبل_ينستالير_ينستالير_ميرج_مكب` | `semble.installer.installer.merge_mcp` | دالة |
| `سيمبل_أنواع_استدعاء_نوع_FIND_ريلاتيد` | `semble.types.CallType.FIND_RELATED` | ثابت |
| `سيمبل_أنواع_استدعاء_نوع_سيرتش` | `semble.types.CallType.SEARCH` | ثابت |
| `سيمبل_أنواع_كونتينت_نوع_CODE` | `semble.types.ContentType.CODE` | ثابت |
| `سيمبل_أنواع_كونتينت_نوع_DOCS` | `semble.types.ContentType.DOCS` | ثابت |
| `سيمبل_أنواع_كونتينت_نوع_إعداد` | `semble.types.ContentType.CONFIG` | ثابت |
| `سيمبل_ذاكرة_مؤقتة_CACHE_فورمات_فيرسيون` | `semble.cache.CACHE_FORMAT_VERSION` | ثابت |
| `سيمبل_ذاكرة_مؤقتة_TYPE_تشيكينج` | `semble.cache.TYPE_CHECKING` | ثابت |
| `سيمبل_فهرس_أنواع_CACHE_فورمات_فيرسيون` | `semble.index.types.CACHE_FORMAT_VERSION` | ثابت |
| `سيمبل_فهرس_إنشاء_MAX_FILE_BYTES` | `semble.index.create.MAX_FILE_BYTES` | ثابت |
| `سيمبل_فهرس_فهرس_CACHE_فورمات_فيرسيون` | `semble.index.index.CACHE_FORMAT_VERSION` | ثابت |
| `سيمبل_فهرس_فيليس_MAX_FILE_BYTES` | `semble.index.files.MAX_FILE_BYTES` | ثابت |
| `سيمبل_فهرس_فيليس_ملف_ستاتوس_EMPTY` | `semble.index.files.FileStatus.EMPTY` | ثابت |
| `سيمبل_فهرس_فيليس_ملف_ستاتوس_TOO_LARGE` | `semble.index.files.FileStatus.TOO_LARGE` | ثابت |
| `سيمبل_فهرس_فيليس_ملف_ستاتوس_VALID` | `semble.index.files.FileStatus.VALID` | ثابت |
| `سيمبل_وتيلس_افتراضي_MODEL_NAME` | `semble.utils.DEFAULT_MODEL_NAME` | ثابت |
| `سيمبل_وتيلس_افتراضي_سبارس_MODEL_NAME` | `semble.utils.DEFAULT_SPARSE_MODEL_NAME` | ثابت |
| `سيمبل_ينستالير_إعداد_سيمبل_END` | `semble.installer.config.SEMBLE_END` | ثابت |
| `سيمبل_ينستالير_إعداد_سيمبل_PIN` | `semble.installer.config.SEMBLE_PIN` | ثابت |
| `سيمبل_ينستالير_إعداد_سيمبل_START` | `semble.installer.config.SEMBLE_START` | ثابت |
| `سيمبل_ينستالير_اجينتس_SKILL_بوينتير` | `semble.installer.agents.SKILL_POINTER` | ثابت |
| `سيمبل_ينستالير_اجينتس_سيمبل_END` | `semble.installer.agents.SEMBLE_END` | ثابت |
| `سيمبل_ينستالير_اجينتس_سيمبل_PIN` | `semble.installer.agents.SEMBLE_PIN` | ثابت |
| `سيمبل_ينستالير_اجينتس_سيمبل_START` | `semble.installer.agents.SEMBLE_START` | ثابت |
| `سيمبل_ينستالير_اجينتس_ينتيجراتيون_نوع_MCP` | `semble.installer.agents.IntegrationType.MCP` | ثابت |
| `سيمبل_ينستالير_اجينتس_ينتيجراتيون_نوع_SKILL` | `semble.installer.agents.IntegrationType.SKILL` | ثابت |
| `سيمبل_ينستالير_اجينتس_ينتيجراتيون_نوع_سوباجينت` | `semble.installer.agents.IntegrationType.SUBAGENT` | ثابت |
| `سيمبل_ينستالير_اجينتس_ينتيجراتيون_نوع_ينستروكتيونس` | `semble.installer.agents.IntegrationType.INSTRUCTIONS` | ثابت |
| `سيمبل_ينستالير_اجينتس_ينستروكتيونس` | `semble.installer.agents.INSTRUCTIONS` | ثابت |
| `سيمبل_ينستالير_ينستالير_SKILL_بوينتير` | `semble.installer.installer.SKILL_POINTER` | ثابت |
| `سيمبل_ينستالير_ينستالير_سيمبل_PIN` | `semble.installer.installer.SEMBLE_PIN` | ثابت |
| `سيمبل_ينستالير_ينستالير_ينستروكتيونس` | `semble.installer.installer.INSTRUCTIONS` | ثابت |
