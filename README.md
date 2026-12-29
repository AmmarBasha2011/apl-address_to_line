Last updated: 2026-12-24

# مكتبة address_to_line للغة APL

مكتبة address_to_line للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `address_to_line`.

## التثبيت

```
عمار مكتبة تحميل address_to_line
```

أو من داخل مشروعك:

```apl
استورد address_to_line
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `address_to_line`، فلازم تكون متسطبة:

```
pip install address-to-line
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 20، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير` | `address_to_line.sections.SectionHeader` | دالة |
| `ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير_تابل` | `address_to_line.sections.SectionHeaderTable` | دالة |
| `ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير_تابل_برينت` | `address_to_line.sections.SectionHeaderTable.print` | دالة |
| `ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير_تابل_جلب_سيكتيون_هيدير` | `address_to_line.sections.SectionHeaderTable.get_section_header` | دالة |
| `ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير_فروم_سطر` | `address_to_line.sections.SectionHeader.from_line` | دالة |
| `ادريس_تو_لاين_سيكتيونس_سيكتيون_هيدير_يحتوي` | `address_to_line.sections.SectionHeader.contains` | دالة |
| `ادريس_تو_لاين_فورمات_ادريس_إلى_صحيح` | `address_to_line.format.address_to_int` | دالة |
| `ادريس_تو_لاين_فورمات_ادريس_إلى_نص` | `address_to_line.format.address_to_str` | دالة |
| `ادريس_تو_لاين_فونكتيونس_ادريس_إلى_وفسيت` | `address_to_line.functions.address_to_offset` | دالة |
| `ادريس_تو_لاين_فونكتيونس_ريسولف_ساورك_لوكاتيونس` | `address_to_line.functions.resolve_source_locations` | دالة |
| `ادريس_تو_لاين_فونكتيونس_ساورك_لوكاتيون` | `address_to_line.functions.SourceLocation` | دالة |
| `ادريس_تو_لاين_مابس_ميموري_ريجيون` | `address_to_line.maps.MemoryRegion` | دالة |
| `ادريس_تو_لاين_مابس_ميموري_ريجيون_باكيد_حسب_ملف` | `address_to_line.maps.MemoryRegion.backed_by_file` | دالة |
| `ادريس_تو_لاين_مابس_ميموري_ريجيون_فروم_سطر` | `address_to_line.maps.MemoryRegion.from_line` | دالة |
| `ادريس_تو_لاين_مابس_ميموري_ريجيون_وفسيت` | `address_to_line.maps.MemoryRegion.offset` | دالة |
| `ادريس_تو_لاين_مابس_ميموري_ريجيون_وفسيت_ينتو_ملف` | `address_to_line.maps.MemoryRegion.offset_into_file` | دالة |
| `ادريس_تو_لاين_مابس_ميموري_ريجيون_يحتوي` | `address_to_line.maps.MemoryRegion.contains` | دالة |
| `ادريس_تو_لاين_مابس_ميموري_طبّق` | `address_to_line.maps.MemoryMap` | دالة |
| `ادريس_تو_لاين_مابس_ميموري_طبّق_جلب_ريجيون` | `address_to_line.maps.MemoryMap.get_region` | دالة |
| `ادريس_تو_لاين_مابس_ميموري_طبّق_مميز_فيليناميس` | `address_to_line.maps.MemoryMap.distinct_filenames` | دالة |
| `ادريس_تو_لاين_سيكتيونس_PIPE` | `address_to_line.sections.PIPE` | ثابت |
