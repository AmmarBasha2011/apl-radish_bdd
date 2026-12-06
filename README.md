# مكتبة radish_bdd للغة APL

مكتبة radish للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `radish`.

## التثبيت

```
عمار مكتبة تحميل radish_bdd
```

أو من داخل مشروعك:

```apl
استورد radish
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `radish`، فلازم تكون متسطبة:

```
pip install radish_bdd
```

## الكلمات اللي بتضيفها

**204 عنصراً عربياً** (الدوال: 185، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `راديش_بارسير_فيتور_بارسير` | `radish.parser.FeatureParser` | دالة |
| `راديش_بارسير_فيتور_بارسير_بارس` | `radish.parser.FeatureParser.parse` | دالة |
| `راديش_بارسير_كيوردس` | `radish.parser.Keywords` | دالة |
| `راديش_باكجراوند_باكجراوند` | `radish.background.Background` | دالة |
| `راديش_باكجراوند_باكجراوند_إنشاء_ينستانك` | `radish.background.Background.create_instance` | دالة |
| `راديش_تيرين_بيك` | `radish.terrain.pick` | دالة |
| `راديش_رونير_رونير` | `radish.runner.Runner` | دالة |
| `راديش_رونير_رونير_استدعاء_هوكس` | `radish.runner.Runner.call_hooks` | دالة |
| `راديش_رونير_رونير_بدء` | `radish.runner.Runner.start` | دالة |
| `راديش_رونير_رونير_سكيب_ستيب` | `radish.runner.Runner.skip_step` | دالة |
| `راديش_رونير_رونير_شغّل_ستيب` | `radish.runner.Runner.run_step` | دالة |
| `راديش_رونير_رونير_شغّل_سيناريو` | `radish.runner.Runner.run_scenario` | دالة |
| `راديش_رونير_رونير_شغّل_فيتور` | `radish.runner.Runner.run_feature` | دالة |
| `راديش_رونير_رونير_هاندل_يكسيت` | `radish.runner.Runner.handle_exit` | دالة |
| `راديش_رونير_رونير_يكسيت` | `radish.runner.Runner.exit` | دالة |
| `راديش_ستيبريجيستري_ثين` | `radish.stepregistry.then` | دالة |
| `راديش_ستيبريجيستري_جيفين` | `radish.stepregistry.given` | دالة |
| `راديش_ستيبريجيستري_ستيب` | `radish.stepregistry.step` | دالة |
| `راديش_ستيبريجيستري_ستيب_ريجيستري` | `radish.stepregistry.StepRegistry` | دالة |
| `راديش_ستيبريجيستري_ستيب_ريجيستري_امسح` | `radish.stepregistry.StepRegistry.clear` | دالة |
| `راديش_ستيبريجيستري_ستيب_ريجيستري_جلب_باتيرن` | `radish.stepregistry.StepRegistry.get_pattern` | دالة |
| `راديش_ستيبريجيستري_ستيب_ريجيستري_ريجيستير` | `radish.stepregistry.StepRegistry.register` | دالة |
| `راديش_ستيبريجيستري_ستيب_ريجيستري_ريجيستير_وبجيكت` | `radish.stepregistry.StepRegistry.register_object` | دالة |
| `راديش_ستيبريجيستري_ستيبس` | `radish.stepregistry.steps` | دالة |
| `راديش_ستيبريجيستري_وهين` | `radish.stepregistry.when` | دالة |
| `راديش_ستيبموديل_ستيب` | `radish.stepmodel.Step` | دالة |
| `راديش_ستيبموديل_ستيب_بيندينج` | `radish.stepmodel.Step.pending` | دالة |
| `راديش_ستيبموديل_ستيب_بيهاف_ليك` | `radish.stepmodel.Step.behave_like` | دالة |
| `راديش_ستيبموديل_ستيب_ديبوج` | `radish.stepmodel.Step.debug` | دالة |
| `راديش_ستيبموديل_ستيب_سكيب` | `radish.stepmodel.Step.skip` | دالة |
| `راديش_ستيبموديل_ستيب_شغّل` | `radish.stepmodel.Step.run` | دالة |
| `راديش_ستيبموديل_ستيب_يمبيد` | `radish.stepmodel.Step.embed` | دالة |
| `راديش_سيناريو_سيناريو` | `radish.scenario.Scenario` | دالة |
| `راديش_سيناريو_سيناريو_بعد_بارس` | `radish.scenario.Scenario.after_parse` | دالة |
| `راديش_سيناريو_سيناريو_يملك_إلى_شغّل` | `radish.scenario.Scenario.has_to_run` | دالة |
| `راديش_سيناريوتلين_سيناريو_اوتلين` | `radish.scenariooutline.ScenarioOutline` | دالة |
| `راديش_سيناريوتلين_سيناريو_اوتلين_بعد_بارس` | `radish.scenariooutline.ScenarioOutline.after_parse` | دالة |
| `راديش_سيناريوتلين_سيناريو_اوتلين_بويلد_سيناريوس` | `radish.scenariooutline.ScenarioOutline.build_scenarios` | دالة |
| `راديش_سيناريوتلين_سيناريو_اوتلين_جلب_كولومن_ويدث` | `radish.scenariooutline.ScenarioOutline.get_column_width` | دالة |
| `راديش_سيناريولوب_سيناريو_لوب` | `radish.scenarioloop.ScenarioLoop` | دالة |
| `راديش_سيناريولوب_سيناريو_لوب_بعد_بارس` | `radish.scenarioloop.ScenarioLoop.after_parse` | دالة |
| `راديش_سيناريولوب_سيناريو_لوب_بويلد_سيناريوس` | `radish.scenarioloop.ScenarioLoop.build_scenarios` | دالة |
| `راديش_فيتور_فيتور` | `radish.feature.Feature` | دالة |
| `راديش_فيتور_فيتور_يملك_إلى_شغّل` | `radish.feature.Feature.has_to_run` | دالة |
| `راديش_كور_كور` | `radish.core.Core` | دالة |
| `راديش_كور_كور_بارس_فيتور` | `radish.core.Core.parse_feature` | دالة |
| `راديش_كور_كور_بارس_فيتوريس` | `radish.core.Core.parse_features` | دالة |
| `راديش_كور_كونفيجوراتيون` | `radish.core.Configuration` | دالة |
| `راديش_كوستومتيبيريجيستري_بولين_نوع` | `radish.customtyperegistry.boolean_type` | دالة |
| `راديش_كوستومتيبيريجيستري_ريجيستير_كوستوم_نوع` | `radish.customtyperegistry.register_custom_type` | دالة |
| `راديش_كوستومتيبيريجيستري_كوتيد_نص_نوع` | `radish.customtyperegistry.quoted_string_type` | دالة |
| `راديش_كوستومتيبيريجيستري_كوستوم_نوع` | `radish.customtyperegistry.custom_type` | دالة |
| `راديش_كوستومتيبيريجيستري_كوستوم_نوع_ريجيستري` | `radish.customtyperegistry.CustomTypeRegistry` | دالة |
| `راديش_كوستومتيبيريجيستري_كوستوم_نوع_ريجيستري_ريجيستير` | `radish.customtyperegistry.CustomTypeRegistry.register` | دالة |
| `راديش_كوستومتيبيريجيستري_ماث_يكسبريسيون_نوع` | `radish.customtyperegistry.math_expression_type` | دالة |
| `راديش_لودير_حمّل_مودول` | `radish.loader.load_module` | دالة |
| `راديش_لودير_حمّل_مودوليس` | `radish.loader.load_modules` | دالة |
| `راديش_ماتشير_بارس_ستيب_ارجومينتس` | `radish.matcher.ParseStepArguments` | دالة |
| `راديش_ماتشير_بارس_ستيب_ارجومينتس_يفالوات` | `radish.matcher.ParseStepArguments.evaluate` | دالة |
| `راديش_ماتشير_جلب_الأطول_جمّع` | `radish.matcher.get_longest_group` | دالة |
| `راديش_ماتشير_ريجيكس_ستيب_ارجومينتس` | `radish.matcher.RegexStepArguments` | دالة |
| `راديش_ماتشير_ريجيكس_ستيب_ارجومينتس_يفالوات` | `radish.matcher.RegexStepArguments.evaluate` | دالة |
| `راديش_ماتشير_ستيب_طابق` | `radish.matcher.StepMatch` | دالة |
| `راديش_ماتشير_طابق_ستيب` | `radish.matcher.match_step` | دالة |
| `راديش_ماتشير_ميرج_ستيب` | `radish.matcher.merge_step` | دالة |
| `راديش_ماتشير_ميرج_ستيبس` | `radish.matcher.merge_steps` | دالة |
| `راديش_موديل_تاج` | `radish.model.Tag` | دالة |
| `راديش_موديل_موديل` | `radish.model.Model` | دالة |
| `راديش_مين_سيتوب_إعداد` | `radish.main.setup_config` | دالة |
| `راديش_مين_شغّل_فيتوريس` | `radish.main.run_features` | دالة |
| `راديش_مين_شو_فيتوريس` | `radish.main.show_features` | دالة |
| `راديش_مين_مين` | `radish.main.main` | دالة |
| `راديش_هوكريجيستري_هوك_ريجيستري` | `radish.hookregistry.HookRegistry` | دالة |
| `راديش_هوكريجيستري_هوك_ريجيستري_استدعاء` | `radish.hookregistry.HookRegistry.call` | دالة |
| `راديش_هوكريجيستري_هوك_ريجيستري_بويلد_هوكس` | `radish.hookregistry.HookRegistry.build_hooks` | دالة |
| `راديش_هوكريجيستري_هوك_ريجيستري_ريجيستير` | `radish.hookregistry.HookRegistry.register` | دالة |
| `راديش_هوكريجيستري_هوك_ريجيستري_ريسيت` | `radish.hookregistry.HookRegistry.reset` | دالة |
| `راديش_وتيلس_جلب_ديبوجير` | `radish.utils.get_debugger` | دالة |
| `راديش_وتيلس_جلب_فونك_ارج_ناميس` | `radish.utils.get_func_arg_names` | دالة |
| `راديش_وتيلس_جلب_فونك_كود` | `radish.utils.get_func_code` | دالة |
| `راديش_وتيلس_جلب_فونك_لوكاتيون` | `radish.utils.get_func_location` | دالة |
| `راديش_وتيلس_ريكورسيف_جلوب` | `radish.utils.recursive_glob` | دالة |
| `راديش_وتيلس_سينجليتون` | `radish.utils.Singleton` | دالة |
| `راديش_وتيلس_فلاتينيد_باسيديرس` | `radish.utils.flattened_basedirs` | دالة |
| `راديش_وتيلس_فورمات_وتك_إلى_لوكال_تز` | `radish.utils.format_utc_to_local_tz` | دالة |
| `راديش_وتيلس_فيلور` | `radish.utils.Failure` | دالة |
| `راديش_وتيلس_قسّم_ونيسكاب` | `radish.utils.split_unescape` | دالة |
| `راديش_وتيلس_كونسول_اكتب` | `radish.utils.console_write` | دالة |
| `راديش_وتيلس_لوكات` | `radish.utils.locate` | دالة |
| `راديش_وتيلس_ماك_فريد_وبج_قائمة` | `radish.utils.make_unique_obj_list` | دالة |
| `راديش_وتيلس_نص_لريبلاك` | `radish.utils.str_lreplace` | دالة |
| `راديش_وتيلس_يكسباندباث` | `radish.utils.expandpath` | دالة |
| `راديش_يتيراتيونسيناريو_يتيراتيون_سيناريو` | `radish.iterationscenario.IterationScenario` | دالة |
| `راديش_يتيراتيونسيناريو_يتيراتيون_سيناريو_يملك_إلى_شغّل` | `radish.iterationscenario.IterationScenario.has_to_run` | دالة |
| `راديش_يروروراكل_ابورت` | `radish.errororacle.abort` | دالة |
| `راديش_يروروراكل_اكتب_خطأ` | `radish.errororacle.write_error` | دالة |
| `راديش_يروروراكل_اكتب_فيلور` | `radish.errororacle.write_failure` | دالة |
| `راديش_يروروراكل_خطأ_وراكل` | `radish.errororacle.error_oracle` | دالة |
| `راديش_يروروراكل_كاتش_ونهاندليد_استثناء` | `radish.errororacle.catch_unhandled_exception` | دالة |
| `راديش_يروروراكل_هاندل_استثناء` | `radish.errororacle.handle_exception` | دالة |
| `راديش_يكسامبليسيناريو_يكسامبل_سيناريو` | `radish.examplescenario.ExampleScenario` | دالة |
| `راديش_يكسامبليسيناريو_يكسامبل_سيناريو_يملك_إلى_شغّل` | `radish.examplescenario.ExampleScenario.has_to_run` | دالة |
| `راديش_يكستينسيونريجيستري_يكستينسيون` | `radish.extensionregistry.extension` | دالة |
| `راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري` | `radish.extensionregistry.ExtensionRegistry` | دالة |
| `راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_جلب_خيار_ديسكريبتيون` | `radish.extensionregistry.ExtensionRegistry.get_option_description` | دالة |
| `راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_جلب_خيارات` | `radish.extensionregistry.ExtensionRegistry.get_options` | دالة |
| `راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_حمّل` | `radish.extensionregistry.ExtensionRegistry.load` | دالة |
| `راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_ريجيستير` | `radish.extensionregistry.ExtensionRegistry.register` | دالة |
| `راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_ريسيت` | `radish.extensionregistry.ExtensionRegistry.reset` | دالة |
| `راديش_يكستينسيونس_بد_كسمل_وريتير_بدكسمل_وريتير` | `radish.extensions.bdd_xml_writer.BDDXMLWriter` | دالة |
| `راديش_يكستينسيونس_بد_كسمل_وريتير_بدكسمل_وريتير_LOAD_IF` | `radish.extensions.bdd_xml_writer.BDDXMLWriter.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_بد_كسمل_وريتير_بدكسمل_وريتير_جينيرات_بد_كسمل` | `radish.extensions.bdd_xml_writer.BDDXMLWriter.generate_bdd_xml` | دالة |
| `راديش_يكستينسيونس_جونيت_كسمل_وريتير_J_ونيت_XML_وريتير` | `radish.extensions.junit_xml_writer.JUnitXMLWriter` | دالة |
| `راديش_يكستينسيونس_جونيت_كسمل_وريتير_J_ونيت_XML_وريتير_LOAD_IF` | `radish.extensions.junit_xml_writer.JUnitXMLWriter.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_جونيت_كسمل_وريتير_J_ونيت_XML_وريتير_جينيرات_جونيت_كسمل` | `radish.extensions.junit_xml_writer.JUnitXMLWriter.generate_junit_xml` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير` | `radish.extensions.syslog_writer.SyslogWriter` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_LOAD_IF` | `radish.extensions.syslog_writer.SyslogWriter.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_جلب_سيناريو_فيتور` | `radish.extensions.syslog_writer.SyslogWriter.get_scenario_feature` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سجل` | `radish.extensions.syslog_writer.SyslogWriter.log` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_بعد_كل` | `radish.extensions.syslog_writer.SyslogWriter.syslog_writer_after_all` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_بعد_يتش_ستيب` | `radish.extensions.syslog_writer.SyslogWriter.syslog_writer_after_each_step` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_بعد_يتش_سيناريو` | `radish.extensions.syslog_writer.SyslogWriter.syslog_writer_after_each_scenario` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_بعد_يتش_فيتور` | `radish.extensions.syslog_writer.SyslogWriter.syslog_writer_after_each_feature` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_قبل_كل` | `radish.extensions.syslog_writer.SyslogWriter.syslog_writer_before_all` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_قبل_يتش_ستيب` | `radish.extensions.syslog_writer.SyslogWriter.syslog_writer_before_each_step` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_قبل_يتش_سيناريو` | `radish.extensions.syslog_writer.SyslogWriter.syslog_writer_before_each_scenario` | دالة |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_سيسلوج_وريتير_قبل_يتش_فيتور` | `radish.extensions.syslog_writer.SyslogWriter.syslog_writer_before_each_feature` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير` | `radish.extensions.formatters.dots.DotOutputFormatter` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_LOAD_IF` | `radish.extensions.formatters.dots.DotOutputFormatter.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_دوت_فورماتير_بعد_يتش_ستيب` | `radish.extensions.formatters.dots.DotOutputFormatter.dot_formatter_after_each_step` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_دوت_فورماتير_بعد_يتش_سيناريو` | `radish.extensions.formatters.dots.DotOutputFormatter.dot_formatter_after_each_scenario` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_دوت_فورماتير_فيلور_سوماري` | `radish.extensions.formatters.dots.DotOutputFormatter.dot_formatter_failure_summary` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_دوت_فورماتير_قبل_يتش_فيتور` | `radish.extensions.formatters.dots.DotOutputFormatter.dot_formatter_before_each_feature` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير` | `radish.extensions.formatters.gherkin.ConsoleWriter` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_LOAD_IF` | `radish.extensions.formatters.gherkin.ConsoleWriter.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_جلب_تابل_كول_ويدثس` | `radish.extensions.formatters.gherkin.ConsoleWriter.get_table_col_widths` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_جلب_سطر_جومب_تسلسل` | `radish.extensions.formatters.gherkin.ConsoleWriter.get_line_jump_seq` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_جلب_كولور_فونك` | `radish.extensions.formatters.gherkin.ConsoleWriter.get_color_func` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_جلب_يد_بادينج` | `radish.extensions.formatters.gherkin.ConsoleWriter.get_id_padding` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_جلب_يد_سينتينك_بريفيكس` | `radish.extensions.formatters.gherkin.ConsoleWriter.get_id_sentence_prefix` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_بعد_يتش_ستيب` | `radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_after_each_step` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_بعد_يتش_سيناريو` | `radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_after_each_scenario` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_بعد_يتش_فيتور` | `radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_after_each_feature` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_قبل_يتش_ستيب` | `radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_before_each_step` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_قبل_يتش_سيناريو` | `radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_before_each_scenario` | دالة |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_كونسول_وريتير_قبل_يتش_فيتور` | `radish.extensions.formatters.gherkin.ConsoleWriter.console_writer_before_each_feature` | دالة |
| `راديش_يكستينسيونس_فيلور_ديبوجير_فيلور_ديبوجير` | `radish.extensions.failure_debugger.FailureDebugger` | دالة |
| `راديش_يكستينسيونس_فيلور_ديبوجير_فيلور_ديبوجير_LOAD_IF` | `radish.extensions.failure_debugger.FailureDebugger.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_فيلور_ديبوجير_فيلور_ديبوجير_فيلور_ديبوجير` | `radish.extensions.failure_debugger.FailureDebugger.failure_debugger` | دالة |
| `راديش_يكستينسيونس_فيلور_ينسبيكتور_فيلور_ينسبيكتور` | `radish.extensions.failure_inspector.FailureInspector` | دالة |
| `راديش_يكستينسيونس_فيلور_ينسبيكتور_فيلور_ينسبيكتور_LOAD_IF` | `radish.extensions.failure_inspector.FailureInspector.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_فيلور_ينسبيكتور_فيلور_ينسبيكتور_فيلور_ينسبيكتور` | `radish.extensions.failure_inspector.FailureInspector.failure_inspector` | دالة |
| `راديش_يكستينسيونس_كوديكوفيراج_كود_كوفيراج` | `radish.extensions.codecoverage.CodeCoverage` | دالة |
| `راديش_يكستينسيونس_كوديكوفيراج_كود_كوفيراج_LOAD_IF` | `radish.extensions.codecoverage.CodeCoverage.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_كوديكوفيراج_كود_كوفيراج_كوفيراج_إيقاف` | `radish.extensions.codecoverage.CodeCoverage.coverage_stop` | دالة |
| `راديش_يكستينسيونس_كوديكوفيراج_كود_كوفيراج_كوفيراج_بدء` | `radish.extensions.codecoverage.CodeCoverage.coverage_start` | دالة |
| `راديش_يكستينسيونس_كوكومبير_جسون_وريتير_كوكومبير_JSON_وريتير` | `radish.extensions.cucumber_json_writer.CucumberJSONWriter` | دالة |
| `راديش_يكستينسيونس_كوكومبير_جسون_وريتير_كوكومبير_JSON_وريتير_LOAD_IF` | `radish.extensions.cucumber_json_writer.CucumberJSONWriter.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_كوكومبير_جسون_وريتير_كوكومبير_JSON_وريتير_جينيرات_كجسون` | `radish.extensions.cucumber_json_writer.CucumberJSONWriter.generate_ccjson` | دالة |
| `راديش_يكستينسيونس_وسير_بيانات_وسير_بيانات` | `radish.extensions.user_data.UserData` | دالة |
| `راديش_يكستينسيونس_وسير_بيانات_وسير_بيانات_LOAD_IF` | `radish.extensions.user_data.UserData.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_وسير_بيانات_وسير_بيانات_بروسيس_وسير_بيانات` | `radish.extensions.user_data.UserData.process_user_data` | دالة |
| `راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير` | `radish.extensions.time_recorder.TimeRecorder` | دالة |
| `راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_LOAD_IF` | `radish.extensions.time_recorder.TimeRecorder.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_بعد_يتش_ستيب` | `radish.extensions.time_recorder.TimeRecorder.time_recorder_after_each_step` | دالة |
| `راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_بعد_يتش_سيناريو` | `radish.extensions.time_recorder.TimeRecorder.time_recorder_after_each_scenario` | دالة |
| `راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_بعد_يتش_فيتور` | `radish.extensions.time_recorder.TimeRecorder.time_recorder_after_each_feature` | دالة |
| `راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_قبل_يتش_ستيب` | `radish.extensions.time_recorder.TimeRecorder.time_recorder_before_each_step` | دالة |
| `راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_قبل_يتش_سيناريو` | `radish.extensions.time_recorder.TimeRecorder.time_recorder_before_each_scenario` | دالة |
| `راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_وقت_ريكوردير_قبل_يتش_فيتور` | `radish.extensions.time_recorder.TimeRecorder.time_recorder_before_each_feature` | دالة |
| `راديش_يكستينسيونس_يندريبورت_وريتير_يندريبورت_وريتير` | `radish.extensions.endreport_writer.EndreportWriter` | دالة |
| `راديش_يكستينسيونس_يندريبورت_وريتير_يندريبورت_وريتير_LOAD_IF` | `radish.extensions.endreport_writer.EndreportWriter.LOAD_IF` | دالة |
| `راديش_يكستينسيونس_يندريبورت_وريتير_يندريبورت_وريتير_كونسول_اكتب` | `radish.extensions.endreport_writer.EndreportWriter.console_write` | دالة |
| `راديش_يكسيبتيونس_راديش_خطأ` | `radish.exceptions.RadishError` | دالة |
| `راديش_يكسيبتيونس_رونير_يرلي_يكسيت` | `radish.exceptions.RunnerEarlyExit` | دالة |
| `راديش_يكسيبتيونس_سام_ستيب_خطأ` | `radish.exceptions.SameStepError` | دالة |
| `راديش_يكسيبتيونس_ستيب_باتيرن_خطأ` | `radish.exceptions.StepPatternError` | دالة |
| `راديش_يكسيبتيونس_ستيب_ديفينيتيون_نوت_فاوند_خطأ` | `radish.exceptions.StepDefinitionNotFoundError` | دالة |
| `راديش_يكسيبتيونس_ستيب_ريجيكس_خطأ` | `radish.exceptions.StepRegexError` | دالة |
| `راديش_يكسيبتيونس_سيناريو_نوت_فاوند_خطأ` | `radish.exceptions.ScenarioNotFoundError` | دالة |
| `راديش_يكسيبتيونس_فاليداتيون_خطأ` | `radish.exceptions.ValidationError` | دالة |
| `راديش_يكسيبتيونس_فيتور_ملف_سينتاكس_خطأ` | `radish.exceptions.FeatureFileSyntaxError` | دالة |
| `راديش_يكسيبتيونس_فيتور_ملف_نوت_فاوند_خطأ` | `radish.exceptions.FeatureFileNotFoundError` | دالة |
| `راديش_يكسيبتيونس_لانجواج_نوت_سوبورتيد_خطأ` | `radish.exceptions.LanguageNotSupportedError` | دالة |
| `راديش_يكسيبتيونس_هوك_خطأ` | `radish.exceptions.HookError` | دالة |
| `راديش_بارسير_فيتور_بارسير_افتراضي_لانجواج` | `radish.parser.FeatureParser.DEFAULT_LANGUAGE` | ثابت |
| `راديش_بارسير_فيتور_بارسير_لانجواج_لوكاتيون` | `radish.parser.FeatureParser.LANGUAGE_LOCATION` | ثابت |
| `راديش_هوكريجيستري_هوك_ريجيستري_افتراضي_HOOK_ORDER` | `radish.hookregistry.HookRegistry.DEFAULT_HOOK_ORDER` | ثابت |
| `راديش_يكستينسيونريجيستري_يكستينسيون_ريجيستري_افتراضي_LOAD_بريوريتي` | `radish.extensionregistry.ExtensionRegistry.DEFAULT_LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_بد_كسمل_وريتير_بدكسمل_وريتير_LOAD_بريوريتي` | `radish.extensions.bdd_xml_writer.BDDXMLWriter.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_جونيت_كسمل_وريتير_J_ونيت_XML_وريتير_LOAD_بريوريتي` | `radish.extensions.junit_xml_writer.JUnitXMLWriter.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_سيسلوج_وريتير_سيسلوج_وريتير_LOAD_بريوريتي` | `radish.extensions.syslog_writer.SyslogWriter.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_فورماتيرس_دوتس_دوت_اوتبوت_فورماتير_LOAD_بريوريتي` | `radish.extensions.formatters.dots.DotOutputFormatter.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_فورماتيرس_غيركين_كونسول_وريتير_LOAD_بريوريتي` | `radish.extensions.formatters.gherkin.ConsoleWriter.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_فيلور_ديبوجير_فيلور_ديبوجير_LOAD_بريوريتي` | `radish.extensions.failure_debugger.FailureDebugger.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_فيلور_ينسبيكتور_فيلور_ينسبيكتور_LOAD_بريوريتي` | `radish.extensions.failure_inspector.FailureInspector.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_كوديكوفيراج_كود_كوفيراج_LOAD_بريوريتي` | `radish.extensions.codecoverage.CodeCoverage.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_كوكومبير_جسون_وريتير_كوكومبير_JSON_وريتير_LOAD_بريوريتي` | `radish.extensions.cucumber_json_writer.CucumberJSONWriter.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_وسير_بيانات_وسير_بيانات_LOAD_بريوريتي` | `radish.extensions.user_data.UserData.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_وقت_ريكوردير_وقت_ريكوردير_LOAD_بريوريتي` | `radish.extensions.time_recorder.TimeRecorder.LOAD_PRIORITY` | ثابت |
| `راديش_يكستينسيونس_يندريبورت_وريتير_يندريبورت_وريتير_LOAD_بريوريتي` | `radish.extensions.endreport_writer.EndreportWriter.LOAD_PRIORITY` | ثابت |
| `راديش_يكسيبتيونس_سام_ستيب_خطأ_ميساج_تيمبلات` | `radish.exceptions.SameStepError.MESSAGE_TEMPLATE` | ثابت |
| `راديش_يكسيبتيونس_ستيب_ديفينيتيون_نوت_فاوند_خطأ_ميساج_تيمبلات` | `radish.exceptions.StepDefinitionNotFoundError.MESSAGE_TEMPLATE` | ثابت |
| `راديش_يكسيبتيونس_فيتور_ملف_سينتاكس_خطأ_ميساج_تيمبلات` | `radish.exceptions.FeatureFileSyntaxError.MESSAGE_TEMPLATE` | ثابت |
