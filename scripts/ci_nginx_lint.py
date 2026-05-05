#!/usr/bin/env python3
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONF_DIR = ROOT / 'conf.d'
NGINX_CONF = ROOT / 'nginx.conf'

proxy_pattern = re.compile(r'proxy_pass\s+http://([A-Za-z0-9._-]+)')
cert_pattern = re.compile(r'\bssl_(?:certificate|certificate_key|trusted_certificate)\s+([^;]+);')

def tracked_conf_paths() -> list[Path]:
    result = subprocess.check_output(['git', 'ls-files', 'conf.d/*.conf'], cwd=ROOT, text=True)
    return [ROOT / line for line in result.splitlines() if line.strip()]

with tempfile.TemporaryDirectory() as tmp:
    tmp_path = Path(tmp)
    hosts = set()
    cert_paths = set()
    conf_paths = tracked_conf_paths()

    for path in conf_paths:
        text = path.read_text(encoding='utf-8', errors='ignore')
        hosts.update(proxy_pattern.findall(text))
        cert_paths.update(cert_pattern.findall(text))

    cert_pem = tmp_path / 'cert.pem'
    key_pem = tmp_path / 'key.pem'
    chain_pem = tmp_path / 'chain.pem'
    subprocess.run([
        'openssl', 'req', '-x509', '-nodes', '-newkey', 'rsa:2048', '-days', '1',
        '-subj', '/CN=localhost', '-keyout', str(key_pem), '-out', str(cert_pem),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.copyfile(cert_pem, chain_pem)

    for cert_path in cert_paths:
        target = tmp_path / cert_path.lstrip('/')
        target.parent.mkdir(parents=True, exist_ok=True)
        if cert_path.endswith('privkey.pem'):
            shutil.copyfile(key_pem, target)
        elif cert_path.endswith('chain.pem'):
            shutil.copyfile(chain_pem, target)
        else:
            shutil.copyfile(cert_pem, target)

    staged_conf_dir = tmp_path / 'nginx' / 'conf.d'
    staged_conf_dir.mkdir(parents=True, exist_ok=True)
    staged_nginx_conf = tmp_path / 'nginx' / 'nginx.conf'
    shutil.copyfile(NGINX_CONF, staged_nginx_conf)

    replacements = {
        '/etc/nginx/certs/': '/tmp/ci-certs/etc/nginx/certs/',
        '/etc/edge-gateway/certs/': '/tmp/ci-certs/etc/edge-gateway/certs/',
        '/etc/letsencrypt/': '/tmp/ci-certs/etc/letsencrypt/',
    }

    for path in conf_paths:
        text = path.read_text(encoding='utf-8', errors='ignore')
        for old, new in replacements.items():
            text = text.replace(old, new)
        (staged_conf_dir / path.name).write_text(text, encoding='utf-8')

    cmd = ['docker', 'run', '--rm']
    cmd.extend(f'--add-host={host}:127.0.0.1' for host in sorted(hosts))
    cmd.extend([
        '-v', f'{staged_nginx_conf}:/etc/nginx/nginx.conf:ro',
        '-v', f'{staged_conf_dir}:/etc/nginx/conf.d:ro',
        '-v', f'{tmp_path}:/tmp/ci-certs:ro',
        'nginx:alpine', 'nginx', '-t',
    ])
    subprocess.run(cmd, check=True)
