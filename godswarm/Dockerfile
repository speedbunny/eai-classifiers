FROM python:3.12-slim

WORKDIR /app

# Install CPU-only PyTorch first (much smaller than full torch)
RUN pip install --no-cache-dir torch==2.5.1+cpu -f https://download.pytorch.org/whl/cpu/torch_stable.html || \
    pip install --no-cache-dir torch==2.5.1 --index-url https://download.pytorch.org/whl/cpu

# Install remaining dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir transformers==4.47.1 fastapi==0.115.6 uvicorn==0.34.0 pydantic==2.10.4

# Copy application code and model
COPY app/ app/
COPY model/ model/
COPY unified_patterns.py .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]