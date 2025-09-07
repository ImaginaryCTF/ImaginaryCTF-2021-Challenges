FROM redpwn/jail
COPY --from=python / /srv
COPY imaginary.py /srv/app/run
COPY solve.py /srv/app/solve.py
RUN chmod 755 /srv/app/run
COPY flag.txt /srv/app/flag.txt
RUN chmod 444 /srv/app/flag.txt

ENV JAIL_MEM 20M
ENV JAIL_TIME 100
ENV JAIL_CONNECTIONS_PER_IP 2
