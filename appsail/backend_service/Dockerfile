FROM python:3.11-slim

WORKDIR /app

RUN pip install poetry

COPY pyproject.toml /app/

# In a real environment, we would copy poetry.lock as well
RUN poetry config virtualenvs.create false \
  && poetry install --no-interaction --no-ansi --no-root

COPY ./app /app/app
COPY agent_skills.yaml /app/

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
