---
description: "Найдите инструкцию по проблеме в Tellem: вход в CRM, отсутствие товаров, недоступный заказ, оплата, промокоды и уведомления."
search:
  boost: 1.5
---

# Что-то не работает { #troubleshooting }

## Владельцу и сотруднику магазина { #store-owners }

| Ситуация | Что проверить |
| --- | --- |
| После оплаты нет кнопки «Открыть CRM» | [Статус подписки в личном кабинете](getting-started/registration.md#personal-account): нажмите «Обновить статус» |
| Нет доступа в CRM или забыли пароль | [Вход в CRM](getting-started/registration.md#signing-in-to-the-crm); логин и пароль уточните в [поддержке Tellem](https://t.me/tellem_tech_bot) |
| Никто не может оформить заказ, в шапке CRM «Доступ ограничен» | [Оплату подписки](getting-started/registration.md#renewal) |
| Товар не виден в приложении | [Категорию товара](modules/crm/products-and-categories.md#categories), [наличие и продажу в сети](modules/crm/inventory.md#check-chain-availability) |
| Покупатель видит «Заказ недоступен» | [Способы получения](modules/crm/stores-and-delivery.md#fulfillment-methods): нужен хотя бы один включённый. У сети — [статус](modules/crm/stores-and-delivery.md#temporary-closure) «Открыта» |
| Покупатель видит «Приём заказов закрыт» | [Часы приёма заказов](modules/crm/stores-and-delivery.md#order-hours) |
| Деньги поступили, но статус заказа не обновился | [Онлайн-оплату и принятие заказа](modules/crm/orders.md#online-payment), [настройку уведомлений провайдера](modules/crm/payment-providers.md#provider-notifications) |
| Telegram-бот не отвечает | [Токен, картинку и длину приветствия](getting-started/bot-setup.md#bot-does-not-reply) |
| Сотрудник не получает сообщения о заказах | [Получателей, магазины и каналы уведомлений](modules/crm/crm-notifications.md#seller-recipients) |
| Не создалось отправление СДЭК или Яндекс | [Статус и сообщение в «Информация о доставке»](modules/crm/delivery.md#delivery-information) |
| Ошибка iiko или заказ не появился на кассе | [Проверку заказа и ошибки iiko](modules/crm/iiko-errors.md) |
| Рассылка не отправлена или отправлена частично | [Статус рассылки и действия после отправки](modules/crm/mass-mailings.md#results) |

## Покупателю { #customers }

| Ситуация | Что проверить |
| --- | --- |
| Не получается войти | [Причины и другие способы входа](modules/app/account.md#sign-in-problems) |
| Нельзя оформить заказ или выбрать получение | [Способ получения и сообщение о недоступности](modules/app/checkout.md#delivery-method) |
| Промокод не подходит | [Сообщение под полем промокода](modules/app/checkout.md#promo-code) |
| Не открывается страница оплаты | [Ссылку на оплату в другом браузере](modules/app/checkout.md#confirmation-and-payment) |
| Платёж не завершён или срок оплаты истёк | [Что делать, если оплата не прошла](modules/app/checkout.md#payment-failed) |
| Нет пункта установки приложения | [Установку на вашем устройстве](modules/app/account.md#installation) |
| Не приходят сообщения в VK | [Разрешение сообщений и ошибки подключения](modules/app/customer-notifications.md#if-it-does-not-work) |
| Не включаются уведомления на устройстве | [Push и ограничения для iPhone и iPad](modules/app/customer-notifications.md#push) |

Вопросы оплаты, отмены и возврата решает магазин. Войдите в приложение, напишите магазину через **Профиль → Поддержка**, если он указал контакты, и сообщите номер заказа. На снимках экрана скройте пароли, коды подтверждения и лишние персональные данные.
