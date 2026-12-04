"""Conservative cleanup of pipeline-owned, idle Compose networks only."""
import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

OWNER_LABEL = 'scientific_task_pipeline.owner_uid'
SCOPE_LABEL = 'scientific_task_pipeline.scope'
SCOPE = 'scientific-task-pipeline-v1'


def inspect_resources(*, docker='docker', cleanup=False, minimum_age_sec=3600):
    report = {'removed': [], 'errors': [], 'inspected': 0}
    try:
        ids = subprocess.check_output([docker, 'network', 'ls', '-q', '--filter',
            'label=' + SCOPE_LABEL + '=' + SCOPE, '--filter',
            'label=' + OWNER_LABEL + '=' + str(os.getuid())], text=True, timeout=30).split()
        for identifier in ids:
            rows = json.loads(subprocess.check_output([docker, 'network', 'inspect', identifier], text=True, timeout=30))
            item = rows[0]; report['inspected'] += 1
            labels = item.get('Labels') or {}
            if (labels.get(OWNER_LABEL) != str(os.getuid()) or labels.get(SCOPE_LABEL) != SCOPE
                    or item.get('Containers') or item.get('Ingress') or item.get('ConfigOnly')): continue
            directory = labels.get('com.docker.compose.project.working_dir')
            if not directory: continue
            # Never race a live or about-to-start run. The writer creates this
            # marker only after Harbor has returned and evidence was handled.
            marker = Path(directory).parent.parent.parent.parent / '03_solver/network-cleanup-ready.json'
            # working_dir is <run>/input/effective/task/environment.
            if Path(directory).name != 'environment': continue
            try:
                value = json.loads(marker.read_text())
                finished = datetime.fromisoformat(value['finished_at'])
                if value.get('scope') != SCOPE or finished.tzinfo is None: continue
            except (OSError, ValueError, KeyError, TypeError): continue
            if (datetime.now(timezone.utc) - finished).total_seconds() < minimum_age_sec: continue
            if cleanup:
                # Docker itself refuses deletion if an endpoint attached since
                # inspect. No forced disconnect, container, volume or image rm.
                result = subprocess.run([docker, 'network', 'rm', identifier], capture_output=True, text=True, timeout=30)
                if result.returncode == 0: report['removed'].append(identifier)
                else: report['errors'].append(result.stderr.strip())
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        report['errors'].append(str(exc))
    return report
