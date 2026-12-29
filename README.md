Last updated: 2026-12-05

# مكتبة sybil للغة APL

مكتبة sybil للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sybil`.

## التثبيت

```
عمار مكتبة تحميل sybil
```

أو من داخل مشروعك:

```apl
استورد sybil
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sybil`، فلازم تكون متسطبة:

```
pip install sybil
```

## الكلمات اللي بتضيفها

**139 عنصراً عربياً** (الدوال: 125، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيبيل_بارسيرس_ريست_امسح_امسح_ناميسباك_بارسير` | `sybil.parsers.rest.clear.ClearNamespaceParser` | دالة |
| `سيبيل_بارسيرس_ريست_دوكتيست_دوك_تيست_بارسير` | `sybil.parsers.rest.doctest.DocTestParser` | دالة |
| `سيبيل_بارسيرس_ريست_دوكتيست_دوك_تيست_ديريكتيف_بارسير` | `sybil.parsers.rest.doctest.DocTestDirectiveParser` | دالة |
| `سيبيل_بارسيرس_ريست_سكيب_سكيب_بارسير` | `sybil.parsers.rest.skip.SkipParser` | دالة |
| `سيبيل_بارسيرس_ريست_كابتور_دوكومينت_معكوس_أسطر` | `sybil.parsers.rest.capture.DocumentReversedLines` | دالة |
| `سيبيل_بارسيرس_ريست_كابتور_دوكومينت_معكوس_أسطر_كرر_ويث_سطر_رقم` | `sybil.parsers.rest.capture.DocumentReversedLines.iterate_with_line_number` | دالة |
| `سيبيل_بارسيرس_ريست_كابتور_كابتور_بارسير` | `sybil.parsers.rest.capture.CaptureParser` | دالة |
| `سيبيل_بارسيرس_ريست_كابتور_يندينت_مطابقات` | `sybil.parsers.rest.capture.indent_matches` | دالة |
| `سيبيل_بارسيرس_ريست_كوديبلوك_بيثون_كود_بلوك_بارسير` | `sybil.parsers.rest.codeblock.PythonCodeBlockParser` | دالة |
| `سيبيل_بارسيرس_ريست_كوديبلوك_كود_بلوك_بارسير` | `sybil.parsers.rest.codeblock.CodeBlockParser` | دالة |
| `سيبيل_بارسيرس_ريست_كوديبلوك_كود_بلوك_بارسير_حشو` | `sybil.parsers.rest.codeblock.CodeBlockParser.pad` | دالة |
| `سيبيل_بارسيرس_ريست_ليكسيرس_بارس_خيارات_اند_ساورك` | `sybil.parsers.rest.lexers.parse_options_and_source` | دالة |
| `سيبيل_بارسيرس_ريست_ليكسيرس_ديريكتيف_ليكسير` | `sybil.parsers.rest.lexers.DirectiveLexer` | دالة |
| `سيبيل_بارسيرس_ريست_ليكسيرس_ديريكتيف_ين_كومينت_ليكسير` | `sybil.parsers.rest.lexers.DirectiveInCommentLexer` | دالة |
| `سيبيل_بارسيرس_سكيب_سكيب` | `sybil.parsers.skip.skip` | دالة |
| `سيبيل_بارسيرس_كابتور_بارس_كابتوريس` | `sybil.parsers.capture.parse_captures` | دالة |
| `سيبيل_بارسيرس_ماركدون_امسح_امسح_ناميسباك_بارسير` | `sybil.parsers.markdown.clear.ClearNamespaceParser` | دالة |
| `سيبيل_بارسيرس_ماركدون_سكيب_سكيب_بارسير` | `sybil.parsers.markdown.skip.SkipParser` | دالة |
| `سيبيل_بارسيرس_ماركدون_كوديبلوك_بيثون_كود_بلوك_بارسير` | `sybil.parsers.markdown.codeblock.PythonCodeBlockParser` | دالة |
| `سيبيل_بارسيرس_ماركدون_كوديبلوك_كود_بلوك_بارسير` | `sybil.parsers.markdown.codeblock.CodeBlockParser` | دالة |
| `سيبيل_بارسيرس_ماركدون_ليكسيرس_ديريكتيف_ين_HTML_كومينت_ليكسير` | `sybil.parsers.markdown.lexers.DirectiveInHTMLCommentLexer` | دالة |
| `سيبيل_بارسيرس_ماركدون_ليكسيرس_راو_فينسيد_كود_بلوك_ليكسير` | `sybil.parsers.markdown.lexers.RawFencedCodeBlockLexer` | دالة |
| `سيبيل_بارسيرس_ماركدون_ليكسيرس_راو_فينسيد_كود_بلوك_ليكسير_طابق_كلوسيس_يكسيستينج` | `sybil.parsers.markdown.lexers.RawFencedCodeBlockLexer.match_closes_existing` | دالة |
| `سيبيل_بارسيرس_ماركدون_ليكسيرس_راو_فينسيد_كود_بلوك_ليكسير_ماك_ريجيون` | `sybil.parsers.markdown.lexers.RawFencedCodeBlockLexer.make_region` | دالة |
| `سيبيل_بارسيرس_ماركدون_ليكسيرس_فينسيد_كود_بلوك_ليكسير` | `sybil.parsers.markdown.lexers.FencedCodeBlockLexer` | دالة |
| `سيبيل_بارسيرس_مجرد_امسح_مجرد_امسح_ناميسباك_بارسير` | `sybil.parsers.abstract.clear.AbstractClearNamespaceParser` | دالة |
| `سيبيل_بارسيرس_مجرد_امسح_مجرد_امسح_ناميسباك_بارسير_يفالوات` | `sybil.parsers.abstract.clear.AbstractClearNamespaceParser.evaluate` | دالة |
| `سيبيل_بارسيرس_مجرد_دوكتيست_دوك_تيست_نص_بارسير` | `sybil.parsers.abstract.doctest.DocTestStringParser` | دالة |
| `سيبيل_بارسيرس_مجرد_سكيب_مجرد_سكيب_بارسير` | `sybil.parsers.abstract.skip.AbstractSkipParser` | دالة |
| `سيبيل_بارسيرس_مجرد_كوديبلوك_بيثون_دوك_تيست_ور_كود_بلوك_بارسير` | `sybil.parsers.abstract.codeblock.PythonDocTestOrCodeBlockParser` | دالة |
| `سيبيل_بارسيرس_مجرد_كوديبلوك_مجرد_كود_بلوك_بارسير` | `sybil.parsers.abstract.codeblock.AbstractCodeBlockParser` | دالة |
| `سيبيل_بارسيرس_مجرد_كوديبلوك_مجرد_كود_بلوك_بارسير_يفالوات` | `sybil.parsers.abstract.codeblock.AbstractCodeBlockParser.evaluate` | دالة |
| `سيبيل_بارسيرس_مجرد_ليكسيرس_بلوك_ليكسير` | `sybil.parsers.abstract.lexers.BlockLexer` | دالة |
| `سيبيل_بارسيرس_مجرد_ليكسيرس_ستريب_بريفيكس` | `sybil.parsers.abstract.lexers.strip_prefix` | دالة |
| `سيبيل_بارسيرس_مجرد_ليكسيرس_ليكسير_كوليكتيون` | `sybil.parsers.abstract.lexers.LexerCollection` | دالة |
| `سيبيل_بارسيرس_مجرد_ليكسيرس_ليكسينج_استثناء` | `sybil.parsers.abstract.lexers.LexingException` | دالة |
| `سيبيل_بارسيرس_ميست_امسح_امسح_ناميسباك_بارسير` | `sybil.parsers.myst.clear.ClearNamespaceParser` | دالة |
| `سيبيل_بارسيرس_ميست_دوكتيست_دوك_تيست_ديريكتيف_بارسير` | `sybil.parsers.myst.doctest.DocTestDirectiveParser` | دالة |
| `سيبيل_بارسيرس_ميست_سكيب_سكيب_بارسير` | `sybil.parsers.myst.skip.SkipParser` | دالة |
| `سيبيل_بارسيرس_ميست_كوديبلوك_بيثون_كود_بلوك_بارسير` | `sybil.parsers.myst.codeblock.PythonCodeBlockParser` | دالة |
| `سيبيل_بارسيرس_ميست_كوديبلوك_كود_بلوك_بارسير` | `sybil.parsers.myst.codeblock.CodeBlockParser` | دالة |
| `سيبيل_بارسيرس_ميست_ليكسيرس_بارس_يامل_خيارات` | `sybil.parsers.myst.lexers.parse_yaml_options` | دالة |
| `سيبيل_بارسيرس_ميست_ليكسيرس_ديريكتيف_ليكسير` | `sybil.parsers.myst.lexers.DirectiveLexer` | دالة |
| `سيبيل_بارسيرس_ميست_ليكسيرس_ديريكتيف_ين_بيرسينت_كومينت_ليكسير` | `sybil.parsers.myst.lexers.DirectiveInPercentCommentLexer` | دالة |
| `سيبيل_بيثون_جد_سبيك` | `sybil.python.find_spec` | دالة |
| `سيبيل_بيثون_جد_كونتينير` | `sybil.python.find_container` | دالة |
| `سيبيل_بيثون_مودول_اسم` | `sybil.python.module_name` | دالة |
| `سيبيل_بيثون_يمبورت_كلينوب` | `sybil.python.import_cleanup` | دالة |
| `سيبيل_بيثون_يمبورت_مودول_فروم_مسار` | `sybil.python.import_module_from_path` | دالة |
| `سيبيل_دوكومينت_بيثون_دوك_نص_دوكومينت` | `sybil.document.PythonDocStringDocument` | دالة |
| `سيبيل_دوكومينت_بيثون_دوك_نص_دوكومينت_بارس` | `sybil.document.PythonDocStringDocument.parse` | دالة |
| `سيبيل_دوكومينت_بيثون_دوك_نص_دوكومينت_يكستراكت_دوكسترينجس` | `sybil.document.PythonDocStringDocument.extract_docstrings` | دالة |
| `سيبيل_دوكومينت_بيثون_دوكومينت` | `sybil.document.PythonDocument` | دالة |
| `سيبيل_دوكومينت_بيثون_دوكومينت_يمبورت_دوكومينت` | `sybil.document.PythonDocument.import_document` | دالة |
| `سيبيل_دوكومينت_بيثون_دوكومينت_يمبورت_مسار` | `sybil.document.PythonDocument.import_path` | دالة |
| `سيبيل_دوكومينت_دوكومينت` | `sybil.document.Document` | دالة |
| `سيبيل_دوكومينت_دوكومينت_أضف` | `sybil.document.Document.add` | دالة |
| `سيبيل_دوكومينت_دوكومينت_اسحب_يفالواتور` | `sybil.document.Document.pop_evaluator` | دالة |
| `سيبيل_دوكومينت_دوكومينت_بارس` | `sybil.document.Document.parse` | دالة |
| `سيبيل_دوكومينت_دوكومينت_بوش_يفالواتور` | `sybil.document.Document.push_evaluator` | دالة |
| `سيبيل_دوكومينت_دوكومينت_ريجيون_ديتيلس` | `sybil.document.Document.region_details` | دالة |
| `سيبيل_دوكومينت_دوكومينت_ريس_وفيرلاب` | `sybil.document.Document.raise_overlap` | دالة |
| `سيبيل_دوكومينت_دوكومينت_سطر_كولومن` | `sybil.document.Document.line_column` | دالة |
| `سيبيل_دوكومينت_دوكومينت_يفالوات` | `sybil.document.Document.evaluate` | دالة |
| `سيبيل_دوكومينت_دوكومينت_يكسامبليس` | `sybil.document.Document.examples` | دالة |
| `سيبيل_دوكومينت_ناميسباك_باكاج_دوكومينت` | `sybil.document.NamespacePackageDocument` | دالة |
| `سيبيل_دوكومينت_ناميسباك_باكاج_دوكومينت_يمبورت_مسار` | `sybil.document.NamespacePackageDocument.import_path` | دالة |
| `سيبيل_ريجيون_ريجيون` | `sybil.region.Region` | دالة |
| `سيبيل_ريجيون_ريجيون_ادجوست` | `sybil.region.Region.adjust` | دالة |
| `سيبيل_ريجيون_ريجيون_تريم` | `sybil.region.Region.trim` | دالة |
| `سيبيل_ريجيون_ليكسيم` | `sybil.region.Lexeme` | دالة |
| `سيبيل_ريجيون_ليكسيم_ستريب_ليدينج_نيولينيس` | `sybil.region.Lexeme.strip_leading_newlines` | دالة |
| `سيبيل_سيبيل_سيبيل` | `sybil.sybil.Sybil` | دالة |
| `سيبيل_سيبيل_سيبيل_بارس` | `sybil.sybil.Sybil.parse` | دالة |
| `سيبيل_سيبيل_سيبيل_بيتيست` | `sybil.sybil.Sybil.pytest` | دالة |
| `سيبيل_سيبيل_سيبيل_شاولد_بارس` | `sybil.sybil.Sybil.should_parse` | دالة |
| `سيبيل_سيبيل_سيبيل_كوليكتيون` | `sybil.sybil.SybilCollection` | دالة |
| `سيبيل_سيبيل_سيبيل_كوليكتيون_بيتيست` | `sybil.sybil.SybilCollection.pytest` | دالة |
| `سيبيل_سيبيل_سيبيل_كوليكتيون_ونيتيست` | `sybil.sybil.SybilCollection.unittest` | دالة |
| `سيبيل_سيبيل_سيبيل_ونيتيست` | `sybil.sybil.Sybil.unittest` | دالة |
| `سيبيل_سيبيل_سيبيل_يدينتيفي` | `sybil.sybil.Sybil.identify` | دالة |
| `سيبيل_نص_سطر_رقم_وفسيتس` | `sybil.text.LineNumberOffsets` | دالة |
| `سيبيل_نص_سطر_رقم_وفسيتس_جلب` | `sybil.text.LineNumberOffsets.get` | دالة |
| `سيبيل_يفالواتورس_بيثون_بيثون_يفالواتور` | `sybil.evaluators.python.PythonEvaluator` | دالة |
| `سيبيل_يفالواتورس_بيثون_حشو` | `sybil.evaluators.python.pad` | دالة |
| `سيبيل_يفالواتورس_دوكتيست_اوتبوت_تشيكير` | `sybil.evaluators.doctest.OutputChecker` | دالة |
| `سيبيل_يفالواتورس_دوكتيست_اوتبوت_تشيكير_اوتبوت_فرق` | `sybil.evaluators.doctest.OutputChecker.output_difference` | دالة |
| `سيبيل_يفالواتورس_دوكتيست_اوتبوت_تشيكير_تشيك_اوتبوت` | `sybil.evaluators.doctest.OutputChecker.check_output` | دالة |
| `سيبيل_يفالواتورس_دوكتيست_دوك_تيست` | `sybil.evaluators.doctest.DocTest` | دالة |
| `سيبيل_يفالواتورس_دوكتيست_دوك_تيست_رونير` | `sybil.evaluators.doctest.DocTestRunner` | دالة |
| `سيبيل_يفالواتورس_دوكتيست_دوك_تيست_يفالواتور` | `sybil.evaluators.doctest.DocTestEvaluator` | دالة |
| `سيبيل_يفالواتورس_دوكتيست_عشري_ابروكس_يكوال` | `sybil.evaluators.doctest.float_approx_equal` | دالة |
| `سيبيل_يفالواتورس_سكيب_سكيب_حالة` | `sybil.evaluators.skip.SkipState` | دالة |
| `سيبيل_يفالواتورس_سكيب_سكيبير` | `sybil.evaluators.skip.Skipper` | دالة |
| `سيبيل_يفالواتورس_سكيب_سكيبير_احذف` | `sybil.evaluators.skip.Skipper.remove` | دالة |
| `سيبيل_يفالواتورس_سكيب_سكيبير_حالة_فور` | `sybil.evaluators.skip.Skipper.state_for` | دالة |
| `سيبيل_يفالواتورس_سكيب_سكيبير_يفالوات_سكيب_يكسامبل` | `sybil.evaluators.skip.Skipper.evaluate_skip_example` | دالة |
| `سيبيل_يفالواتورس_سكيب_سكيبير_يفالوات_وثير_يكسامبل` | `sybil.evaluators.skip.Skipper.evaluate_other_example` | دالة |
| `سيبيل_يفالواتورس_سكيب_سكيبير_ينستال` | `sybil.evaluators.skip.Skipper.install` | دالة |
| `سيبيل_يفالواتورس_سكيب_يف` | `sybil.evaluators.skip.If` | دالة |
| `سيبيل_يفالواتورس_كابتور_يفالوات_كابتور` | `sybil.evaluators.capture.evaluate_capture` | دالة |
| `سيبيل_يكسامبل_سيبيل_فيلور` | `sybil.example.SybilFailure` | دالة |
| `سيبيل_يكسامبل_نوت_يفالواتيد` | `sybil.example.NotEvaluated` | دالة |
| `سيبيل_يكسامبل_يكسامبل` | `sybil.example.Example` | دالة |
| `سيبيل_يكسامبل_يكسامبل_يفالوات` | `sybil.example.Example.evaluate` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_بيتيست_ينتيجراتيون` | `sybil.integration.pytest.pytest_integration` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر` | `sybil.integration.pytest.SybilItem` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_جيتبارينت` | `sybil.integration.pytest.SybilItem.getparent` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_رونتيست` | `sybil.integration.pytest.SybilItem.runtest` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_ريبر_فيلور` | `sybil.integration.pytest.SybilItem.repr_failure` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_ريبورتينفو` | `sybil.integration.pytest.SybilItem.reportinfo` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_ريكويست_فيكستوريس` | `sybil.integration.pytest.SybilItem.request_fixtures` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_عنصر_سيتوب` | `sybil.integration.pytest.SybilItem.setup` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_فيلور_ريبر` | `sybil.integration.pytest.SybilFailureRepr` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_فيلور_ريبر_توتيرمينال` | `sybil.integration.pytest.SybilFailureRepr.toterminal` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_ملف` | `sybil.integration.pytest.SybilFile` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_ملف_تيردون` | `sybil.integration.pytest.SybilFile.teardown` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_ملف_سيتوب` | `sybil.integration.pytest.SybilFile.setup` | دالة |
| `سيبيل_ينتيجراتيون_بيتيست_سيبيل_ملف_كوليكت` | `sybil.integration.pytest.SybilFile.collect` | دالة |
| `سيبيل_ينتيجراتيون_ونيتيست_تيست_كاس` | `sybil.integration.unittest.TestCase` | دالة |
| `سيبيل_ينتيجراتيون_ونيتيست_تيست_كاس_تير_دون_كلاس` | `sybil.integration.unittest.TestCase.tearDownClass` | دالة |
| `سيبيل_ينتيجراتيون_ونيتيست_تيست_كاس_شغّل_تيست` | `sybil.integration.unittest.TestCase.runTest` | دالة |
| `سيبيل_ينتيجراتيون_ونيتيست_تيست_كاس_ضبط_وب_كلاس` | `sybil.integration.unittest.TestCase.setUpClass` | دالة |
| `سيبيل_ينتيجراتيون_ونيتيست_تيست_كاس_يد` | `sybil.integration.unittest.TestCase.id` | دالة |
| `سيبيل_ينتيجراتيون_ونيتيست_ونيتيست_ينتيجراتيون` | `sybil.integration.unittest.unittest_integration` | دالة |
| `سيبيل_بارسيرس_ريست_ليكسيرس_END_باتيرن_تيمبلات` | `sybil.parsers.rest.lexers.END_PATTERN_TEMPLATE` | ثابت |
| `سيبيل_بارسيرس_ريست_ليكسيرس_START_باتيرن_تيمبلات` | `sybil.parsers.rest.lexers.START_PATTERN_TEMPLATE` | ثابت |
| `سيبيل_بارسيرس_ماركدون_ليكسيرس_ديريكتيف_IN_HTML_كومينت_END` | `sybil.parsers.markdown.lexers.DIRECTIVE_IN_HTML_COMMENT_END` | ثابت |
| `سيبيل_بارسيرس_ماركدون_ليكسيرس_ديريكتيف_IN_HTML_كومينت_START` | `sybil.parsers.markdown.lexers.DIRECTIVE_IN_HTML_COMMENT_START` | ثابت |
| `سيبيل_بارسيرس_ميست_ليكسيرس_INFO_باتيرن` | `sybil.parsers.myst.lexers.INFO_PATTERN` | ثابت |
| `سيبيل_بارسيرس_ميست_ليكسيرس_ديريكتيف_IN_بيرسينت_كومينت_END` | `sybil.parsers.myst.lexers.DIRECTIVE_IN_PERCENT_COMMENT_END` | ثابت |
| `سيبيل_بارسيرس_ميست_ليكسيرس_ديريكتيف_IN_بيرسينت_كومينت_START` | `sybil.parsers.myst.lexers.DIRECTIVE_IN_PERCENT_COMMENT_START` | ثابت |
| `سيبيل_بيثون_INIT_FILE` | `sybil.python.INIT_FILE` | ثابت |
| `سيبيل_تيبينج_TYPE_تشيكينج` | `sybil.typing.TYPE_CHECKING` | ثابت |
| `سيبيل_ريجيون_MAX_REPR_PART_طول` | `sybil.region.MAX_REPR_PART_LENGTH` | ثابت |
| `سيبيل_ريجيون_كونتراكتيد` | `sybil.region.CONTRACTED` | ثابت |
| `سيبيل_يفالواتورس_دوكتيست_KEEP_تريلينج_وهيتيسباك` | `sybil.evaluators.doctest.KEEP_TRAILING_WHITESPACE` | ثابت |
| `سيبيل_يفالواتورس_دوكتيست_رقم` | `sybil.evaluators.doctest.NUMBER` | ثابت |
| `سيبيل_يكسامبل_TYPE_تشيكينج` | `sybil.example.TYPE_CHECKING` | ثابت |
