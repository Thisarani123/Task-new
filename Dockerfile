# Dockerfile
# Use official lightweight Python image
FROM python:3.10-slim

# Set working directory inside the container
WORKDIR /app

# Copy requirements.txt first to install dependencies
COPY requirements.txt .

# Install Python packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy all your project files into the container
COPY . .

# Expose port 8080 (your Flask app runs on this)
EXPOSE 8080

# Run the Flask app when the container starts
CMD ["python", "api.py"]