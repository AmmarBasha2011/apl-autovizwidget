"""مولّد تلقائياً — مكتبة autovizwidget لـ APL.

مكتبة autovizwidget للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية autovizwidget، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTOVIZWIDGET_FUNCS = {
    "اوتوفيزويدجيت_بلوتليجرافس_اريجراف_اري_جراف": "autovizwidget.plotlygraphs.areagraph.AreaGraph",
    "اوتوفيزويدجيت_بلوتليجرافس_بارجراف_بار_جراف": "autovizwidget.plotlygraphs.bargraph.BarGraph",
    "اوتوفيزويدجيت_بلوتليجرافس_بيجراف_بي_جراف": "autovizwidget.plotlygraphs.piegraph.PieGraph",
    "اوتوفيزويدجيت_بلوتليجرافس_بيجراف_بي_جراف_ديسبلي_لوجاريثميك_كس_اكسيس": "autovizwidget.plotlygraphs.piegraph.PieGraph.display_logarithmic_x_axis",
    "اوتوفيزويدجيت_بلوتليجرافس_بيجراف_بي_جراف_ديسبلي_لوجاريثميك_ي_اكسيس": "autovizwidget.plotlygraphs.piegraph.PieGraph.display_logarithmic_y_axis",
    "اوتوفيزويدجيت_بلوتليجرافس_بيجراف_بي_جراف_ريندير": "autovizwidget.plotlygraphs.piegraph.PieGraph.render",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافباس_جراف_أساس": "autovizwidget.plotlygraphs.graphbase.GraphBase",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافباس_جراف_أساس_ديسبلي_كس": "autovizwidget.plotlygraphs.graphbase.GraphBase.display_x",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافباس_جراف_أساس_ديسبلي_لوجاريثميك_كس_اكسيس": "autovizwidget.plotlygraphs.graphbase.GraphBase.display_logarithmic_x_axis",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافباس_جراف_أساس_ديسبلي_لوجاريثميك_ي_اكسيس": "autovizwidget.plotlygraphs.graphbase.GraphBase.display_logarithmic_y_axis",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافباس_جراف_أساس_ديسبلي_ي": "autovizwidget.plotlygraphs.graphbase.GraphBase.display_y",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافباس_جراف_أساس_ريندير": "autovizwidget.plotlygraphs.graphbase.GraphBase.render",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافرينديرير_جراف_رينديرير": "autovizwidget.plotlygraphs.graphrenderer.GraphRenderer",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافرينديرير_جراف_رينديرير_ديسبلي_كس": "autovizwidget.plotlygraphs.graphrenderer.GraphRenderer.display_x",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافرينديرير_جراف_رينديرير_ديسبلي_كونترولس": "autovizwidget.plotlygraphs.graphrenderer.GraphRenderer.display_controls",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافرينديرير_جراف_رينديرير_ديسبلي_لوجاريثميك_كس_اكسيس": "autovizwidget.plotlygraphs.graphrenderer.GraphRenderer.display_logarithmic_x_axis",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافرينديرير_جراف_رينديرير_ديسبلي_لوجاريثميك_ي_اكسيس": "autovizwidget.plotlygraphs.graphrenderer.GraphRenderer.display_logarithmic_y_axis",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافرينديرير_جراف_رينديرير_ديسبلي_ي": "autovizwidget.plotlygraphs.graphrenderer.GraphRenderer.display_y",
    "اوتوفيزويدجيت_بلوتليجرافس_جرافرينديرير_جراف_رينديرير_ريندير": "autovizwidget.plotlygraphs.graphrenderer.GraphRenderer.render",
    "اوتوفيزويدجيت_بلوتليجرافس_داتاجراف_بيانات_جراف": "autovizwidget.plotlygraphs.datagraph.DataGraph",
    "اوتوفيزويدجيت_بلوتليجرافس_داتاجراف_بيانات_جراف_ديسبلي_كس": "autovizwidget.plotlygraphs.datagraph.DataGraph.display_x",
    "اوتوفيزويدجيت_بلوتليجرافس_داتاجراف_بيانات_جراف_ديسبلي_لوجاريثميك_كس_اكسيس": "autovizwidget.plotlygraphs.datagraph.DataGraph.display_logarithmic_x_axis",
    "اوتوفيزويدجيت_بلوتليجرافس_داتاجراف_بيانات_جراف_ديسبلي_لوجاريثميك_ي_اكسيس": "autovizwidget.plotlygraphs.datagraph.DataGraph.display_logarithmic_y_axis",
    "اوتوفيزويدجيت_بلوتليجرافس_داتاجراف_بيانات_جراف_ديسبلي_ي": "autovizwidget.plotlygraphs.datagraph.DataGraph.display_y",
    "اوتوفيزويدجيت_بلوتليجرافس_داتاجراف_بيانات_جراف_ريندير": "autovizwidget.plotlygraphs.datagraph.DataGraph.render",
    "اوتوفيزويدجيت_بلوتليجرافس_سكاتيرجراف_سكاتير_جراف": "autovizwidget.plotlygraphs.scattergraph.ScatterGraph",
    "اوتوفيزويدجيت_بلوتليجرافس_لينيجراف_سطر_جراف": "autovizwidget.plotlygraphs.linegraph.LineGraph",
    "اوتوفيزويدجيت_وتيلس_كونفيجوراتيون_وفيريد": "autovizwidget.utils.configuration.override",
    "اوتوفيزويدجيت_وتيلس_كونفيجوراتيون_وفيريد_كل": "autovizwidget.utils.configuration.override_all",
    "اوتوفيزويدجيت_وتيلس_يفينتس_اوتو_فيز_يفينتس": "autovizwidget.utils.events.AutoVizEvents",
    "اوتوفيزويدجيت_وتيلس_يفينتس_اوتو_فيز_يفينتس_يميت_جراف_ريندير_يفينت": "autovizwidget.utils.events.AutoVizEvents.emit_graph_render_event",
    "اوتوفيزويدجيت_ويدجيت_اوتوفيزويدجيت_اوتو_فيز_ويدجيت": "autovizwidget.widget.autovizwidget.AutoVizWidget",
    "اوتوفيزويدجيت_ويدجيت_اوتوفيزويدجيت_اوتو_فيز_ويدجيت_عند_ريندير_فيز": "autovizwidget.widget.autovizwidget.AutoVizWidget.on_render_viz",
    "اوتوفيزويدجيت_ويدجيت_وتيلس_ديسبلي_داتافرام": "autovizwidget.widget.utils.display_dataframe",
    "اوتوفيزويدجيت_ويدجيت_وتيلس_سيليكت_كس": "autovizwidget.widget.utils.select_x",
    "اوتوفيزويدجيت_ويدجيت_وتيلس_سيليكت_ي": "autovizwidget.widget.utils.select_y",
    "اوتوفيزويدجيت_ويدجيت_وتيلس_ينفير_فيجاليت_نوع": "autovizwidget.widget.utils.infer_vegalite_type",
    "اوتوفيزويدجيت_ويدجيت_ينفاليدينكودينجيرور_ينفاليد_ينكودينج_خطأ": "autovizwidget.widget.invalidencodingerror.InvalidEncodingError",
    "اوتوفيزويدجيت_ويدجيت_ينكودينج_ينكودينج": "autovizwidget.widget.encoding.Encoding",
    "اوتوفيزويدجيت_ويدجيت_ينكودينجويدجيت_ينكودينج_ويدجيت": "autovizwidget.widget.encodingwidget.EncodingWidget",
    "اوتوفيزويدجيت_ويدجيت_ينكودينجويدجيت_ينكودينج_ويدجيت_شو_كس": "autovizwidget.widget.encodingwidget.EncodingWidget.show_x",
    "اوتوفيزويدجيت_ويدجيت_ينكودينجويدجيت_ينكودينج_ويدجيت_شو_كونترولس": "autovizwidget.widget.encodingwidget.EncodingWidget.show_controls",
    "اوتوفيزويدجيت_ويدجيت_ينكودينجويدجيت_ينكودينج_ويدجيت_شو_لوجاريثميك_كس_اكسيس": "autovizwidget.widget.encodingwidget.EncodingWidget.show_logarithmic_x_axis",
    "اوتوفيزويدجيت_ويدجيت_ينكودينجويدجيت_ينكودينج_ويدجيت_شو_لوجاريثميك_ي_اكسيس": "autovizwidget.widget.encodingwidget.EncodingWidget.show_logarithmic_y_axis",
    "اوتوفيزويدجيت_ويدجيت_ينكودينجويدجيت_ينكودينج_ويدجيت_شو_ي": "autovizwidget.widget.encodingwidget.EncodingWidget.show_y",
}

AUTOVIZWIDGET_CONSTS = {
    "اوتوفيزويدجيت_وتيلس_كونستانتس_GRAPH_TYPE": "autovizwidget.utils.constants.GRAPH_TYPE",
    "اوتوفيزويدجيت_وتيلس_كونستانتس_GRAPH_ريندير_EVENT": "autovizwidget.utils.constants.GRAPH_RENDER_EVENT",
    "اوتوفيزويدجيت_وتيلس_كونستانتس_HOME_PATH": "autovizwidget.utils.constants.HOME_PATH",
    "اوتوفيزويدجيت_وتيلس_كونستانتس_إعداد_FILE": "autovizwidget.utils.constants.CONFIG_FILE",
    "اوتوفيزويدجيت_وتيلس_كونفيجوراتيون_HOME_PATH": "autovizwidget.utils.configuration.HOME_PATH",
    "اوتوفيزويدجيت_وتيلس_كونفيجوراتيون_إعداد_FILE": "autovizwidget.utils.configuration.CONFIG_FILE",
    "اوتوفيزويدجيت_وتيلس_كونفيجوراتيون_تسجيل_إعداد_CLASS_NAME": "autovizwidget.utils.configuration.LOGGING_CONFIG_CLASS_NAME",
    "اوتوفيزويدجيت_وتيلس_كونفيجوراتيون_يفينتس_هاندلير_CLASS_NAME": "autovizwidget.utils.configuration.EVENTS_HANDLER_CLASS_NAME",
    "اوتوفيزويدجيت_وتيلس_يفينتس_EVENT_NAME": "autovizwidget.utils.events.EVENT_NAME",
    "اوتوفيزويدجيت_وتيلس_يفينتس_GRAPH_TYPE": "autovizwidget.utils.events.GRAPH_TYPE",
    "اوتوفيزويدجيت_وتيلس_يفينتس_GRAPH_ريندير_EVENT": "autovizwidget.utils.events.GRAPH_RENDER_EVENT",
    "اوتوفيزويدجيت_وتيلس_يفينتس_تيميستامب": "autovizwidget.utils.events.TIMESTAMP",
}

IMPORT_MODULES = ['autovizwidget', 'autovizwidget.plotlygraphs.areagraph', 'autovizwidget.plotlygraphs.bargraph', 'autovizwidget.plotlygraphs.datagraph', 'autovizwidget.plotlygraphs.graphbase', 'autovizwidget.plotlygraphs.graphrenderer', 'autovizwidget.plotlygraphs.linegraph', 'autovizwidget.plotlygraphs.piegraph', 'autovizwidget.plotlygraphs.scattergraph', 'autovizwidget.utils.configuration', 'autovizwidget.utils.constants', 'autovizwidget.utils.events', 'autovizwidget.widget.autovizwidget', 'autovizwidget.widget.encoding', 'autovizwidget.widget.encodingwidget', 'autovizwidget.widget.invalidencodingerror', 'autovizwidget.widget.utils']
IMPORT_CHECK = r"(?<![\w.])(?:autovizwidget)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTOVIZWIDGET_HELP = [
    "# autovizwidget - مكتبة autovizwidget للغة APL",
]

_AUTOVIZWIDGET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _autovizwidget_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTOVIZWIDGET_CONSTS:
        return AUTOVIZWIDGET_CONSTS[word]
    if word in AUTOVIZWIDGET_FUNCS:
        return AUTOVIZWIDGET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTOVIZWIDGET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTOVIZWIDGET_TOKEN.sub(_autovizwidget_replace, text)
