"""مولّد تلقائياً — مكتبة radish_bdd لـ APL.

مكتبة radish للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية radish، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RADISH_BDD_FUNCS = {
    "راديش_بارسير_فيتور_بارسير": "radish.parser.FeatureParser",
    "راديش_بارسير_فيتور_بارسير_بارس": "radish.parser.FeatureParser.parse",
    "راديش_بارسير_كيوردس": "radish.parser.Keywords",
    "راديش_باكجراوند_باكجراوند": "radish.background.Background",
    "راديش_باكجراوند_باكجراوند_إنشاء_ينستانك": "radish.background.Background.create_instance",
    "راديش_تيرين_بيك": "radish.terrain.pick",
    "راديش_رونير_رونير": "radish.runner.Runner",
    "راديش_رونير_رونير_استدعاء_هوكس": "radish.runner.Runner.call_hooks",
    "راديش_رونير_رونير_بدء": "radish.runner.Runner.start",
    "راديش_رونير_رونير_سكيب_ستيب": "radish.runner.Runner.skip_step",
    "راديش_رونير_رونير_شغّل_ستيب": "radish.runner.Runner.run_step",
    "راديش_رونير_رونير_شغّل_سيناريو": "radish.runner.Runner.run_scenario",
    "راديش_رونير_رونير_شغّل_فيتور": "radish.runner.Runner.run_feature",
    "راديش_رونير_رونير_هاندل_يكسيت": "radish.runner.Runner.handle_exit",
    "راديش_رونير_رونير_يكسيت": "radish.runner.Runner.exit",
    "راديش_ستيبريجيستري_ثين": "radish.stepregistry.then",
    "راديش_ستيبريجيستري_جيفين": "radish.stepregistry.given",
    "راديش_ستيبريجيستري_ستيب": "radish.stepregistry.step",
    "راديش_ستيبريجيستري_ستيب_ريجيستري": "radish.stepregistry.StepRegistry",
    "راديش_ستيبريجيستري_ستيب_ريجيستري_امسح": "radish.stepregistry.StepRegistry.clear",
    "راديش_ستيبريجيستري_ستيب_ريجيستري_جلب_باتيرن": "radish.stepregistry.StepRegistry.get_pattern",
    "راديش_ستيبريجيستري_ستيب_ريجيستري_ريجيستير": "radish.stepregistry.StepRegistry.register",
    "راديش_ستيبريجيستري_ستيب_ريجيستري_ريجيستير_وبجيكت": "radish.stepregistry.StepRegistry.register_object",
    "راديش_ستيبريجيستري_ستيبس": "radish.stepregistry.steps",
    "راديش_ستيبريجيستري_وهين": "radish.stepregistry.when",
    "راديش_ستيبموديل_ستيب": "radish.stepmodel.Step",
    "راديش_ستيبموديل_ستيب_بيندينج": "radish.stepmodel.Step.pending",
    "راديش_ستيبموديل_ستيب_بيهاف_ليك": "radish.stepmodel.Step.behave_like",
    "راديش_ستيبموديل_ستيب_ديبوج": "radish.stepmodel.Step.debug",
    "راديش_ستيبموديل_ستيب_سكيب": "radish.stepmodel.Step.skip",
    "راديش_ستيبموديل_ستيب_شغّل": "radish.stepmodel.Step.run",
    "راديش_ستيبموديل_ستيب_يمبيد": "radish.stepmodel.Step.embed",
    "راديش_سيناريو_سيناريو": "radish.scenario.Scenario",
    "راديش_سيناريو_سيناريو_بعد_بارس": "radish.scenario.Scenario.after_parse",
    "راديش_سيناريو_سيناريو_يملك_إلى_شغّل": "radish.scenario.Scenario.has_to_run",
    "راديش_سيناريوتلين_سيناريو_اوتلين": "radish.scenariooutline.ScenarioOutline",
    "راديش_سيناريوتلين_سيناريو_اوتلين_بعد_بارس": "radish.scenariooutline.ScenarioOutline.after_parse",
    "راديش_سيناريوتلين_سيناريو_اوتلين_بويلد_سيناريوس": "radish.scenariooutline.ScenarioOutline.build_scenarios",
    "راديش_سيناريوتلين_سيناريو_اوتلين_جلب_كولومن_ويدث": "radish.scenariooutline.ScenarioOutline.get_column_width",
    "راديش_سيناريولوب_سيناريو_لوب": "radish.scenarioloop.ScenarioLoop",
    "راديش_سيناريولوب_سيناريو_لوب_بعد_بارس": "radish.scenarioloop.ScenarioLoop.after_parse",
    "راديش_سيناريولوب_سيناريو_لوب_بويلد_سيناريوس": "radish.scenarioloop.ScenarioLoop.build_scenarios",
    "راديش_فيتور_فيتور": "radish.feature.Feature",
    "راديش_فيتور_فيتور_يملك_إلى_شغّل": "radish.feature.Feature.has_to_run",
    "راديش_كور_كور": "radish.core.Core",
    "راديش_كور_كور_بارس_فيتور": "radish.core.Core.parse_feature",
    "راديش_كور_كور_بارس_فيتوريس": "radish.core.Core.parse_features",
    "راديش_كور_كونفيجوراتيون": "radish.core.Configuration",
    "راديش_كوستومتيبيريجيستري_بولين_نوع": "radish.customtyperegistry.boolean_type",
    "راديش_كوستومتيبيريجيستري_ريجيستير_كوستوم_نوع": "radish.customtyperegistry.register_custom_type",
    "راديش_كوستومتيبيريجيستري_كوتيد_نص_نوع": "radish.customtyperegistry.quoted_string_type",
    "راديش_كوستومتيبيريجيستري_كوستوم_نوع": "radish.customtyperegistry.custom_type",
    "راديش_كوستومتيبيريجيستري_كوستوم_نوع_ريجيستري": "radish.customtyperegistry.CustomTypeRegistry",
    "راديش_كوستومتيبيريجيستري_كوستوم_نوع_ريجيستري_ريجيستير": "radish.customtyperegistry.CustomTypeRegistry.register",
    "راديش_كوستومتيبيريجيستري_ماث_يكسبريسيون_نوع": "radish.customtyperegistry.math_expression_type",
    "راديش_لودير_حمّل_مودول": "radish.loader.load_module",
    "راديش_لودير_حمّل_مودوليس": "radish.loader.load_modules",
    "راديش_ماتشير_بارس_ستيب_ارجومينتس": "radish.matcher.ParseStepArguments",
    "راديش_ماتشير_بارس_ستيب_ارجومينتس_يفالوات": "radish.matcher.ParseStepArguments.evaluate",
    "راديش_ماتشير_جلب_الأطول_جمّع": "radish.matcher.get_longest_group",
    "راديش_ماتشير_ريجيكس_ستيب_ارجومينتس": "radish.matcher.RegexStepArguments",
    "راديش_ماتشير_ريجيكس_ستيب_ارجومينتس_يفالوات": "radish.matcher.RegexStepArguments.evaluate",
    "راديش_ماتشير_ستيب_طابق": "radish.matcher.StepMatch",
    "راديش_ماتشير_طابق_ستيب": "radish.matcher.match_step",
    "راديش_ماتشير_ميرج_ستيب": "radish.matcher.merge_step",
    "راديش_ماتشير_ميرج_ستيبس": "radish.matcher.merge_steps",
    "راديش_موديل_تاج": "radish.model.Tag",
    "راديش_موديل_موديل": "radish.model.Model",
    "راديش_مين_سيتوب_إعداد": "radish.main.setup_config",
    "راديش_مين_شغّل_فيتوريس": "radish.main.run_features",
    "راديش_مين_شو_فيتوريس": "radish.main.show_features",
    "راديش_مين_مين": "radish.main.main",
    "راديش_هوكريجيستري_هوك_ريجيستري": "radish.hookregistry.HookRegistry",
    "راديش_هوكريجيستري_هوك_ريجيستري_استدعاء": "radish.hookregistry.HookRegistry.call",
    "راديش_هوكريجيستري_هوك_ريجيستري_بويلد_هوكس": "radish.hookregistry.HookRegistry.build_hooks",
    "راديش_هوكريجيستري_هوك_ريجيستري_ريجيستير": "radish.hookregistry.HookRegistry.register",
    "راديش_هوكريجيستري_هوك_ريجيستري_ريسيت": "radish.hookregistry.HookRegistry.reset",
    "راديش_وتيلس_جلب_ديبوجير": "radish.utils.get_debugger",
    "راديش_وتيلس_جلب_فونك_ارج_ناميس": "radish.utils.get_func_arg_names",
    "راديش_وتيلس_جلب_فونك_كود": "radish.utils.get_func_code",
    "راديش_وتيلس_جلب_فونك_لوكاتيون": "radish.utils.get_func_location",
    "راديش_وتيلس_ريكورسيف_جلوب": "radish.utils.recursive_glob",
    "راديش_وتيلس_سينجليتون": "radish.utils.Singleton",
    "راديش_وتيلس_فلاتينيد_باسيديرس": "radish.utils.flattened_basedirs",
    "راديش_وتيلس_فورمات_وتك_إلى_لوكال_تز": "radish.utils.format_utc_to_local_tz",
    "راديش_وتيلس_فيلور": "radish.utils.Failure",
    "راديش_وتيلس_قسّم_ونيسكاب": "radish.utils.split_unescape",
    "راديش_وتيلس_كونسول_اكتب": "radish.utils.console_write",
    "راديش_وتيلس_لوكات": "radish.utils.locate",
    "راديش_وتيلس_ماك_فريد_وبج_قائمة": "radish.utils.make_unique_obj_list",
    "راديش_وتيلس_نص_لريبلاك": "radish.utils.str_lreplace",
    "راديش_وتيلس_يكسباندباث": "radish.utils.expandpath",
    "راديش_يتيراتيونسيناريو_يتيراتيون_سيناريو": "radish.iterationscenario.IterationScenario",
    "راديش_يتيراتيونسيناريو_يتيراتيون_سيناريو_يملك_إلى_شغّل": "radish.iterationscenario.IterationScenario.has_to_run",
    "راديش_يروروراكل_ابورت": "radish.errororacle.abort",
    "راديش_يروروراكل_اكتب_خطأ": "radish.errororacle.write_error",
    "راديش_يروروراكل_اكتب_فيلور": "radish.errororacle.write_failure",
    "راديش_يروروراكل_خطأ_وراكل": "radish.errororacle.error_oracle",
    "راديش_يروروراكل_كاتش_ونهاندليد_استثناء": "radish.errororacle.catch_unhandled_exception",
    "راديش_يروروراكل_هاندل_استثناء": "radish.errororacle.handle_exception",
    "راديش_يكسامبليسيناريو_يكسامبل_سيناريو": "radish.examplescenario.ExampleScenario",
    "راديش_يكسامبليسيناريو_يكسامبل_سيناريو_يملك_إلى_شغّل": "radish.examplescenario.ExampleScenario.has_to_run",
    "راديش_يكستينسيونريجيستري_يكستينسيون": "radish.extensionregistry.extension",
    "راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري": "radish.extensionregistry.ExtensionRegistry",
    "راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_جلب_خيار_ديسكريبتيون": "radish.extensionregistry.ExtensionRegistry.get_option_description",
    "راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_جلب_خيارات": "radish.extensionregistry.ExtensionRegistry.get_options",
    "راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_حمّل": "radish.extensionregistry.ExtensionRegistry.load",
    "راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_ريجيستير": "radish.extensionregistry.ExtensionRegistry.register",
    "راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_ريسيت": "radish.extensionregistry.ExtensionRegistry.reset",
    "راديش_يكستينسيونس_بد_كسمل_وريتير_بدكسمل_وريتير": "radish.extensions.bdd_xml_writer.BDDXMLWriter",
    "راديش_يكستينسيونس_بد_كسمل_وريتير_بدكسمل_وريتير_LOAD_IF": "radish.extensions.bdd_xml_writer.BDDXMLWriter.LOAD_IF",
    "راديش_يكستينسيونس_بد_كسمل_وريتير_بدكسمل_وريتير_جينيرات_بد_كسمل": "radish.extensions.bdd_xml_writer.BDDXMLWriter.generate_bdd_xml",
    "راديش_يكستينسيونس_جونيت_كسمل_وريتير_J_ونيت_XML_وريتير": "radish.extensions.junit_xml_writer.JUnitXMLWriter",
    "راديش_يكستينسيونس_جونيت_كسمل_وريتير_J_ونيت_XML_وريتير_LOAD_IF": "radish.extensions.junit_xml_writer.JUnitXMLWriter.LOAD_IF",
    "راديش_يكستينسيونس_جونيت_كسمل_وريتير_J_ونيت_XML_وريتير_جينيرات_جونيت_كسمل": "radish.extensions.junit_xml_writer.JUnitXMLWriter.generate_junit_xml",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير": "radish.extensions.syslog_writer.SyslogWriter",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_LOAD_IF": "radish.extensions.syslog_writer.SyslogWriter.LOAD_IF",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_جلب_سيناريو_فيتور": "radish.extensions.syslog_writer.SyslogWriter.get_scenario_feature",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سجل": "radish.extensions.syslog_writer.SyslogWriter.log",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_بعد_كل": "radish.extensions.syslog_writer.SyslogWriter.syslog_writer_after_all",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_بعد_يتش_ستيب": "radish.extensions.syslog_writer.SyslogWriter.syslog_writer_after_each_step",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_بعد_يتش_سيناريو": "radish.extensions.syslog_writer.SyslogWriter.syslog_writer_after_each_scenario",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_بعد_يتش_فيتور": "radish.extensions.syslog_writer.SyslogWriter.syslog_writer_after_each_feature",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_قبل_كل": "radish.extensions.syslog_writer.SyslogWriter.syslog_writer_before_all",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_قبل_يتش_ستيب": "radish.extensions.syslog_writer.SyslogWriter.syslog_writer_before_each_step",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_قبل_يتش_سيناريو": "radish.extensions.syslog_writer.SyslogWriter.syslog_writer_before_each_scenario",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_قبل_يتش_فيتور": "radish.extensions.syslog_writer.SyslogWriter.syslog_writer_before_each_feature",
    "راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير": "radish.extensions.formatters.dots.DotOutputFormatter",
    "راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_LOAD_IF": "radish.extensions.formatters.dots.DotOutputFormatter.LOAD_IF",
    "راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_دوت_فورماتير_بعد_يتش_ستيب": "radish.extensions.formatters.dots.DotOutputFormatter.dot_formatter_after_each_step",
    "راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_دوت_فورماتير_بعد_يتش_سيناريو": "radish.extensions.formatters.dots.DotOutputFormatter.dot_formatter_after_each_scenario",
    "راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_دوت_فورماتير_فيلور_سوماري": "radish.extensions.formatters.dots.DotOutputFormatter.dot_formatter_failure_summary",
    "راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_دوت_فورماتير_قبل_يتش_فيتور": "radish.extensions.formatters.dots.DotOutputFormatter.dot_formatter_before_each_feature",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير": "radish.extensions.formatters.gherkin.ConsoleWriter",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_LOAD_IF": "radish.extensions.formatters.gherkin.ConsoleWriter.LOAD_IF",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_جلب_تابل_كول_ويدثس": "radish.extensions.formatters.gherkin.ConsoleWriter.get_table_col_widths",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_جلب_سطر_جومب_تسلسل": "radish.extensions.formatters.gherkin.ConsoleWriter.get_line_jump_seq",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_جلب_كولور_فونك": "radish.extensions.formatters.gherkin.ConsoleWriter.get_color_func",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_جلب_يد_بادينج": "radish.extensions.formatters.gherkin.ConsoleWriter.get_id_padding",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_جلب_يد_سينتينك_بريفيكس": "radish.extensions.formatters.gherkin.ConsoleWriter.get_id_sentence_prefix",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_بعد_يتش_ستيب": "radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_after_each_step",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_بعد_يتش_سيناريو": "radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_after_each_scenario",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_بعد_يتش_فيتور": "radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_after_each_feature",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_قبل_يتش_ستيب": "radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_before_each_step",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_قبل_يتش_سيناريو": "radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_before_each_scenario",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_قبل_يتش_فيتور": "radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_before_each_feature",
    "راديش_يكستينسيونس_فيلور_ديبوجير_فيلور_ديبوجير": "radish.extensions.failure_debugger.FailureDebugger",
    "راديش_يكستينسيونس_فيلور_ديبوجير_فيلور_ديبوجير_LOAD_IF": "radish.extensions.failure_debugger.FailureDebugger.LOAD_IF",
    "راديش_يكستينسيونس_فيلور_ديبوجير_فيلور_ديبوجير_فيلور_ديبوجير": "radish.extensions.failure_debugger.FailureDebugger.failure_debugger",
    "راديش_يكستينسيونس_فيلور_ينسبيكتور_فيلور_ينسبيكتور": "radish.extensions.failure_inspector.FailureInspector",
    "راديش_يكستينسيونس_فيلور_ينسبيكتور_فيلور_ينسبيكتور_LOAD_IF": "radish.extensions.failure_inspector.FailureInspector.LOAD_IF",
    "راديش_يكستينسيونس_فيلور_ينسبيكتور_فيلور_ينسبيكتور_فيلور_ينسبيكتور": "radish.extensions.failure_inspector.FailureInspector.failure_inspector",
    "راديش_يكستينسيونس_كوديكوفيراج_كود_كوفيراج": "radish.extensions.codecoverage.CodeCoverage",
    "راديش_يكستينسيونس_كوديكوفيراج_كود_كوفيراج_LOAD_IF": "radish.extensions.codecoverage.CodeCoverage.LOAD_IF",
    "راديش_يكستينسيونس_كوديكوفيراج_كود_كوفيراج_كوفيراج_إيقاف": "radish.extensions.codecoverage.CodeCoverage.coverage_stop",
    "راديش_يكستينسيونس_كوديكوفيراج_كود_كوفيراج_كوفيراج_بدء": "radish.extensions.codecoverage.CodeCoverage.coverage_start",
    "راديش_يكستينسيونس_كوكومبير_جسون_وريتير_كوكومبير_JSON_وريتير": "radish.extensions.cucumber_json_writer.CucumberJSONWriter",
    "راديش_يكستينسيونس_كوكومبير_جسون_وريتير_كوكومبير_JSON_وريتير_LOAD_IF": "radish.extensions.cucumber_json_writer.CucumberJSONWriter.LOAD_IF",
    "راديش_يكستينسيونس_كوكومبير_جسون_وريتير_كوكومبير_JSON_وريتير_جينيرات_كجسون": "radish.extensions.cucumber_json_writer.CucumberJSONWriter.generate_ccjson",
    "راديش_يكستينسيونس_وسير_بيانات_وسير_بيانات": "radish.extensions.user_data.UserData",
    "راديش_يكستينسيونس_وسير_بيانات_وسير_بيانات_LOAD_IF": "radish.extensions.user_data.UserData.LOAD_IF",
    "راديش_يكستينسيونس_وسير_بيانات_وسير_بيانات_بروسيس_وسير_بيانات": "radish.extensions.user_data.UserData.process_user_data",
    "راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير": "radish.extensions.time_recorder.TimeRecorder",
    "راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_LOAD_IF": "radish.extensions.time_recorder.TimeRecorder.LOAD_IF",
    "راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_بعد_يتش_ستيب": "radish.extensions.time_recorder.TimeRecorder.time_recorder_after_each_step",
    "راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_بعد_يتش_سيناريو": "radish.extensions.time_recorder.TimeRecorder.time_recorder_after_each_scenario",
    "راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_بعد_يتش_فيتور": "radish.extensions.time_recorder.TimeRecorder.time_recorder_after_each_feature",
    "راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_قبل_يتش_ستيب": "radish.extensions.time_recorder.TimeRecorder.time_recorder_before_each_step",
    "راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_قبل_يتش_سيناريو": "radish.extensions.time_recorder.TimeRecorder.time_recorder_before_each_scenario",
    "راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_قبل_يتش_فيتور": "radish.extensions.time_recorder.TimeRecorder.time_recorder_before_each_feature",
    "راديش_يكستينسيونس_يندريبورت_وريتير_يندريبورت_وريتير": "radish.extensions.endreport_writer.EndreportWriter",
    "راديش_يكستينسيونس_يندريبورت_وريتير_يندريبورت_وريتير_LOAD_IF": "radish.extensions.endreport_writer.EndreportWriter.LOAD_IF",
    "راديش_يكستينسيونس_يندريبورت_وريتير_يندريبورت_وريتير_كونسول_اكتب": "radish.extensions.endreport_writer.EndreportWriter.console_write",
    "راديش_يكسيبتيونس_راديش_خطأ": "radish.exceptions.RadishError",
    "راديش_يكسيبتيونس_رونير_يرلي_يكسيت": "radish.exceptions.RunnerEarlyExit",
    "راديش_يكسيبتيونس_سام_ستيب_خطأ": "radish.exceptions.SameStepError",
    "راديش_يكسيبتيونس_ستيب_باتيرن_خطأ": "radish.exceptions.StepPatternError",
    "راديش_يكسيبتيونس_ستيب_ديفينيتيون_نوت_فاوند_خطأ": "radish.exceptions.StepDefinitionNotFoundError",
    "راديش_يكسيبتيونس_ستيب_ريجيكس_خطأ": "radish.exceptions.StepRegexError",
    "راديش_يكسيبتيونس_سيناريو_نوت_فاوند_خطأ": "radish.exceptions.ScenarioNotFoundError",
    "راديش_يكسيبتيونس_فاليداتيون_خطأ": "radish.exceptions.ValidationError",
    "راديش_يكسيبتيونس_فيتور_ملف_سينتاكس_خطأ": "radish.exceptions.FeatureFileSyntaxError",
    "راديش_يكسيبتيونس_فيتور_ملف_نوت_فاوند_خطأ": "radish.exceptions.FeatureFileNotFoundError",
    "راديش_يكسيبتيونس_لانجواج_نوت_سوبورتيد_خطأ": "radish.exceptions.LanguageNotSupportedError",
    "راديش_يكسيبتيونس_هوك_خطأ": "radish.exceptions.HookError",
}

RADISH_BDD_CONSTS = {
    "راديش_بارسير_فيتور_بارسير_افتراضي_لانجواج": "radish.parser.FeatureParser.DEFAULT_LANGUAGE",
    "راديش_بارسير_فيتور_بارسير_لانجواج_لوكاتيون": "radish.parser.FeatureParser.LANGUAGE_LOCATION",
    "راديش_هوكريجيستري_هوك_ريجيستري_افتراضي_HOOK_ORDER": "radish.hookregistry.HookRegistry.DEFAULT_HOOK_ORDER",
    "راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_افتراضي_LOAD_بريوريتي": "radish.extensionregistry.ExtensionRegistry.DEFAULT_LOAD_PRIORITY",
    "راديش_يكستينسيونس_بد_كسمل_وريتير_بدكسمل_وريتير_LOAD_بريوريتي": "radish.extensions.bdd_xml_writer.BDDXMLWriter.LOAD_PRIORITY",
    "راديش_يكستينسيونس_جونيت_كسمل_وريتير_J_ونيت_XML_وريتير_LOAD_بريوريتي": "radish.extensions.junit_xml_writer.JUnitXMLWriter.LOAD_PRIORITY",
    "راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_LOAD_بريوريتي": "radish.extensions.syslog_writer.SyslogWriter.LOAD_PRIORITY",
    "راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_LOAD_بريوريتي": "radish.extensions.formatters.dots.DotOutputFormatter.LOAD_PRIORITY",
    "راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_LOAD_بريوريتي": "radish.extensions.formatters.gherkin.ConsoleWriter.LOAD_PRIORITY",
    "راديش_يكستينسيونس_فيلور_ديبوجير_فيلور_ديبوجير_LOAD_بريوريتي": "radish.extensions.failure_debugger.FailureDebugger.LOAD_PRIORITY",
    "راديش_يكستينسيونس_فيلور_ينسبيكتور_فيلور_ينسبيكتور_LOAD_بريوريتي": "radish.extensions.failure_inspector.FailureInspector.LOAD_PRIORITY",
    "راديش_يكستينسيونس_كوديكوفيراج_كود_كوفيراج_LOAD_بريوريتي": "radish.extensions.codecoverage.CodeCoverage.LOAD_PRIORITY",
    "راديش_يكستينسيونس_كوكومبير_جسون_وريتير_كوكومبير_JSON_وريتير_LOAD_بريوريتي": "radish.extensions.cucumber_json_writer.CucumberJSONWriter.LOAD_PRIORITY",
    "راديش_يكستينسيونس_وسير_بيانات_وسير_بيانات_LOAD_بريوريتي": "radish.extensions.user_data.UserData.LOAD_PRIORITY",
    "راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_LOAD_بريوريتي": "radish.extensions.time_recorder.TimeRecorder.LOAD_PRIORITY",
    "راديش_يكستينسيونس_يندريبورت_وريتير_يندريبورت_وريتير_LOAD_بريوريتي": "radish.extensions.endreport_writer.EndreportWriter.LOAD_PRIORITY",
    "راديش_يكسيبتيونس_سام_ستيب_خطأ_ميساج_تيمبلات": "radish.exceptions.SameStepError.MESSAGE_TEMPLATE",
    "راديش_يكسيبتيونس_ستيب_ديفينيتيون_نوت_فاوند_خطأ_ميساج_تيمبلات": "radish.exceptions.StepDefinitionNotFoundError.MESSAGE_TEMPLATE",
    "راديش_يكسيبتيونس_فيتور_ملف_سينتاكس_خطأ_ميساج_تيمبلات": "radish.exceptions.FeatureFileSyntaxError.MESSAGE_TEMPLATE",
}

IMPORT_MODULES = ['radish', 'radish.background', 'radish.core', 'radish.customtyperegistry', 'radish.errororacle', 'radish.examplescenario', 'radish.exceptions', 'radish.extensionregistry', 'radish.extensions.bdd_xml_writer', 'radish.extensions.codecoverage', 'radish.extensions.cucumber_json_writer', 'radish.extensions.endreport_writer', 'radish.extensions.failure_debugger', 'radish.extensions.failure_inspector', 'radish.extensions.formatters.dots', 'radish.extensions.formatters.gherkin', 'radish.extensions.junit_xml_writer', 'radish.extensions.syslog_writer', 'radish.extensions.time_recorder', 'radish.extensions.user_data', 'radish.feature', 'radish.hookregistry', 'radish.iterationscenario', 'radish.loader', 'radish.main', 'radish.matcher', 'radish.model', 'radish.parser', 'radish.runner', 'radish.scenario', 'radish.scenarioloop', 'radish.scenariooutline', 'radish.stepmodel', 'radish.stepregistry', 'radish.terrain', 'radish.utils']
IMPORT_CHECK = r"(?<![\w.])(?:radish)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RADISH_BDD_HELP = [
    "# radish_bdd - مكتبة radish للغة APL",
]

_RADISH_BDD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _radish_bdd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RADISH_BDD_CONSTS:
        return RADISH_BDD_CONSTS[word]
    if word in RADISH_BDD_FUNCS:
        return RADISH_BDD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RADISH_BDD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RADISH_BDD_TOKEN.sub(_radish_bdd_replace, text)
