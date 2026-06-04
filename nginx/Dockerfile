FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt update && apt install -y \
    nginx \
    openssh-server \
    supervisor \
    openssl \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash devuser \
    && echo 'devuser:TempDisabledPassword123!' | chpasswd

RUN mkdir -p /var/run/sshd
RUN mkdir -p /home/devuser/.ssh

COPY authorized_keys /home/devuser/.ssh/authorized_keys

RUN chown devuser:devuser /home/devuser \
    && chown -R devuser:devuser /home/devuser/.ssh \
    && chmod 755 /home/devuser \
    && chmod 700 /home/devuser/.ssh \
    && chmod 600 /home/devuser/.ssh/authorized_keys

COPY sshd_config /etc/ssh/sshd_config

RUN mkdir -p /etc/nginx/certs
COPY certs/local.crt /etc/nginx/certs/local.crt
COPY certs/local.key /etc/nginx/certs/local.key
COPY nginx.conf /etc/nginx/sites-available/secure-reverse-proxy

RUN rm -f /etc/nginx/sites-enabled/default \
    && ln -s /etc/nginx/sites-available/secure-reverse-proxy /etc/nginx/sites-enabled/secure-reverse-proxy

COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf

EXPOSE 80 443 2222

CMD ["/usr/bin/supervisord", "-n"]