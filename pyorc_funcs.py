"""مولّد تلقائياً — مكتبة pyorc لـ APL.

مكتبة pyorc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyorc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYORC_FUNCS = {
    "بيورك_ORC_فيرسيون_معلومات": "pyorc.ORCVersionInfo",
    "بيورك_بروتوبوف_فيرسيون_معلومات": "pyorc.ProtobufVersionInfo",
    "بيورك_بريديكاتيس_محمول": "pyorc.predicates.Predicate",
    "بيورك_بريديكاتيس_محمول_كولومن": "pyorc.predicates.PredicateColumn",
    "بيورك_بريديكاتيس_وبيراتور": "pyorc.predicates.Operator",
    "بيورك_تيبيديسكريبتيون_اتحاد": "pyorc.typedescription.Union",
    "بيورك_تيبيديسكريبتيون_اتحاد_ضبط_كولومن_يد": "pyorc.typedescription.Union.set_column_id",
    "بيورك_تيبيديسكريبتيون_اري": "pyorc.typedescription.Array",
    "بيورك_تيبيديسكريبتيون_اري_ضبط_كولومن_يد": "pyorc.typedescription.Array.set_column_id",
    "بيورك_تيبيديسكريبتيون_بولين": "pyorc.typedescription.Boolean",
    "بيورك_تيبيديسكريبتيون_بيج_صحيح": "pyorc.typedescription.BigInt",
    "بيورك_تيبيديسكريبتيون_بيناري": "pyorc.typedescription.Binary",
    "بيورك_تيبيديسكريبتيون_تاريخ": "pyorc.typedescription.Date",
    "بيورك_تيبيديسكريبتيون_تيميستامب": "pyorc.typedescription.Timestamp",
    "بيورك_تيبيديسكريبتيون_تيميستامب_ينستانت": "pyorc.typedescription.TimestampInstant",
    "بيورك_تيبيديسكريبتيون_تيني_صحيح": "pyorc.typedescription.TinyInt",
    "بيورك_تيبيديسكريبتيون_حرف": "pyorc.typedescription.Char",
    "بيورك_تيبيديسكريبتيون_داوبل": "pyorc.typedescription.Double",
    "بيورك_تيبيديسكريبتيون_ديسيمال": "pyorc.typedescription.Decimal",
    "بيورك_تيبيديسكريبتيون_ستروكت": "pyorc.typedescription.Struct",
    "بيورك_تيبيديسكريبتيون_ستروكت_جد_كولومن_يد": "pyorc.typedescription.Struct.find_column_id",
    "بيورك_تيبيديسكريبتيون_ستروكت_ضبط_كولومن_يد": "pyorc.typedescription.Struct.set_column_id",
    "بيورك_تيبيديسكريبتيون_سمال_صحيح": "pyorc.typedescription.SmallInt",
    "بيورك_تيبيديسكريبتيون_صحيح": "pyorc.typedescription.Int",
    "بيورك_تيبيديسكريبتيون_طبّق": "pyorc.typedescription.Map",
    "بيورك_تيبيديسكريبتيون_طبّق_ضبط_كولومن_يد": "pyorc.typedescription.Map.set_column_id",
    "بيورك_تيبيديسكريبتيون_عشري": "pyorc.typedescription.Float",
    "بيورك_تيبيديسكريبتيون_فار_حرف": "pyorc.typedescription.VarChar",
    "بيورك_تيبيديسكريبتيون_نص": "pyorc.typedescription.String",
    "بيورك_تيبيديسكريبتيون_نوع_ديسكريبتيون": "pyorc.typedescription.TypeDescription",
    "بيورك_تيبيديسكريبتيون_نوع_ديسكريبتيون_جد_كولومن_يد": "pyorc.typedescription.TypeDescription.find_column_id",
    "بيورك_تيبيديسكريبتيون_نوع_ديسكريبتيون_ضبط_اتريبوتيس": "pyorc.typedescription.TypeDescription.set_attributes",
    "بيورك_تيبيديسكريبتيون_نوع_ديسكريبتيون_ضبط_كولومن_يد": "pyorc.typedescription.TypeDescription.set_column_id",
    "بيورك_تيبيديسكريبتيون_نوع_ديسكريبتيون_فروم_نص": "pyorc.typedescription.TypeDescription.from_string",
    "بيورك_ريدير_ريدير": "pyorc.reader.Reader",
    "بيورك_ريدير_ريدير_اقرأ_ستريب": "pyorc.reader.Reader.read_stripe",
    "بيورك_ريدير_ريدير_تكرار_ستريبيس": "pyorc.reader.Reader.iter_stripes",
    "بيورك_ريدير_ستريب": "pyorc.reader.Stripe",
    "بيورك_ريدير_كولومن": "pyorc.reader.Column",
    "بيورك_كونفيرتيرس_ORC_كونفيرتير": "pyorc.converters.ORCConverter",
    "بيورك_كونفيرتيرس_ORC_كونفيرتير_إلى_ورك": "pyorc.converters.ORCConverter.to_orc",
    "بيورك_كونفيرتيرس_ORC_كونفيرتير_فروم_ورك": "pyorc.converters.ORCConverter.from_orc",
    "بيورك_كونفيرتيرس_تاريخ_كونفيرتير": "pyorc.converters.DateConverter",
    "بيورك_كونفيرتيرس_تاريخ_كونفيرتير_إلى_ورك": "pyorc.converters.DateConverter.to_orc",
    "بيورك_كونفيرتيرس_تاريخ_كونفيرتير_فروم_ورك": "pyorc.converters.DateConverter.from_orc",
    "بيورك_كونفيرتيرس_تيميستامب_كونفيرتير": "pyorc.converters.TimestampConverter",
    "بيورك_كونفيرتيرس_تيميستامب_كونفيرتير_إلى_ورك": "pyorc.converters.TimestampConverter.to_orc",
    "بيورك_كونفيرتيرس_تيميستامب_كونفيرتير_فروم_ورك": "pyorc.converters.TimestampConverter.from_orc",
    "بيورك_كونفيرتيرس_ديسيمال_كونفيرتير": "pyorc.converters.DecimalConverter",
    "بيورك_كونفيرتيرس_ديسيمال_كونفيرتير_إلى_ورك": "pyorc.converters.DecimalConverter.to_orc",
    "بيورك_كونفيرتيرس_ديسيمال_كونفيرتير_فروم_ورك": "pyorc.converters.DecimalConverter.from_orc",
    "بيورك_وريتير_وريتير": "pyorc.writer.Writer",
    "بيورك_وريتير_وريتير_أغلق": "pyorc.writer.Writer.close",
    "بيورك_وريتير_وريتير_ضبط_وسير_ميتاداتا": "pyorc.writer.Writer.set_user_metadata",
    "بيورك_يرورس_ORC_خطأ": "pyorc.errors.ORCError",
    "بيورك_يرورس_بارس_خطأ": "pyorc.errors.ParseError",
    "بيورك_ينومس_ستروكت_ريبر": "pyorc.enums.StructRepr",
    "بيورك_ينومس_كومبريسيون_ستراتيجي": "pyorc.enums.CompressionStrategy",
    "بيورك_ينومس_كومبريسيون_كيند": "pyorc.enums.CompressionKind",
    "بيورك_ينومس_نوع_كيند": "pyorc.enums.TypeKind",
    "بيورك_ينومس_نوع_كيند_يملك_قيمة": "pyorc.enums.TypeKind.has_value",
    "بيورك_ينومس_وريتير_فيرسيون": "pyorc.enums.WriterVersion",
}

PYORC_CONSTS = {
    "بيورك_بريديكاتيس_وبيراتور_AND": "pyorc.predicates.Operator.AND",
    "بيورك_بريديكاتيس_وبيراتور_EQ": "pyorc.predicates.Operator.EQ",
    "بيورك_بريديكاتيس_وبيراتور_LE": "pyorc.predicates.Operator.LE",
    "بيورك_بريديكاتيس_وبيراتور_LT": "pyorc.predicates.Operator.LT",
    "بيورك_بريديكاتيس_وبيراتور_NOT": "pyorc.predicates.Operator.NOT",
    "بيورك_بريديكاتيس_وبيراتور_OR": "pyorc.predicates.Operator.OR",
    "بيورك_ريدير_TYPE_تشيكينج": "pyorc.reader.TYPE_CHECKING",
    "بيورك_وريتير_TYPE_تشيكينج": "pyorc.writer.TYPE_CHECKING",
    "بيورك_ينومس_ستروكت_ريبر_DICT": "pyorc.enums.StructRepr.DICT",
    "بيورك_ينومس_ستروكت_ريبر_TUPLE": "pyorc.enums.StructRepr.TUPLE",
    "بيورك_ينومس_كومبريسيون_ستراتيجي_SPEED": "pyorc.enums.CompressionStrategy.SPEED",
    "بيورك_ينومس_كومبريسيون_ستراتيجي_كومبريسيون": "pyorc.enums.CompressionStrategy.COMPRESSION",
    "بيورك_ينومس_كومبريسيون_كيند_LZ4": "pyorc.enums.CompressionKind.LZ4",
    "بيورك_ينومس_كومبريسيون_كيند_LZO": "pyorc.enums.CompressionKind.LZO",
    "بيورك_ينومس_كومبريسيون_كيند_NONE": "pyorc.enums.CompressionKind.NONE",
    "بيورك_ينومس_كومبريسيون_كيند_ZLIB": "pyorc.enums.CompressionKind.ZLIB",
    "بيورك_ينومس_كومبريسيون_كيند_ZSTD": "pyorc.enums.CompressionKind.ZSTD",
    "بيورك_ينومس_كومبريسيون_كيند_سنابي": "pyorc.enums.CompressionKind.SNAPPY",
    "بيورك_ينومس_نوع_كيند_BYTE": "pyorc.enums.TypeKind.BYTE",
    "بيورك_ينومس_نوع_كيند_CHAR": "pyorc.enums.TypeKind.CHAR",
    "بيورك_ينومس_نوع_كيند_DATE": "pyorc.enums.TypeKind.DATE",
    "بيورك_ينومس_نوع_كيند_FLOAT": "pyorc.enums.TypeKind.FLOAT",
    "بيورك_ينومس_نوع_كيند_INT": "pyorc.enums.TypeKind.INT",
    "بيورك_ينومس_نوع_كيند_LIST": "pyorc.enums.TypeKind.LIST",
    "بيورك_ينومس_نوع_كيند_LONG": "pyorc.enums.TypeKind.LONG",
    "بيورك_ينومس_نوع_كيند_MAP": "pyorc.enums.TypeKind.MAP",
    "بيورك_ينومس_نوع_كيند_SHORT": "pyorc.enums.TypeKind.SHORT",
    "بيورك_ينومس_نوع_كيند_UNION": "pyorc.enums.TypeKind.UNION",
    "بيورك_ينومس_نوع_كيند_بولين": "pyorc.enums.TypeKind.BOOLEAN",
    "بيورك_ينومس_نوع_كيند_بيناري": "pyorc.enums.TypeKind.BINARY",
    "بيورك_ينومس_نوع_كيند_تيميستامب": "pyorc.enums.TypeKind.TIMESTAMP",
    "بيورك_ينومس_نوع_كيند_تيميستامب_ينستانت": "pyorc.enums.TypeKind.TIMESTAMP_INSTANT",
    "بيورك_ينومس_نوع_كيند_داوبل": "pyorc.enums.TypeKind.DOUBLE",
    "بيورك_ينومس_نوع_كيند_ديسيمال": "pyorc.enums.TypeKind.DECIMAL",
    "بيورك_ينومس_نوع_كيند_ستروكت": "pyorc.enums.TypeKind.STRUCT",
    "بيورك_ينومس_نوع_كيند_فارتشار": "pyorc.enums.TypeKind.VARCHAR",
    "بيورك_ينومس_نوع_كيند_نص": "pyorc.enums.TypeKind.STRING",
    "بيورك_ينومس_وريتير_فيرسيون_HIVE_12055": "pyorc.enums.WriterVersion.HIVE_12055",
    "بيورك_ينومس_وريتير_فيرسيون_HIVE_13083": "pyorc.enums.WriterVersion.HIVE_13083",
    "بيورك_ينومس_وريتير_فيرسيون_HIVE_4243": "pyorc.enums.WriterVersion.HIVE_4243",
    "بيورك_ينومس_وريتير_فيرسيون_HIVE_8732": "pyorc.enums.WriterVersion.HIVE_8732",
    "بيورك_ينومس_وريتير_فيرسيون_ORC_101": "pyorc.enums.WriterVersion.ORC_101",
    "بيورك_ينومس_وريتير_فيرسيون_ORC_135": "pyorc.enums.WriterVersion.ORC_135",
    "بيورك_ينومس_وريتير_فيرسيون_ORC_14": "pyorc.enums.WriterVersion.ORC_14",
    "بيورك_ينومس_وريتير_فيرسيون_ORC_203": "pyorc.enums.WriterVersion.ORC_203",
    "بيورك_ينومس_وريتير_فيرسيون_ORC_517": "pyorc.enums.WriterVersion.ORC_517",
    "بيورك_ينومس_وريتير_فيرسيون_وريجينال": "pyorc.enums.WriterVersion.ORIGINAL",
}

IMPORT_MODULES = ['pyorc', 'pyorc.converters', 'pyorc.enums', 'pyorc.errors', 'pyorc.predicates', 'pyorc.reader', 'pyorc.typedescription', 'pyorc.writer']
IMPORT_CHECK = r"(?<![\w.])(?:pyorc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYORC_HELP = [
    "# pyorc - مكتبة pyorc للغة APL",
]

_PYORC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyorc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYORC_CONSTS:
        return PYORC_CONSTS[word]
    if word in PYORC_FUNCS:
        return PYORC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYORC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYORC_TOKEN.sub(_pyorc_replace, text)
