FROM ubuntu AS app
RUN apt-get update && apt-get install -y build-essential python3 gcc && rm -rf /var/lib/apt/lists/*

FROM redpwn/jail
COPY --from=app / /srv
COPY speedrun.py /srv/app/run
COPY ld /srv/app/ld
RUN chmod 755 /srv/app/ld
RUN chmod 755 /srv/app/run
COPY flag.txt /srv/app/flag.txt
RUN chmod 444 /srv/app/flag.txt
COPY hook.sh /jail

ENV JAIL_MEM 20M
ENV JAIL_TIME 100
ENV JAIL_CONNS_PER_IP 1
