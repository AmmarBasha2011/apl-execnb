"""مولّد تلقائياً — مكتبة execnb لـ APL.

مكتبة execnb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية execnb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXECNB_FUNCS = {
    "يكسيكنب_شيل_اوت_تدفق": "execnb.shell.out_stream",
    "يكسيكنب_شيل_اوت_خطأ": "execnb.shell.out_error",
    "يكسيكنب_شيل_اوت_يكسيك": "execnb.shell.out_exec",
    "يكسيكنب_شيل_جد_اوتبوت": "execnb.shell.find_output",
    "يكسيكنب_شيل_ريندير_اوتبوتس": "execnb.shell.render_outputs",
    "يكسيكنب_شيل_فورمات_يكسك": "execnb.shell.format_exc",
    "يكسيكنب_شيل_كابتور_اوتبوت": "execnb.shell.capture_output",
    "يكسيكنب_شيل_كابتور_شيل": "execnb.shell.CaptureShell",
    "يكسيكنب_شيل_ليدينج_كومينت_أسطر": "execnb.shell.leading_comment_lines",
    "يكسيكنب_شيل_نب_نتيجة": "execnb.shell.NbResult",
    "يكسيكنب_شيل_يكسيك_نب": "execnb.shell.exec_nb",
    "يكسيكنب_مينيبي_بريتي_استدعاء_يكسبريسيون": "execnb.minipy.pretty.CallExpression",
    "يكسيكنب_مينيبي_بريتي_استدعاء_يكسبريسيون_فاكتوري": "execnb.minipy.pretty.CallExpression.factory",
    "يكسيكنب_مينيبي_بريتي_بريتي": "execnb.minipy.pretty.pretty",
    "يكسيكنب_مينيبي_بريتي_بريتي_برينتير": "execnb.minipy.pretty.PrettyPrinter",
    "يكسيكنب_مينيبي_بريتي_بريتي_برينتير_بداية_جمّع": "execnb.minipy.pretty.PrettyPrinter.begin_group",
    "يكسيكنب_مينيبي_بريتي_بريتي_برينتير_بريك": "execnb.minipy.pretty.PrettyPrinter.break_",
    "يكسيكنب_مينيبي_بريتي_بريتي_برينتير_بريكابل": "execnb.minipy.pretty.PrettyPrinter.breakable",
    "يكسيكنب_مينيبي_بريتي_بريتي_برينتير_فلوش": "execnb.minipy.pretty.PrettyPrinter.flush",
    "يكسيكنب_مينيبي_بريتي_بريتي_برينتير_نص": "execnb.minipy.pretty.PrettyPrinter.text",
    "يكسيكنب_مينيبي_بريتي_بريتي_برينتير_نهاية_جمّع": "execnb.minipy.pretty.PrettyPrinter.end_group",
    "يكسيكنب_مينيبي_بريتي_بريكابل": "execnb.minipy.pretty.Breakable",
    "يكسيكنب_مينيبي_بريتي_بريكابل_اوتبوت": "execnb.minipy.pretty.Breakable.output",
    "يكسيكنب_مينيبي_بريتي_برينت": "execnb.minipy.pretty.pprint",
    "يكسيكنب_مينيبي_بريتي_برينتابل": "execnb.minipy.pretty.Printable",
    "يكسيكنب_مينيبي_بريتي_برينتابل_اوتبوت": "execnb.minipy.pretty.Printable.output",
    "يكسيكنب_مينيبي_بريتي_جمّع": "execnb.minipy.pretty.Group",
    "يكسيكنب_مينيبي_بريتي_جمّع_كويوي": "execnb.minipy.pretty.GroupQueue",
    "يكسيكنب_مينيبي_بريتي_جمّع_كويوي_احذف": "execnb.minipy.pretty.GroupQueue.remove",
    "يكسيكنب_مينيبي_بريتي_جمّع_كويوي_ديق": "execnb.minipy.pretty.GroupQueue.deq",
    "يكسيكنب_مينيبي_بريتي_جمّع_كويوي_ينق": "execnb.minipy.pretty.GroupQueue.enq",
    "يكسيكنب_مينيبي_بريتي_راو_نص": "execnb.minipy.pretty.RawText",
    "يكسيكنب_مينيبي_بريتي_راو_نص_ليتيرال": "execnb.minipy.pretty.RawStringLiteral",
    "يكسيكنب_مينيبي_بريتي_ريبريسينتاتيون_برينتير": "execnb.minipy.pretty.RepresentationPrinter",
    "يكسيكنب_مينيبي_بريتي_ريبريسينتاتيون_برينتير_بريتي": "execnb.minipy.pretty.RepresentationPrinter.pretty",
    "يكسيكنب_مينيبي_بريتي_فور_نوع": "execnb.minipy.pretty.for_type",
    "يكسيكنب_مينيبي_بريتي_نص": "execnb.minipy.pretty.Text",
    "يكسيكنب_مينيبي_بريتي_نص_أضف": "execnb.minipy.pretty.Text.add",
    "يكسيكنب_مينيبي_بريتي_نص_اوتبوت": "execnb.minipy.pretty.Text.output",
    "يكسيكنب_مينيبي_تيمينج_تيميت_تيمبلات_فيلير": "execnb.minipy.timing.TimeitTemplateFiller",
    "يكسيكنب_مينيبي_تيمينج_تيميت_تيمبلات_فيلير_فيسيت_فور": "execnb.minipy.timing.TimeitTemplateFiller.visit_For",
    "يكسيكنب_مينيبي_تيمينج_تيميت_تيمبلات_فيلير_فيسيت_فونكتيون_ديف": "execnb.minipy.timing.TimeitTemplateFiller.visit_FunctionDef",
    "يكسيكنب_مينيبي_تيمينج_تيميت_نتيجة": "execnb.minipy.timing.TimeitResult",
    "يكسيكنب_مينيبي_تيمينج_كلوك": "execnb.minipy.timing.clock",
    "يكسيكنب_مينيبي_تيمينج_كلوك_2": "execnb.minipy.timing.clock2",
    "يكسيكنب_مينيبي_ديسبلي_HTML": "execnb.minipy.display.HTML",
    "يكسيكنب_مينيبي_ديسبلي_JSON": "execnb.minipy.display.JSON",
    "يكسيكنب_مينيبي_ديسبلي_SVG": "execnb.minipy.display.SVG",
    "يكسيكنب_مينيبي_ديسبلي_امسح_اوتبوت": "execnb.minipy.display.clear_output",
    "يكسيكنب_مينيبي_ديسبلي_بريتي": "execnb.minipy.display.Pretty",
    "يكسيكنب_مينيبي_ديسبلي_جافاسكريبت": "execnb.minipy.display.Javascript",
    "يكسيكنب_مينيبي_ديسبلي_حدّث_ديسبلي": "execnb.minipy.display.update_display",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي": "execnb.minipy.display.display",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_بدف": "execnb.minipy.display.display_pdf",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_بريتي": "execnb.minipy.display.display_pretty",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_بنج": "execnb.minipy.display.display_png",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_بوبليشير": "execnb.minipy.display.DisplayPublisher",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_بوبليشير_امسح_اوتبوت": "execnb.minipy.display.DisplayPublisher.clear_output",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_بوبليشير_بوبليش": "execnb.minipy.display.DisplayPublisher.publish",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_جافاسكريبت": "execnb.minipy.display.display_javascript",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_جبيج": "execnb.minipy.display.display_jpeg",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_جسون": "execnb.minipy.display.display_json",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_سفج": "execnb.minipy.display.display_svg",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_لاتيكس": "execnb.minipy.display.display_latex",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_ماركدون": "execnb.minipy.display.display_markdown",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_هاندل": "execnb.minipy.display.DisplayHandle",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_هاندل_حدّث": "execnb.minipy.display.DisplayHandle.update",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_هاندل_ديسبلي": "execnb.minipy.display.DisplayHandle.display",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_هتمل": "execnb.minipy.display.display_html",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك": "execnb.minipy.display.DisplayHook",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك_اكتب_اوتبوت_برومبت": "execnb.minipy.display.DisplayHook.write_output_prompt",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك_اكتب_فورمات_بيانات": "execnb.minipy.display.DisplayHook.write_format_data",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك_سيميكولون_عند_نهاية_من_يكسبريسيون": "execnb.minipy.display.DisplayHook.semicolon_at_end_of_expression",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك_كومبوت_فورمات_بيانات": "execnb.minipy.display.DisplayHook.compute_format_data",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_هوك_كويت": "execnb.minipy.display.DisplayHook.quiet",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_وبجيكت": "execnb.minipy.display.DisplayObject",
    "يكسيكنب_مينيبي_ديسبلي_ديسبلي_ويب": "execnb.minipy.display.display_webp",
    "يكسيكنب_مينيبي_ديسبلي_ريتش_اوتبوت": "execnb.minipy.display.RichOutput",
    "يكسيكنب_مينيبي_ديسبلي_كابتور_اوتبوت": "execnb.minipy.display.capture_output",
    "يكسيكنب_مينيبي_ديسبلي_كابتوريد_IO": "execnb.minipy.display.CapturedIO",
    "يكسيكنب_مينيبي_ديسبلي_كابتوريد_IO_شو": "execnb.minipy.display.CapturedIO.show",
    "يكسيكنب_مينيبي_ديسبلي_كابتورينج_ديسبلي_بوبليشير": "execnb.minipy.display.CapturingDisplayPublisher",
    "يكسيكنب_مينيبي_ديسبلي_كابتورينج_ديسبلي_بوبليشير_امسح_اوتبوت": "execnb.minipy.display.CapturingDisplayPublisher.clear_output",
    "يكسيكنب_مينيبي_ديسبلي_كابتورينج_ديسبلي_بوبليشير_بوبليش": "execnb.minipy.display.CapturingDisplayPublisher.publish",
    "يكسيكنب_مينيبي_ديسبلي_لاتيكس": "execnb.minipy.display.Latex",
    "يكسيكنب_مينيبي_ديسبلي_ماث": "execnb.minipy.display.Math",
    "يكسيكنب_مينيبي_ديسبلي_ماركدون": "execnb.minipy.display.Markdown",
    "يكسيكنب_مينيبي_ديسبلي_نص_ديسبلي_وبجيكت": "execnb.minipy.display.TextDisplayObject",
    "يكسيكنب_مينيبي_ديسبلي_يماج": "execnb.minipy.display.Image",
    "يكسيكنب_مينيبي_سكريبت_ارج_قسّم": "execnb.minipy.script.arg_split",
    "يكسيكنب_مينيبي_سكريبت_سكريبت_ارجف": "execnb.minipy.script.script_argv",
    "يكسيكنب_مينيبي_سكريبت_شغّل_سكريبت": "execnb.minipy.script.run_script",
    "يكسيكنب_مينيبي_فورماتيرس_ديسبلي_فورماتير": "execnb.minipy.formatters.DisplayFormatter",
    "يكسيكنب_مينيبي_فورماتيرس_ديسبلي_فورماتير_فورمات": "execnb.minipy.formatters.DisplayFormatter.format",
    "يكسيكنب_مينيبي_كومبيليروب_كاتشينج_كومبيلير": "execnb.minipy.compilerop.CachingCompiler",
    "يكسيكنب_مينيبي_كومبيليروب_كاتشينج_كومبيلير_است_بارس": "execnb.minipy.compilerop.CachingCompiler.ast_parse",
    "يكسيكنب_مينيبي_كومبيليروب_كاتشينج_كومبيلير_ذاكرة_مؤقتة": "execnb.minipy.compilerop.CachingCompiler.cache",
    "يكسيكنب_مينيبي_كومبيليروب_كاتشينج_كومبيلير_يكسترا_أعلام": "execnb.minipy.compilerop.CachingCompiler.extra_flags",
    "يكسيكنب_مينيبي_كومبيليروب_كود_اسم": "execnb.minipy.compilerop.code_name",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين": "execnb.minipy.magics.MagicsMixin",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_إعداد": "execnb.minipy.magics.MagicsMixin.config",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_بود": "execnb.minipy.magics.MagicsMixin.pwd",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_بينفو": "execnb.minipy.magics.MagicsMixin.pinfo",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_بينفو_2": "execnb.minipy.magics.MagicsMixin.pinfo2",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_تيميت": "execnb.minipy.magics.MagicsMixin.timeit",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_جيتاوتبوت": "execnb.minipy.magics.MagicsMixin.getoutput",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_ريجيستير_ماجيك_فونكتيون": "execnb.minipy.magics.MagicsMixin.register_magic_function",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_سيستيم": "execnb.minipy.magics.MagicsMixin.system",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_شغّل_سطر_ماجيك": "execnb.minipy.magics.MagicsMixin.run_line_magic",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_شغّل_سيل_ماجيك": "execnb.minipy.magics.MagicsMixin.run_cell_magic",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_شو_وساج": "execnb.minipy.magics.MagicsMixin.show_usage",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_ضبط_ينف": "execnb.minipy.magics.MagicsMixin.set_env",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_فار_يكسباند": "execnb.minipy.magics.MagicsMixin.var_expand",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_كابتور": "execnb.minipy.magics.MagicsMixin.capture",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_كد": "execnb.minipy.magics.MagicsMixin.cd",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_لسماجيك": "execnb.minipy.magics.MagicsMixin.lsmagic",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_ماتبلوتليب": "execnb.minipy.magics.MagicsMixin.matplotlib",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_هتمل": "execnb.minipy.magics.MagicsMixin.html",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_وريتيفيل": "execnb.minipy.magics.MagicsMixin.writefile",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_وقت": "execnb.minipy.magics.MagicsMixin.time",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_وهو": "execnb.minipy.magics.MagicsMixin.who",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_وهو_لس": "execnb.minipy.magics.MagicsMixin.who_ls",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_وهوس": "execnb.minipy.magics.MagicsMixin.whos",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_ينف": "execnb.minipy.magics.MagicsMixin.env",
    "يكسيكنب_مينيبي_ماجيكس_ماجيكس_ميكسين_ينيت_ماجيكس": "execnb.minipy.magics.MagicsMixin.init_magics",
    "يكسيكنب_مينيبي_ماجيكس_وساج_خطأ": "execnb.minipy.magics.UsageError",
    "يكسيكنب_مينيبي_نص_S_قائمة": "execnb.minipy.text.SList",
    "يكسيكنب_مينيبي_نص_دولار_فورماتير": "execnb.minipy.text.DollarFormatter",
    "يكسيكنب_مينيبي_نص_دولار_فورماتير_بارس": "execnb.minipy.text.DollarFormatter.parse",
    "يكسيكنب_مينيبي_نص_فول_يفال_فورماتير": "execnb.minipy.text.FullEvalFormatter",
    "يكسيكنب_مينيبي_نص_فول_يفال_فورماتير_فورمات": "execnb.minipy.text.FullEvalFormatter.vformat",
    "يكسيكنب_مينيبي_يفينتس_يفينت_ماناجير": "execnb.minipy.events.EventManager",
    "يكسيكنب_مينيبي_يفينتس_يفينت_ماناجير_تريجير": "execnb.minipy.events.EventManager.trigger",
    "يكسيكنب_مينيبي_يفينتس_يفينت_ماناجير_ريجيستير": "execnb.minipy.events.EventManager.register",
    "يكسيكنب_مينيبي_يفينتس_يفينت_ماناجير_ونريجيستير": "execnb.minipy.events.EventManager.unregister",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_اسيمبل_كونتينويد_سطر": "execnb.minipy.inputtransformer2.assemble_continued_line",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ترانسفورمير_ماناجير": "execnb.minipy.inputtransformer2.TransformerManager",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ترانسفورمير_ماناجير_ترانسفورم_سيل": "execnb.minipy.inputtransformer2.TransformerManager.transform_cell",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ترانسفورمير_ماناجير_دو_توكين_ترانسفورمس": "execnb.minipy.inputtransformer2.TransformerManager.do_token_transforms",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ترانسفورمير_ماناجير_دو_واحد_توكين_ترانسفورم": "execnb.minipy.inputtransformer2.TransformerManager.do_one_token_transform",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_توكين_ترانسفورم_أساس": "execnb.minipy.inputtransformer2.TokenTransformBase",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_توكين_ترانسفورم_أساس_ترانسفورم": "execnb.minipy.inputtransformer2.TokenTransformBase.transform",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_توكين_ترانسفورم_أساس_جد": "execnb.minipy.inputtransformer2.TokenTransformBase.find",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_توكين_ترانسفورم_أساس_سورتبي": "execnb.minipy.inputtransformer2.TokenTransformBase.sortby",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_جد_نهاية_من_كونتينويد_سطر": "execnb.minipy.inputtransformer2.find_end_of_continued_line",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_جينيرات_توكينس_كاتش_يرورس": "execnb.minipy.inputtransformer2.generate_tokens_catch_errors",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيستيم_اسيجن": "execnb.minipy.inputtransformer2.SystemAssign",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيستيم_اسيجن_ترانسفورم": "execnb.minipy.inputtransformer2.SystemAssign.transform",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيستيم_اسيجن_جد": "execnb.minipy.inputtransformer2.SystemAssign.find",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيستيم_اسيجن_جد_بر_312": "execnb.minipy.inputtransformer2.SystemAssign.find_pre_312",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيستيم_اسيجن_جد_بوست_312": "execnb.minipy.inputtransformer2.SystemAssign.find_post_312",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_سيل_ماجيك": "execnb.minipy.inputtransformer2.cell_magic",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ليدينج_يمبتي_أسطر": "execnb.minipy.inputtransformer2.leading_empty_lines",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ليدينج_يندينت": "execnb.minipy.inputtransformer2.leading_indent",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ماجيك_اسيجن": "execnb.minipy.inputtransformer2.MagicAssign",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ماجيك_اسيجن_ترانسفورم": "execnb.minipy.inputtransformer2.MagicAssign.transform",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ماجيك_اسيجن_جد": "execnb.minipy.inputtransformer2.MagicAssign.find",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ماك_توكينس_حسب_سطر": "execnb.minipy.inputtransformer2.make_tokens_by_line",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_هيلب_نهاية": "execnb.minipy.inputtransformer2.HelpEnd",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_هيلب_نهاية_ترانسفورم": "execnb.minipy.inputtransformer2.HelpEnd.transform",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_هيلب_نهاية_جد": "execnb.minipy.inputtransformer2.HelpEnd.find",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_يسكابيد_كوماند": "execnb.minipy.inputtransformer2.EscapedCommand",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_يسكابيد_كوماند_ترانسفورم": "execnb.minipy.inputtransformer2.EscapedCommand.transform",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_يسكابيد_كوماند_جد": "execnb.minipy.inputtransformer2.EscapedCommand.find",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_يكسيكوتيون_معلومات": "execnb.minipy.interactiveshell.ExecutionInfo",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_يكسيكوتيون_نتيجة": "execnb.minipy.interactiveshell.ExecutionResult",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_يكسيكوتيون_نتيجة_ريس_خطأ": "execnb.minipy.interactiveshell.ExecutionResult.raise_error",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل": "execnb.minipy.interactiveshell.InteractiveShell",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_بويلتين_تراب": "execnb.minipy.interactiveshell.InteractiveShell.builtin_trap",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_ترانسفورم_سيل": "execnb.minipy.interactiveshell.InteractiveShell.transform_cell",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_جلب_يبيثون": "execnb.minipy.interactiveshell.InteractiveShell.get_ipython",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_شغّل_است_نوديس": "execnb.minipy.interactiveshell.InteractiveShell.run_ast_nodes",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_شغّل_سيل": "execnb.minipy.interactiveshell.InteractiveShell.run_cell",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_شغّل_سيل_اسينك": "execnb.minipy.interactiveshell.InteractiveShell.run_cell_async",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_شغّل_كود": "execnb.minipy.interactiveshell.InteractiveShell.run_code",
    "يكسيكنب_مينيبي_ينتيراكتيفيشيل_ينتيراكتيف_شيل_شوتراسيباك": "execnb.minipy.interactiveshell.InteractiveShell.showtraceback",
    "يكسيكنب_مينيبي_ينلين_برينت_فيجور": "execnb.minipy.inline.print_figure",
    "يكسيكنب_مينيبي_ينلين_جديد_فيجور_ماناجير": "execnb.minipy.inline.new_figure_manager",
    "يكسيكنب_مينيبي_ينلين_جديد_فيجور_ماناجير_جيفين_فيجور": "execnb.minipy.inline.new_figure_manager_given_figure",
    "يكسيكنب_مينيبي_ينلين_ريتينا_فيجور": "execnb.minipy.inline.retina_figure",
    "يكسيكنب_مينيبي_ينلين_سيليكت_فيجور_فورمات": "execnb.minipy.inline.select_figure_format",
    "يكسيكنب_مينيبي_ينلين_شو": "execnb.minipy.inline.show",
    "يكسيكنب_مينيبي_ينلين_فلوش_فيجوريس": "execnb.minipy.inline.flush_figures",
    "يكسيكنب_مينيبي_ينلين_كونفيجور_ينلين_سوبورت": "execnb.minipy.inline.configure_inline_support",
}

EXECNB_CONSTS = {
    "يكسيكنب_شيل_IN_COLAB": "execnb.shell.IN_COLAB",
    "يكسيكنب_شيل_IN_جوبيتير": "execnb.shell.IN_JUPYTER",
    "يكسيكنب_شيل_IN_نوتيبوك": "execnb.shell.IN_NOTEBOOK",
    "يكسيكنب_شيل_IN_يبيثون": "execnb.shell.IN_IPYTHON",
    "يكسيكنب_شيل_ماكسلين": "execnb.shell.MAXLEN",
    "يكسيكنب_مينيبي_بريتي_MAX_SEQ_طول": "execnb.minipy.pretty.MAX_SEQ_LENGTH",
    "يكسيكنب_مينيبي_تيمينج_روساج_SELF": "execnb.minipy.timing.RUSAGE_SELF",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ESC_HELP": "execnb.minipy.inputtransformer2.ESC_HELP",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ESC_HELP2": "execnb.minipy.inputtransformer2.ESC_HELP2",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ESC_MAGIC": "execnb.minipy.inputtransformer2.ESC_MAGIC",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ESC_SHELL": "execnb.minipy.inputtransformer2.ESC_SHELL",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ESC_SH_CAP": "execnb.minipy.inputtransformer2.ESC_SH_CAP",
    "يكسيكنب_مينيبي_ينبوترانسفورمير_2_ترانسفورم_LOOP_LIMIT": "execnb.minipy.inputtransformer2.TRANSFORM_LOOP_LIMIT",
}

IMPORT_MODULES = ['execnb', 'execnb.minipy.compilerop', 'execnb.minipy.display', 'execnb.minipy.events', 'execnb.minipy.formatters', 'execnb.minipy.inline', 'execnb.minipy.inputtransformer2', 'execnb.minipy.interactiveshell', 'execnb.minipy.magics', 'execnb.minipy.pretty', 'execnb.minipy.script', 'execnb.minipy.text', 'execnb.minipy.timing', 'execnb.shell']
IMPORT_CHECK = r"(?<![\w.])(?:execnb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXECNB_HELP = [
    "# execnb - مكتبة execnb للغة APL",
]

_EXECNB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _execnb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXECNB_CONSTS:
        return EXECNB_CONSTS[word]
    if word in EXECNB_FUNCS:
        return EXECNB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXECNB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXECNB_TOKEN.sub(_execnb_replace, text)
