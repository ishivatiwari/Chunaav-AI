# Build step #1: build the React front end
FROM node:20-alpine as build-step
WORKDIR /app
COPY frontend/package.json frontend/package-lock.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

# Build step #2: build the API with the client as static files
FROM python:3.11-slim

WORKDIR /app

COPY backend/requirements.txt ./

# 🔥 Critical fixes here
RUN pip install --no-cache-dir --upgrade pip \
 && pip install --no-cache-dir --upgrade -r requirements.txt \
 && pip install --no-cache-dir google-generativeai --upgrade

COPY backend/ ./
COPY --from=build-step /app/dist ./static

EXPOSE 8080

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
