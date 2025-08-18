#Какой язык программирования будем использовать
FROM python:latest
#Создаем рабочую папку
WORKDIR /app
#Копируем библиотеки в папку app
COPY requirements.txt .
#Устанавливаем все библиотеки
RUN pip install -r requirements.txt
#Копируем код проекта
COPY . .
#Указываем порт нашего сайта или апи
EXPOSE 8000
#Код для запуска FastAPI
CMD ["uvicorn", "main:app", "--reload"]

#docker build -t name_of_project .
#docker run -p 8000:8000 name_of_project
