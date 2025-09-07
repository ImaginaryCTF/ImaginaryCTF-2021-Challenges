FROM ubuntu:20.04

RUN apt-get -y update && DEBIAN_FRONTEND=noninteractive apt-get install -y \
    nginx \
    php7.4-fpm \
    && rm -rf /var/lib/apt/lists/*


RUN mkdir /app
COPY *.php /app/
COPY nginx.conf /etc/nginx/sites-available/default

EXPOSE 5000

CMD service php7.4-fpm start && service nginx start && tail -f /var/log/nginx/access.log /var/log/nginx/error.log
