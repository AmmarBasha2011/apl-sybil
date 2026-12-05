"""مولّد تلقائياً — مكتبة sybil لـ APL.

مكتبة sybil للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sybil، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYBIL_FUNCS = {
    "سيبيل_بارسيرس_ريست_امسح_امسح_ناميسباك_بارسير": "sybil.parsers.rest.clear.ClearNamespaceParser",
    "سيبيل_بارسيرس_ريست_دوكتيست_دوك_تيست_بارسير": "sybil.parsers.rest.doctest.DocTestParser",
    "سيبيل_بارسيرس_ريست_دوكتيست_دوك_تيست_ديريكتيف_بارسير": "sybil.parsers.rest.doctest.DocTestDirectiveParser",
    "سيبيل_بارسيرس_ريست_سكيب_سكيب_بارسير": "sybil.parsers.rest.skip.SkipParser",
    "سيبيل_بارسيرس_ريست_كابتور_دوكومينت_معكوس_أسطر": "sybil.parsers.rest.capture.DocumentReversedLines",
    "سيبيل_بارسيرس_ريست_كابتور_دوكومينت_معكوس_أسطر_كرر_ويث_سطر_رقم": "sybil.parsers.rest.capture.DocumentReversedLines.iterate_with_line_number",
    "سيبيل_بارسيرس_ريست_كابتور_كابتور_بارسير": "sybil.parsers.rest.capture.CaptureParser",
    "سيبيل_بارسيرس_ريست_كابتور_يندينت_مطابقات": "sybil.parsers.rest.capture.indent_matches",
    "سيبيل_بارسيرس_ريست_كوديبلوك_بيثون_كود_بلوك_بارسير": "sybil.parsers.rest.codeblock.PythonCodeBlockParser",
    "سيبيل_بارسيرس_ريست_كوديبلوك_كود_بلوك_بارسير": "sybil.parsers.rest.codeblock.CodeBlockParser",
    "سيبيل_بارسيرس_ريست_كوديبلوك_كود_بلوك_بارسير_حشو": "sybil.parsers.rest.codeblock.CodeBlockParser.pad",
    "سيبيل_بارسيرس_ريست_ليكسيرس_بارس_خيارات_اند_ساورك": "sybil.parsers.rest.lexers.parse_options_and_source",
    "سيبيل_بارسيرس_ريست_ليكسيرس_ديريكتيف_ليكسير": "sybil.parsers.rest.lexers.DirectiveLexer",
    "سيبيل_بارسيرس_ريست_ليكسيرس_ديريكتيف_ين_كومينت_ليكسير": "sybil.parsers.rest.lexers.DirectiveInCommentLexer",
    "سيبيل_بارسيرس_سكيب_سكيب": "sybil.parsers.skip.skip",
    "سيبيل_بارسيرس_كابتور_بارس_كابتوريس": "sybil.parsers.capture.parse_captures",
    "سيبيل_بارسيرس_ماركدون_امسح_امسح_ناميسباك_بارسير": "sybil.parsers.markdown.clear.ClearNamespaceParser",
    "سيبيل_بارسيرس_ماركدون_سكيب_سكيب_بارسير": "sybil.parsers.markdown.skip.SkipParser",
    "سيبيل_بارسيرس_ماركدون_كوديبلوك_بيثون_كود_بلوك_بارسير": "sybil.parsers.markdown.codeblock.PythonCodeBlockParser",
    "سيبيل_بارسيرس_ماركدون_كوديبلوك_كود_بلوك_بارسير": "sybil.parsers.markdown.codeblock.CodeBlockParser",
    "سيبيل_بارسيرس_ماركدون_ليكسيرس_ديريكتيف_ين_HTML_كومينت_ليكسير": "sybil.parsers.markdown.lexers.DirectiveInHTMLCommentLexer",
    "سيبيل_بارسيرس_ماركدون_ليكسيرس_راو_فينسيد_كود_بلوك_ليكسير": "sybil.parsers.markdown.lexers.RawFencedCodeBlockLexer",
    "سيبيل_بارسيرس_ماركدون_ليكسيرس_راو_فينسيد_كود_بلوك_ليكسير_طابق_كلوسيس_يكسيستينج": "sybil.parsers.markdown.lexers.RawFencedCodeBlockLexer.match_closes_existing",
    "سيبيل_بارسيرس_ماركدون_ليكسيرس_راو_فينسيد_كود_بلوك_ليكسير_ماك_ريجيون": "sybil.parsers.markdown.lexers.RawFencedCodeBlockLexer.make_region",
    "سيبيل_بارسيرس_ماركدون_ليكسيرس_فينسيد_كود_بلوك_ليكسير": "sybil.parsers.markdown.lexers.FencedCodeBlockLexer",
    "سيبيل_بارسيرس_مجرد_امسح_مجرد_امسح_ناميسباك_بارسير": "sybil.parsers.abstract.clear.AbstractClearNamespaceParser",
    "سيبيل_بارسيرس_مجرد_امسح_مجرد_امسح_ناميسباك_بارسير_يفالوات": "sybil.parsers.abstract.clear.AbstractClearNamespaceParser.evaluate",
    "سيبيل_بارسيرس_مجرد_دوكتيست_دوك_تيست_نص_بارسير": "sybil.parsers.abstract.doctest.DocTestStringParser",
    "سيبيل_بارسيرس_مجرد_سكيب_مجرد_سكيب_بارسير": "sybil.parsers.abstract.skip.AbstractSkipParser",
    "سيبيل_بارسيرس_مجرد_كوديبلوك_بيثون_دوك_تيست_ور_كود_بلوك_بارسير": "sybil.parsers.abstract.codeblock.PythonDocTestOrCodeBlockParser",
    "سيبيل_بارسيرس_مجرد_كوديبلوك_مجرد_كود_بلوك_بارسير": "sybil.parsers.abstract.codeblock.AbstractCodeBlockParser",
    "سيبيل_بارسيرس_مجرد_كوديبلوك_مجرد_كود_بلوك_بارسير_يفالوات": "sybil.parsers.abstract.codeblock.AbstractCodeBlockParser.evaluate",
    "سيبيل_بارسيرس_مجرد_ليكسيرس_بلوك_ليكسير": "sybil.parsers.abstract.lexers.BlockLexer",
    "سيبيل_بارسيرس_مجرد_ليكسيرس_ستريب_بريفيكس": "sybil.parsers.abstract.lexers.strip_prefix",
    "سيبيل_بارسيرس_مجرد_ليكسيرس_ليكسير_كوليكتيون": "sybil.parsers.abstract.lexers.LexerCollection",
    "سيبيل_بارسيرس_مجرد_ليكسيرس_ليكسينج_استثناء": "sybil.parsers.abstract.lexers.LexingException",
    "سيبيل_بارسيرس_ميست_امسح_امسح_ناميسباك_بارسير": "sybil.parsers.myst.clear.ClearNamespaceParser",
    "سيبيل_بارسيرس_ميست_دوكتيست_دوك_تيست_ديريكتيف_بارسير": "sybil.parsers.myst.doctest.DocTestDirectiveParser",
    "سيبيل_بارسيرس_ميست_سكيب_سكيب_بارسير": "sybil.parsers.myst.skip.SkipParser",
    "سيبيل_بارسيرس_ميست_كوديبلوك_بيثون_كود_بلوك_بارسير": "sybil.parsers.myst.codeblock.PythonCodeBlockParser",
    "سيبيل_بارسيرس_ميست_كوديبلوك_كود_بلوك_بارسير": "sybil.parsers.myst.codeblock.CodeBlockParser",
    "سيبيل_بارسيرس_ميست_ليكسيرس_بارس_يامل_خيارات": "sybil.parsers.myst.lexers.parse_yaml_options",
    "سيبيل_بارسيرس_ميست_ليكسيرس_ديريكتيف_ليكسير": "sybil.parsers.myst.lexers.DirectiveLexer",
    "سيبيل_بارسيرس_ميست_ليكسيرس_ديريكتيف_ين_بيرسينت_كومينت_ليكسير": "sybil.parsers.myst.lexers.DirectiveInPercentCommentLexer",
    "سيبيل_بيثون_جد_سبيك": "sybil.python.find_spec",
    "سيبيل_بيثون_جد_كونتينير": "sybil.python.find_container",
    "سيبيل_بيثون_مودول_اسم": "sybil.python.module_name",
    "سيبيل_بيثون_يمبورت_كلينوب": "sybil.python.import_cleanup",
    "سيبيل_بيثون_يمبورت_مودول_فروم_مسار": "sybil.python.import_module_from_path",
    "سيبيل_دوكومينت_بيثون_دوك_نص_دوكومينت": "sybil.document.PythonDocStringDocument",
    "سيبيل_دوكومينت_بيثون_دوك_نص_دوكومينت_بارس": "sybil.document.PythonDocStringDocument.parse",
    "سيبيل_دوكومينت_بيثون_دوك_نص_دوكومينت_يكستراكت_دوكسترينجس": "sybil.document.PythonDocStringDocument.extract_docstrings",
    "سيبيل_دوكومينت_بيثون_دوكومينت": "sybil.document.PythonDocument",
    "سيبيل_دوكومينت_بيثون_دوكومينت_يمبورت_دوكومينت": "sybil.document.PythonDocument.import_document",
    "سيبيل_دوكومينت_بيثون_دوكومينت_يمبورت_مسار": "sybil.document.PythonDocument.import_path",
    "سيبيل_دوكومينت_دوكومينت": "sybil.document.Document",
    "سيبيل_دوكومينت_دوكومينت_أضف": "sybil.document.Document.add",
    "سيبيل_دوكومينت_دوكومينت_اسحب_يفالواتور": "sybil.document.Document.pop_evaluator",
    "سيبيل_دوكومينت_دوكومينت_بارس": "sybil.document.Document.parse",
    "سيبيل_دوكومينت_دوكومينت_بوش_يفالواتور": "sybil.document.Document.push_evaluator",
    "سيبيل_دوكومينت_دوكومينت_ريجيون_ديتيلس": "sybil.document.Document.region_details",
    "سيبيل_دوكومينت_دوكومينت_ريس_وفيرلاب": "sybil.document.Document.raise_overlap",
    "سيبيل_دوكومينت_دوكومينت_سطر_كولومن": "sybil.document.Document.line_column",
    "سيبيل_دوكومينت_دوكومينت_يفالوات": "sybil.document.Document.evaluate",
    "سيبيل_دوكومينت_دوكومينت_يكسامبليس": "sybil.document.Document.examples",
    "سيبيل_دوكومينت_ناميسباك_باكاج_دوكومينت": "sybil.document.NamespacePackageDocument",
    "سيبيل_دوكومينت_ناميسباك_باكاج_دوكومينت_يمبورت_مسار": "sybil.document.NamespacePackageDocument.import_path",
    "سيبيل_ريجيون_ريجيون": "sybil.region.Region",
    "سيبيل_ريجيون_ريجيون_ادجوست": "sybil.region.Region.adjust",
    "سيبيل_ريجيون_ريجيون_تريم": "sybil.region.Region.trim",
    "سيبيل_ريجيون_ليكسيم": "sybil.region.Lexeme",
    "سيبيل_ريجيون_ليكسيم_ستريب_ليدينج_نيولينيس": "sybil.region.Lexeme.strip_leading_newlines",
    "سيبيل_سيبيل_سيبيل": "sybil.sybil.Sybil",
    "سيبيل_سيبيل_سيبيل_بارس": "sybil.sybil.Sybil.parse",
    "سيبيل_سيبيل_سيبيل_بيتيست": "sybil.sybil.Sybil.pytest",
    "سيبيل_سيبيل_سيبيل_شاولد_بارس": "sybil.sybil.Sybil.should_parse",
    "سيبيل_سيبيل_سيبيل_كوليكتيون": "sybil.sybil.SybilCollection",
    "سيبيل_سيبيل_سيبيل_كوليكتيون_بيتيست": "sybil.sybil.SybilCollection.pytest",
    "سيبيل_سيبيل_سيبيل_كوليكتيون_ونيتيست": "sybil.sybil.SybilCollection.unittest",
    "سيبيل_سيبيل_سيبيل_ونيتيست": "sybil.sybil.Sybil.unittest",
    "سيبيل_سيبيل_سيبيل_يدينتيفي": "sybil.sybil.Sybil.identify",
    "سيبيل_نص_سطر_رقم_وفسيتس": "sybil.text.LineNumberOffsets",
    "سيبيل_نص_سطر_رقم_وفسيتس_جلب": "sybil.text.LineNumberOffsets.get",
    "سيبيل_يفالواتورس_بيثون_بيثون_يفالواتور": "sybil.evaluators.python.PythonEvaluator",
    "سيبيل_يفالواتورس_بيثون_حشو": "sybil.evaluators.python.pad",
    "سيبيل_يفالواتورس_دوكتيست_اوتبوت_تشيكير": "sybil.evaluators.doctest.OutputChecker",
    "سيبيل_يفالواتورس_دوكتيست_اوتبوت_تشيكير_اوتبوت_فرق": "sybil.evaluators.doctest.OutputChecker.output_difference",
    "سيبيل_يفالواتورس_دوكتيست_اوتبوت_تشيكير_تشيك_اوتبوت": "sybil.evaluators.doctest.OutputChecker.check_output",
    "سيبيل_يفالواتورس_دوكتيست_دوك_تيست": "sybil.evaluators.doctest.DocTest",
    "سيبيل_يفالواتورس_دوكتيست_دوك_تيست_رونير": "sybil.evaluators.doctest.DocTestRunner",
    "سيبيل_يفالواتورس_دوكتيست_دوك_تيست_يفالواتور": "sybil.evaluators.doctest.DocTestEvaluator",
    "سيبيل_يفالواتورس_دوكتيست_عشري_ابروكس_يكوال": "sybil.evaluators.doctest.float_approx_equal",
    "سيبيل_يفالواتورس_سكيب_سكيب_حالة": "sybil.evaluators.skip.SkipState",
    "سيبيل_يفالواتورس_سكيب_سكيبير": "sybil.evaluators.skip.Skipper",
    "سيبيل_يفالواتورس_سكيب_سكيبير_احذف": "sybil.evaluators.skip.Skipper.remove",
    "سيبيل_يفالواتورس_سكيب_سكيبير_حالة_فور": "sybil.evaluators.skip.Skipper.state_for",
    "سيبيل_يفالواتورس_سكيب_سكيبير_يفالوات_سكيب_يكسامبل": "sybil.evaluators.skip.Skipper.evaluate_skip_example",
    "سيبيل_يفالواتورس_سكيب_سكيبير_يفالوات_وثير_يكسامبل": "sybil.evaluators.skip.Skipper.evaluate_other_example",
    "سيبيل_يفالواتورس_سكيب_سكيبير_ينستال": "sybil.evaluators.skip.Skipper.install",
    "سيبيل_يفالواتورس_سكيب_يف": "sybil.evaluators.skip.If",
    "سيبيل_يفالواتورس_كابتور_يفالوات_كابتور": "sybil.evaluators.capture.evaluate_capture",
    "سيبيل_يكسامبل_سيبيل_فيلور": "sybil.example.SybilFailure",
    "سيبيل_يكسامبل_نوت_يفالواتيد": "sybil.example.NotEvaluated",
    "سيبيل_يكسامبل_يكسامبل": "sybil.example.Example",
    "سيبيل_يكسامبل_يكسامبل_يفالوات": "sybil.example.Example.evaluate",
    "سيبيل_ينتيجراتيون_بيتيست_بيتيست_ينتيجراتيون": "sybil.integration.pytest.pytest_integration",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر": "sybil.integration.pytest.SybilItem",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_جيتبارينت": "sybil.integration.pytest.SybilItem.getparent",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_رونتيست": "sybil.integration.pytest.SybilItem.runtest",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_ريبر_فيلور": "sybil.integration.pytest.SybilItem.repr_failure",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_ريبورتينفو": "sybil.integration.pytest.SybilItem.reportinfo",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_ريكويست_فيكستوريس": "sybil.integration.pytest.SybilItem.request_fixtures",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_سيتوب": "sybil.integration.pytest.SybilItem.setup",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_فيلور_ريبر": "sybil.integration.pytest.SybilFailureRepr",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_فيلور_ريبر_توتيرمينال": "sybil.integration.pytest.SybilFailureRepr.toterminal",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_ملف": "sybil.integration.pytest.SybilFile",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_ملف_تيردون": "sybil.integration.pytest.SybilFile.teardown",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_ملف_سيتوب": "sybil.integration.pytest.SybilFile.setup",
    "سيبيل_ينتيجراتيون_بيتيست_سيبيل_ملف_كوليكت": "sybil.integration.pytest.SybilFile.collect",
    "سيبيل_ينتيجراتيون_ونيتيست_تيست_كاس": "sybil.integration.unittest.TestCase",
    "سيبيل_ينتيجراتيون_ونيتيست_تيست_كاس_تير_دون_كلاس": "sybil.integration.unittest.TestCase.tearDownClass",
    "سيبيل_ينتيجراتيون_ونيتيست_تيست_كاس_شغّل_تيست": "sybil.integration.unittest.TestCase.runTest",
    "سيبيل_ينتيجراتيون_ونيتيست_تيست_كاس_ضبط_وب_كلاس": "sybil.integration.unittest.TestCase.setUpClass",
    "سيبيل_ينتيجراتيون_ونيتيست_تيست_كاس_يد": "sybil.integration.unittest.TestCase.id",
    "سيبيل_ينتيجراتيون_ونيتيست_ونيتيست_ينتيجراتيون": "sybil.integration.unittest.unittest_integration",
}

SYBIL_CONSTS = {
    "سيبيل_بارسيرس_ريست_ليكسيرس_END_باتيرن_تيمبلات": "sybil.parsers.rest.lexers.END_PATTERN_TEMPLATE",
    "سيبيل_بارسيرس_ريست_ليكسيرس_START_باتيرن_تيمبلات": "sybil.parsers.rest.lexers.START_PATTERN_TEMPLATE",
    "سيبيل_بارسيرس_ماركدون_ليكسيرس_ديريكتيف_IN_HTML_كومينت_END": "sybil.parsers.markdown.lexers.DIRECTIVE_IN_HTML_COMMENT_END",
    "سيبيل_بارسيرس_ماركدون_ليكسيرس_ديريكتيف_IN_HTML_كومينت_START": "sybil.parsers.markdown.lexers.DIRECTIVE_IN_HTML_COMMENT_START",
    "سيبيل_بارسيرس_ميست_ليكسيرس_INFO_باتيرن": "sybil.parsers.myst.lexers.INFO_PATTERN",
    "سيبيل_بارسيرس_ميست_ليكسيرس_ديريكتيف_IN_بيرسينت_كومينت_END": "sybil.parsers.myst.lexers.DIRECTIVE_IN_PERCENT_COMMENT_END",
    "سيبيل_بارسيرس_ميست_ليكسيرس_ديريكتيف_IN_بيرسينت_كومينت_START": "sybil.parsers.myst.lexers.DIRECTIVE_IN_PERCENT_COMMENT_START",
    "سيبيل_بيثون_INIT_FILE": "sybil.python.INIT_FILE",
    "سيبيل_تيبينج_TYPE_تشيكينج": "sybil.typing.TYPE_CHECKING",
    "سيبيل_ريجيون_MAX_REPR_PART_طول": "sybil.region.MAX_REPR_PART_LENGTH",
    "سيبيل_ريجيون_كونتراكتيد": "sybil.region.CONTRACTED",
    "سيبيل_يفالواتورس_دوكتيست_KEEP_تريلينج_وهيتيسباك": "sybil.evaluators.doctest.KEEP_TRAILING_WHITESPACE",
    "سيبيل_يفالواتورس_دوكتيست_رقم": "sybil.evaluators.doctest.NUMBER",
    "سيبيل_يكسامبل_TYPE_تشيكينج": "sybil.example.TYPE_CHECKING",
}

IMPORT_MODULES = ['sybil', 'sybil.document', 'sybil.evaluators.capture', 'sybil.evaluators.doctest', 'sybil.evaluators.python', 'sybil.evaluators.skip', 'sybil.example', 'sybil.integration.pytest', 'sybil.integration.unittest', 'sybil.parsers.abstract.clear', 'sybil.parsers.abstract.codeblock', 'sybil.parsers.abstract.doctest', 'sybil.parsers.abstract.lexers', 'sybil.parsers.abstract.skip', 'sybil.parsers.capture', 'sybil.parsers.markdown.clear', 'sybil.parsers.markdown.codeblock', 'sybil.parsers.markdown.lexers', 'sybil.parsers.markdown.skip', 'sybil.parsers.myst.clear', 'sybil.parsers.myst.codeblock', 'sybil.parsers.myst.doctest', 'sybil.parsers.myst.lexers', 'sybil.parsers.myst.skip', 'sybil.parsers.rest.capture', 'sybil.parsers.rest.clear', 'sybil.parsers.rest.codeblock', 'sybil.parsers.rest.doctest', 'sybil.parsers.rest.lexers', 'sybil.parsers.rest.skip', 'sybil.parsers.skip', 'sybil.python', 'sybil.region', 'sybil.sybil', 'sybil.text', 'sybil.typing']
IMPORT_CHECK = r"(?<![\w.])(?:sybil)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYBIL_HELP = [
    "# sybil - مكتبة sybil للغة APL",
]

_SYBIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sybil_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYBIL_CONSTS:
        return SYBIL_CONSTS[word]
    if word in SYBIL_FUNCS:
        return SYBIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYBIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYBIL_TOKEN.sub(_sybil_replace, text)
