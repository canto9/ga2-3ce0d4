# Use full Python 3.11 image (works reliably on HF Spaces)
FROM python:3.11

# Set a non-root user (UID 1000)
RUN useradd -m -u 1000 appuser
USER appuser

# Set environment variable for the app port
ENV APP_PORT=7284
EXPOSE 7284

# Copy all project files into container
COPY . /app
WORKDIR /app

# Upgrade pip and install dependencies
RUN python -m pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Run the FastAPI app on the configured port
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7284"]
