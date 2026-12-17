FROM python:3.13-alpine
WORKDIR /srv
COPY service service
USER nobody
EXPOSE 8000
CMD ["python", "-m", "service.web"]
