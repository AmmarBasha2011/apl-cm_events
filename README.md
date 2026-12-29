Last updated: 2026-12-08

# مكتبة cm_events للغة APL

مكتبة events للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `events`.

## التثبيت

```
عمار مكتبة تحميل cm_events
```

أو من داخل مشروعك:

```apl
استورد events
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `events`، فلازم تكون متسطبة:

```
pip install cm-events
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 29، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يفينتس_كور_بروكير_بروكير` | `events.core.broker.Broker` | دالة |
| `يفينتس_كور_بروكير_بروكير_إيقاف` | `events.core.broker.Broker.stop` | دالة |
| `يفينتس_كور_بروكير_بروكير_بدء` | `events.core.broker.Broker.start` | دالة |
| `يفينتس_كور_بروكير_بروكير_بوبليش` | `events.core.broker.Broker.publish` | دالة |
| `يفينتس_كور_بروكير_بروكير_جلب_سوبسكريبير_عدد` | `events.core.broker.Broker.get_subscriber_count` | دالة |
| `يفينتس_كور_بروكير_بروكير_جلب_كومبونينت_معلومات` | `events.core.broker.Broker.get_component_info` | دالة |
| `يفينتس_كور_بروكير_بروكير_ريجيستير_كومبونينت` | `events.core.broker.Broker.register_component` | دالة |
| `يفينتس_كور_بروكير_بروكير_سوبسكريب` | `events.core.broker.Broker.subscribe` | دالة |
| `يفينتس_كور_بروكير_بروكير_قائمة_كومبونينتس` | `events.core.broker.Broker.list_components` | دالة |
| `يفينتس_كور_بروكير_بروكير_قائمة_يفينت_أنواع` | `events.core.broker.Broker.list_event_types` | دالة |
| `يفينتس_كور_ديكوراتورس_سينجل_ريجيستير` | `events.core.decorators.single.register` | دالة |
| `يفينتس_كور_ديكوراتورس_مولتيبل_ريجيستير_مولتيبل` | `events.core.decorators.multiple.register_multiple` | دالة |
| `يفينتس_كور_ريجيستري_ريجيستراتيون_كومبونينت_ريجيستراتيون` | `events.core.registry.registration.ComponentRegistration` | دالة |
| `يفينتس_كور_ريجيستري_كومبونينت_ريجيستري` | `events.core.registry.ComponentRegistry` | دالة |
| `يفينتس_كور_ريجيستري_كومبونينت_ريجيستري_أضف_ريجيستراتيون` | `events.core.registry.ComponentRegistry.add_registration` | دالة |
| `يفينتس_كور_ريجيستري_كومبونينت_ريجيستري_امسح` | `events.core.registry.ComponentRegistry.clear` | دالة |
| `يفينتس_كور_ريجيستري_كومبونينت_ريجيستري_جلب_كل_ريجيستراتيونس` | `events.core.registry.ComponentRegistry.get_all_registrations` | دالة |
| `يفينتس_كور_كومبونينتس_بوبليشير_بوبليشير` | `events.core.components.publisher.Publisher` | دالة |
| `يفينتس_كور_كومبونينتس_بوبليشير_بوبليشير_بوبليش` | `events.core.components.publisher.Publisher.publish` | دالة |
| `يفينتس_كور_كومبونينتس_بوبليشير_بوبليشير_شغّل` | `events.core.components.publisher.Publisher.run` | دالة |
| `يفينتس_كور_كومبونينتس_ترانسيفير_ترانسيفير` | `events.core.components.transceiver.Transceiver` | دالة |
| `يفينتس_كور_كومبونينتس_سوبسكريبير_سوبسكريبير` | `events.core.components.subscriber.Subscriber` | دالة |
| `يفينتس_كور_كومبونينتس_سوبسكريبير_سوبسكريبير_ريجيستير_بيندينج_سوبسكريبتيونس` | `events.core.components.subscriber.Subscriber.register_pending_subscriptions` | دالة |
| `يفينتس_كور_كومبونينتس_سوبسكريبير_سوبسكريبير_سوبسكريب_إلى` | `events.core.components.subscriber.Subscriber.subscribe_to` | دالة |
| `يفينتس_كور_كومبونينتس_سوبسكريبير_سوبسكريبير_هاندل_يفينت` | `events.core.components.subscriber.Subscriber.handle_event` | دالة |
| `يفينتس_كور_يفينت_نوع_يفينت_نوع` | `events.core.event.type.EventType` | دالة |
| `يفينتس_كور_يفينت_يفينت` | `events.core.event.Event` | دالة |
| `يفينتس_يفينتس_يفينتس` | `events.events.Events` | دالة |
| `يفينتس_يفينتس_يفينتس_استثناء` | `events.events.EventsException` | دالة |
| `يفينتس_كور_كومبونينتس_ترانسيفير_TYPE_تشيكينج` | `events.core.components.transceiver.TYPE_CHECKING` | ثابت |
| `يفينتس_كور_كومبونينتس_سوبسكريبير_TYPE_تشيكينج` | `events.core.components.subscriber.TYPE_CHECKING` | ثابت |
