# AutoDeploy Flask App

Учебный проект для домашнего задания по GitHub Actions, Docker и GitHub Container Registry.

## Что делает приложение

Flask API запускается на порту `5000` и отдает простые JSON-ответы:

- `GET /` - информация о приложении.
- `GET /health` - проверка состояния.
- `GET /time` - текущее время в UTC.

## Локальный запуск через Docker Compose

```bash
docker compose up --build
```

После запуска открой:

```text
http://localhost:5000/
http://localhost:5000/health
http://localhost:5000/time
```

Остановить контейнер:

```bash
docker compose down
```

## GitHub Actions

Workflow находится в `.github/workflows/deploy.yml`.

Он запускается:

- автоматически при `push` в ветку `main`;
- вручную через `Actions` -> `Build and Publish Docker Image` -> `Run workflow`.

Workflow выполняет:

1. Checkout репозитория.
2. Авторизацию в GitHub Container Registry (`ghcr.io`) через `GITHUB_TOKEN`.
3. Сборку Docker-образа.
4. Публикацию образа в `ghcr.io/<github-user>/<repo>`.

## Что проверить после push в main

1. Открыть вкладку `Actions` в GitHub-репозитории.
2. Проверить, что workflow завершился успешно.
3. Открыть вкладку `Packages` у репозитория или профиля.
4. Убедиться, что появился Docker-образ.

## Важно

Для публикации в GHCR в workflow указаны права:

```yaml
permissions:
  contents: read
  packages: write
```

Отдельные GitHub Secrets для обязательной части не нужны, используется встроенный `GITHUB_TOKEN`.
