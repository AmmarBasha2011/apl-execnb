Last updated: 2026-12-06

# مكتبة execnb للغة APL

مكتبة execnb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `execnb`.

## التثبيت

```
عمار مكتبة تحميل execnb
```

أو من داخل مشروعك:

```apl
استورد execnb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `execnb`، فلازم تكون متسطبة:

```
pip install execnb
```

## الكلمات اللي بتضيفها

**197 عنصراً عربياً** (الدوال: 184، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكسيكنب_شيل_اوت_تدفق` | `execnb.shell.out_stream` | دالة |
| `يكسيكنب_شيل_اوت_خطأ` | `execnb.shell.out_error` | دالة |
| `يكسيكنب_شيل_اوت_يكسيك` | `execnb.shell.out_exec` | دالة |
| `يكسيكنب_شيل_جد_اوتبوت` | `execnb.shell.find_output` | دالة |
| `يكسيكنب_شيل_ريندير_اوتبوتس` | `execnb.shell.render_outputs` | دالة |
| `يكسيكنب_شيل_فورمات_يكسك` | `execnb.shell.format_exc` | دالة |
| `يكسيكنب_شيل_كابتور_اوتبوت` | `execnb.shell.capture_output` | دالة |
| `يكسيكنب_شيل_كابتور_شيل` | `execnb.shell.CaptureShell` | دالة |
| `يكسيكنب_شيل_ليدينج_كومينت_أسطر` | `execnb.shell.leading_comment_lines` | دالة |
| `يكسيكنب_شيل_نب_نتيجة` | `execnb.shell.NbResult` | دالة |
| `يكسيكنب_شيل_يكسيك_نب` | `execnb.shell.exec_nb` | دالة |
| `يكسيكنب_مينيبي_بريتي_استدعاء_يكسبريسيون` | `execnb.minipy.pretty.CallExpression` | دالة |
| `يكسيكنب_مينيبي_بريتي_استدعاء_يكسبريسيون_فاكتوري` | `execnb.minipy.pretty.CallExpression.factory` | دالة |
| `يكسيكنب_مينيبي_بريتي_بريتي` | `execnb.minipy.pretty.pretty` | دالة |
| `يكسيكنب_مينيبي_بريتي_بريتي_برينتير` | `execnb.minipy.pretty.PrettyPrinter` | دالة |
| `يكسيكنب_مينيبي_بريتي_بريتي_برينتير_بداية_جمّع` | `execnb.minipy.pretty.PrettyPrinter.begin_group` | دالة |
| `يكسيكنب_مينيبي_بريتي_بريتي_برينتير_بريك` | `execnb.minipy.pretty.PrettyPrinter.break_` | دالة |
| `يكسيكنب_مينيبي_بريتي_بريتي_برينتير_بريكابل` | `execnb.minipy.pretty.PrettyPrinter.breakable` | دالة |
| `يكسيكنب_مينيبي_بريتي_بريتي_برينتير_فلوش` | `execnb.minipy.pretty.PrettyPrinter.flush` | دالة |
| `يكسيكنب_مينيبي_بريتي_بريتي_برينتير_نص` | `execnb.minipy.pretty.PrettyPrinter.text` | دالة |
| `يكسيكنب_مينيبي_بريتي_بريتي_برينتير_نهاية_جمّع` | `execnb.minipy.pretty.PrettyPrinter.end_group` | دالة |
| `يكسيكنب_مينيبي_بريتي_بريكابل` | `execnb.minipy.pretty.Breakable` | دالة |
| `يكسيكنب_مينيبي_بريتي_بريكابل_اوتبوت` | `execnb.minipy.pretty.Breakable.output` | دالة |
| `يكسيكنب_مينيبي_بريتي_برينت` | `execnb.minipy.pretty.pprint` | دالة |
| `يكسيكنب_مينيبي_بريتي_برينتابل` | `execnb.minipy.pretty.Printable` | دالة |
| `يكسيكنب_مينيبي_بريتي_برينتابل_اوتبوت` | `execnb.minipy.pretty.Printable.output` | دالة |
| `يكسيكنب_مينيبي_بريتي_جمّع` | `execnb.minipy.pretty.Group` | دالة |
| `يكسيكنب_مينيبي_بريتي_جمّع_كويوي` | `execnb.minipy.pretty.GroupQueue` | دالة |
| `يكسيكنب_مينيبي_بريتي_جمّع_كويوي_احذف` | `execnb.minipy.pretty.GroupQueue.remove` | دالة |
| `يكسيكنب_مينيبي_بريتي_جمّع_كويوي_ديق` | `execnb.minipy.pretty.GroupQueue.deq` | دالة |
| `يكسيكنب_مينيبي_بريتي_جمّع_كويوي_ينق` | `execnb.minipy.pretty.GroupQueue.enq` | دالة |
| `يكسيكنب_مينيبي_بريتي_راو_نص` | `execnb.minipy.pretty.RawText` | دالة |
| `يكسيكنب_مينيبي_بريتي_راو_نص_ليتيرال` | `execnb.minipy.pretty.RawStringLiteral` | دالة |
| `يكسيكنب_مينيبي_بريتي_ريبريسينتاتيون_برينتير` | `execnb.minipy.pretty.RepresentationPrinter` | دالة |
| `يكسيكنب_مينيبي_بريتي_ريبريسينتاتيون_برينتير_بريتي` | `execnb.minipy.pretty.RepresentationPrinter.pretty` | دالة |
| `يكسيكنب_مينيبي_بريتي_فور_نوع` | `execnb.minipy.pretty.for_type` | دالة |
| `يكسيكنب_مينيبي_بريتي_نص` | `execnb.minipy.pretty.Text` | دالة |
| `يكسيكنب_مينيبي_بريتي_نص_أضف` | `execnb.minipy.pretty.Text.add` | دالة |
| `يكسيكنب_مينيبي_بريتي_نص_اوتبوت` | `execnb.minipy.pretty.Text.output` | دالة |
| `يكسيكنب_مينيبي_تيمينج_تيميت_تيمبلات_فيلير` | `execnb.minipy.timing.TimeitTemplateFiller` | دالة |
| `يكسيكنب_مينيبي_تيمينج_تيميت_تيمبلات_فيلير_فيسيت_فور` | `execnb.minipy.timing.TimeitTemplateFiller.visit_For` | دالة |
| `يكسيكنب_مينيبي_تيمينج_تيميت_تيمبلات_فيلير_فيسيت_فونكتيون_ديف` | `execnb.minipy.timing.TimeitTemplateFiller.visit_FunctionDef` | دالة |
| `يكسيكنب_مينيبي_تيمينج_تيميت_نتيجة` | `execnb.minipy.timing.TimeitResult` | دالة |
| `يكسيكنب_مينيبي_تيمينج_كلوك` | `execnb.minipy.timing.clock` | دالة |
| `يكسيكنب_مينيبي_تيمينج_كلوك_2` | `execnb.minipy.timing.clock2` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_HTML` | `execnb.minipy.display.HTML` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_JSON` | `execnb.minipy.display.JSON` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_SVG` | `execnb.minipy.display.SVG` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_امسح_اوتبوت` | `execnb.minipy.display.clear_output` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_بريتي` | `execnb.minipy.display.Pretty` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_جافاسكريبت` | `execnb.minipy.display.Javascript` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_حدّث_ديسبلي` | `execnb.minipy.display.update_display` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي` | `execnb.minipy.display.display` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_بدف` | `execnb.minipy.display.display_pdf` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_بريتي` | `execnb.minipy.display.display_pretty` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_بنج` | `execnb.minipy.display.display_png` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_بوبليشير` | `execnb.minipy.display.DisplayPublisher` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_بوبليشير_امسح_اوتبوت` | `execnb.minipy.display.DisplayPublisher.clear_output` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_بوبليشير_بوبليش` | `execnb.minipy.display.DisplayPublisher.publish` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_جافاسكريبت` | `execnb.minipy.display.display_javascript` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_جبيج` | `execnb.minipy.display.display_jpeg` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_جسون` | `execnb.minipy.display.display_json` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_سفج` | `execnb.minipy.display.display_svg` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_لاتيكس` | `execnb.minipy.display.display_latex` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_ماركدون` | `execnb.minipy.display.display_markdown` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_هاندل` | `execnb.minipy.display.DisplayHandle` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_هاندل_حدّث` | `execnb.minipy.display.DisplayHandle.update` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_هاندل_ديسبلي` | `execnb.minipy.display.DisplayHandle.display` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_هتمل` | `execnb.minipy.display.display_html` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك` | `execnb.minipy.display.DisplayHook` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك_اكتب_اوتبوت_برومبت` | `execnb.minipy.display.DisplayHook.write_output_prompt` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك_اكتب_فورمات_بيانات` | `execnb.minipy.display.DisplayHook.write_format_data` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك_سيميكولون_عند_نهاية_من_يكسبريسيون` | `execnb.minipy.display.DisplayHook.semicolon_at_end_of_expression` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك_كومبوت_فورمات_بيانات` | `execnb.minipy.display.DisplayHook.compute_format_data` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك_كويت` | `execnb.minipy.display.DisplayHook.quiet` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_وبجيكت` | `execnb.minipy.display.DisplayObject` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ديسبلي_ويب` | `execnb.minipy.display.display_webp` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ريتش_اوتبوت` | `execnb.minipy.display.RichOutput` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_كابتور_اوتبوت` | `execnb.minipy.display.capture_output` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_كابتوريد_IO` | `execnb.minipy.display.CapturedIO` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_كابتوريد_IO_شو` | `execnb.minipy.display.CapturedIO.show` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_كابتورينج_ديسبلي_بوبليشير` | `execnb.minipy.display.CapturingDisplayPublisher` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_كابتورينج_ديسبلي_بوبليشير_امسح_اوتبوت` | `execnb.minipy.display.CapturingDisplayPublisher.clear_output` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_كابتورينج_ديسبلي_بوبليشير_بوبليش` | `execnb.minipy.display.CapturingDisplayPublisher.publish` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_لاتيكس` | `execnb.minipy.display.Latex` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ماث` | `execnb.minipy.display.Math` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_ماركدون` | `execnb.minipy.display.Markdown` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_نص_ديسبلي_وبجيكت` | `execnb.minipy.display.TextDisplayObject` | دالة |
| `يكسيكنب_مينيبي_ديسبلي_يماج` | `execnb.minipy.display.Image` | دالة |
| `يكسيكنب_مينيبي_سكريبت_ارج_قسّم` | `execnb.minipy.script.arg_split` | دالة |
| `يكسيكنب_مينيبي_سكريبت_سكريبت_ارجف` | `execnb.minipy.script.script_argv` | دالة |
| `يكسيكنب_مينيبي_سكريبت_شغّل_سكريبت` | `execnb.minipy.script.run_script` | دالة |
| `يكسيكنب_مينيبي_فورماتيرس_ديسبلي_فورماتير` | `execnb.minipy.formatters.DisplayFormatter` | دالة |
| `يكسيكنب_مينيبي_فورماتيرس_ديسبلي_فورماتير_فورمات` | `execnb.minipy.formatters.DisplayFormatter.format` | دالة |
| `يكسيكنب_مينيبي_كومبيليروب_كاتشينج_كومبيلير` | `execnb.minipy.compilerop.CachingCompiler` | دالة |
| `يكسيكنب_مينيبي_كومبيليروب_كاتشينج_كومبيلير_است_بارس` | `execnb.minipy.compilerop.CachingCompiler.ast_parse` | دالة |
| `يكسيكنب_مينيبي_كومبيليروب_كاتشينج_كومبيلير_ذاكرة_مؤقتة` | `execnb.minipy.compilerop.CachingCompiler.cache` | دالة |
| `يكسيكنب_مينيبي_كومبيليروب_كاتشينج_كومبيلير_يكسترا_أعلام` | `execnb.minipy.compilerop.CachingCompiler.extra_flags` | دالة |
| `يكسيكنب_مينيبي_كومبيليروب_كود_اسم` | `execnb.minipy.compilerop.code_name` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين` | `execnb.minipy.magics.MagicsMixin` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_إعداد` | `execnb.minipy.magics.MagicsMixin.config` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_بود` | `execnb.minipy.magics.MagicsMixin.pwd` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_بينفو` | `execnb.minipy.magics.MagicsMixin.pinfo` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_بينفو_2` | `execnb.minipy.magics.MagicsMixin.pinfo2` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_تيميت` | `execnb.minipy.magics.MagicsMixin.timeit` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_جيتاوتبوت` | `execnb.minipy.magics.MagicsMixin.getoutput` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_ريجيستير_ماجيك_فونكتيون` | `execnb.minipy.magics.MagicsMixin.register_magic_function` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_سيستيم` | `execnb.minipy.magics.MagicsMixin.system` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_شغّل_سطر_ماجيك` | `execnb.minipy.magics.MagicsMixin.run_line_magic` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_شغّل_سيل_ماجيك` | `execnb.minipy.magics.MagicsMixin.run_cell_magic` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_شو_وساج` | `execnb.minipy.magics.MagicsMixin.show_usage` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_ضبط_ينف` | `execnb.minipy.magics.MagicsMixin.set_env` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_فار_يكسباند` | `execnb.minipy.magics.MagicsMixin.var_expand` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_كابتور` | `execnb.minipy.magics.MagicsMixin.capture` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_كد` | `execnb.minipy.magics.MagicsMixin.cd` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_لسماجيك` | `execnb.minipy.magics.MagicsMixin.lsmagic` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_ماتبلوتليب` | `execnb.minipy.magics.MagicsMixin.matplotlib` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_هتمل` | `execnb.minipy.magics.MagicsMixin.html` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_وريتيفيل` | `execnb.minipy.magics.MagicsMixin.writefile` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_وقت` | `execnb.minipy.magics.MagicsMixin.time` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_وهو` | `execnb.minipy.magics.MagicsMixin.who` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_وهو_لس` | `execnb.minipy.magics.MagicsMixin.who_ls` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_وهوس` | `execnb.minipy.magics.MagicsMixin.whos` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_ينف` | `execnb.minipy.magics.MagicsMixin.env` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_ينيت_ماجيكس` | `execnb.minipy.magics.MagicsMixin.init_magics` | دالة |
| `يكسيكنب_مينيبي_ماجيكس_وساج_خطأ` | `execnb.minipy.magics.UsageError` | دالة |
| `يكسيكنب_مينيبي_نص_S_قائمة` | `execnb.minipy.text.SList` | دالة |
| `يكسيكنب_مينيبي_نص_دولار_فورماتير` | `execnb.minipy.text.DollarFormatter` | دالة |
| `يكسيكنب_مينيبي_نص_دولار_فورماتير_بارس` | `execnb.minipy.text.DollarFormatter.parse` | دالة |
| `يكسيكنب_مينيبي_نص_فول_يفال_فورماتير` | `execnb.minipy.text.FullEvalFormatter` | دالة |
| `يكسيكنب_مينيبي_نص_فول_يفال_فورماتير_فورمات` | `execnb.minipy.text.FullEvalFormatter.vformat` | دالة |
| `يكسيكنب_مينيبي_يفينتس_يفينت_ماناجير` | `execnb.minipy.events.EventManager` | دالة |
| `يكسيكنب_مينيبي_يفينتس_يفينت_ماناجير_تريجير` | `execnb.minipy.events.EventManager.trigger` | دالة |
| `يكسيكنب_مينيبي_يفينتس_يفينت_ماناجير_ريجيستير` | `execnb.minipy.events.EventManager.register` | دالة |
| `يكسيكنب_مينيبي_يفينتس_يفينت_ماناجير_ونريجيستير` | `execnb.minipy.events.EventManager.unregister` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_اسيمبل_كونتينويد_سطر` | `execnb.minipy.inputtransformer2.assemble_continued_line` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ترانسفورمير_ماناجير` | `execnb.minipy.inputtransformer2.TransformerManager` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ترانسفورمير_ماناجير_ترانسفورم_سيل` | `execnb.minipy.inputtransformer2.TransformerManager.transform_cell` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ترانسفورمير_ماناجير_دو_توكين_ترانسفورمس` | `execnb.minipy.inputtransformer2.TransformerManager.do_token_transforms` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ترانسفورمير_ماناجير_دو_واحد_توكين_ترانسفورم` | `execnb.minipy.inputtransformer2.TransformerManager.do_one_token_transform` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_توكين_ترانسفورم_أساس` | `execnb.minipy.inputtransformer2.TokenTransformBase` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_توكين_ترانسفورم_أساس_ترانسفورم` | `execnb.minipy.inputtransformer2.TokenTransformBase.transform` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_توكين_ترانسفورم_أساس_جد` | `execnb.minipy.inputtransformer2.TokenTransformBase.find` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_توكين_ترانسفورم_أساس_سورتبي` | `execnb.minipy.inputtransformer2.TokenTransformBase.sortby` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_جد_نهاية_من_كونتينويد_سطر` | `execnb.minipy.inputtransformer2.find_end_of_continued_line` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_جينيرات_توكينس_كاتش_يرورس` | `execnb.minipy.inputtransformer2.generate_tokens_catch_errors` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيستيم_اسيجن` | `execnb.minipy.inputtransformer2.SystemAssign` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيستيم_اسيجن_ترانسفورم` | `execnb.minipy.inputtransformer2.SystemAssign.transform` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيستيم_اسيجن_جد` | `execnb.minipy.inputtransformer2.SystemAssign.find` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيستيم_اسيجن_جد_بر_312` | `execnb.minipy.inputtransformer2.SystemAssign.find_pre_312` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيستيم_اسيجن_جد_بوست_312` | `execnb.minipy.inputtransformer2.SystemAssign.find_post_312` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيل_ماجيك` | `execnb.minipy.inputtransformer2.cell_magic` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ليدينج_يمبتي_أسطر` | `execnb.minipy.inputtransformer2.leading_empty_lines` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ليدينج_يندينت` | `execnb.minipy.inputtransformer2.leading_indent` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ماجيك_اسيجن` | `execnb.minipy.inputtransformer2.MagicAssign` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ماجيك_اسيجن_ترانسفورم` | `execnb.minipy.inputtransformer2.MagicAssign.transform` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ماجيك_اسيجن_جد` | `execnb.minipy.inputtransformer2.MagicAssign.find` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ماك_توكينس_حسب_سطر` | `execnb.minipy.inputtransformer2.make_tokens_by_line` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_هيلب_نهاية` | `execnb.minipy.inputtransformer2.HelpEnd` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_هيلب_نهاية_ترانسفورم` | `execnb.minipy.inputtransformer2.HelpEnd.transform` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_هيلب_نهاية_جد` | `execnb.minipy.inputtransformer2.HelpEnd.find` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_يسكابيد_كوماند` | `execnb.minipy.inputtransformer2.EscapedCommand` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_يسكابيد_كوماند_ترانسفورم` | `execnb.minipy.inputtransformer2.EscapedCommand.transform` | دالة |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_يسكابيد_كوماند_جد` | `execnb.minipy.inputtransformer2.EscapedCommand.find` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_يكسيكوتيون_معلومات` | `execnb.minipy.interactiveshell.ExecutionInfo` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_يكسيكوتيون_نتيجة` | `execnb.minipy.interactiveshell.ExecutionResult` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_يكسيكوتيون_نتيجة_ريس_خطأ` | `execnb.minipy.interactiveshell.ExecutionResult.raise_error` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل` | `execnb.minipy.interactiveshell.InteractiveShell` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_بويلتين_تراب` | `execnb.minipy.interactiveshell.InteractiveShell.builtin_trap` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_ترانسفورم_سيل` | `execnb.minipy.interactiveshell.InteractiveShell.transform_cell` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_جلب_يبيثون` | `execnb.minipy.interactiveshell.InteractiveShell.get_ipython` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_شغّل_است_نوديس` | `execnb.minipy.interactiveshell.InteractiveShell.run_ast_nodes` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_شغّل_سيل` | `execnb.minipy.interactiveshell.InteractiveShell.run_cell` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_شغّل_سيل_اسينك` | `execnb.minipy.interactiveshell.InteractiveShell.run_cell_async` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_شغّل_كود` | `execnb.minipy.interactiveshell.InteractiveShell.run_code` | دالة |
| `يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_شوتراسيباك` | `execnb.minipy.interactiveshell.InteractiveShell.showtraceback` | دالة |
| `يكسيكنب_مينيبي_ينلين_برينت_فيجور` | `execnb.minipy.inline.print_figure` | دالة |
| `يكسيكنب_مينيبي_ينلين_جديد_فيجور_ماناجير` | `execnb.minipy.inline.new_figure_manager` | دالة |
| `يكسيكنب_مينيبي_ينلين_جديد_فيجور_ماناجير_جيفين_فيجور` | `execnb.minipy.inline.new_figure_manager_given_figure` | دالة |
| `يكسيكنب_مينيبي_ينلين_ريتينا_فيجور` | `execnb.minipy.inline.retina_figure` | دالة |
| `يكسيكنب_مينيبي_ينلين_سيليكت_فيجور_فورمات` | `execnb.minipy.inline.select_figure_format` | دالة |
| `يكسيكنب_مينيبي_ينلين_شو` | `execnb.minipy.inline.show` | دالة |
| `يكسيكنب_مينيبي_ينلين_فلوش_فيجوريس` | `execnb.minipy.inline.flush_figures` | دالة |
| `يكسيكنب_مينيبي_ينلين_كونفيجور_ينلين_سوبورت` | `execnb.minipy.inline.configure_inline_support` | دالة |
| `يكسيكنب_شيل_IN_COLAB` | `execnb.shell.IN_COLAB` | ثابت |
| `يكسيكنب_شيل_IN_جوبيتير` | `execnb.shell.IN_JUPYTER` | ثابت |
| `يكسيكنب_شيل_IN_نوتيبوك` | `execnb.shell.IN_NOTEBOOK` | ثابت |
| `يكسيكنب_شيل_IN_يبيثون` | `execnb.shell.IN_IPYTHON` | ثابت |
| `يكسيكنب_شيل_ماكسلين` | `execnb.shell.MAXLEN` | ثابت |
| `يكسيكنب_مينيبي_بريتي_MAX_SEQ_طول` | `execnb.minipy.pretty.MAX_SEQ_LENGTH` | ثابت |
| `يكسيكنب_مينيبي_تيمينج_روساج_SELF` | `execnb.minipy.timing.RUSAGE_SELF` | ثابت |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ESC_HELP` | `execnb.minipy.inputtransformer2.ESC_HELP` | ثابت |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ESC_HELP2` | `execnb.minipy.inputtransformer2.ESC_HELP2` | ثابت |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ESC_MAGIC` | `execnb.minipy.inputtransformer2.ESC_MAGIC` | ثابت |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ESC_SHELL` | `execnb.minipy.inputtransformer2.ESC_SHELL` | ثابت |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ESC_SH_CAP` | `execnb.minipy.inputtransformer2.ESC_SH_CAP` | ثابت |
| `يكسيكنب_مينيبي_ينبوترانسفورمير_2_ترانسفورم_LOOP_LIMIT` | `execnb.minipy.inputtransformer2.TRANSFORM_LOOP_LIMIT` | ثابت |
