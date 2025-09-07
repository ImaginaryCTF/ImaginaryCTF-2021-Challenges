FROM python:slim AS app

RUN pip install pycryptodome --no-cache-dir

FROM redpwn/jail
COPY --from=app / /srv
COPY flop.py /srv/app/run
RUN chmod 755 /srv/app/run
COPY flag.txt /srv/app/flag.txt
RUN chmod 444 /srv/app/flag.txt

ENV JAIL_MEM 30M
ENV JAIL_TIME 100
ENV JAIL_POW 5000
