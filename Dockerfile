# Python image
FROM python:3.12-slim

# set workdir
WORKDIR /app

# Prevent Python from buffering stdout
ENV PYTHONUNBUFFERED=1

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY . .

# Expose port
EXPOSE 8000

# Run Django with Gunicorn in production
CMD ["gunicorn", "yuksalish.wsgi:application", "--bind", "0.0.0.0:8000"]
