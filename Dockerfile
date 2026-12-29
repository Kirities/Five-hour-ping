FROM python:3.13-slim
LABEL org.opencontainers.image.source="https://github.com/Kirities/Five-hour-ping" \
      org.opencontainers.image.description="Preview five-hour schedules in your browser or print them as JSON." \
      org.opencontainers.image.licenses="MIT"
COPY LICENSE /usr/share/doc/five-hour-ping/LICENSE
COPY skills/five-hour-ping/scripts/preview.py /app/preview.py
COPY docs/preview.html /app/public/index.html
WORKDIR /app/public
USER 65534:65534
EXPOSE 8080
ENTRYPOINT ["python", "-I", "-B"]
CMD ["-m", "http.server", "8080"]
