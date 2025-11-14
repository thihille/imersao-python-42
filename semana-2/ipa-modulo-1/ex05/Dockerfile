FROM python:3.10.12
WORKDIR /public
COPY public/ /app/
ENTRYPOINT ["python", "-m", "http.server"]
CMD ["8080", "-d", "/app"]

