FROM python:3.8

RUN useradd -m ctf

RUN mkdir -p /chal
WORKDIR /chal
COPY ./database.db /chal/database.db
COPY ./app.py /chal/app.py
COPY ./templates/ /chal/templates/

RUN pip3 install --upgrade --no-cache-dir flask gunicorn

RUN chown -R root:ctf /chal && \
    chmod -R 750 /chal && \
    chmod -R 740 /chal/database.db /chal/templates/* && \
    rm -rf /home/

USER ctf
WORKDIR /chal
CMD ["/usr/local/bin/python3", "/usr/local/bin/gunicorn", "app:app", "--preload", "-b", "0.0.0.0:5000", "-w", "4"]

EXPOSE 5000
