Last updated: 2026-12-08

# مكتبة gps_toolkit_py للغة APL

مكتبة gps_tools للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gps_tools`.

## التثبيت

```
عمار مكتبة تحميل gps_toolkit_py
```

أو من داخل مشروعك:

```apl
استورد gps_tools
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gps_tools`، فلازم تكون متسطبة:

```
pip install gps-toolkit-py
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 46، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جبس_تولس_ديستانك_بيرينج` | `gps_tools.distance.bearing` | دالة |
| `جبس_تولس_ديستانك_ديستيناتيون_بوينت` | `gps_tools.distance.destination_point` | دالة |
| `جبس_تولس_ديستانك_فينسينتي_ديستانك` | `gps_tools.distance.vincenty_distance` | دالة |
| `جبس_تولس_ديستانك_مسار_ديستانك` | `gps_tools.distance.path_distance` | دالة |
| `جبس_تولس_ديستانك_ميدبوينت` | `gps_tools.distance.midpoint` | دالة |
| `جبس_تولس_ديستانك_هافيرسين_ديستانك` | `gps_tools.distance.haversine_distance` | دالة |
| `جبس_تولس_كالكولاتيونس_كالكولات_بوكس` | `gps_tools.calculations.calculate_bbox` | دالة |
| `جبس_تولس_كالكولاتيونس_كالكولات_ديستانك` | `gps_tools.calculations.calculate_distance` | دالة |
| `جبس_تولس_كالكولاتيونس_كالكولات_ديستيناتيون` | `gps_tools.calculations.calculate_destination` | دالة |
| `جبس_تولس_كالكولاتيونس_كالكولات_سينترويد` | `gps_tools.calculations.calculate_centroid` | دالة |
| `جبس_تولس_كالكولاتيونس_كالكولات_مسار_ديستانك` | `gps_tools.calculations.calculate_path_distance` | دالة |
| `جبس_تولس_كالكولاتيونس_نورماليز_لونجيتود` | `gps_tools.calculations.normalize_longitude` | دالة |
| `جبس_تولس_كور_MGRS_كوردينات` | `gps_tools.core.MGRSCoordinate` | دالة |
| `جبس_تولس_كور_UTM_كوردينات` | `gps_tools.core.UTMCoordinate` | دالة |
| `جبس_تولس_كور_إنشاء_كوردينات` | `gps_tools.core.create_coordinate` | دالة |
| `جبس_تولس_كور_بارس_كوردينات` | `gps_tools.core.parse_coordinate` | دالة |
| `جبس_تولس_كور_كوردينات` | `gps_tools.core.Coordinate` | دالة |
| `جبس_تولس_كور_كوردينات_إلى_صف` | `gps_tools.core.Coordinate.to_tuple` | دالة |
| `جبس_تولس_كور_كوردينات_إلى_قاموس` | `gps_tools.core.Coordinate.to_dict` | دالة |
| `جبس_تولس_كور_كوردينات_قائمة` | `gps_tools.core.CoordinateList` | دالة |
| `جبس_تولس_كور_كوردينات_قائمة_أضف` | `gps_tools.core.CoordinateList.add` | دالة |
| `جبس_تولس_كور_كوردينات_قائمة_جلب_باوندينج_بوكس` | `gps_tools.core.CoordinateList.get_bounding_box` | دالة |
| `جبس_تولس_كور_كوردينات_قائمة_جلب_سينتير` | `gps_tools.core.CoordinateList.get_center` | دالة |
| `جبس_تولس_كونفيرتيرس_دمس_إلى_ديسيمال` | `gps_tools.converters.dms_to_decimal` | دالة |
| `جبس_تولس_كونفيرتيرس_ديسيمال_إلى_دمس` | `gps_tools.converters.decimal_to_dms` | دالة |
| `جبس_تولس_كونفيرتيرس_فاليدات_لاتيتود` | `gps_tools.converters.validate_latitude` | دالة |
| `جبس_تولس_كونفيرتيرس_فاليدات_لونجيتود` | `gps_tools.converters.validate_longitude` | دالة |
| `جبس_تولس_كونفيرتيرس_لاتلون_إلى_مجرس` | `gps_tools.converters.latlon_to_mgrs` | دالة |
| `جبس_تولس_كونفيرتيرس_لاتلون_إلى_وتم` | `gps_tools.converters.latlon_to_utm` | دالة |
| `جبس_تولس_كونفيرتيرس_مجرس_إلى_لاتلون` | `gps_tools.converters.mgrs_to_latlon` | دالة |
| `جبس_تولس_كونفيرتيرس_مجرس_إلى_وتم` | `gps_tools.converters.mgrs_to_utm` | دالة |
| `جبس_تولس_كونفيرتيرس_هافيرسين_ديستانك` | `gps_tools.converters.haversine_distance` | دالة |
| `جبس_تولس_كونفيرتيرس_وتم_إلى_لاتلون` | `gps_tools.converters.utm_to_latlon` | دالة |
| `جبس_تولس_هيلب` | `gps_tools.help` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_دمس_نص` | `gps_tools.utils.validation.validate_dms_string` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_كوردينات_ينبوت` | `gps_tools.utils.validation.validate_coordinate_input` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_كورديناتيس` | `gps_tools.utils.validation.validate_coordinates` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_لاتيتود` | `gps_tools.utils.validation.validate_latitude` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_لونجيتود` | `gps_tools.utils.validation.validate_longitude` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_مجرس_نص` | `gps_tools.utils.validation.validate_mgrs_string` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_وتم_زون_رقم` | `gps_tools.utils.validation.validate_utm_zone_number` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_وتم_زون_ليتير` | `gps_tools.utils.validation.validate_utm_zone_letter` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_يستينج_نورثينج` | `gps_tools.utils.validation.validate_easting_northing` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_يليفاتيون` | `gps_tools.utils.validation.validate_elevation` | دالة |
| `جبس_تولس_وتيلس_فاليداتيون_فاليدات_ينبوت` | `gps_tools.utils.validation.validate_input` | دالة |
| `جبس_تولس_ونيفيد_كونفيرتير_كونفيرت_إلى_لاتلون` | `gps_tools.unified_converter.convert_to_latlon` | دالة |
| `جبس_تولس_كونفيرتيرس_WGS84_SEMI_MAJOR_AXIS` | `gps_tools.converters.WGS84_SEMI_MAJOR_AXIS` | ثابت |
| `جبس_تولس_كونفيرتيرس_WGS84_SEMI_MINOR_AXIS` | `gps_tools.converters.WGS84_SEMI_MINOR_AXIS` | ثابت |
| `جبس_تولس_كونفيرتيرس_WGS84_فلاتينينج` | `gps_tools.converters.WGS84_FLATTENING` | ثابت |
| `جبس_تولس_كونفيرتيرس_WGS84_يكسينتريسيتي` | `gps_tools.converters.WGS84_ECCENTRICITY` | ثابت |
| `جبس_تولس_كونفيرتيرس_WGS84_يكسينتريسيتي_SQ` | `gps_tools.converters.WGS84_ECCENTRICITY_SQ` | ثابت |
| `جبس_تولس_وتيلس_فاليداتيون_UTM_ZONE_MAX` | `gps_tools.utils.validation.UTM_ZONE_MAX` | ثابت |
| `جبس_تولس_وتيلس_فاليداتيون_UTM_ZONE_MIN` | `gps_tools.utils.validation.UTM_ZONE_MIN` | ثابت |
| `جبس_تولس_وتيلس_فاليداتيون_UTM_ZONE_ليتيرس` | `gps_tools.utils.validation.UTM_ZONE_LETTERS` | ثابت |
| `جبس_تولس_وتيلس_فاليداتيون_لاتيتود_MAX` | `gps_tools.utils.validation.LATITUDE_MAX` | ثابت |
| `جبس_تولس_وتيلس_فاليداتيون_لاتيتود_MIN` | `gps_tools.utils.validation.LATITUDE_MIN` | ثابت |
| `جبس_تولس_وتيلس_فاليداتيون_لونجيتود_MAX` | `gps_tools.utils.validation.LONGITUDE_MAX` | ثابت |
| `جبس_تولس_وتيلس_فاليداتيون_لونجيتود_MIN` | `gps_tools.utils.validation.LONGITUDE_MIN` | ثابت |
