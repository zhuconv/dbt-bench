#!/usr/bin/env python3
"""Deploy a task for a backend: set its image, and on Docker turn its network off.

    deploy_task.py --backend docker|apptainer --tree TASK --dest DIR --index IMAGES.json [--index ...]
        [--record PATH] [--network no-network|keep]

Each shipped task names its environment in environment/next-v2-image.json (env_id and family), and its task.toml
says `docker_image = "<env_id>"`. This tool copies TASK to DEST, which must not exist, and changes only task.toml's
[environment] table:
- `docker_image` becomes the image of that env_id for the backend, from the images index (--index, repeatable; the
  env_id must have an entry for the backend's architecture in exactly one of them):
  - docker (x86_64): the entry's `ref`, after checking that Docker's image id for that ref is the entry's `image_id`
    (the config digest, which Docker's classic image store reports as the id) or, where the entry gives one, its
    `registry_digest` (the manifest digest, which the containerd image store reports as the id). The record says
    which one matched;
  - apptainer (aarch64): the entry's `path`, a .sif file that Harbor's singularity backend runs as it is. A relative
    path is read from the index file's folder. The file's sha256 is checked when the entry records one.
- docker only, with --network no-network (the default there): `network_mode = "no-network"`. Harbor's docker backend
  then starts its egress-control sidecar and runs the task's container in that sidecar's network namespace, with an
  empty allowlist. This task.toml setting is what turns egress control on; a Harbor job config has no network
  setting. An agent's own inference host is added for the agent phase when Harbor can determine it, and a job can
  allow more hosts (`extra_allowed_hosts`). An explicit network_mode overrides the deprecated `allow_internet`.
  --network keep leaves the task's policy as it is (Harbor's default, public). Apptainer allows only keep: Harbor
  0.25's singularity backend can't turn the network off, so run it on hosts without internet access where that
  matters. No task step needs the network.
An images index is a JSON object: env_id -> {"family": ...,
"x86_64": {"ref": ..., "image_id": ..., "registry_digest": ... (optional)},
"aarch64": {"path": ..., "sha256": ...}}. Both task.toml texts are parsed (tomllib), and they may differ only in
environment.docker_image and, with no-network, environment.network_mode. The record of the change goes to --record,
default DEST + '.deployment.json' beside the copy, so the copy differs from TASK in task.toml alone.
Python 3.11 or later, standard library only (3.11 brought tomllib). Docker needs the `docker` command.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

if sys.version_info < (3, 11):
    raise SystemExit('needs Python 3.11+ (tomllib)')
import tomllib  # noqa: E402

ARCH = {'docker': 'x86_64', 'apptainer': 'aarch64'}


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def set_image(text, image):
    """Replace or add [environment] docker_image; refuse any other change."""
    before = tomllib.loads(text)
    assignment = 'docker_image = ' + json.dumps(image) + '\n'
    section = re.search(r'(?m)^\[environment\][ \t]*(?:#.*)?$', text)
    if section:
        start = text.find('\n', section.end())
        start = len(text) if start == -1 else start + 1
        following = re.search(r'(?m)^\[', text[start:])
        end = start + following.start() if following else len(text)
        body = text[start:end]
        if 'docker_image' in before.get('environment', {}):
            body, n = re.subn(r'(?m)^docker_image\s*=.*(?:\n|$)', assignment, body)
            if n != 1:
                raise SystemExit('cannot safely replace the docker_image line')
        else:
            body = assignment + body
        new = text[:start] + body + text[end:]
    else:
        new = text.rstrip('\n') + '\n\n[environment]\n' + assignment
    expected = json.loads(json.dumps(before))
    expected.setdefault('environment', {})['docker_image'] = image
    if tomllib.loads(new) != expected:
        raise SystemExit('the edit would change another task setting')
    return new, before.get('environment', {}).get('docker_image')


def set_network(text, mode):
    """Add `network_mode = "<mode>"` right after [environment]'s docker_image line; refuse any other change."""
    before = tomllib.loads(text)
    if 'network_mode' in before.get('environment', {}):
        raise SystemExit('task.toml already sets environment.network_mode')
    new, n = re.subn(r'(?m)^(docker_image = .*\n)', lambda m: m.group(1) + f'network_mode = {json.dumps(mode)}\n', text, count=1)
    expected = json.loads(json.dumps(before))
    expected['environment']['network_mode'] = mode
    if n != 1 or tomllib.loads(new) != expected:
        raise SystemExit('the network_mode edit would change another task setting')
    return new


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--backend', required=True, choices=sorted(ARCH))
    ap.add_argument('--tree', required=True)
    ap.add_argument('--dest', required=True)
    ap.add_argument('--index', action='append', required=True, help='an images index (repeatable)')
    ap.add_argument('--record')
    ap.add_argument('--network', choices=('no-network', 'keep'))
    a = ap.parse_args()
    network = a.network or ('no-network' if a.backend == 'docker' else 'keep')
    if a.backend == 'apptainer' and network != 'keep':
        raise SystemExit("apptainer: Harbor 0.25's singularity backend can't turn the network off; run on hosts "
                         'without internet access (--network keep)')
    tree, dest = Path(a.tree).resolve(), Path(a.dest).resolve()
    record = Path(a.record) if a.record else dest.with_name(dest.name + '.deployment.json')
    if dest.exists() or record.exists():
        raise SystemExit(f'{dest} or {record} exists')
    img = json.loads((tree / 'environment/next-v2-image.json').read_text())
    env_id, arch = img['env_id'], ARCH[a.backend]
    found = []
    for ip in [Path(p).resolve() for p in a.index]:
        e = json.loads(ip.read_text()).get(env_id)
        if e and e.get(arch):
            found.append((ip, e))
    if len(found) != 1:
        raise SystemExit(f'{env_id}: {len(found)} index entries for {arch}')
    ip, e = found[0]
    if e.get('family') != img['family']:
        raise SystemExit(f'{env_id}: family {e.get("family")} in the index, {img["family"]} in the tree')
    x = e[arch]
    if a.backend == 'docker':
        image = x['ref']
        p = subprocess.run(['docker', 'image', 'inspect', '--format', '{{.Id}}', image], capture_output=True, text=True)
        got = p.stdout.strip() if p.returncode == 0 else None
        ids = {'image_id': x['image_id']}
        if x.get('registry_digest'):
            ids['registry_digest'] = x['registry_digest']
        matched = next((k for k, v in ids.items() if got == v), None)
        if matched is None:
            raise SystemExit(f'{image}: docker image id {got}, index {x["image_id"]}'
                             + (f' or registry digest {ids["registry_digest"]}' if 'registry_digest' in ids else ''))
        identity = {'ref': image, **ids, 'matched': matched}
    else:
        image = str((ip.parent / x['path']).resolve()) if not Path(x['path']).is_absolute() else x['path']
        if not image.endswith('.sif') or not Path(image).is_file():
            raise SystemExit(f'{image}: not a .sif file')
        identity = {'path': image, 'sha256_index': x.get('sha256')}
        if x.get('sha256'):
            got = sha(image)
            if got != x['sha256']:
                raise SystemExit(f'{image}: sha256 {got}, index {x["sha256"]}')
            identity['sha256'] = got
    text = (tree / 'task.toml').read_text()
    new, old = set_image(text, image)
    if old != env_id:
        raise SystemExit(f'{tree}: task.toml docker_image is {old!r}, not the env_id {env_id!r}')
    if network != 'keep':
        new = set_network(new, network)
    tmp = dest.with_name(dest.name + '.part')
    if tmp.exists():
        raise SystemExit(f'{tmp} exists')
    shutil.copytree(tree, tmp, symlinks=True)
    (tmp / 'task.toml').write_text(new)
    tmp.rename(dest)
    rec = {'adaptation': {'type': 'environment', 'changed_file': 'task.toml', 'changed_key': 'environment.docker_image',
                          'before': env_id, 'after': image,
                          'before_sha256': sha(tree / 'task.toml'), 'after_sha256': sha(dest / 'task.toml')},
           'network': {'changed_key': 'environment.network_mode', 'before': None, 'after': network}
           if network != 'keep' else {'kept': tomllib.loads(text).get('environment', {}).get('network_mode', 'public (default)')},
           'backend': a.backend, 'architecture': arch, 'env_id': env_id, 'family': img['family'],
           'image': identity, 'index': {'path': str(ip), 'sha256': sha(ip)},
           'source_tree': str(tree), 'dest': str(dest), 'tool': {'name': 'tools/deploy_task.py', 'sha256': sha(__file__)}}
    part = record.with_name(record.name + '.part')
    part.write_text(json.dumps(rec, indent=1, sort_keys=True) + '\n')
    part.rename(record)
    print(json.dumps({'dest': str(dest), 'image': image, 'network': network, 'record': str(record)}))


if __name__ == '__main__':
    main()
