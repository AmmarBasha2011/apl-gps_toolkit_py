"""مولّد تلقائياً — مكتبة gps_toolkit_py لـ APL.

مكتبة gps_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gps_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GPS_TOOLKIT_PY_FUNCS = {
    "جبس_تولس_ديستانك_بيرينج": "gps_tools.distance.bearing",
    "جبس_تولس_ديستانك_ديستيناتيون_بوينت": "gps_tools.distance.destination_point",
    "جبس_تولس_ديستانك_فينسينتي_ديستانك": "gps_tools.distance.vincenty_distance",
    "جبس_تولس_ديستانك_مسار_ديستانك": "gps_tools.distance.path_distance",
    "جبس_تولس_ديستانك_ميدبوينت": "gps_tools.distance.midpoint",
    "جبس_تولس_ديستانك_هافيرسين_ديستانك": "gps_tools.distance.haversine_distance",
    "جبس_تولس_كالكولاتيونس_كالكولات_بوكس": "gps_tools.calculations.calculate_bbox",
    "جبس_تولس_كالكولاتيونس_كالكولات_ديستانك": "gps_tools.calculations.calculate_distance",
    "جبس_تولس_كالكولاتيونس_كالكولات_ديستيناتيون": "gps_tools.calculations.calculate_destination",
    "جبس_تولس_كالكولاتيونس_كالكولات_سينترويد": "gps_tools.calculations.calculate_centroid",
    "جبس_تولس_كالكولاتيونس_كالكولات_مسار_ديستانك": "gps_tools.calculations.calculate_path_distance",
    "جبس_تولس_كالكولاتيونس_نورماليز_لونجيتود": "gps_tools.calculations.normalize_longitude",
    "جبس_تولس_كور_MGRS_كوردينات": "gps_tools.core.MGRSCoordinate",
    "جبس_تولس_كور_UTM_كوردينات": "gps_tools.core.UTMCoordinate",
    "جبس_تولس_كور_إنشاء_كوردينات": "gps_tools.core.create_coordinate",
    "جبس_تولس_كور_بارس_كوردينات": "gps_tools.core.parse_coordinate",
    "جبس_تولس_كور_كوردينات": "gps_tools.core.Coordinate",
    "جبس_تولس_كور_كوردينات_إلى_صف": "gps_tools.core.Coordinate.to_tuple",
    "جبس_تولس_كور_كوردينات_إلى_قاموس": "gps_tools.core.Coordinate.to_dict",
    "جبس_تولس_كور_كوردينات_قائمة": "gps_tools.core.CoordinateList",
    "جبس_تولس_كور_كوردينات_قائمة_أضف": "gps_tools.core.CoordinateList.add",
    "جبس_تولس_كور_كوردينات_قائمة_جلب_باوندينج_بوكس": "gps_tools.core.CoordinateList.get_bounding_box",
    "جبس_تولس_كور_كوردينات_قائمة_جلب_سينتير": "gps_tools.core.CoordinateList.get_center",
    "جبس_تولس_كونفيرتيرس_دمس_إلى_ديسيمال": "gps_tools.converters.dms_to_decimal",
    "جبس_تولس_كونفيرتيرس_ديسيمال_إلى_دمس": "gps_tools.converters.decimal_to_dms",
    "جبس_تولس_كونفيرتيرس_فاليدات_لاتيتود": "gps_tools.converters.validate_latitude",
    "جبس_تولس_كونفيرتيرس_فاليدات_لونجيتود": "gps_tools.converters.validate_longitude",
    "جبس_تولس_كونفيرتيرس_لاتلون_إلى_مجرس": "gps_tools.converters.latlon_to_mgrs",
    "جبس_تولس_كونفيرتيرس_لاتلون_إلى_وتم": "gps_tools.converters.latlon_to_utm",
    "جبس_تولس_كونفيرتيرس_مجرس_إلى_لاتلون": "gps_tools.converters.mgrs_to_latlon",
    "جبس_تولس_كونفيرتيرس_مجرس_إلى_وتم": "gps_tools.converters.mgrs_to_utm",
    "جبس_تولس_كونفيرتيرس_هافيرسين_ديستانك": "gps_tools.converters.haversine_distance",
    "جبس_تولس_كونفيرتيرس_وتم_إلى_لاتلون": "gps_tools.converters.utm_to_latlon",
    "جبس_تولس_هيلب": "gps_tools.help",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_دمس_نص": "gps_tools.utils.validation.validate_dms_string",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_كوردينات_ينبوت": "gps_tools.utils.validation.validate_coordinate_input",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_كورديناتيس": "gps_tools.utils.validation.validate_coordinates",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_لاتيتود": "gps_tools.utils.validation.validate_latitude",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_لونجيتود": "gps_tools.utils.validation.validate_longitude",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_مجرس_نص": "gps_tools.utils.validation.validate_mgrs_string",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_وتم_زون_رقم": "gps_tools.utils.validation.validate_utm_zone_number",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_وتم_زون_ليتير": "gps_tools.utils.validation.validate_utm_zone_letter",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_يستينج_نورثينج": "gps_tools.utils.validation.validate_easting_northing",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_يليفاتيون": "gps_tools.utils.validation.validate_elevation",
    "جبس_تولس_وتيلس_فاليداتيون_فاليدات_ينبوت": "gps_tools.utils.validation.validate_input",
    "جبس_تولس_ونيفيد_كونفيرتير_كونفيرت_إلى_لاتلون": "gps_tools.unified_converter.convert_to_latlon",
}

GPS_TOOLKIT_PY_CONSTS = {
    "جبس_تولس_كونفيرتيرس_WGS84_SEMI_MAJOR_AXIS": "gps_tools.converters.WGS84_SEMI_MAJOR_AXIS",
    "جبس_تولس_كونفيرتيرس_WGS84_SEMI_MINOR_AXIS": "gps_tools.converters.WGS84_SEMI_MINOR_AXIS",
    "جبس_تولس_كونفيرتيرس_WGS84_فلاتينينج": "gps_tools.converters.WGS84_FLATTENING",
    "جبس_تولس_كونفيرتيرس_WGS84_يكسينتريسيتي": "gps_tools.converters.WGS84_ECCENTRICITY",
    "جبس_تولس_كونفيرتيرس_WGS84_يكسينتريسيتي_SQ": "gps_tools.converters.WGS84_ECCENTRICITY_SQ",
    "جبس_تولس_وتيلس_فاليداتيون_UTM_ZONE_MAX": "gps_tools.utils.validation.UTM_ZONE_MAX",
    "جبس_تولس_وتيلس_فاليداتيون_UTM_ZONE_MIN": "gps_tools.utils.validation.UTM_ZONE_MIN",
    "جبس_تولس_وتيلس_فاليداتيون_UTM_ZONE_ليتيرس": "gps_tools.utils.validation.UTM_ZONE_LETTERS",
    "جبس_تولس_وتيلس_فاليداتيون_لاتيتود_MAX": "gps_tools.utils.validation.LATITUDE_MAX",
    "جبس_تولس_وتيلس_فاليداتيون_لاتيتود_MIN": "gps_tools.utils.validation.LATITUDE_MIN",
    "جبس_تولس_وتيلس_فاليداتيون_لونجيتود_MAX": "gps_tools.utils.validation.LONGITUDE_MAX",
    "جبس_تولس_وتيلس_فاليداتيون_لونجيتود_MIN": "gps_tools.utils.validation.LONGITUDE_MIN",
}

IMPORT_MODULES = ['gps_tools', 'gps_tools.calculations', 'gps_tools.converters', 'gps_tools.core', 'gps_tools.distance', 'gps_tools.unified_converter', 'gps_tools.utils.validation']
IMPORT_CHECK = r"(?<![\w.])(?:gps_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GPS_TOOLKIT_PY_HELP = [
    "# gps_toolkit_py - مكتبة gps_tools للغة APL",
]

_GPS_TOOLKIT_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gps_toolkit_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GPS_TOOLKIT_PY_CONSTS:
        return GPS_TOOLKIT_PY_CONSTS[word]
    if word in GPS_TOOLKIT_PY_FUNCS:
        return GPS_TOOLKIT_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GPS_TOOLKIT_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GPS_TOOLKIT_PY_TOKEN.sub(_gps_toolkit_py_replace, text)
