# Статический анализ Python-клиента

[![Static analysis](https://github.com/obladaetplayersclub/task6-static-analysis-ci/actions/workflows/static-analysis.yml/badge.svg)](https://github.com/obladaetplayersclub/task6-static-analysis-ci/actions/workflows/static-analysis.yml)

Клиент регистрирует пользователей, открывает и закрывает сессии, получает баланс и выполняет операции со счётом. В комплект входят Java-сервер и 71 тест из задания.

## Отчёт

- [Фактическая часть](reports/factual.md) — копия Markdown из артефакта GitHub Actions. В заголовке указаны коммит и запуск.
- [Аналитическая часть](reports/analysis.md) — исходные ошибки, изменения, обоснование исключений и результаты повторной проверки.

[Workflow](.github/workflows/static-analysis.yml) запускается при push и pull request. В [списке запусков](https://github.com/obladaetplayersclub/task6-static-analysis-ci/actions) откройте нужный коммит. На странице Summary доступен отчёт, а в Artifacts — архив `static-analysis`. В репозитории сохранён отчёт по коммиту с готовым кодом и тестами. В ZIP для сдачи включён отчёт по итоговому коммиту.

## Локальная проверка

Нужны Python 3.12 и Java 25 в PATH. Команды для Bash из корня проекта:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-dev.txt
black --check --diff src tests
flake8 src --extend-ignore=CCR001
flake8 src --select=CCR001 --max-cognitive-complexity=7
pyrefly check
vulture src vulture_whitelist.py
vulture tests vulture_tests_whitelist.py
bandit -r src
bandit -r tests -c bandit-tests.yaml
pytest -q
```

Два системных теста сами поднимают JAR из `server/` на свободном порту и используют временную базу. Для проверки с уже запущенным учебным сервером можно задать переменную `SERVER_URL`. Во время тестов на нём создаются учётные записи.
