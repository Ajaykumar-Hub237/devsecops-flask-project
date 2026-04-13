FROM python:3.9-slim
WORKDIR /app

# Non-root user for container security
RUN useradd -m devsecops_user
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copying entire src folder
COPY src/ ./src/

RUN chown -R devsecops_user:devsecops_user /app
USER devsecops_user

EXPOSE 5000
CMD ["python", "src/main.py"]