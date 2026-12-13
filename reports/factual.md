# Статический анализ и тесты

Коммит `ba3b46f79b8bad61e5b7447ddcddf04b2cde8ef9`

[Запуск GitHub Actions](https://github.com/obladaetplayersclub/task6-static-analysis-ci/actions/runs/49119876884)

Окружение — Python 3.12.16, openjdk version "25.0.5.1" 2026-11-17 LTS

### Версии инструментов

```text
bandit==1.9.4
black==26.12.0
cognitive_complexity==1.3.0
flake8==7.5.0
flake8_cognitive_complexity==0.1.0
pyrefly==1.5.3
pytest==8.1.1
types-requests==2.33.0.20261030
vulture==2.16
```

## 1. Black

```text
$ black --check --diff src tests
All done! ✨ 🍰 ✨
16 files would be left unchanged.

```

Код возврата — **0**

## 2. Flake8

```text
$ flake8 src --extend-ignore=CCR001

```

Код возврата — **0**

## 3. Когнитивная сложность

```text
$ flake8 src --max-cognitive-complexity=7 --select=CCR001

```

Код возврата — **0**

## 4. Pyrefly

```text
$ pyrefly check
 INFO Checking project configured at `/home/runner/work/task6-static-analysis-ci/task6-static-analysis-ci/pyrefly.toml`
 INFO 0 errors

```

Код возврата — **0**

## 5.1. Vulture · src

```text
$ vulture src vulture_whitelist.py

```

Код возврата — **0**

## 5.2. Vulture · tests

```text
$ vulture tests vulture_tests_whitelist.py

```

Код возврата — **0**

## 6.1. Bandit · src

```text
$ bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
Run started:2026-12-13 14:12:02.402667+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 496
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

```

Код возврата — **0**

## 6.2. Bandit · tests

```text
$ bandit -r tests -c bandit-tests.yaml
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	using config: bandit-tests.yaml
[main]	INFO	running on Python 3.12.16
Run started:2026-12-13 14:12:02.557840+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 1302
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 2

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

```

Код возврата — **0**

## 7. Pytest

```text
$ pytest -q
.......................................................................  [100%]
71 passed in 5.96s

```

Код возврата — **0**
