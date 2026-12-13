#!/usr/bin/env bash
set -euo pipefail

report=static-analysis.md
if [[ ! -f "$report" ]]; then
    {
        echo '# Статический анализ и тесты'
        echo
        printf 'Коммит `%s`\n' "${GITHUB_SHA:-$(git rev-parse HEAD)}"
        if [[ -n "${GITHUB_RUN_ID:-}" ]]; then
            echo
            echo "[Запуск GitHub Actions](https://github.com/$GITHUB_REPOSITORY/actions/runs/$GITHUB_RUN_ID)"
        fi
        echo
        echo "Окружение — $(python --version), $(java -version 2>&1 | head -n 1)"
        echo
        echo '### Версии инструментов'
        echo
        echo '```text'
        python -m pip freeze | grep -Ei '^(black|bandit|flake8|flake8.cognitive.complexity|cognitive.complexity|pyrefly|pytest|vulture|types.requests)=='
        echo '```'
    } > "$report"
fi

title="$1"
shift
{
    echo
    echo "## $title"
    echo
    echo '```text'
    echo "$ $*"
} >> "$report"

if "$@" 2>&1 | tee -a "$report"; then
    status=0
else
    status=$?
fi
{
    echo
    echo '```'
    echo
    echo "Код возврата — **$status**"
} >> "$report"
exit "$status"
