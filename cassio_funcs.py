"""مولّد تلقائياً — مكتبة cassio لـ APL.

مكتبة cassio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cassio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASSIO_FUNCS = {
    "كاسيو_إعداد_بوندل_دونلود_جلب_استرا_بوندل_ورل": "cassio.config.bundle_download.get_astra_bundle_url",
    "كاسيو_إعداد_بوندل_دونلود_دونلود_استرا_بوندل_ورل": "cassio.config.bundle_download.download_astra_bundle_url",
    "كاسيو_إعداد_بوندل_ماناجيمينت_إنشاء_ينيت_نص_وتيليتي": "cassio.config.bundle_management.create_init_string_utility",
    "كاسيو_إعداد_بوندل_ماناجيمينت_بوندل_مسار_إلى_ينيت_نص": "cassio.config.bundle_management.bundle_path_to_init_string",
    "كاسيو_إعداد_بوندل_ماناجيمينت_ديكود_نص": "cassio.config.bundle_management.decode_str",
    "كاسيو_إعداد_بوندل_ماناجيمينت_ينفير_كيسباك_فروم_بوندل": "cassio.config.bundle_management.infer_keyspace_from_bundle",
    "كاسيو_إعداد_بوندل_ماناجيمينت_ينكود_نص": "cassio.config.bundle_management.encode_str",
    "كاسيو_إعداد_بوندل_ماناجيمينت_ينيت_نص_إلى_بوندل_مسار_اند_خيارات": "cassio.config.bundle_management.init_string_to_bundle_path_and_options",
    "كاسيو_إعداد_تشيك_ريسولف_سيسيون": "cassio.config.check_resolve_session",
    "كاسيو_إعداد_تشيك_ريسولف_كيسباك": "cassio.config.check_resolve_keyspace",
    "كاسيو_إعداد_جلب_سيسيون_اند_كيسباك": "cassio.config.get_session_and_keyspace",
    "كاسيو_إعداد_ريسولف_سيسيون": "cassio.config.resolve_session",
    "كاسيو_إعداد_ريسولف_كيسباك": "cassio.config.resolve_keyspace",
    "كاسيو_إعداد_ينيت": "cassio.config.init",
    "كاسيو_تابل_أساس_تابل_أساس_تابل": "cassio.table.base_table.BaseTable",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_ابوت": "cassio.table.base_table.BaseTable.aput",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_اجيت": "cassio.table.base_table.BaseTable.aget",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_احذف": "cassio.table.base_table.BaseTable.delete",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_احذف_اسينك": "cassio.table.base_table.BaseTable.delete_async",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_ادب_سيتوب": "cassio.table.base_table.BaseTable.adb_setup",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_اديليت": "cassio.table.base_table.BaseTable.adelete",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_اكلير": "cassio.table.base_table.BaseTable.aclear",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_امسح": "cassio.table.base_table.BaseTable.clear",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_امسح_اسينك": "cassio.table.base_table.BaseTable.clear_async",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_ايكسيكوت_كقل": "cassio.table.base_table.BaseTable.aexecute_cql",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_بوت": "cassio.table.base_table.BaseTable.put",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_بوت_اسينك": "cassio.table.base_table.BaseTable.put_async",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_جلب": "cassio.table.base_table.BaseTable.get",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_جلب_اسينك": "cassio.table.base_table.BaseTable.get_async",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_دب_سيتوب": "cassio.table.base_table.BaseTable.db_setup",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_يكسيكوت_كقل": "cassio.table.base_table.BaseTable.execute_cql",
    "كاسيو_تابل_أساس_تابل_أساس_تابل_يكسيكوت_كقل_اسينك": "cassio.table.base_table.BaseTable.execute_cql_async",
    "كاسيو_تابل_أساس_تابل_كوستوم_لوجير": "cassio.table.base_table.CustomLogger",
    "كاسيو_تابل_أساس_تابل_كوستوم_لوجير_تراك": "cassio.table.base_table.CustomLogger.trace",
    "كاسيو_تابل_تابل_أنواع_ريرانج_بك_نوع": "cassio.table.table_types.rearrange_pk_type",
    "كاسيو_تابل_تابل_أنواع_ميتاداتا_ينديكسينج_نمط": "cassio.table.table_types.MetadataIndexingMode",
    "كاسيو_تابل_تابل_أنواع_نورماليز_نوع_ديسك": "cassio.table.table_types.normalize_type_desc",
    "كاسيو_تابل_تابل_أنواع_هل_ميتاداتا_فيلد_ينديكسيد": "cassio.table.table_types.is_metadata_field_indexed",
    "كاسيو_تابل_تابليس_بلين_كاساندرا_تابل": "cassio.table.tables.PlainCassandraTable",
    "كاسيو_تابل_تابليس_فيكتور_كاساندرا_تابل": "cassio.table.tables.VectorCassandraTable",
    "كاسيو_تابل_تابليس_كلوستيريد_فيكتور_كاساندرا_تابل": "cassio.table.tables.ClusteredVectorCassandraTable",
    "كاسيو_تابل_تابليس_كلوستيريد_كاساندرا_تابل": "cassio.table.tables.ClusteredCassandraTable",
    "كاسيو_تابل_تابليس_كلوستيريد_ميتاداتا_فيكتور_كاساندرا_تابل": "cassio.table.tables.ClusteredMetadataVectorCassandraTable",
    "كاسيو_تابل_تابليس_كلوستيريد_ميتاداتا_كاساندرا_تابل": "cassio.table.tables.ClusteredMetadataCassandraTable",
    "كاسيو_تابل_تابليس_كلوستيريد_يلاستيك_فيكتور_كاساندرا_تابل": "cassio.table.tables.ClusteredElasticVectorCassandraTable",
    "كاسيو_تابل_تابليس_كلوستيريد_يلاستيك_كاساندرا_تابل": "cassio.table.tables.ClusteredElasticCassandraTable",
    "كاسيو_تابل_تابليس_كلوستيريد_يلاستيك_ميتاداتا_فيكتور_كاساندرا_تابل": "cassio.table.tables.ClusteredElasticMetadataVectorCassandraTable",
    "كاسيو_تابل_تابليس_كلوستيريد_يلاستيك_ميتاداتا_كاساندرا_تابل": "cassio.table.tables.ClusteredElasticMetadataCassandraTable",
    "كاسيو_تابل_تابليس_ميتاداتا_فيكتور_كاساندرا_تابل": "cassio.table.tables.MetadataVectorCassandraTable",
    "كاسيو_تابل_تابليس_ميتاداتا_كاساندرا_تابل": "cassio.table.tables.MetadataCassandraTable",
    "كاسيو_تابل_تابليس_يلاستيك_فيكتور_كاساندرا_تابل": "cassio.table.tables.ElasticVectorCassandraTable",
    "كاسيو_تابل_تابليس_يلاستيك_كاساندرا_تابل": "cassio.table.tables.ElasticCassandraTable",
    "كاسيو_تابل_تابليس_يلاستيك_ميتاداتا_فيكتور_كاساندرا_تابل": "cassio.table.tables.ElasticMetadataVectorCassandraTable",
    "كاسيو_تابل_تابليس_يلاستيك_ميتاداتا_كاساندرا_تابل": "cassio.table.tables.ElasticMetadataCassandraTable",
    "كاسيو_تابل_كقل_CQL_وب_نوع": "cassio.table.cql.CQLOpType",
    "كاسيو_تابل_كقل_موك_DB_سيسيون": "cassio.table.cql.MockDBSession",
    "كاسيو_تابل_كقل_موك_DB_سيسيون_آخر": "cassio.table.cql.MockDBSession.last",
    "كاسيو_تابل_كقل_موك_DB_سيسيون_آخر_راو": "cassio.table.cql.MockDBSession.last_raw",
    "كاسيو_تابل_كقل_موك_DB_سيسيون_اسيرت_آخر_يكوال": "cassio.table.cql.MockDBSession.assert_last_equal",
    "كاسيو_تابل_كقل_موك_DB_سيسيون_بريبار": "cassio.table.cql.MockDBSession.prepare",
    "كاسيو_تابل_كقل_موك_DB_سيسيون_جلب_ستاتيمينت_بودي": "cassio.table.cql.MockDBSession.get_statement_body",
    "كاسيو_تابل_كقل_موك_DB_سيسيون_نورماليز_كقل_ستاتيمينت": "cassio.table.cql.MockDBSession.normalize_cql_statement",
    "كاسيو_تابل_كقل_موك_DB_سيسيون_يكسيكوت": "cassio.table.cql.MockDBSession.execute",
    "كاسيو_تابل_كويري_محمول": "cassio.table.query.Predicate",
    "كاسيو_تابل_كويري_محمول_ريندير": "cassio.table.query.Predicate.render",
    "كاسيو_تابل_كويري_محمول_وبيراتور": "cassio.table.query.PredicateOperator",
    "كاسيو_تابل_ميكسينس_أساس_تابل_أساس_تابل_ميكسين": "cassio.table.mixins.base_table.BaseTableMixin",
    "كاسيو_تابل_ميكسينس_فيكتور_فيكتور_ميكسين": "cassio.table.mixins.vector.VectorMixin",
    "كاسيو_تابل_ميكسينس_فيكتور_فيكتور_ميكسين_ادب_سيتوب": "cassio.table.mixins.vector.VectorMixin.adb_setup",
    "كاسيو_تابل_ميكسينس_فيكتور_فيكتور_ميكسين_اميتريك_ان_سيرتش": "cassio.table.mixins.vector.VectorMixin.ametric_ann_search",
    "كاسيو_تابل_ميكسينس_فيكتور_فيكتور_ميكسين_ان_سيرتش": "cassio.table.mixins.vector.VectorMixin.aann_search",
    "كاسيو_تابل_ميكسينس_فيكتور_فيكتور_ميكسين_ان_سيرتش_2": "cassio.table.mixins.vector.VectorMixin.ann_search",
    "كاسيو_تابل_ميكسينس_فيكتور_فيكتور_ميكسين_ان_سيرتش_اسينك": "cassio.table.mixins.vector.VectorMixin.ann_search_async",
    "كاسيو_تابل_ميكسينس_فيكتور_فيكتور_ميكسين_دب_سيتوب": "cassio.table.mixins.vector.VectorMixin.db_setup",
    "كاسيو_تابل_ميكسينس_فيكتور_فيكتور_ميكسين_متري_ان_سيرتش": "cassio.table.mixins.vector.VectorMixin.metric_ann_search",
    "كاسيو_تابل_ميكسينس_فيكتور_فيكتور_ميكسين_متري_ان_سيرتش_اسينك": "cassio.table.mixins.vector.VectorMixin.metric_ann_search_async",
    "كاسيو_تابل_ميكسينس_كلوستيريد_كلوستيريد_ميكسين": "cassio.table.mixins.clustered.ClusteredMixin",
    "كاسيو_تابل_ميكسينس_كلوستيريد_كلوستيريد_ميكسين_اجيت_قسّم": "cassio.table.mixins.clustered.ClusteredMixin.aget_partition",
    "كاسيو_تابل_ميكسينس_كلوستيريد_كلوستيريد_ميكسين_احذف_قسّم": "cassio.table.mixins.clustered.ClusteredMixin.delete_partition",
    "كاسيو_تابل_ميكسينس_كلوستيريد_كلوستيريد_ميكسين_احذف_قسّم_اسينك": "cassio.table.mixins.clustered.ClusteredMixin.delete_partition_async",
    "كاسيو_تابل_ميكسينس_كلوستيريد_كلوستيريد_ميكسين_اديليت_قسّم": "cassio.table.mixins.clustered.ClusteredMixin.adelete_partition",
    "كاسيو_تابل_ميكسينس_كلوستيريد_كلوستيريد_ميكسين_جلب_قسّم": "cassio.table.mixins.clustered.ClusteredMixin.get_partition",
    "كاسيو_تابل_ميكسينس_كلوستيريد_كلوستيريد_ميكسين_جلب_قسّم_اسينك": "cassio.table.mixins.clustered.ClusteredMixin.get_partition_async",
    "كاسيو_تابل_ميكسينس_ميتاداتا_ميتاداتا_ميكسين": "cassio.table.mixins.metadata.MetadataMixin",
    "كاسيو_تابل_ميكسينس_ميتاداتا_ميتاداتا_ميكسين_ادب_سيتوب": "cassio.table.mixins.metadata.MetadataMixin.adb_setup",
    "كاسيو_تابل_ميكسينس_ميتاداتا_ميتاداتا_ميكسين_افيند_اند_احذف_ينتريس": "cassio.table.mixins.metadata.MetadataMixin.afind_and_delete_entries",
    "كاسيو_تابل_ميكسينس_ميتاداتا_ميتاداتا_ميكسين_افيند_ينتريس": "cassio.table.mixins.metadata.MetadataMixin.afind_entries",
    "كاسيو_تابل_ميكسينس_ميتاداتا_ميتاداتا_ميكسين_جد_اند_احذف_ينتريس": "cassio.table.mixins.metadata.MetadataMixin.find_and_delete_entries",
    "كاسيو_تابل_ميكسينس_ميتاداتا_ميتاداتا_ميكسين_جد_اند_احذف_ينتريس_اسينك": "cassio.table.mixins.metadata.MetadataMixin.find_and_delete_entries_async",
    "كاسيو_تابل_ميكسينس_ميتاداتا_ميتاداتا_ميكسين_جد_ينتريس": "cassio.table.mixins.metadata.MetadataMixin.find_entries",
    "كاسيو_تابل_ميكسينس_ميتاداتا_ميتاداتا_ميكسين_جد_ينتريس_اسينك": "cassio.table.mixins.metadata.MetadataMixin.find_entries_async",
    "كاسيو_تابل_ميكسينس_ميتاداتا_ميتاداتا_ميكسين_دب_سيتوب": "cassio.table.mixins.metadata.MetadataMixin.db_setup",
    "كاسيو_تابل_ميكسينس_نوع_نورماليزير_نوع_نورماليزير_ميكسين": "cassio.table.mixins.type_normalizer.TypeNormalizerMixin",
    "كاسيو_تابل_ميكسينس_يلاستيك_مفتاح_يلاستيك_مفتاح_ميكسين": "cassio.table.mixins.elastic_key.ElasticKeyMixin",
    "كاسيو_تابل_وتيلس_استدعاء_ورابيد_اسينك": "cassio.table.utils.call_wrapped_async",
    "كاسيو_تابل_وتيلس_هاندل_مولتيكولومن_باكينج": "cassio.table.utils.handle_multicolumn_packing",
    "كاسيو_تابل_وتيلس_هاندل_مولتيكولومن_ونباكينج": "cassio.table.utils.handle_multicolumn_unpacking",
    "كاسيو_دب_ريدير_مولتي_تابل_كاساندرا_ريدير_مولتي_تابل_كاساندرا_ريدير": "cassio.db_reader.multi_table_cassandra_reader.MultiTableCassandraReader",
    "كاسيو_دب_ريدير_مولتي_تابل_كاساندرا_ريدير_مولتي_تابل_كاساندرا_ريدير_ديكتيوناري_باسيد_استدعاء": "cassio.db_reader.multi_table_cassandra_reader.MultiTableCassandraReader.dictionary_based_call",
    "كاسيو_فيكتور_فيكتور_تابل_فيكتور_تابل": "cassio.vector.vector_table.VectorTable",
    "كاسيو_فيكتور_فيكتور_تابل_فيكتور_تابل_احذف": "cassio.vector.vector_table.VectorTable.delete",
    "كاسيو_فيكتور_فيكتور_تابل_فيكتور_تابل_امسح": "cassio.vector.vector_table.VectorTable.clear",
    "كاسيو_فيكتور_فيكتور_تابل_فيكتور_تابل_بوت": "cassio.vector.vector_table.VectorTable.put",
    "كاسيو_فيكتور_فيكتور_تابل_فيكتور_تابل_بوت_اسينك": "cassio.vector.vector_table.VectorTable.put_async",
    "كاسيو_فيكتور_فيكتور_تابل_فيكتور_تابل_جلب": "cassio.vector.vector_table.VectorTable.get",
    "كاسيو_فيكتور_فيكتور_تابل_فيكتور_تابل_سيرتش": "cassio.vector.vector_table.VectorTable.search",
    "كاسيو_كيفالوي_ك_ف_ذاكرة_مؤقتة_KV_ذاكرة_مؤقتة": "cassio.keyvalue.k_v_cache.KVCache",
    "كاسيو_كيفالوي_ك_ف_ذاكرة_مؤقتة_KV_ذاكرة_مؤقتة_احذف": "cassio.keyvalue.k_v_cache.KVCache.delete",
    "كاسيو_كيفالوي_ك_ف_ذاكرة_مؤقتة_KV_ذاكرة_مؤقتة_امسح": "cassio.keyvalue.k_v_cache.KVCache.clear",
    "كاسيو_كيفالوي_ك_ف_ذاكرة_مؤقتة_KV_ذاكرة_مؤقتة_بوت": "cassio.keyvalue.k_v_cache.KVCache.put",
    "كاسيو_كيفالوي_ك_ف_ذاكرة_مؤقتة_KV_ذاكرة_مؤقتة_جلب": "cassio.keyvalue.k_v_cache.KVCache.get",
    "كاسيو_هيستوري_ستوريد_بلوب_هيستوري_ستوريد_بلوب_هيستوري": "cassio.history.stored_blob_history.StoredBlobHistory",
    "كاسيو_هيستوري_ستوريد_بلوب_هيستوري_ستوريد_بلوب_هيستوري_امسح_سيسيون_يد": "cassio.history.stored_blob_history.StoredBlobHistory.clear_session_id",
    "كاسيو_هيستوري_ستوريد_بلوب_هيستوري_ستوريد_بلوب_هيستوري_ريتريف": "cassio.history.stored_blob_history.StoredBlobHistory.retrieve",
    "كاسيو_هيستوري_ستوريد_بلوب_هيستوري_ستوريد_بلوب_هيستوري_ستور": "cassio.history.stored_blob_history.StoredBlobHistory.store",
    "كاسيو_وتيلس_دب_ينسبيكتيون_تابل_بارتيتيونكي": "cassio.utils.db_inspection.table_partitionkey",
    "كاسيو_وتيلس_دب_ينسبيكتيون_تابل_بريماريكي": "cassio.utils.db_inspection.table_primarykey",
    "كاسيو_وتيلس_دب_ينسبيكتيون_تابل_كلوستيرينجكولومنس": "cassio.utils.db_inspection.table_clusteringcolumns",
}

CASSIO_CONSTS = {
    "كاسيو_إعداد_ASTRA_CLOUD_AUTH_وسيرنام": "cassio.config.ASTRA_CLOUD_AUTH_USERNAME",
    "كاسيو_إعداد_افتراضي_ASTRA_DB_بروتوكول_فيرسيون": "cassio.config.DEFAULT_ASTRA_DB_PROTOCOL_VERSION",
    "كاسيو_إعداد_بوندل_دونلود_افتراضي_GET_بوندل_URL_تيمبلات": "cassio.config.bundle_download.DEFAULT_GET_BUNDLE_URL_TEMPLATE",
    "كاسيو_إعداد_بوندل_ماناجيمينت_إعداد_FILE_NAME": "cassio.config.bundle_management.CONFIG_FILE_NAME",
    "كاسيو_إعداد_دونلوديد_بوندل_FILE_NAME": "cassio.config.DOWNLOADED_BUNDLE_FILE_NAME",
    "كاسيو_تابل_أساس_تابل_أدرج_ROW_CQL_تيمبلات": "cassio.table.base_table.INSERT_ROW_CQL_TEMPLATE",
    "كاسيو_تابل_أساس_تابل_إنشاء_INDEX_CQL_تيمبلات": "cassio.table.base_table.CREATE_INDEX_CQL_TEMPLATE",
    "كاسيو_تابل_أساس_تابل_إنشاء_TABLE_CQL_تيمبلات": "cassio.table.base_table.CREATE_TABLE_CQL_TEMPLATE",
    "كاسيو_تابل_أساس_تابل_احذف_CQL_تيمبلات": "cassio.table.base_table.DELETE_CQL_TEMPLATE",
    "كاسيو_تابل_أساس_تابل_ترونكات_TABLE_CQL_تيمبلات": "cassio.table.base_table.TRUNCATE_TABLE_CQL_TEMPLATE",
    "كاسيو_تابل_أساس_تابل_سيليكت_CQL_تيمبلات": "cassio.table.base_table.SELECT_CQL_TEMPLATE",
    "كاسيو_تابل_كقل_أدرج_ROW_CQL_تيمبلات": "cassio.table.cql.INSERT_ROW_CQL_TEMPLATE",
    "كاسيو_تابل_كقل_إنشاء_INDEX_CQL_بريفيكس": "cassio.table.cql.CREATE_INDEX_CQL_PREFIX",
    "كاسيو_تابل_كقل_إنشاء_INDEX_CQL_تيمبلات": "cassio.table.cql.CREATE_INDEX_CQL_TEMPLATE",
    "كاسيو_تابل_كقل_إنشاء_KEYS_INDEX_CQL_تيمبلات": "cassio.table.cql.CREATE_KEYS_INDEX_CQL_TEMPLATE",
    "كاسيو_تابل_كقل_إنشاء_TABLE_CQL_تيمبلات": "cassio.table.cql.CREATE_TABLE_CQL_TEMPLATE",
    "كاسيو_تابل_كقل_إنشاء_ينتريس_INDEX_CQL_تيمبلات": "cassio.table.cql.CREATE_ENTRIES_INDEX_CQL_TEMPLATE",
    "كاسيو_تابل_كقل_احذف_CQL_تيمبلات": "cassio.table.cql.DELETE_CQL_TEMPLATE",
    "كاسيو_تابل_كقل_ترونكات_TABLE_CQL_تيمبلات": "cassio.table.cql.TRUNCATE_TABLE_CQL_TEMPLATE",
    "كاسيو_تابل_كقل_سيليكت_ANN_CQL_تيمبلات": "cassio.table.cql.SELECT_ANN_CQL_TEMPLATE",
    "كاسيو_تابل_كقل_سيليكت_CQL_تيمبلات": "cassio.table.cql.SELECT_CQL_TEMPLATE",
    "كاسيو_تابل_ميكسينس_فيكتور_سيليكت_ANN_CQL_تيمبلات": "cassio.table.mixins.vector.SELECT_ANN_CQL_TEMPLATE",
    "كاسيو_تابل_ميكسينس_كلوستيريد_احذف_CQL_تيمبلات": "cassio.table.mixins.clustered.DELETE_CQL_TEMPLATE",
    "كاسيو_تابل_ميكسينس_كلوستيريد_سيليكت_CQL_تيمبلات": "cassio.table.mixins.clustered.SELECT_CQL_TEMPLATE",
    "كاسيو_تابل_ميكسينس_ميتاداتا_إنشاء_ينتريس_INDEX_CQL_تيمبلات": "cassio.table.mixins.metadata.CREATE_ENTRIES_INDEX_CQL_TEMPLATE",
    "كاسيو_تابل_ميكسينس_ميتاداتا_سيليكت_CQL_تيمبلات": "cassio.table.mixins.metadata.SELECT_CQL_TEMPLATE",
    "كاسيو_دب_ريدير_مولتي_تابل_كاساندرا_ريدير_سيليكت_CQL_تيمبلات": "cassio.db_reader.multi_table_cassandra_reader.SELECT_CQL_TEMPLATE",
    "كاسيو_فيكتور_فيكتور_تابل_فيكتور_تابل_ديبريكاتيون_ميساج": "cassio.vector.vector_table.VectorTable.DEPRECATION_MESSAGE",
    "كاسيو_كيفالوي_ك_ف_ذاكرة_مؤقتة_KV_ذاكرة_مؤقتة_ديبريكاتيون_ميساج": "cassio.keyvalue.k_v_cache.KVCache.DEPRECATION_MESSAGE",
    "كاسيو_هيستوري_ستوريد_بلوب_هيستوري_ستوريد_بلوب_هيستوري_ديبريكاتيون_ميساج": "cassio.history.stored_blob_history.StoredBlobHistory.DEPRECATION_MESSAGE",
}

IMPORT_MODULES = ['cassio', 'cassio.config', 'cassio.config.bundle_download', 'cassio.config.bundle_management', 'cassio.db_reader.multi_table_cassandra_reader', 'cassio.history.stored_blob_history', 'cassio.keyvalue.k_v_cache', 'cassio.table.base_table', 'cassio.table.cql', 'cassio.table.mixins.base_table', 'cassio.table.mixins.clustered', 'cassio.table.mixins.elastic_key', 'cassio.table.mixins.metadata', 'cassio.table.mixins.type_normalizer', 'cassio.table.mixins.vector', 'cassio.table.query', 'cassio.table.table_types', 'cassio.table.tables', 'cassio.table.utils', 'cassio.utils.db_inspection', 'cassio.utils.vector.distance_metrics', 'cassio.vector.vector_table']
IMPORT_CHECK = r"(?<![\w.])(?:cassio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASSIO_HELP = [
    "# cassio - مكتبة cassio للغة APL",
]

_CASSIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cassio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASSIO_CONSTS:
        return CASSIO_CONSTS[word]
    if word in CASSIO_FUNCS:
        return CASSIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASSIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASSIO_TOKEN.sub(_cassio_replace, text)
