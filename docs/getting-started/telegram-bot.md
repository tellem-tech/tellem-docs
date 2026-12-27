---
description: "Создание Telegram-бота через BotFather: название, токен, аватар и переход к подключению в Tellem."
---

<span id="telegram-"></span>

# Создание Telegram-бота { #creating-a-telegram-bot }

Через бота покупатели открывают каталог, входят в приложение и получают уведомления. Бота создают в самом Telegram, а затем [подключают к CRM](bot-setup.md).

!!! info "Бот уже есть?"
    Новый не нужен. Скопируйте токен: в [@BotFather](https://t.me/BotFather) отправьте `/mybots`, выберите бота и нажмите **API Token**. Перевыпускать токен не нужно. Затем переходите к [подключению](bot-setup.md).

<span id="1-botfather"></span>

## 1. Откройте BotFather { #1-open-botfather }

1. Войдите в Telegram с аккаунта, которому должен принадлежать бот.
2. Откройте [@BotFather](https://t.me/BotFather). Если ищете его через поиск, проверьте точное имя **@BotFather** и значок верификации.
3. Нажмите **«Запустить» / Start**, если такая кнопка есть.

<figure markdown="span">
[![Поиск BotFather в Telegram: выделен официальный чат со значком верификации.](../media/telegram/botfather-search.png){ width="1280" height="720" loading=lazy }](../media/telegram/botfather-search.png)
</figure>

<span id="2-username"></span>

## 2. Задайте название и username { #2-choose-a-name-and-username }

1. Отправьте команду `/newbot`.
2. Отправьте название, которое увидят покупатели. Например: **Мой магазин | Каталог и заказы**.
3. Отправьте username — имя бота для поиска и ссылки. Например, **my_shop_order_bot** даст ссылку `https://t.me/my_shop_order_bot`.

<figure markdown="span">
[![Чат с BotFather: выделена команда /newbot, ниже два вопроса, о названии и об уникальном username. Ответ владельца скрыт.](../media/telegram/botfather-newbot.png){ width="1280" height="720" loading=lazy }](../media/telegram/botfather-newbot.png)
</figure>

[По правилам Telegram](https://core.telegram.org/bots/features#creating-a-new-bot) в username должно быть от 5 до 32 символов: латинские буквы, цифры и подчёркивание. Он заканчивается на **bot**. Если имя занято, отправьте другое.

!!! warning "Сразу выберите постоянный username"
    Поменять его потом через BotFather нельзя, а он входит в ссылку на бота. Название можно изменить в любой момент.

<span id="3"></span>

## 3. Скопируйте токен { #3-copy-the-token }

BotFather пришлёт сообщение **“Done! Congratulations on your new bot”**. Скопируйте из него токен — всю строку под **“Use this token to access the HTTP API”**: цифры, двоеточие и символы после него, без пробелов.

<figure markdown="span">
[![Сообщение BotFather о создании бота: выделено место токена под строкой «Use this token to access the HTTP API». Имя бота и токен скрыты.](../media/telegram/botfather-token.png){ width="1280" height="720" loading=lazy }](../media/telegram/botfather-token.png)
</figure>

!!! warning "Храните токен как пароль"
    Он позволяет управлять ботом. Не публикуйте его в чатах и на скриншотах.

<span id="4"></span>

## 4. Добавьте аватар и описание { #4-add-an-avatar-and-description }

Этот шаг необязателен. Отправьте BotFather команду, выберите бота и следуйте подсказкам:

- `/setuserpic` — аватар бота, например логотип.
- `/setdescription` — описание, которое видно до запуска бота. Например: «Каталог и заказы магазина „Мой магазин“. Нажмите „Запустить“, чтобы начать».

Дальше — [подключите бота к CRM и настройте приветствие](bot-setup.md).
