Last updated: 2026-12-05

# مكتبة ovh للغة APL

مكتبة ovh للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ovh`.

## التثبيت

```
عمار مكتبة تحميل ovh
```

أو من داخل مشروعك:

```apl
استورد ovh
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ovh`، فلازم تكون متسطبة:

```
pip install ovh
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 40، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وفه_إعداد_كونفيجوراتيون_ماناجير` | `ovh.config.ConfigurationManager` | دالة |
| `وفه_إعداد_كونفيجوراتيون_ماناجير_اقرأ` | `ovh.config.ConfigurationManager.read` | دالة |
| `وفه_إعداد_كونفيجوراتيون_ماناجير_جلب` | `ovh.config.ConfigurationManager.get` | دالة |
| `وفه_كلينت_كلينت` | `ovh.client.Client` | دالة |
| `وفه_كلينت_كلينت_احذف` | `ovh.client.Client.delete` | دالة |
| `وفه_كلينت_كلينت_استدعاء` | `ovh.client.Client.call` | دالة |
| `وفه_كلينت_كلينت_بوت` | `ovh.client.Client.put` | دالة |
| `وفه_كلينت_كلينت_بوست` | `ovh.client.Client.post` | دالة |
| `وفه_كلينت_كلينت_جديد_كونسومير_مفتاح_ريكويست` | `ovh.client.Client.new_consumer_key_request` | دالة |
| `وفه_كلينت_كلينت_جلب` | `ovh.client.Client.get` | دالة |
| `وفه_كلينت_كلينت_راو_استدعاء` | `ovh.client.Client.raw_call` | دالة |
| `وفه_كلينت_كلينت_ريكويست_كونسوميركي` | `ovh.client.Client.request_consumerkey` | دالة |
| `وفه_كونسومير_مفتاح_كونسومير_مفتاح_ريكويست` | `ovh.consumer_key.ConsumerKeyRequest` | دالة |
| `وفه_كونسومير_مفتاح_كونسومير_مفتاح_ريكويست_أضف_رول` | `ovh.consumer_key.ConsumerKeyRequest.add_rule` | دالة |
| `وفه_كونسومير_مفتاح_كونسومير_مفتاح_ريكويست_أضف_روليس` | `ovh.consumer_key.ConsumerKeyRequest.add_rules` | دالة |
| `وفه_كونسومير_مفتاح_كونسومير_مفتاح_ريكويست_أضف_ريكورسيف_روليس` | `ovh.consumer_key.ConsumerKeyRequest.add_recursive_rules` | دالة |
| `وفه_كونسومير_مفتاح_كونسومير_مفتاح_ريكويست_ريكويست` | `ovh.consumer_key.ConsumerKeyRequest.request` | دالة |
| `وفه_وث_2_O_اوث_2` | `ovh.oauth2.OAuth2` | دالة |
| `وفه_وث_2_O_اوث_2_توكين_وبداتير` | `ovh.oauth2.OAuth2.token_updater` | دالة |
| `وفه_وث_2_ريفريش_O_اوث_2_سيسيون` | `ovh.oauth2.RefreshOAuth2Session` | دالة |
| `وفه_وث_2_ريفريش_O_اوث_2_سيسيون_ريكويست` | `ovh.oauth2.RefreshOAuth2Session.request` | دالة |
| `وفه_وث_2_ريفريش_O_اوث_2_سيسيون_ساف_خطأ` | `ovh.oauth2.RefreshOAuth2Session.save_error` | دالة |
| `وفه_وث_2_ريفريش_O_اوث_2_سيسيون_فيتش_توكين` | `ovh.oauth2.RefreshOAuth2Session.fetch_token` | دالة |
| `وفه_يكسيبتيونس_API_خطأ` | `ovh.exceptions.APIError` | دالة |
| `وفه_يكسيبتيونس_HTTP_خطأ` | `ovh.exceptions.HTTPError` | دالة |
| `وفه_يكسيبتيونس_O_اوث_2_فيلور_خطأ` | `ovh.exceptions.OAuth2FailureError` | دالة |
| `وفه_يكسيبتيونس_اقرأ_فقط_خطأ` | `ovh.exceptions.ReadOnlyError` | دالة |
| `وفه_يكسيبتيونس_باد_باراميتيرس_خطأ` | `ovh.exceptions.BadParametersError` | دالة |
| `وفه_يكسيبتيونس_ريساورك_كونفليكت_خطأ` | `ovh.exceptions.ResourceConflictError` | دالة |
| `وفه_يكسيبتيونس_ريساورك_منتهي_خطأ` | `ovh.exceptions.ResourceExpiredError` | دالة |
| `وفه_يكسيبتيونس_ريساورك_نوت_فاوند_خطأ` | `ovh.exceptions.ResourceNotFoundError` | دالة |
| `وفه_يكسيبتيونس_فوربيدين` | `ovh.exceptions.Forbidden` | دالة |
| `وفه_يكسيبتيونس_نوت_جرانتيد_استدعاء` | `ovh.exceptions.NotGrantedCall` | دالة |
| `وفه_يكسيبتيونس_نوت_كريدينتيال` | `ovh.exceptions.NotCredential` | دالة |
| `وفه_يكسيبتيونس_نيتورك_خطأ` | `ovh.exceptions.NetworkError` | دالة |
| `وفه_يكسيبتيونس_ينفاليد_ريجيون` | `ovh.exceptions.InvalidRegion` | دالة |
| `وفه_يكسيبتيونس_ينفاليد_ريسبونس` | `ovh.exceptions.InvalidResponse` | دالة |
| `وفه_يكسيبتيونس_ينفاليد_كريدينتيال` | `ovh.exceptions.InvalidCredential` | دالة |
| `وفه_يكسيبتيونس_ينفاليد_كونفيجوراتيون` | `ovh.exceptions.InvalidConfiguration` | دالة |
| `وفه_يكسيبتيونس_ينفاليد_مفتاح` | `ovh.exceptions.InvalidKey` | دالة |
| `وفه_كلينت_مهلة` | `ovh.client.TIMEOUT` | ثابت |
