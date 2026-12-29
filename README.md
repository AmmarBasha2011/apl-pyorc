Last updated: 2026-12-07

# مكتبة pyorc للغة APL

مكتبة pyorc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyorc`.

## التثبيت

```
عمار مكتبة تحميل pyorc
```

أو من داخل مشروعك:

```apl
استورد pyorc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyorc`، فلازم تكون متسطبة:

```
pip install pyorc
```

## الكلمات اللي بتضيفها

**109 عنصراً عربياً** (الدوال: 62، الثوابت: 47).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيورك_ORC_فيرسيون_معلومات` | `pyorc.ORCVersionInfo` | دالة |
| `بيورك_بروتوبوف_فيرسيون_معلومات` | `pyorc.ProtobufVersionInfo` | دالة |
| `بيورك_بريديكاتيس_محمول` | `pyorc.predicates.Predicate` | دالة |
| `بيورك_بريديكاتيس_محمول_كولومن` | `pyorc.predicates.PredicateColumn` | دالة |
| `بيورك_بريديكاتيس_وبيراتور` | `pyorc.predicates.Operator` | دالة |
| `بيورك_تيبيديسكريبتيون_اتحاد` | `pyorc.typedescription.Union` | دالة |
| `بيورك_تيبيديسكريبتيون_اتحاد_ضبط_كولومن_يد` | `pyorc.typedescription.Union.set_column_id` | دالة |
| `بيورك_تيبيديسكريبتيون_اري` | `pyorc.typedescription.Array` | دالة |
| `بيورك_تيبيديسكريبتيون_اري_ضبط_كولومن_يد` | `pyorc.typedescription.Array.set_column_id` | دالة |
| `بيورك_تيبيديسكريبتيون_بولين` | `pyorc.typedescription.Boolean` | دالة |
| `بيورك_تيبيديسكريبتيون_بيج_صحيح` | `pyorc.typedescription.BigInt` | دالة |
| `بيورك_تيبيديسكريبتيون_بيناري` | `pyorc.typedescription.Binary` | دالة |
| `بيورك_تيبيديسكريبتيون_تاريخ` | `pyorc.typedescription.Date` | دالة |
| `بيورك_تيبيديسكريبتيون_تيميستامب` | `pyorc.typedescription.Timestamp` | دالة |
| `بيورك_تيبيديسكريبتيون_تيميستامب_ينستانت` | `pyorc.typedescription.TimestampInstant` | دالة |
| `بيورك_تيبيديسكريبتيون_تيني_صحيح` | `pyorc.typedescription.TinyInt` | دالة |
| `بيورك_تيبيديسكريبتيون_حرف` | `pyorc.typedescription.Char` | دالة |
| `بيورك_تيبيديسكريبتيون_داوبل` | `pyorc.typedescription.Double` | دالة |
| `بيورك_تيبيديسكريبتيون_ديسيمال` | `pyorc.typedescription.Decimal` | دالة |
| `بيورك_تيبيديسكريبتيون_ستروكت` | `pyorc.typedescription.Struct` | دالة |
| `بيورك_تيبيديسكريبتيون_ستروكت_جد_كولومن_يد` | `pyorc.typedescription.Struct.find_column_id` | دالة |
| `بيورك_تيبيديسكريبتيون_ستروكت_ضبط_كولومن_يد` | `pyorc.typedescription.Struct.set_column_id` | دالة |
| `بيورك_تيبيديسكريبتيون_سمال_صحيح` | `pyorc.typedescription.SmallInt` | دالة |
| `بيورك_تيبيديسكريبتيون_صحيح` | `pyorc.typedescription.Int` | دالة |
| `بيورك_تيبيديسكريبتيون_طبّق` | `pyorc.typedescription.Map` | دالة |
| `بيورك_تيبيديسكريبتيون_طبّق_ضبط_كولومن_يد` | `pyorc.typedescription.Map.set_column_id` | دالة |
| `بيورك_تيبيديسكريبتيون_عشري` | `pyorc.typedescription.Float` | دالة |
| `بيورك_تيبيديسكريبتيون_فار_حرف` | `pyorc.typedescription.VarChar` | دالة |
| `بيورك_تيبيديسكريبتيون_نص` | `pyorc.typedescription.String` | دالة |
| `بيورك_تيبيديسكريبتيون_نوع_ديسكريبتيون` | `pyorc.typedescription.TypeDescription` | دالة |
| `بيورك_تيبيديسكريبتيون_نوع_ديسكريبتيون_جد_كولومن_يد` | `pyorc.typedescription.TypeDescription.find_column_id` | دالة |
| `بيورك_تيبيديسكريبتيون_نوع_ديسكريبتيون_ضبط_اتريبوتيس` | `pyorc.typedescription.TypeDescription.set_attributes` | دالة |
| `بيورك_تيبيديسكريبتيون_نوع_ديسكريبتيون_ضبط_كولومن_يد` | `pyorc.typedescription.TypeDescription.set_column_id` | دالة |
| `بيورك_تيبيديسكريبتيون_نوع_ديسكريبتيون_فروم_نص` | `pyorc.typedescription.TypeDescription.from_string` | دالة |
| `بيورك_ريدير_ريدير` | `pyorc.reader.Reader` | دالة |
| `بيورك_ريدير_ريدير_اقرأ_ستريب` | `pyorc.reader.Reader.read_stripe` | دالة |
| `بيورك_ريدير_ريدير_تكرار_ستريبيس` | `pyorc.reader.Reader.iter_stripes` | دالة |
| `بيورك_ريدير_ستريب` | `pyorc.reader.Stripe` | دالة |
| `بيورك_ريدير_كولومن` | `pyorc.reader.Column` | دالة |
| `بيورك_كونفيرتيرس_ORC_كونفيرتير` | `pyorc.converters.ORCConverter` | دالة |
| `بيورك_كونفيرتيرس_ORC_كونفيرتير_إلى_ورك` | `pyorc.converters.ORCConverter.to_orc` | دالة |
| `بيورك_كونفيرتيرس_ORC_كونفيرتير_فروم_ورك` | `pyorc.converters.ORCConverter.from_orc` | دالة |
| `بيورك_كونفيرتيرس_تاريخ_كونفيرتير` | `pyorc.converters.DateConverter` | دالة |
| `بيورك_كونفيرتيرس_تاريخ_كونفيرتير_إلى_ورك` | `pyorc.converters.DateConverter.to_orc` | دالة |
| `بيورك_كونفيرتيرس_تاريخ_كونفيرتير_فروم_ورك` | `pyorc.converters.DateConverter.from_orc` | دالة |
| `بيورك_كونفيرتيرس_تيميستامب_كونفيرتير` | `pyorc.converters.TimestampConverter` | دالة |
| `بيورك_كونفيرتيرس_تيميستامب_كونفيرتير_إلى_ورك` | `pyorc.converters.TimestampConverter.to_orc` | دالة |
| `بيورك_كونفيرتيرس_تيميستامب_كونفيرتير_فروم_ورك` | `pyorc.converters.TimestampConverter.from_orc` | دالة |
| `بيورك_كونفيرتيرس_ديسيمال_كونفيرتير` | `pyorc.converters.DecimalConverter` | دالة |
| `بيورك_كونفيرتيرس_ديسيمال_كونفيرتير_إلى_ورك` | `pyorc.converters.DecimalConverter.to_orc` | دالة |
| `بيورك_كونفيرتيرس_ديسيمال_كونفيرتير_فروم_ورك` | `pyorc.converters.DecimalConverter.from_orc` | دالة |
| `بيورك_وريتير_وريتير` | `pyorc.writer.Writer` | دالة |
| `بيورك_وريتير_وريتير_أغلق` | `pyorc.writer.Writer.close` | دالة |
| `بيورك_وريتير_وريتير_ضبط_وسير_ميتاداتا` | `pyorc.writer.Writer.set_user_metadata` | دالة |
| `بيورك_يرورس_ORC_خطأ` | `pyorc.errors.ORCError` | دالة |
| `بيورك_يرورس_بارس_خطأ` | `pyorc.errors.ParseError` | دالة |
| `بيورك_ينومس_ستروكت_ريبر` | `pyorc.enums.StructRepr` | دالة |
| `بيورك_ينومس_كومبريسيون_ستراتيجي` | `pyorc.enums.CompressionStrategy` | دالة |
| `بيورك_ينومس_كومبريسيون_كيند` | `pyorc.enums.CompressionKind` | دالة |
| `بيورك_ينومس_نوع_كيند` | `pyorc.enums.TypeKind` | دالة |
| `بيورك_ينومس_نوع_كيند_يملك_قيمة` | `pyorc.enums.TypeKind.has_value` | دالة |
| `بيورك_ينومس_وريتير_فيرسيون` | `pyorc.enums.WriterVersion` | دالة |
| `بيورك_بريديكاتيس_وبيراتور_AND` | `pyorc.predicates.Operator.AND` | ثابت |
| `بيورك_بريديكاتيس_وبيراتور_EQ` | `pyorc.predicates.Operator.EQ` | ثابت |
| `بيورك_بريديكاتيس_وبيراتور_LE` | `pyorc.predicates.Operator.LE` | ثابت |
| `بيورك_بريديكاتيس_وبيراتور_LT` | `pyorc.predicates.Operator.LT` | ثابت |
| `بيورك_بريديكاتيس_وبيراتور_NOT` | `pyorc.predicates.Operator.NOT` | ثابت |
| `بيورك_بريديكاتيس_وبيراتور_OR` | `pyorc.predicates.Operator.OR` | ثابت |
| `بيورك_ريدير_TYPE_تشيكينج` | `pyorc.reader.TYPE_CHECKING` | ثابت |
| `بيورك_وريتير_TYPE_تشيكينج` | `pyorc.writer.TYPE_CHECKING` | ثابت |
| `بيورك_ينومس_ستروكت_ريبر_DICT` | `pyorc.enums.StructRepr.DICT` | ثابت |
| `بيورك_ينومس_ستروكت_ريبر_TUPLE` | `pyorc.enums.StructRepr.TUPLE` | ثابت |
| `بيورك_ينومس_كومبريسيون_ستراتيجي_SPEED` | `pyorc.enums.CompressionStrategy.SPEED` | ثابت |
| `بيورك_ينومس_كومبريسيون_ستراتيجي_كومبريسيون` | `pyorc.enums.CompressionStrategy.COMPRESSION` | ثابت |
| `بيورك_ينومس_كومبريسيون_كيند_LZ4` | `pyorc.enums.CompressionKind.LZ4` | ثابت |
| `بيورك_ينومس_كومبريسيون_كيند_LZO` | `pyorc.enums.CompressionKind.LZO` | ثابت |
| `بيورك_ينومس_كومبريسيون_كيند_NONE` | `pyorc.enums.CompressionKind.NONE` | ثابت |
| `بيورك_ينومس_كومبريسيون_كيند_ZLIB` | `pyorc.enums.CompressionKind.ZLIB` | ثابت |
| `بيورك_ينومس_كومبريسيون_كيند_ZSTD` | `pyorc.enums.CompressionKind.ZSTD` | ثابت |
| `بيورك_ينومس_كومبريسيون_كيند_سنابي` | `pyorc.enums.CompressionKind.SNAPPY` | ثابت |
| `بيورك_ينومس_نوع_كيند_BYTE` | `pyorc.enums.TypeKind.BYTE` | ثابت |
| `بيورك_ينومس_نوع_كيند_CHAR` | `pyorc.enums.TypeKind.CHAR` | ثابت |
| `بيورك_ينومس_نوع_كيند_DATE` | `pyorc.enums.TypeKind.DATE` | ثابت |
| `بيورك_ينومس_نوع_كيند_FLOAT` | `pyorc.enums.TypeKind.FLOAT` | ثابت |
| `بيورك_ينومس_نوع_كيند_INT` | `pyorc.enums.TypeKind.INT` | ثابت |
| `بيورك_ينومس_نوع_كيند_LIST` | `pyorc.enums.TypeKind.LIST` | ثابت |
| `بيورك_ينومس_نوع_كيند_LONG` | `pyorc.enums.TypeKind.LONG` | ثابت |
| `بيورك_ينومس_نوع_كيند_MAP` | `pyorc.enums.TypeKind.MAP` | ثابت |
| `بيورك_ينومس_نوع_كيند_SHORT` | `pyorc.enums.TypeKind.SHORT` | ثابت |
| `بيورك_ينومس_نوع_كيند_UNION` | `pyorc.enums.TypeKind.UNION` | ثابت |
| `بيورك_ينومس_نوع_كيند_بولين` | `pyorc.enums.TypeKind.BOOLEAN` | ثابت |
| `بيورك_ينومس_نوع_كيند_بيناري` | `pyorc.enums.TypeKind.BINARY` | ثابت |
| `بيورك_ينومس_نوع_كيند_تيميستامب` | `pyorc.enums.TypeKind.TIMESTAMP` | ثابت |
| `بيورك_ينومس_نوع_كيند_تيميستامب_ينستانت` | `pyorc.enums.TypeKind.TIMESTAMP_INSTANT` | ثابت |
| `بيورك_ينومس_نوع_كيند_داوبل` | `pyorc.enums.TypeKind.DOUBLE` | ثابت |
| `بيورك_ينومس_نوع_كيند_ديسيمال` | `pyorc.enums.TypeKind.DECIMAL` | ثابت |
| `بيورك_ينومس_نوع_كيند_ستروكت` | `pyorc.enums.TypeKind.STRUCT` | ثابت |
| `بيورك_ينومس_نوع_كيند_فارتشار` | `pyorc.enums.TypeKind.VARCHAR` | ثابت |
| `بيورك_ينومس_نوع_كيند_نص` | `pyorc.enums.TypeKind.STRING` | ثابت |
| `بيورك_ينومس_وريتير_فيرسيون_HIVE_12055` | `pyorc.enums.WriterVersion.HIVE_12055` | ثابت |
| `بيورك_ينومس_وريتير_فيرسيون_HIVE_13083` | `pyorc.enums.WriterVersion.HIVE_13083` | ثابت |
| `بيورك_ينومس_وريتير_فيرسيون_HIVE_4243` | `pyorc.enums.WriterVersion.HIVE_4243` | ثابت |
| `بيورك_ينومس_وريتير_فيرسيون_HIVE_8732` | `pyorc.enums.WriterVersion.HIVE_8732` | ثابت |
| `بيورك_ينومس_وريتير_فيرسيون_ORC_101` | `pyorc.enums.WriterVersion.ORC_101` | ثابت |
| `بيورك_ينومس_وريتير_فيرسيون_ORC_135` | `pyorc.enums.WriterVersion.ORC_135` | ثابت |
| `بيورك_ينومس_وريتير_فيرسيون_ORC_14` | `pyorc.enums.WriterVersion.ORC_14` | ثابت |
| `بيورك_ينومس_وريتير_فيرسيون_ORC_203` | `pyorc.enums.WriterVersion.ORC_203` | ثابت |
| `بيورك_ينومس_وريتير_فيرسيون_ORC_517` | `pyorc.enums.WriterVersion.ORC_517` | ثابت |
| `بيورك_ينومس_وريتير_فيرسيون_وريجينال` | `pyorc.enums.WriterVersion.ORIGINAL` | ثابت |
