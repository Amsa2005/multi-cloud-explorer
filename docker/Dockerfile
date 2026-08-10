FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install dependencies
COPY ./app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app folder
COPY ./app /app

EXPOSE 5000
CMD ["python", "app.py"]
