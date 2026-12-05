"""مولّد تلقائياً — مكتبة isosurfaces لـ APL.

مكتبة isosurfaces للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية isosurfaces، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ISOSURFACES_FUNCS = {
    "يسوسورفاسيس_بوينت_بيناري_سيرتش_زيرو": "isosurfaces.point.binary_search_zero",
    "يسوسورفاسيس_بوينت_فالويد_بوينت": "isosurfaces.point.ValuedPoint",
    "يسوسورفاسيس_بوينت_فالويد_بوينت_كالك": "isosurfaces.point.ValuedPoint.calc",
    "يسوسورفاسيس_بوينت_فالويد_بوينت_ميدبوينت": "isosurfaces.point.ValuedPoint.midpoint",
    "يسوسورفاسيس_بوينت_فالويد_بوينت_ينتيرسيكت_زيرو": "isosurfaces.point.ValuedPoint.intersectZero",
    "يسوسورفاسيس_سيل_بويلد_تري": "isosurfaces.cell.build_tree",
    "يسوسورفاسيس_سيل_سيل": "isosurfaces.cell.Cell",
    "يسوسورفاسيس_سيل_سيل_جلب_ليفيس_ين_ديريكتيون": "isosurfaces.cell.Cell.get_leaves_in_direction",
    "يسوسورفاسيس_سيل_سيل_كومبوت_تشيلدرين": "isosurfaces.cell.Cell.compute_children",
    "يسوسورفاسيس_سيل_سيل_والك_ليفيس_ين_ديريكتيون": "isosurfaces.cell.Cell.walk_leaves_in_direction",
    "يسوسورفاسيس_سيل_سيل_والك_ين_ديريكتيون": "isosurfaces.cell.Cell.walk_in_direction",
    "يسوسورفاسيس_سيل_شاولد_ديسيند_ديب_سيل": "isosurfaces.cell.should_descend_deep_cell",
    "يسوسورفاسيس_سيل_فيرتيسيس_فروم_يكستريميس": "isosurfaces.cell.vertices_from_extremes",
    "يسوسورفاسيس_سيل_مينيمال_سيل": "isosurfaces.cell.MinimalCell",
    "يسوسورفاسيس_سيل_مينيمال_سيل_جلب_دوال": "isosurfaces.cell.MinimalCell.get_dual",
    "يسوسورفاسيس_سيل_مينيمال_سيل_جلب_سوبسيل": "isosurfaces.cell.MinimalCell.get_subcell",
    "يسوسورفاسيس_يسوسورفاك_بلوت_يسوسورفاك": "isosurfaces.isosurface.plot_isosurface",
    "يسوسورفاسيس_يسوسورفاك_سيمبليكس_جينيراتور": "isosurfaces.isosurface.SimplexGenerator",
    "يسوسورفاسيس_يسوسورفاك_سيمبليكس_جينيراتور_جلب_سيمبليسيس": "isosurfaces.isosurface.SimplexGenerator.get_simplices",
    "يسوسورفاسيس_يسوسورفاك_سيمبليكس_جينيراتور_جلب_سيمبليسيس_بيتوين": "isosurfaces.isosurface.SimplexGenerator.get_simplices_between",
    "يسوسورفاسيس_يسوسورفاك_سيمبليكس_جينيراتور_جلب_سيمبليسيس_بيتوين_فاك": "isosurfaces.isosurface.SimplexGenerator.get_simplices_between_face",
    "يسوسورفاسيس_يسوسورفاك_سيمبليكس_جينيراتور_جلب_سيمبليسيس_ويثين": "isosurfaces.isosurface.SimplexGenerator.get_simplices_within",
    "يسوسورفاسيس_يسوسورفاك_مارتش_سيمبليكس": "isosurfaces.isosurface.march_simplex",
    "يسوسورفاسيس_يسوسورفاك_مارتش_ينديسيس": "isosurfaces.isosurface.march_indices",
    "يسوسورفاسيس_يسولين_بلوت_يسولين": "isosurfaces.isoline.plot_isoline",
    "يسوسورفاسيس_يسولين_تريانجل": "isosurfaces.isoline.Triangle",
    "يسوسورفاسيس_يسولين_تريانجولاتور": "isosurfaces.isoline.Triangulator",
    "يسوسورفاسيس_يسولين_تريانجولاتور_أضف_فاور_تريانجليس": "isosurfaces.isoline.Triangulator.add_four_triangles",
    "يسوسورفاسيس_يسولين_تريانجولاتور_التالي_ساندويتش_تريانجليس": "isosurfaces.isoline.Triangulator.next_sandwich_triangles",
    "يسوسورفاسيس_يسولين_تريانجولاتور_تريانجولات": "isosurfaces.isoline.Triangulator.triangulate",
    "يسوسورفاسيس_يسولين_تريانجولاتور_تريانجولات_كروسينج_رو": "isosurfaces.isoline.Triangulator.triangulate_crossing_row",
    "يسوسورفاسيس_يسولين_تريانجولاتور_تريانجولات_كروسينج_كول": "isosurfaces.isoline.Triangulator.triangulate_crossing_col",
    "يسوسورفاسيس_يسولين_تريانجولاتور_تريانجولات_ينسيد": "isosurfaces.isoline.Triangulator.triangulate_inside",
    "يسوسورفاسيس_يسولين_تريانجولاتور_جلب_فاك_دوال": "isosurfaces.isoline.Triangulator.get_face_dual",
    "يسوسورفاسيس_يسولين_تريانجولاتور_جلب_يدج_دوال": "isosurfaces.isoline.Triangulator.get_edge_dual",
    "يسوسورفاسيس_يسولين_تريانجولاتور_ضبط_التالي": "isosurfaces.isoline.Triangulator.set_next",
    "يسوسورفاسيس_يسولين_فاور_تريانجليس": "isosurfaces.isoline.four_triangles",
    "يسوسورفاسيس_يسولين_كورف_تراسير": "isosurfaces.isoline.CurveTracer",
    "يسوسورفاسيس_يسولين_كورف_تراسير_تراك": "isosurfaces.isoline.CurveTracer.trace",
    "يسوسورفاسيس_يسولين_كورف_تراسير_مارتش_تريانجل": "isosurfaces.isoline.CurveTracer.march_triangle",
}

ISOSURFACES_CONSTS = {
}

IMPORT_MODULES = ['isosurfaces', 'isosurfaces.cell', 'isosurfaces.isoline', 'isosurfaces.isosurface', 'isosurfaces.point']
IMPORT_CHECK = r"(?<![\w.])(?:isosurfaces)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ISOSURFACES_HELP = [
    "# isosurfaces - مكتبة isosurfaces للغة APL",
]

_ISOSURFACES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _isosurfaces_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ISOSURFACES_CONSTS:
        return ISOSURFACES_CONSTS[word]
    if word in ISOSURFACES_FUNCS:
        return ISOSURFACES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ISOSURFACES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ISOSURFACES_TOKEN.sub(_isosurfaces_replace, text)
