FROM python:3.12-slim

WORKDIR /app

# Ensure basic packages are installed
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright Chromium headless browser and all OS system dependencies
RUN playwright install --with-deps chromium

# Copy application source code
COPY . .

# Expose Render Cloud Web Service Port
ENV PORT=10000
ENV PYTHONUNBUFFERED=1

EXPOSE 10000

# Run 24/7 Daemon: Continuous 86,400 searches/day + Status Web Server + 12 emails/day
CMD ["python", "zyphuel_auto_monitor.py", "--daemon"]
