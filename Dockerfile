FROM python:3.11

RUN useradd -m -u 1000 appuser
USER appuser

ENV APP_PORT=7284
EXPOSE 7284

COPY . /app
WORKDIR /app

RUN python -m pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7284"]
