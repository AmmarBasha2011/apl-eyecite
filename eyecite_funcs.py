"""مولّد تلقائياً — مكتبة eyecite لـ APL.

مكتبة eyecite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية eyecite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EYECITE_FUNCS = {
    "يسيت_انوتات_انوتات_سيتاتيونس": "eyecite.annotate.annotate_citations",
    "يسيت_انوتات_سبان_وبداتير": "eyecite.annotate.SpanUpdater",
    "يسيت_انوتات_سبان_وبداتير_جلب_ديف_ستيبس": "eyecite.annotate.SpanUpdater.get_diff_steps",
    "يسيت_انوتات_سبان_وبداتير_جلب_ديف_ستيبس_بويلتين": "eyecite.annotate.SpanUpdater.get_diff_steps_builtin",
    "يسيت_انوتات_سبان_وبداتير_حدّث": "eyecite.annotate.SpanUpdater.update",
    "يسيت_توكينيزيرس_اهوكوراسيك_توكينيزير": "eyecite.tokenizers.AhocorasickTokenizer",
    "يسيت_توكينيزيرس_اهوكوراسيك_توكينيزير_جلب_يكستراكتورس": "eyecite.tokenizers.AhocorasickTokenizer.get_extractors",
    "يسيت_توكينيزيرس_اهوكوراسيك_توكينيزير_ماك_اهوكوراسيك_صفّي": "eyecite.tokenizers.AhocorasickTokenizer.make_ahocorasick_filter",
    "يسيت_توكينيزيرس_توكين_هل_فروم_نوميناتيف_ريبورتير": "eyecite.tokenizers.token_is_from_nominative_reporter",
    "يسيت_توكينيزيرس_توكينيزير": "eyecite.tokenizers.Tokenizer",
    "يسيت_توكينيزيرس_توكينيزير_ألحق_نص": "eyecite.tokenizers.Tokenizer.append_text",
    "يسيت_توكينيزيرس_توكينيزير_توكينيز": "eyecite.tokenizers.Tokenizer.tokenize",
    "يسيت_توكينيزيرس_توكينيزير_جلب_يكستراكتورس": "eyecite.tokenizers.Tokenizer.get_extractors",
    "يسيت_توكينيزيرس_توكينيزير_يكستراكت_توكينس": "eyecite.tokenizers.Tokenizer.extract_tokens",
    "يسيت_توكينيزيرس_هيبيرسكان_توكينيزير": "eyecite.tokenizers.HyperscanTokenizer",
    "يسيت_توكينيزيرس_هيبيرسكان_توكينيزير_يكستراكت_توكينس": "eyecite.tokenizers.HyperscanTokenizer.extract_tokens",
    "يسيت_تيست_فاكتوريس_جاورنال_سيتاتيون": "eyecite.test_factories.journal_citation",
    "يسيت_تيست_فاكتوريس_ريساورك_سيتاتيون": "eyecite.test_factories.resource_citation",
    "يسيت_تيست_فاكتوريس_ريفيرينك_سيتاتيون": "eyecite.test_factories.reference_citation",
    "يسيت_تيست_فاكتوريس_سوبرا_سيتاتيون": "eyecite.test_factories.supra_citation",
    "يسيت_تيست_فاكتوريس_كاس_سيتاتيون": "eyecite.test_factories.case_citation",
    "يسيت_تيست_فاكتوريس_لاو_سيتاتيون": "eyecite.test_factories.law_citation",
    "يسيت_تيست_فاكتوريس_ونكنون_سيتاتيون": "eyecite.test_factories.unknown_citation",
    "يسيت_تيست_فاكتوريس_يد_سيتاتيون": "eyecite.test_factories.id_citation",
    "يسيت_جد_جد_ريفيرينك_سيتاتيونس_فروم_ماركوب": "eyecite.find.find_reference_citations_from_markup",
    "يسيت_جد_جلب_سيتاتيونس": "eyecite.find.get_citations",
    "يسيت_جد_يكستراكت_بينسيتيد_ريفيرينك_سيتاتيونس": "eyecite.find.extract_pincited_reference_citations",
    "يسيت_جد_يكستراكت_ريفيرينك_سيتاتيونس": "eyecite.find.extract_reference_citations",
    "يسيت_ريجيكسيس_ريفيرينك_بين_سيت_ري": "eyecite.regexes.reference_pin_cite_re",
    "يسيت_ريجيكسيس_سباك_باونداريس_ري": "eyecite.regexes.space_boundaries_re",
    "يسيت_ريجيكسيس_ستريب_بونكتواتيون_ري": "eyecite.regexes.strip_punctuation_re",
    "يسيت_ريجيكسيس_شورت_سيت_ري": "eyecite.regexes.short_cite_re",
    "يسيت_ريجيكسيس_نونالفانوم_باونداريس_ري": "eyecite.regexes.nonalphanum_boundaries_re",
    "يسيت_ريسولف_ريسولف_سيتاتيونس": "eyecite.resolve.resolve_citations",
    "يسيت_ريسولف_ريسولف_فول_سيتاتيون": "eyecite.resolve.resolve_full_citation",
    "يسيت_كلين_كسمل": "eyecite.clean.xml",
    "يسيت_كلين_كل_وهيتيسباك": "eyecite.clean.all_whitespace",
    "يسيت_كلين_كلين_نص": "eyecite.clean.clean_text",
    "يسيت_كلين_هتمل": "eyecite.clean.html",
    "يسيت_كلين_ونديرسكوريس": "eyecite.clean.underscores",
    "يسيت_كلين_ينلين_وهيتيسباك": "eyecite.clean.inline_whitespace",
    "يسيت_موديلس_إيقاف_كلمة_توكين": "eyecite.models.StopWordToken",
    "يسيت_موديلس_باراجراف_توكين": "eyecite.models.ParagraphToken",
    "يسيت_موديلس_بلاسيهولدير_سيتاتيون_توكين": "eyecite.models.PlaceholderCitationToken",
    "يسيت_موديلس_توكين": "eyecite.models.Token",
    "يسيت_موديلس_توكين_فروم_طابق": "eyecite.models.Token.from_match",
    "يسيت_موديلس_توكين_ميرج": "eyecite.models.Token.merge",
    "يسيت_موديلس_توكين_يكستراكتور": "eyecite.models.TokenExtractor",
    "يسيت_موديلس_توكين_يكستراكتور_جلب_توكين": "eyecite.models.TokenExtractor.get_token",
    "يسيت_موديلس_توكين_يكستراكتور_جلب_مطابقات": "eyecite.models.TokenExtractor.get_matches",
    "يسيت_موديلس_دوكومينت": "eyecite.models.Document",
    "يسيت_موديلس_دوكومينت_توكينيز": "eyecite.models.Document.tokenize",
    "يسيت_موديلس_دوكومينت_يدينتيفي_يمفاسيس_تاجس": "eyecite.models.Document.identify_emphasis_tags",
    "يسيت_موديلس_ريبورتير": "eyecite.models.Reporter",
    "يسيت_موديلس_ريساورك": "eyecite.models.Resource",
    "يسيت_موديلس_ريساورك_سيتاتيون": "eyecite.models.ResourceCitation",
    "يسيت_موديلس_ريساورك_سيتاتيون_أضف_ميتاداتا": "eyecite.models.ResourceCitation.add_metadata",
    "يسيت_موديلس_ريساورك_سيتاتيون_جويس_يديتيون": "eyecite.models.ResourceCitation.guess_edition",
    "يسيت_موديلس_ريساورك_سيتاتيون_فرّغ": "eyecite.models.ResourceCitation.dump",
    "يسيت_موديلس_ريساورك_سيتاتيون_كوريكتيد_باج": "eyecite.models.ResourceCitation.corrected_page",
    "يسيت_موديلس_ريساورك_سيتاتيون_كوريكتيد_ريبورتير": "eyecite.models.ResourceCitation.corrected_reporter",
    "يسيت_موديلس_ريساورك_سيتاتيون_كوريكتيد_سيتاتيون": "eyecite.models.ResourceCitation.corrected_citation",
    "يسيت_موديلس_ريفيرينك_سيتاتيون": "eyecite.models.ReferenceCitation",
    "يسيت_موديلس_سوبرا_توكين": "eyecite.models.SupraToken",
    "يسيت_موديلس_سوبرا_سيتاتيون": "eyecite.models.SupraCitation",
    "يسيت_موديلس_سوبرا_سيتاتيون_فورماتيد": "eyecite.models.SupraCitation.formatted",
    "يسيت_موديلس_سيتاتيون_أساس": "eyecite.models.CitationBase",
    "يسيت_موديلس_سيتاتيون_أساس_سبان": "eyecite.models.CitationBase.span",
    "يسيت_موديلس_سيتاتيون_أساس_سبان_ويث_بينسيت": "eyecite.models.CitationBase.span_with_pincite",
    "يسيت_موديلس_سيتاتيون_أساس_فرّغ": "eyecite.models.CitationBase.dump",
    "يسيت_موديلس_سيتاتيون_أساس_فول_سبان": "eyecite.models.CitationBase.full_span",
    "يسيت_موديلس_سيتاتيون_أساس_كوريكتيد_سيتاتيون": "eyecite.models.CitationBase.corrected_citation",
    "يسيت_موديلس_سيتاتيون_أساس_كوريكتيد_سيتاتيون_فول": "eyecite.models.CitationBase.corrected_citation_full",
    "يسيت_موديلس_سيتاتيون_أساس_ماتشيد_نص": "eyecite.models.CitationBase.matched_text",
    "يسيت_موديلس_سيتاتيون_توكين": "eyecite.models.CitationToken",
    "يسيت_موديلس_سيتاتيون_توكين_ميرج": "eyecite.models.CitationToken.merge",
    "يسيت_موديلس_سيكتيون_توكين": "eyecite.models.SectionToken",
    "يسيت_موديلس_شورت_كاس_سيتاتيون": "eyecite.models.ShortCaseCitation",
    "يسيت_موديلس_شورت_كاس_سيتاتيون_كوريكتيد_سيتاتيون_فول": "eyecite.models.ShortCaseCitation.corrected_citation_full",
    "يسيت_موديلس_فول_جاورنال_سيتاتيون": "eyecite.models.FullJournalCitation",
    "يسيت_موديلس_فول_جاورنال_سيتاتيون_أضف_ميتاداتا": "eyecite.models.FullJournalCitation.add_metadata",
    "يسيت_موديلس_فول_جاورنال_سيتاتيون_كوريكتيد_سيتاتيون_فول": "eyecite.models.FullJournalCitation.corrected_citation_full",
    "يسيت_موديلس_فول_سيتاتيون": "eyecite.models.FullCitation",
    "يسيت_موديلس_فول_كاس_سيتاتيون": "eyecite.models.FullCaseCitation",
    "يسيت_موديلس_فول_كاس_سيتاتيون_أضف_ميتاداتا": "eyecite.models.FullCaseCitation.add_metadata",
    "يسيت_موديلس_فول_كاس_سيتاتيون_كوريكتيد_سيتاتيون_فول": "eyecite.models.FullCaseCitation.corrected_citation_full",
    "يسيت_موديلس_فول_كاس_سيتاتيون_هل_باراليل_سيتاتيون": "eyecite.models.FullCaseCitation.is_parallel_citation",
    "يسيت_موديلس_فول_لاو_سيتاتيون": "eyecite.models.FullLawCitation",
    "يسيت_موديلس_فول_لاو_سيتاتيون_أضف_ميتاداتا": "eyecite.models.FullLawCitation.add_metadata",
    "يسيت_موديلس_فول_لاو_سيتاتيون_كوريكتيد_سيتاتيون_فول": "eyecite.models.FullLawCitation.corrected_citation_full",
    "يسيت_موديلس_كاس_ريفيرينك_توكين": "eyecite.models.CaseReferenceToken",
    "يسيت_موديلس_كاس_سيتاتيون": "eyecite.models.CaseCitation",
    "يسيت_موديلس_كاس_سيتاتيون_جويس_كاورت": "eyecite.models.CaseCitation.guess_court",
    "يسيت_موديلس_ونكنون_سيتاتيون": "eyecite.models.UnknownCitation",
    "يسيت_موديلس_يد_توكين": "eyecite.models.IdToken",
    "يسيت_موديلس_يد_سيتاتيون": "eyecite.models.IdCitation",
    "يسيت_موديلس_يد_سيتاتيون_فورماتيد": "eyecite.models.IdCitation.formatted",
    "يسيت_موديلس_يديتيون": "eyecite.models.Edition",
    "يسيت_موديلس_يديتيون_ينكلوديس_سنة": "eyecite.models.Edition.includes_year",
    "يسيت_هيلبيرس_أضف_بر_سيتاتيون": "eyecite.helpers.add_pre_citation",
    "يسيت_هيلبيرس_أضف_بوست_سيتاتيون": "eyecite.helpers.add_post_citation",
    "يسيت_هيلبيرس_أضف_جاورنال_ميتاداتا": "eyecite.helpers.add_journal_metadata",
    "يسيت_هيلبيرس_أضف_لاو_ميتاداتا": "eyecite.helpers.add_law_metadata",
    "يسيت_هيلبيرس_بروسيس_بارينثيتيكال": "eyecite.helpers.process_parenthetical",
    "يسيت_هيلبيرس_جد_كاس_اسم": "eyecite.helpers.find_case_name",
    "يسيت_هيلبيرس_جد_كاس_اسم_ين_هتمل": "eyecite.helpers.find_case_name_in_html",
    "يسيت_هيلبيرس_جد_هتمل_تاجس_عند_بوسيتيون": "eyecite.helpers.find_html_tags_at_position",
    "يسيت_هيلبيرس_جلب_سنة": "eyecite.helpers.get_year",
    "يسيت_هيلبيرس_جلب_كاورت_حسب_بارين": "eyecite.helpers.get_court_by_paren",
    "يسيت_هيلبيرس_ديسامبيجوات_ريبورتيرس": "eyecite.helpers.disambiguate_reporters",
    "يسيت_هيلبيرس_ستريب_إيقاف_كلمات": "eyecite.helpers.strip_stop_words",
    "يسيت_هيلبيرس_صفّي_سيتاتيونس": "eyecite.helpers.filter_citations",
    "يسيت_هيلبيرس_طابق_عند_توكينس": "eyecite.helpers.match_on_tokens",
    "يسيت_هيلبيرس_كلين_بين_سيت": "eyecite.helpers.clean_pin_cite",
    "يسيت_هيلبيرس_كونفيرت_هتمل_إلى_بلين_نص_اند_لوك": "eyecite.helpers.convert_html_to_plain_text_and_loc",
    "يسيت_هيلبيرس_وفيرلابينج_سيتاتيونس": "eyecite.helpers.overlapping_citations",
    "يسيت_هيلبيرس_يكستراكت_بين_سيت": "eyecite.helpers.extract_pin_cite",
    "يسيت_وتيلس_بلاسيهولدير_ماركوب": "eyecite.utils.placeholder_markup",
    "يسيت_وتيلس_ستريب_بونكت": "eyecite.utils.strip_punct",
    "يسيت_وتيلس_فرّغ_سيتاتيونس": "eyecite.utils.dump_citations",
    "يسيت_وتيلس_ميب_بالانك_ستيل_تاجس": "eyecite.utils.maybe_balance_style_tags",
    "يسيت_وتيلس_هاش_شا_256": "eyecite.utils.hash_sha256",
    "يسيت_وتيلس_هل_بالانسيد_هتمل": "eyecite.utils.is_balanced_html",
    "يسيت_وتيلس_هل_فاليد_اسم": "eyecite.utils.is_valid_name",
    "يسيت_وتيلس_هيبيرسكان_طابق": "eyecite.utils.hyperscan_match",
    "يسيت_وتيلس_وراب_هتمل_تاجس": "eyecite.utils.wrap_html_tags",
}

EYECITE_CONSTS = {
    "يسيت_توكينيزيرس_ID_REGEX": "eyecite.tokenizers.ID_REGEX",
    "يسيت_توكينيزيرس_PAGE_رقم_REGEX": "eyecite.tokenizers.PAGE_NUMBER_REGEX",
    "يسيت_توكينيزيرس_STOP_WORD_REGEX": "eyecite.tokenizers.STOP_WORD_REGEX",
    "يسيت_توكينيزيرس_SUPRA_REGEX": "eyecite.tokenizers.SUPRA_REGEX",
    "يسيت_توكينيزيرس_باراجراف_REGEX": "eyecite.tokenizers.PARAGRAPH_REGEX",
    "يسيت_توكينيزيرس_بلاسيهولدير_سيتاتيونس": "eyecite.tokenizers.PLACEHOLDER_CITATIONS",
    "يسيت_توكينيزيرس_سيكتيون_REGEX": "eyecite.tokenizers.SECTION_REGEX",
    "يسيت_جد_SUPRA_انتيسيدينت_REGEX": "eyecite.find.SUPRA_ANTECEDENT_REGEX",
    "يسيت_ريجيكسيس_ID_REGEX": "eyecite.regexes.ID_REGEX",
    "يسيت_ريجيكسيس_LAW_PIN_CITE_REGEX": "eyecite.regexes.LAW_PIN_CITE_REGEX",
    "يسيت_ريجيكسيس_LAW_سوبسيكتيون": "eyecite.regexes.LAW_SUBSECTION",
    "يسيت_ريجيكسيس_MONTH_REGEX": "eyecite.regexes.MONTH_REGEX",
    "يسيت_ريجيكسيس_PAGE_رقم_REGEX": "eyecite.regexes.PAGE_NUMBER_REGEX",
    "يسيت_ريجيكسيس_PIN_CITE_REGEX": "eyecite.regexes.PIN_CITE_REGEX",
    "يسيت_ريجيكسيس_PIN_CITE_TOKEN_REGEX": "eyecite.regexes.PIN_CITE_TOKEN_REGEX",
    "يسيت_ريجيكسيس_POST_FULL_سيتاتيون_REGEX": "eyecite.regexes.POST_FULL_CITATION_REGEX",
    "يسيت_ريجيكسيس_POST_LAW_سيتاتيون_REGEX": "eyecite.regexes.POST_LAW_CITATION_REGEX",
    "يسيت_ريجيكسيس_POST_SHORT_سيتاتيون_REGEX": "eyecite.regexes.POST_SHORT_CITATION_REGEX",
    "يسيت_ريجيكسيس_POST_جاورنال_سيتاتيون_REGEX": "eyecite.regexes.POST_JOURNAL_CITATION_REGEX",
    "يسيت_ريجيكسيس_PRE_FULL_سيتاتيون_REGEX": "eyecite.regexes.PRE_FULL_CITATION_REGEX",
    "يسيت_ريجيكسيس_ROMAN_نوميرال_REGEX": "eyecite.regexes.ROMAN_NUMERAL_REGEX",
    "يسيت_ريجيكسيس_SHORT_CITE_انتيسيدينت_REGEX": "eyecite.regexes.SHORT_CITE_ANTECEDENT_REGEX",
    "يسيت_ريجيكسيس_STOP_WORD_REGEX": "eyecite.regexes.STOP_WORD_REGEX",
    "يسيت_ريجيكسيس_SUPRA_REGEX": "eyecite.regexes.SUPRA_REGEX",
    "يسيت_ريجيكسيس_SUPRA_انتيسيدينت_REGEX": "eyecite.regexes.SUPRA_ANTECEDENT_REGEX",
    "يسيت_ريجيكسيس_YEAR_REGEX": "eyecite.regexes.YEAR_REGEX",
    "يسيت_ريجيكسيس_باراجراف_REGEX": "eyecite.regexes.PARAGRAPH_REGEX",
    "يسيت_ريجيكسيس_بارينثيتيكال_REGEX": "eyecite.regexes.PARENTHETICAL_REGEX",
    "يسيت_ريجيكسيس_بلاسيهولدير_سيتاتيونس": "eyecite.regexes.PLACEHOLDER_CITATIONS",
    "يسيت_ريجيكسيس_بونكتواتيون_REGEX": "eyecite.regexes.PUNCTUATION_REGEX",
    "يسيت_ريجيكسيس_ديفيندانت_YEAR_REGEX": "eyecite.regexes.DEFENDANT_YEAR_REGEX",
    "يسيت_ريجيكسيس_سيكتيون_REGEX": "eyecite.regexes.SECTION_REGEX",
    "يسيت_ريسولف_MAX_وبينيون_PAGE_COUNT": "eyecite.resolve.MAX_OPINION_PAGE_COUNT",
    "يسيت_هيلبيرس_MAX_MATCH_CHARS": "eyecite.helpers.MAX_MATCH_CHARS",
    "يسيت_هيلبيرس_POST_FULL_سيتاتيون_REGEX": "eyecite.helpers.POST_FULL_CITATION_REGEX",
    "يسيت_هيلبيرس_POST_LAW_سيتاتيون_REGEX": "eyecite.helpers.POST_LAW_CITATION_REGEX",
    "يسيت_هيلبيرس_POST_SHORT_سيتاتيون_REGEX": "eyecite.helpers.POST_SHORT_CITATION_REGEX",
    "يسيت_هيلبيرس_POST_جاورنال_سيتاتيون_REGEX": "eyecite.helpers.POST_JOURNAL_CITATION_REGEX",
    "يسيت_هيلبيرس_PRE_FULL_سيتاتيون_REGEX": "eyecite.helpers.PRE_FULL_CITATION_REGEX",
    "يسيت_هيلبيرس_STOP_WORD_REGEX": "eyecite.helpers.STOP_WORD_REGEX",
    "يسيت_هيلبيرس_YEAR_REGEX": "eyecite.helpers.YEAR_REGEX",
    "يسيت_هيلبيرس_باكوارد_SEEK": "eyecite.helpers.BACKWARD_SEEK",
}

IMPORT_MODULES = ['eyecite', 'eyecite.annotate', 'eyecite.clean', 'eyecite.find', 'eyecite.helpers', 'eyecite.models', 'eyecite.regexes', 'eyecite.resolve', 'eyecite.test_factories', 'eyecite.tokenizers', 'eyecite.utils']
IMPORT_CHECK = r"(?<![\w.])(?:eyecite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EYECITE_HELP = [
    "# eyecite - مكتبة eyecite للغة APL",
]

_EYECITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eyecite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EYECITE_CONSTS:
        return EYECITE_CONSTS[word]
    if word in EYECITE_FUNCS:
        return EYECITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EYECITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EYECITE_TOKEN.sub(_eyecite_replace, text)
