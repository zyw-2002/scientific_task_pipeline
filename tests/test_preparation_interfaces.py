import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from pipeline._legacy_loader import STAGE2_ROOT, load_file
from pipeline.stage2_construction.contracts.resource_contract import recipe_argument_errors, preparation_timeout
from pipeline.stage3_execution.runtime.outcome import job_outcome
from pipeline.stage3_execution.runtime import docker_resources


class PreparationInterfacesTests(unittest.TestCase):
    def test_local_argparse_is_checked_without_importing_scientific_dependencies(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            script = root / 'prepare.py'
            code = 'import absent_scientific_library\nimport argparse\np=argparse.ArgumentParser(description="Test description")\np.add_argument("--output")\np.parse_args()\n'
            script.write_text(code)
            cmd = ['python', '{package}/prepare.py', '--output', '{output}', '--data-dir', '/task/problem/data']
            self.assertIn('unsupported argument --data-dir', recipe_argument_errors(root, cmd)[0])
            self.assertEqual(recipe_argument_errors(root, cmd[:4]), [])
            script.write_text(code.replace('parse_args()', 'parse_known_args()'))
            self.assertEqual(recipe_argument_errors(root, cmd), [])
            script.write_text(code.replace('p.parse_args()', 'register_options(p)\np.parse_args()'))
            self.assertEqual(recipe_argument_errors(root, cmd), [])

    def test_acquisition_and_outer_timeout_cover_large_resources(self):
        self.assertEqual(preparation_timeout({'timeout_sec': 600}, 'command'), 7200)
        self.assertEqual(preparation_timeout({'timeout_sec': 600}, 'validate'), 600)
        self.assertEqual(preparation_timeout({'timeout_sec': 14400}, 'command'), 14400)

    def test_job_network_failure_is_seen_even_without_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            job = Path(tmp); trial = job/'trial'; trial.mkdir()
            (trial/'result.json').write_text(json.dumps({'finished_at': 'now', 'exception_info': {
                'exception_type': 'RuntimeError', 'exception_message': 'could not find an available, non-overlapping IPv4 address pool'}}))
            result = job_outcome(job)
            self.assertEqual(result['execution_status'], 'failed')
            self.assertEqual(result['failure_attribution'], 'infrastructure_fail')
            self.assertEqual(result['failure'], 'docker_network_pool_exhausted')

    def test_network_cleanup_requires_ownership_empty_endpoints_and_finished_run(self):
        import os
        from datetime import datetime, timezone
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp); environment = run/'input/effective/task/environment'; environment.mkdir(parents=True)
            (run/'03_solver').mkdir()
            marker = run/'03_solver/network-cleanup-ready.json'
            marker.write_text(json.dumps({'scope': docker_resources.SCOPE, 'finished_at': datetime.now(timezone.utc).isoformat()}))
            item = {'Labels': {docker_resources.OWNER_LABEL: str(os.getuid()), docker_resources.SCOPE_LABEL: docker_resources.SCOPE,
                              'com.docker.compose.project.working_dir': str(environment)}, 'Containers': {}}
            with patch.object(docker_resources.subprocess, 'check_output', side_effect=lambda args, **kw: 'net1\n' if 'ls' in args else json.dumps([item])), patch.object(docker_resources.subprocess, 'run') as remove:
                remove.return_value.returncode = 0
                self.assertEqual(docker_resources.inspect_resources(cleanup=True, minimum_age_sec=0)['removed'], ['net1'])
                item['Containers'] = {'running': {}}
                self.assertEqual(docker_resources.inspect_resources(cleanup=True, minimum_age_sec=0)['removed'], [])
                item['Containers'] = {}; marker.unlink()
                self.assertEqual(docker_resources.inspect_resources(cleanup=True, minimum_age_sec=0)['removed'], [])
                self.assertEqual(remove.call_count, 1)
