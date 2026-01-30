FROM python:3.13.5-slim

WORKDIR /app

# 安裝編譯依賴
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    python3-dev \
    build-essential \
 && rm -rf /var/lib/apt/lists/*

# 複製 requirements.txt
COPY requirements.txt .

# 升級 pip
RUN pip install --upgrade pip

# 安裝 Python 套件
RUN pip install --no-cache-dir -r requirements.txt

# 複製專案程式碼
COPY . .

# 建立非 root 使用者
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]