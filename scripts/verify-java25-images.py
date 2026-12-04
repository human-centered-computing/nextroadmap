import concurrent.futures
import json
import secrets
import subprocess
import time
from pathlib import Path

import argparse
parser = argparse.ArgumentParser(description='Verify prebuilt Java 25 images with fresh synthetic PostgreSQL 18.7')
parser.add_argument('--workspace', type=Path, required=True, help='Directory containing the nextorg source checkout; results are written here')
ROOT = parser.parse_args().workspace.resolve()
if not (ROOT/'nextorg/backend/src/test/resources/catalog-test.json').is_file():
    raise SystemExit('Missing synthetic NextOrg test fixture')
PREFIX = 'nrm-check-' + secrets.token_hex(4)
PG = 'postgres:18.7@sha256:64c8b0d31e4ab6ea665e8426ea406a94bf52de3c05b3a4a8bf713704eefa9328'
MODULES = {'nextvoice':8099,'nextorg':8101,'nextproject':8103,'nextresult':8105,'nextai':8107,'nextdeveloper':8080,'nextcontribution':8211,'nextlog':8095}
PASSWORD = secrets.token_hex(24)

def docker(*args, check=True):
    result = subprocess.run(['docker', *args], capture_output=True, text=True)
    if check and result.returncode:
        raise RuntimeError(result.stderr)
    return result

def check_module(name, port):
    container = PREFIX + '-' + name
    if name != 'nextai':
        docker('exec', PREFIX+'-db', 'createdb', '-U', 'test', name)
    env = {
        'SPRING_DATASOURCE_URL': f'jdbc:postgresql://{PREFIX}-db:5432/{name}',
        'SPRING_DATASOURCE_USERNAME': 'test', 'SPRING_DATASOURCE_PASSWORD': PASSWORD,
        'ISSUER_URI':'http://identity.invalid/realms/synthetic', 'JWKS_URI':'http://identity.invalid/jwks',
        'NEXTVOICE_ISSUER_URI':'http://identity.invalid/realms/synthetic',
        'NEXTVOICE_JWKS_URI':'http://identity.invalid/jwks',
        'NEXTORG_ISSUER_URI':'http://identity.invalid/realms/synthetic',
        'NEXTORG_JWKS_URI':'http://identity.invalid/jwks',
        'INSTITUTION_ID':'bffb3544-1500-49ab-9e11-c3b4c5271736',
        'NEXTORG_INSTITUTION_ID':'bffb3544-1500-49ab-9e11-c3b4c5271736',
        'NEXTORG_CATALOG_PATH':'/tmp/catalog.json',
        'NEXTAI_REGISTRY_PATH':'/data/registry.json',
        'ND_REAL_DELIVERY_ENABLED':'false','ND_EXECUTE_GENERATED_TESTS':'false',
        'NEXTCONTRIBUTION_LEDGER_WORKER_ENABLED':'false',
        'NEXTLOG_IDENTITY_SERVER_URL':'http://identity.invalid',
    }
    args = ['create','--name',container,'--network',PREFIX]
    for key, value in env.items(): args += ['-e', key+'='+value]
    args += ['nextroadmap-check/'+name+':java25']
    docker(*args)
    if name == 'nextorg':
        docker('cp',str(ROOT/'nextorg/backend/src/test/resources/catalog-test.json'),container+':/tmp/catalog.json')
    docker('start',container)
    try:
        for _ in range(90):
            result = docker('exec',container,'curl','-fsS',f'http://127.0.0.1:{port}/actuator/health',check=False)
            if result.returncode == 0 and json.loads(result.stdout).get('status') == 'UP':
                version = docker('exec',container,'java','-version').stderr.splitlines()[0]
                return {'module':name,'health':'UP','java':version,'database':'18.7' if name!='nextai' else None}
            if docker('inspect','--format','{{.State.Running}}',container).stdout.strip() != 'true': break
            time.sleep(1)
        logs = docker('logs','--tail','100',container,check=False)
        (ROOT/(name+'-smoke.log')).write_text(logs.stdout+logs.stderr)
        raise RuntimeError(name+' failed health check; see local smoke log')
    finally:
        docker('rm','-f',container,check=False)

try:
    docker('network','create','--internal',PREFIX)
    docker('run','-d','--name',PREFIX+'-db','--network',PREFIX,'--tmpfs','/var/lib/postgresql',
           '-e','POSTGRES_USER=test','-e','POSTGRES_PASSWORD='+PASSWORD,PG)
    for _ in range(60):
        if docker('exec',PREFIX+'-db','pg_isready','-U','test',check=False).returncode == 0: break
        time.sleep(1)
    else: raise RuntimeError('Synthetic PostgreSQL failed readiness')
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(lambda item:check_module(*item),MODULES.items()))
    (ROOT/'smoke-results.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2),flush=True)
finally:
    for name in MODULES: docker('rm','-f',PREFIX+'-'+name,check=False)
    docker('rm','-f',PREFIX+'-db',check=False)
    docker('network','rm',PREFIX,check=False)
