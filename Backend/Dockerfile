
FROM python:3.13.4-slim-bullseye

RUN python -m venv /opt/venv
ENV PATH=/opt/venv/bin:$PATH

WORKDIR /app


COPY requirements.txt /temp/requirements.txt
RUN pip install -r /temp/requirements.txt

COPY ./src .

CMD ["python", "-m", "http.server", "8000"]
