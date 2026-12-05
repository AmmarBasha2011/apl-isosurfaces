# مكتبة isosurfaces للغة APL

مكتبة isosurfaces للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `isosurfaces`.

## التثبيت

```
عمار مكتبة تحميل isosurfaces
```

أو من داخل مشروعك:

```apl
استورد isosurfaces
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `isosurfaces`، فلازم تكون متسطبة:

```
pip install isosurfaces
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسوسورفاسيس_بوينت_بيناري_سيرتش_زيرو` | `isosurfaces.point.binary_search_zero` | دالة |
| `يسوسورفاسيس_بوينت_فالويد_بوينت` | `isosurfaces.point.ValuedPoint` | دالة |
| `يسوسورفاسيس_بوينت_فالويد_بوينت_كالك` | `isosurfaces.point.ValuedPoint.calc` | دالة |
| `يسوسورفاسيس_بوينت_فالويد_بوينت_ميدبوينت` | `isosurfaces.point.ValuedPoint.midpoint` | دالة |
| `يسوسورفاسيس_بوينت_فالويد_بوينت_ينتيرسيكت_زيرو` | `isosurfaces.point.ValuedPoint.intersectZero` | دالة |
| `يسوسورفاسيس_سيل_بويلد_تري` | `isosurfaces.cell.build_tree` | دالة |
| `يسوسورفاسيس_سيل_سيل` | `isosurfaces.cell.Cell` | دالة |
| `يسوسورفاسيس_سيل_سيل_جلب_ليفيس_ين_ديريكتيون` | `isosurfaces.cell.Cell.get_leaves_in_direction` | دالة |
| `يسوسورفاسيس_سيل_سيل_كومبوت_تشيلدرين` | `isosurfaces.cell.Cell.compute_children` | دالة |
| `يسوسورفاسيس_سيل_سيل_والك_ليفيس_ين_ديريكتيون` | `isosurfaces.cell.Cell.walk_leaves_in_direction` | دالة |
| `يسوسورفاسيس_سيل_سيل_والك_ين_ديريكتيون` | `isosurfaces.cell.Cell.walk_in_direction` | دالة |
| `يسوسورفاسيس_سيل_شاولد_ديسيند_ديب_سيل` | `isosurfaces.cell.should_descend_deep_cell` | دالة |
| `يسوسورفاسيس_سيل_فيرتيسيس_فروم_يكستريميس` | `isosurfaces.cell.vertices_from_extremes` | دالة |
| `يسوسورفاسيس_سيل_مينيمال_سيل` | `isosurfaces.cell.MinimalCell` | دالة |
| `يسوسورفاسيس_سيل_مينيمال_سيل_جلب_دوال` | `isosurfaces.cell.MinimalCell.get_dual` | دالة |
| `يسوسورفاسيس_سيل_مينيمال_سيل_جلب_سوبسيل` | `isosurfaces.cell.MinimalCell.get_subcell` | دالة |
| `يسوسورفاسيس_يسوسورفاك_بلوت_يسوسورفاك` | `isosurfaces.isosurface.plot_isosurface` | دالة |
| `يسوسورفاسيس_يسوسورفاك_سيمبليكس_جينيراتور` | `isosurfaces.isosurface.SimplexGenerator` | دالة |
| `يسوسورفاسيس_يسوسورفاك_سيمبليكس_جينيراتور_جلب_سيمبليسيس` | `isosurfaces.isosurface.SimplexGenerator.get_simplices` | دالة |
| `يسوسورفاسيس_يسوسورفاك_سيمبليكس_جينيراتور_جلب_سيمبليسيس_بيتوين` | `isosurfaces.isosurface.SimplexGenerator.get_simplices_between` | دالة |
| `يسوسورفاسيس_يسوسورفاك_سيمبليكس_جينيراتور_جلب_سيمبليسيس_بيتوين_فاك` | `isosurfaces.isosurface.SimplexGenerator.get_simplices_between_face` | دالة |
| `يسوسورفاسيس_يسوسورفاك_سيمبليكس_جينيراتور_جلب_سيمبليسيس_ويثين` | `isosurfaces.isosurface.SimplexGenerator.get_simplices_within` | دالة |
| `يسوسورفاسيس_يسوسورفاك_مارتش_سيمبليكس` | `isosurfaces.isosurface.march_simplex` | دالة |
| `يسوسورفاسيس_يسوسورفاك_مارتش_ينديسيس` | `isosurfaces.isosurface.march_indices` | دالة |
| `يسوسورفاسيس_يسولين_بلوت_يسولين` | `isosurfaces.isoline.plot_isoline` | دالة |
| `يسوسورفاسيس_يسولين_تريانجل` | `isosurfaces.isoline.Triangle` | دالة |
| `يسوسورفاسيس_يسولين_تريانجولاتور` | `isosurfaces.isoline.Triangulator` | دالة |
| `يسوسورفاسيس_يسولين_تريانجولاتور_أضف_فاور_تريانجليس` | `isosurfaces.isoline.Triangulator.add_four_triangles` | دالة |
| `يسوسورفاسيس_يسولين_تريانجولاتور_التالي_ساندويتش_تريانجليس` | `isosurfaces.isoline.Triangulator.next_sandwich_triangles` | دالة |
| `يسوسورفاسيس_يسولين_تريانجولاتور_تريانجولات` | `isosurfaces.isoline.Triangulator.triangulate` | دالة |
| `يسوسورفاسيس_يسولين_تريانجولاتور_تريانجولات_كروسينج_رو` | `isosurfaces.isoline.Triangulator.triangulate_crossing_row` | دالة |
| `يسوسورفاسيس_يسولين_تريانجولاتور_تريانجولات_كروسينج_كول` | `isosurfaces.isoline.Triangulator.triangulate_crossing_col` | دالة |
| `يسوسورفاسيس_يسولين_تريانجولاتور_تريانجولات_ينسيد` | `isosurfaces.isoline.Triangulator.triangulate_inside` | دالة |
| `يسوسورفاسيس_يسولين_تريانجولاتور_جلب_فاك_دوال` | `isosurfaces.isoline.Triangulator.get_face_dual` | دالة |
| `يسوسورفاسيس_يسولين_تريانجولاتور_جلب_يدج_دوال` | `isosurfaces.isoline.Triangulator.get_edge_dual` | دالة |
| `يسوسورفاسيس_يسولين_تريانجولاتور_ضبط_التالي` | `isosurfaces.isoline.Triangulator.set_next` | دالة |
| `يسوسورفاسيس_يسولين_فاور_تريانجليس` | `isosurfaces.isoline.four_triangles` | دالة |
| `يسوسورفاسيس_يسولين_كورف_تراسير` | `isosurfaces.isoline.CurveTracer` | دالة |
| `يسوسورفاسيس_يسولين_كورف_تراسير_تراك` | `isosurfaces.isoline.CurveTracer.trace` | دالة |
| `يسوسورفاسيس_يسولين_كورف_تراسير_مارتش_تريانجل` | `isosurfaces.isoline.CurveTracer.march_triangle` | دالة |
