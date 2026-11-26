# Stage 1: Build dependencies
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
# Build wheels instead of installing directly to reduce final image size
RUN pip wheel --no-cache-dir --no-deps --wheel-dir /app/wheels -r requirements.txt

# Stage 2: Minimal runtime image
FROM python:3.11-slim
WORKDIR /app

# Create a restricted non root user named 'abduuser'
RUN groupadd -r abduuser && useradd -r -g abduuser abduuser

# Copy built dependencies from the builder stage
COPY --from=builder /app/wheels /wheels
COPY --from=builder /app/requirements.txt .
RUN pip install --no-cache /wheels/*

# Copy the application logic
COPY main.py .

# Lock down directory ownership
RUN chown -R abduuser:abduuser /app

# Drop root privileges
USER abduuser
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]