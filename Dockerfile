FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && mkdir /state && chown 10001 /state
COPY app/ app/
COPY data/fixtures/ data/fixtures/
COPY data/policies/ data/policies/
ENV FG_DB=/state/finguard.sqlite3 FG_BIND=0.0.0.0
USER 10001
EXPOSE 8000
CMD ["python","-m","app.main"]
