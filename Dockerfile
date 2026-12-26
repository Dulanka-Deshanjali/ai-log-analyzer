# Stage 1: Builder (Libraries install කරන තැන)
FROM python:3.11-slim AS builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Stage 2: Final Image (ඇත්තටම app එක run වෙන තැන - size එක අඩුයි)
FROM python:3.11-slim

WORKDIR /app

# Stage 1 එකේ install කරපු libraries විතරක් copy කරගන්නවා
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH

# අපේ app.py file එක copy කරනවා
COPY app.py .

# Streamlit run වෙන port එක
EXPOSE 8501

# App එක start කරන command එක
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]