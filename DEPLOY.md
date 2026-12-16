# Установка и запуск проекта

Проект «Студия дизайна интерьера» (Django). База данных в репозиторий не входит —
она создаётся на компьютере командами `migrate` и `seed.py`, поэтому проект
запускается на любой машине после четырёх шагов.

## 1. Что нужно установить

- **Python 3.10 или новее** (проверить: `python --version` или `python3 --version`)
- **pip** (идёт вместе с Python)
- **PyCharm** — любая версия; для кнопки запуска Django нужна Professional
- **Git** — если скачиваете проект через `git clone`

Проверить, что всё есть:

```bash
python3 --version
git --version
```

## 2. Запуск на Windows (как делал автор)

```powershell
python manage.py migrate           # создаёт таблицы в db.sqlite3
python seed.py                     # администратор admin/admin12345 + категории
python manage.py runserver 8001    # порт 8000 занят XAMPP
```

Открыть в браузере: http://127.0.0.1:8001/

## 3. Запуск на Linux (техникум, PyCharm)

### Шаг 1. Скачать проект

В PyCharm: `File → Get from VCS` → адрес репозитория:

```
https://github.com/aleksandr22-creat/interior-design.git
```

Либо в терминале:

```bash
git clone https://github.com/aleksandr22-creat/interior-design.git
cd interior-design
```

### Шаг 2. Создать своё окружение и поставить Django

```bash
python3 -m venv .venv        # отдельное окружение, систему не трогаем
source .venv/bin/activate
pip install -r requirements.txt
```

Если PyCharm сам предложил «Create a virtualenv» — согласиться, он создаст `.venv`,
и останется выполнить только `pip install -r requirements.txt`.

### Шаг 3. Создать базу данных

```bash
python manage.py migrate
python seed.py
```

### Шаг 4. Запустить сервер

```bash
python manage.py runserver
```

Открыть в браузере: http://127.0.0.1:8000/
Если порт занят: `python manage.py runserver 8001`.

## 4. Настройки PyCharm (один раз)

- **Интерпретатор:** `Settings → Project → Python Interpreter` — должен быть выбран `.venv`.
- **Поддержка Django** (в Professional): `Settings → Languages & Frameworks → Django`
  - галочка «Enable Django Support»
  - Django project root = папка проекта (там, где `manage.py`)
  - Settings = `interior/settings.py`
  - Manage script = `manage.py`

  После этого появится конфигурация запуска «Django Server» — запуск кнопкой Run.
- В **Community**-версии отдельной Django-кнопки нет, запускать через терминал
  (`Alt+F12`): `python manage.py runserver`.

## 5. Если проект должен открыться с другого компьютера

```bash
python manage.py runserver 0.0.0.0:8000
```

Тогда заходить по адресу вида `http://192.168.1.50:8000/` (свой IP можно узнать
командой `hostname -I`). В настройках стоит `ALLOWED_HOSTS = ['*']`, так что доступ
заработает сразу. Это режим разработки — для «боевого» сервера используют gunicorn + nginx.

## 6. Частые ошибки

| Ошибка | Причина и решение |
|--------|-------------------|
| `python: command not found` | В Linux команда называется `python3` |
| `No module named django` | Не активировано окружение: `source .venv/bin/activate` |
| `ModuleNotFoundError: No module named 'interior'` | Запуск не из папки проекта — сделать `cd` туда, где лежит `manage.py` |
| `That port is already in use` | Указать другой порт: `python manage.py runserver 8001` |
| `no such table: orders_order` | Не выполнен `python manage.py migrate` |
| Пустой список категорий на главной | Не выполнен `python seed.py` |
| `Permission denied` при `source .venv/bin/activate` | Выполнять команду из папки проекта, в bash: `source ./.venv/bin/activate` |
| Страница открывается, но без данных администратора | Админ создаётся командой `python seed.py` (логин `admin`, пароль `admin12345`) |

## 7. Проверка после установки (чек-лист)

1. Главная страница открывается, видно 4 категории.
2. `Регистрация` → создать пользователя (пароль не слишком простой, например `StudioDes1gn!2026`).
3. Войти этим пользователем, создать заявку — она появилась в «Мои заявки».
4. Выйти, войти как `admin` / `admin12345` — в меню появились «Все заявки» и «Категории».
5. В «Все заявки» сменить статус заявки на «Принято в работу», затем на «Выполнено».
6. В «Категориях» добавить, переименовать и удалить категорию.
7. Войти обычным пользователем и попробовать открыть `/panel/orders/` вручную — должно
   перекинуть на главную (прав у пользователя нет).

## 8. Данные для входа

| Роль | Логин | Пароль |
|------|-------|--------|
| Администратор | `admin` | `admin12345` |

Своего администратора можно создать командой `python manage.py createsuperuser`.
Признак администратора — галочка «Статус сотрудника» (`is_staff`) в разделе `/admin/`.
