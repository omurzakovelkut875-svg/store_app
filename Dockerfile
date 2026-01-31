FROM python:3.12

ENV PYTHONUNBUFFERED=1

WORKDIR /my_site

COPY req.txt .

RUN pip install --upgrade pip && \
    pip install -r req.txt

COPY nginx.conf /etc/nginx/conf.d/

COPY . /my_site/

