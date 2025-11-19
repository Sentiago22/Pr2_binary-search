FROM python:3.12-slim

WORKDIR /app

COPY search_app.py /app/search_app.py

ENTRYPOINT ["python", "search_app.py"]
CMD []
