# Студия дизайна интерьера (Django)

Учебный проект: заявки на разработку дизайна интерьера помещения.

Оформления нет специально — только чистый HTML и функционал (никаких CSS и Bootstrap).

## Что нужно было сделать и где это в коде

| Задание | Где смотреть |
|---------|--------------|
| Вход в личный кабинет по логину и паролю | `orders/urls.py` → готовый `LoginView`, шаблон `login.html` |
| Регистрация | `views.register` + `forms.RegisterForm` |
| Просмотр главной страницы | `views.home` + `home.html` |
| Выход | `views.logout_view` |
| Создание заявки | `views.order_create` + `forms.OrderForm` |
| Просмотр своих заявок | `views.my_orders` |
| Удаление своей заявки | `views.order_delete` |
| Смена статуса заявки | `views.admin_order_status` |
| Управление категориями | `views.category_list`, `category_edit`, `category_delete` |

## Аккаунт администратора

- логин: `admin`
- пароль: `admin12345`

Администратор — это пользователь с галочкой «Статус сотрудника» (`is_staff`).
Своего администратора можно создать командой `python manage.py createsuperuser`.

## Как запустить

### На Windows (как делал я)

```powershell
python manage.py migrate
python seed.py            # создаст администратора и категории по умолчанию
python manage.py runserver 8001   # порт 8000 занят XAMPP
```

Открыть в браузере: http://127.0.0.1:8001/

### На Linux (техникум, PyCharm)

```bash
git clone https://github.com/aleksandr22-creat/interior-design.git
cd interior-design
python3 -m venv .venv          # своё окружение, чтобы не портить систему
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate       # создаёт таблицы в db.sqlite3
python seed.py                 # администратор admin/admin12345 + категории
python manage.py runserver
```

Открыть в браузере: http://127.0.0.1:8000/
Если порт занят — `python manage.py runserver 8001`.

**В PyCharm:**

1. `File → Open` → папка проекта (или `Get from VCS` с адресом репозитория).
2. При запросе интерпретатора выбрать `Add Interpreter → Virtualenv` (папка `.venv`).
3. Включить поддержку Django: `Settings → Languages & Frameworks → Django` →
   Django project root = папка проекта, Settings = `interior/settings.py`, Manage script = `manage.py`.
4. Запуск: кнопка Run (в Professional-версии появится конфигурация Django Server;
   в Community-версии запускать через терминал — `Alt+F12`, команда `python manage.py runserver`).

Подробная инструкция по установке (включая частые ошибки и чек-лист проверки):
**[DEPLOY.md](DEPLOY.md)**. Вопросы для защиты: **[ВОПРОС-ОТВЕТ.md](ВОПРОС-ОТВЕТ.md)**.


## Структура (всего 4 файла с кодом)

```
interior/settings.py   настройки проекта
orders/models.py       Category (категория) и Order (заявка)
orders/forms.py        RegisterForm (регистрация) и OrderForm (заявка)
orders/views.py        все представления
orders/urls.py         адреса страниц
orders/templates/orders/  9 простых HTML-шаблонов
```

## Модели

**Category** — категория заявки: `name`.

**Order** — заявка: `user` (кто создал), `category`, `title` (помещение),
`description` (описание), `status`, `created_at` (дата создания).

Статусы: `new` — «Новая», `in_work` — «Принято в работу», `done` — «Выполнено».

## Как это объяснять (коротко)

1. **Регистрация** — берём готовую форму Django `UserCreationForm`, добавляем поля
   «Имя» и «Фамилия», сохраняем пользователя и отправляем его на страницу входа.
2. **Вход/выход** — вход делает готовый `LoginView` (проверяет логин и пароль сам),
   выход — своя функция из 3 строк: `logout(request)` и возврат на главную.
3. **Своих заявок не видит никто, кроме владельца** — в запросе всегда есть условие
   `user=request.user`, поэтому пользователь получает только свои заявки.
4. **Чужую заявку удалить нельзя** — `get_object_or_404(Order, pk=pk, user=request.user)`:
   если заявка не принадлежит текущему пользователю, будет ошибка 404.
5. **Права администратора** — функция `is_admin(user)` проверяет `is_staff`
   (галочка «Статус сотрудника»). В каждом admin-представлении стоит
   `if not is_admin(request.user): return redirect('home')`.
6. **Заявка создаётся от имени вошедшего** — `form.save(commit=False)` не сохраняет
   объект сразу, мы подставляем `order.user = request.user` и только потом `save()`.
7. **Смена статуса** — администратор нажимает ссылку «Принято в работу» или «Выполнено»,
   статус приходит в адресе (`?status=...`), проверяется по списку допустимых и сохраняется.
8. **Категории** — один шаблон со списком и формой добавления; редактирование и удаление —
   отдельные представления. При добавлении проверяем, что такая категория уже есть,
   чтобы не было ошибки базы данных.
