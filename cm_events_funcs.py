"""مولّد تلقائياً — مكتبة cm_events لـ APL.

مكتبة events للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية events، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CM_EVENTS_FUNCS = {
    "يفينتس_كور_بروكير_بروكير": "events.core.broker.Broker",
    "يفينتس_كور_بروكير_بروكير_إيقاف": "events.core.broker.Broker.stop",
    "يفينتس_كور_بروكير_بروكير_بدء": "events.core.broker.Broker.start",
    "يفينتس_كور_بروكير_بروكير_بوبليش": "events.core.broker.Broker.publish",
    "يفينتس_كور_بروكير_بروكير_جلب_سوبسكريبير_عدد": "events.core.broker.Broker.get_subscriber_count",
    "يفينتس_كور_بروكير_بروكير_جلب_كومبونينت_معلومات": "events.core.broker.Broker.get_component_info",
    "يفينتس_كور_بروكير_بروكير_ريجيستير_كومبونينت": "events.core.broker.Broker.register_component",
    "يفينتس_كور_بروكير_بروكير_سوبسكريب": "events.core.broker.Broker.subscribe",
    "يفينتس_كور_بروكير_بروكير_قائمة_كومبونينتس": "events.core.broker.Broker.list_components",
    "يفينتس_كور_بروكير_بروكير_قائمة_يفينت_أنواع": "events.core.broker.Broker.list_event_types",
    "يفينتس_كور_ديكوراتورس_سينجل_ريجيستير": "events.core.decorators.single.register",
    "يفينتس_كور_ديكوراتورس_مولتيبل_ريجيستير_مولتيبل": "events.core.decorators.multiple.register_multiple",
    "يفينتس_كور_ريجيستري_ريجيستراتيون_كومبونينت_ريجيستراتيون": "events.core.registry.registration.ComponentRegistration",
    "يفينتس_كور_ريجيستري_كومبونينت_ريجيستري": "events.core.registry.ComponentRegistry",
    "يفينتس_كور_ريجيستري_كومبونينت_ريجيستري_أضف_ريجيستراتيون": "events.core.registry.ComponentRegistry.add_registration",
    "يفينتس_كور_ريجيستري_كومبونينت_ريجيستري_امسح": "events.core.registry.ComponentRegistry.clear",
    "يفينتس_كور_ريجيستري_كومبونينت_ريجيستري_جلب_كل_ريجيستراتيونس": "events.core.registry.ComponentRegistry.get_all_registrations",
    "يفينتس_كور_كومبونينتس_بوبليشير_بوبليشير": "events.core.components.publisher.Publisher",
    "يفينتس_كور_كومبونينتس_بوبليشير_بوبليشير_بوبليش": "events.core.components.publisher.Publisher.publish",
    "يفينتس_كور_كومبونينتس_بوبليشير_بوبليشير_شغّل": "events.core.components.publisher.Publisher.run",
    "يفينتس_كور_كومبونينتس_ترانسيفير_ترانسيفير": "events.core.components.transceiver.Transceiver",
    "يفينتس_كور_كومبونينتس_سوبسكريبير_سوبسكريبير": "events.core.components.subscriber.Subscriber",
    "يفينتس_كور_كومبونينتس_سوبسكريبير_سوبسكريبير_ريجيستير_بيندينج_سوبسكريبتيونس": "events.core.components.subscriber.Subscriber.register_pending_subscriptions",
    "يفينتس_كور_كومبونينتس_سوبسكريبير_سوبسكريبير_سوبسكريب_إلى": "events.core.components.subscriber.Subscriber.subscribe_to",
    "يفينتس_كور_كومبونينتس_سوبسكريبير_سوبسكريبير_هاندل_يفينت": "events.core.components.subscriber.Subscriber.handle_event",
    "يفينتس_كور_يفينت_نوع_يفينت_نوع": "events.core.event.type.EventType",
    "يفينتس_كور_يفينت_يفينت": "events.core.event.Event",
    "يفينتس_يفينتس_يفينتس": "events.events.Events",
    "يفينتس_يفينتس_يفينتس_استثناء": "events.events.EventsException",
}

CM_EVENTS_CONSTS = {
    "يفينتس_كور_كومبونينتس_ترانسيفير_TYPE_تشيكينج": "events.core.components.transceiver.TYPE_CHECKING",
    "يفينتس_كور_كومبونينتس_سوبسكريبير_TYPE_تشيكينج": "events.core.components.subscriber.TYPE_CHECKING",
}

IMPORT_MODULES = ['events', 'events.core.broker', 'events.core.components.publisher', 'events.core.components.subscriber', 'events.core.components.transceiver', 'events.core.decorators.multiple', 'events.core.decorators.single', 'events.core.event', 'events.core.event.type', 'events.core.registry', 'events.core.registry.registration', 'events.events', 'events.state.decorators.initial_state', 'events.state.decorators.state', 'events.state.decorators.transitions', 'events.state.machine']
IMPORT_CHECK = r"(?<![\w.])(?:events)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CM_EVENTS_HELP = [
    "# cm_events - مكتبة events للغة APL",
]

_CM_EVENTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cm_events_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CM_EVENTS_CONSTS:
        return CM_EVENTS_CONSTS[word]
    if word in CM_EVENTS_FUNCS:
        return CM_EVENTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CM_EVENTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CM_EVENTS_TOKEN.sub(_cm_events_replace, text)
