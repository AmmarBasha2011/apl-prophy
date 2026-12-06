"""مولّد تلقائياً — مكتبة prophy لـ APL.

مكتبة prophy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prophy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROPHY_FUNCS = {
    "بروفي_أساس_اري_أساس_اري": "prophy.base_array.base_array",
    "بروفي_أساس_اري_أساس_اري_رتّب": "prophy.base_array.base_array.sort",
    "بروفي_استثناء_بروفي_خطأ": "prophy.exception.ProphyError",
    "بروفي_جينيراتورس_اتحاد_جينيراتور": "prophy.generators.union_generator",
    "بروفي_جينيراتورس_اتحاد_جينيراتور_أضف_اتحاد_ديسكريميناتور_بروبيرتي": "prophy.generators.union_generator.add_union_discriminator_property",
    "بروفي_جينيراتورس_اتحاد_جينيراتور_أضف_اتحاد_سكالار_بروبيرتي": "prophy.generators.union_generator.add_union_scalar_property",
    "بروفي_جينيراتورس_اتحاد_جينيراتور_أضف_اتحاد_كومبوسيت_بروبيرتي": "prophy.generators.union_generator.add_union_composite_property",
    "بروفي_جينيراتورس_اتحاد_جينيراتور_أضف_اتريبوتيس": "prophy.generators.union_generator.add_attributes",
    "بروفي_جينيراتورس_اتحاد_جينيراتور_أضف_بروبيرتيس": "prophy.generators.union_generator.add_properties",
    "بروفي_جينيراتورس_اتحاد_جينيراتور_فاليدات": "prophy.generators.union_generator.validate",
    "بروفي_جينيراتورس_بويلد_كونتينير_طول_فيلد": "prophy.generators.build_container_length_field",
    "بروفي_جينيراتورس_ستروكت_جينيراتور": "prophy.generators.struct_generator",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_أضف_اتريبوتيس": "prophy.generators.struct_generator.add_attributes",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_أضف_بروبيرتيس": "prophy.generators.struct_generator.add_properties",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_أضف_ريبيتيد_بروبيرتي": "prophy.generators.struct_generator.add_repeated_property",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_أضف_سكالار_بروبيرتي": "prophy.generators.struct_generator.add_scalar_property",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_أضف_سيزيرس": "prophy.generators.struct_generator.add_sizers",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_أضف_كومبوسيت_بروبيرتي": "prophy.generators.struct_generator.add_composite_property",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_سوبستيتوت_طول_فيلد": "prophy.generators.struct_generator.substitute_len_field",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_فاليدات": "prophy.generators.struct_generator.validate",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_فاليدات_اند_فيكس_سيزير_اسم": "prophy.generators.struct_generator.validate_and_fix_sizer_name",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_فاليدات_باوند_شيفت": "prophy.generators.struct_generator.validate_bound_shift",
    "بروفي_جينيراتورس_ستروكت_جينيراتور_فاليدات_سيزير_نوع": "prophy.generators.struct_generator.validate_sizer_type",
    "بروفي_جينيراتورس_ينوم_جينيراتور": "prophy.generators.enum_generator",
    "بروفي_جينيراتورس_ينوم_جينيراتور_أضف_اتريبوتيس": "prophy.generators.enum_generator.add_attributes",
    "بروفي_جينيراتورس_ينوم_جينيراتور_فاليدات": "prophy.generators.enum_generator.validate",
    "بروفي_ديسكريبتور_ديسكريبتور_فيلد": "prophy.descriptor.DescriptorField",
    "بروفي_ديسكريبتور_ديسكريبتور_فيلد_يفالوات_كوديكس": "prophy.descriptor.DescriptorField.evaluate_codecs",
    "بروفي_ديسكريبتور_ديكود_اري": "prophy.descriptor.decode_array",
    "بروفي_ديسكريبتور_ديكود_اري_ديليميتير": "prophy.descriptor.decode_array_delimiter",
    "بروفي_ديسكريبتور_ديكود_بايتات": "prophy.descriptor.decode_bytes",
    "بروفي_ديسكريبتور_ديكود_سكالار": "prophy.descriptor.decode_scalar",
    "بروفي_ديسكريبتور_ديكود_كومبوسيت": "prophy.descriptor.decode_composite",
    "بروفي_ديسكريبتور_ديكود_وبتيونال": "prophy.descriptor.decode_optional",
    "بروفي_ديسكريبتور_فيلد_ديسكريبتور": "prophy.descriptor.FieldDescriptor",
    "بروفي_ديسكريبتور_كيند": "prophy.descriptor.kind",
    "بروفي_ديسكريبتور_ينكود_اري": "prophy.descriptor.encode_array",
    "بروفي_ديسكريبتور_ينكود_اري_ديليميتير": "prophy.descriptor.encode_array_delimiter",
    "بروفي_ديسكريبتور_ينكود_بايتات": "prophy.descriptor.encode_bytes",
    "بروفي_ديسكريبتور_ينكود_سكالار": "prophy.descriptor.encode_scalar",
    "بروفي_ديسكريبتور_ينكود_كومبوسيت": "prophy.descriptor.encode_composite",
    "بروفي_ديسكريبتور_ينكود_وبتيونال": "prophy.descriptor.encode_optional",
    "بروفي_سكالار_بروفي_بيانات_وبجيكت": "prophy.scalar.prophy_data_object",
    "بروفي_سكالار_ر_32": "prophy.scalar.r32",
    "بروفي_سكالار_ر_64": "prophy.scalar.r64",
    "بروفي_سكالار_صحيح_مزخرف": "prophy.scalar.int_decorator",
    "بروفي_سكالار_عشري_مزخرف": "prophy.scalar.float_decorator",
    "بروفي_سكالار_نوميريك_مزخرف": "prophy.scalar.numeric_decorator",
    "بروفي_سكالار_و_16": "prophy.scalar.u16",
    "بروفي_سكالار_و_32": "prophy.scalar.u32",
    "بروفي_سكالار_و_64": "prophy.scalar.u64",
    "بروفي_سكالار_و_8": "prophy.scalar.u8",
    "بروفي_سكالار_ي_16": "prophy.scalar.i16",
    "بروفي_سكالار_ي_32": "prophy.scalar.i32",
    "بروفي_سكالار_ي_64": "prophy.scalar.i64",
    "بروفي_سكالار_ي_8": "prophy.scalar.i8",
    "بروفي_سكالار_ينوم": "prophy.scalar.enum",
    "بروفي_سكالار_ينوم_8": "prophy.scalar.enum8",
    "بروفي_سيكس_ريبر_بايتات": "prophy.six.repr_bytes",
    "بروفي_سيكس_ويث_ميتاكلاس": "prophy.six.with_metaclass",
    "بروفي_كومبوسيت_اتحاد": "prophy.composite.union",
    "بروفي_كومبوسيت_اتحاد_جلب_ديسكريميناتيد": "prophy.composite.union.get_discriminated",
    "بروفي_كومبوسيت_اتحاد_ديكود": "prophy.composite.union.decode",
    "بروفي_كومبوسيت_اتحاد_ينكود": "prophy.composite.union.encode",
    "بروفي_كومبوسيت_بايتات": "prophy.composite.bytes_",
    "بروفي_كومبوسيت_ديستانك_إلى_التالي_مولتيبلي": "prophy.composite.distance_to_next_multiply",
    "بروفي_كومبوسيت_ستروكت": "prophy.composite.struct",
    "بروفي_كومبوسيت_ستروكت_باكيد": "prophy.composite.struct_packed",
    "بروفي_كومبوسيت_ستروكت_جلب_ديسكريبتور": "prophy.composite.struct.get_descriptor",
    "بروفي_كومبوسيت_ستروكت_ديكود": "prophy.composite.struct.decode",
    "بروفي_كومبوسيت_ستروكت_ضبط_فيلد": "prophy.composite.struct.set_field",
    "بروفي_كومبوسيت_ستروكت_ينكود": "prophy.composite.struct.encode",
    "بروفي_كومبوسيت_فيلد_إلى_نص": "prophy.composite.field_to_string",
    "بروفي_كومبوسيت_كوديك_كيند": "prophy.composite.codec_kind",
    "بروفي_كومبوسيت_كوديك_كيند_كلاسيفي": "prophy.composite.codec_kind.classify",
    "بروفي_كومبوسيت_كوديك_كيند_هل_اتحاد": "prophy.composite.codec_kind.is_union",
    "بروفي_كومبوسيت_كوديك_كيند_هل_اري": "prophy.composite.codec_kind.is_array",
    "بروفي_كومبوسيت_كوديك_كيند_هل_اري_سيزير": "prophy.composite.codec_kind.is_array_sizer",
    "بروفي_كومبوسيت_كوديك_كيند_هل_بايتات": "prophy.composite.codec_kind.is_bytes",
    "بروفي_كومبوسيت_كوديك_كيند_هل_ستروكت": "prophy.composite.codec_kind.is_struct",
    "بروفي_كومبوسيت_كوديك_كيند_هل_كومبوسيت": "prophy.composite.codec_kind.is_composite",
    "بروفي_كومبوسيت_كوديك_كيند_هل_وبتيونال": "prophy.composite.codec_kind.is_optional",
    "بروفي_كومبوسيت_كوديك_كيند_هل_ينوم": "prophy.composite.codec_kind.is_enum",
    "بروفي_كونتينير_اري": "prophy.container.array",
    "بروفي_كونتينير_باوند_سكالار_اري": "prophy.container.bound_scalar_array",
    "بروفي_كونتينير_باوند_سكالار_اري_أدرج": "prophy.container.bound_scalar_array.insert",
    "بروفي_كونتينير_باوند_سكالار_اري_ألحق": "prophy.container.bound_scalar_array.append",
    "بروفي_كونتينير_باوند_سكالار_اري_احذف": "prophy.container.bound_scalar_array.remove",
    "بروفي_كونتينير_باوند_سكالار_اري_مدّد": "prophy.container.bound_scalar_array.extend",
    "بروفي_كونتينير_باوند_كومبوسيت_اري": "prophy.container.bound_composite_array",
    "بروفي_كونتينير_باوند_كومبوسيت_اري_أضف": "prophy.container.bound_composite_array.add",
    "بروفي_كونتينير_باوند_كومبوسيت_اري_مدّد": "prophy.container.bound_composite_array.extend",
    "بروفي_كونتينير_ثابت_سكالار_اري": "prophy.container.fixed_scalar_array",
    "بروفي_كونتينير_ثابت_كومبوسيت_اري": "prophy.container.fixed_composite_array",
    "بروفي_كونتينير_ديكود_سكالار_اري": "prophy.container.decode_scalar_array",
    "بروفي_كونتينير_سكالار_اري_يق": "prophy.container.scalar_array_eq",
    "بروفي_كونتينير_كومبوسيت_اري_يق": "prophy.container.composite_array_eq",
}

PROPHY_CONSTS = {
    "بروفي_كومبوسيت_كوديك_كيند_ARRAY": "prophy.composite.codec_kind.ARRAY",
    "بروفي_كومبوسيت_كوديك_كيند_ARRAY_SIZER": "prophy.composite.codec_kind.ARRAY_SIZER",
    "بروفي_كومبوسيت_كوديك_كيند_BYTES": "prophy.composite.codec_kind.BYTES",
    "بروفي_كومبوسيت_كوديك_كيند_سكالار": "prophy.composite.codec_kind.SCALAR",
    "بروفي_كومبوسيت_كوديك_كيند_كومبوسيت": "prophy.composite.codec_kind.COMPOSITE",
    "بروفي_كومبوسيت_كوديك_كيند_وبتيونال": "prophy.composite.codec_kind.OPTIONAL",
}

IMPORT_MODULES = ['prophy', 'prophy.base_array', 'prophy.composite', 'prophy.container', 'prophy.descriptor', 'prophy.exception', 'prophy.generators', 'prophy.optional', 'prophy.scalar', 'prophy.six']
IMPORT_CHECK = r"(?<![\w.])(?:prophy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROPHY_HELP = [
    "# prophy - مكتبة prophy للغة APL",
]

_PROPHY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prophy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROPHY_CONSTS:
        return PROPHY_CONSTS[word]
    if word in PROPHY_FUNCS:
        return PROPHY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROPHY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROPHY_TOKEN.sub(_prophy_replace, text)
