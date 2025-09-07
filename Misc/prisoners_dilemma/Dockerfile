FROM ubuntu:20.04


RUN apt-get -y update && DEBIAN_FRONTEND=noninteractive apt-get install -y \
    autoconf \
    bison \
    flex \
    gcc \
    g++ \
    git \
    libprotobuf-dev \
    libnl-route-3-dev \
    libtool \
    make \
    pkg-config \
    protobuf-compiler \
    dropbear-bin \
    vim \
    && rm -rf /var/lib/apt/lists/*

RUN git clone https://github.com/google/nsjail --branch 3.0 \
    && cd nsjail \
    && make \
    && mv nsjail /bin \
    && cd / \
    && rm -rf nsjail

RUN mkdir /etc/dropbear

RUN adduser user
COPY authorized_keys /home/user/.ssh/authorized_keys
RUN chown -R user:user /home/user

COPY 0696b44f21ad9d1f.ext /home/user
COPY run.sh /home/user
COPY dilemma.cfg /
COPY /run_nsjail.sh /run.sh

CMD dropbear -R -F -E -w -s  
