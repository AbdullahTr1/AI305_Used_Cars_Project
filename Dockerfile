
# Use Python 3.12
FROM python:3.12.10-slim

# Set working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY app.py .
COPY models/ ./models/

# Expose Flask port
EXPOSE 5000

# Run Flask application
CMD ["python", "app.py"]
