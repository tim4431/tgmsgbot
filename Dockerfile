# Use a lightweight Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install requests library
RUN pip install --no-cache-dir requests

# Copy the script into the container
COPY notify.py .

# Set the entrypoint.
# This allows you to pass arguments (like -s "hello") directly to the run command.
ENTRYPOINT ["python", "notify.py"]