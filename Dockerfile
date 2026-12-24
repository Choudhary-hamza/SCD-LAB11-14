FROM python:3.14-slim-trixie
WORKDIR /app
COPY *.py ./
RUN useradd --no-create-home app
USER app
CMD ["python", "demo.py"]
