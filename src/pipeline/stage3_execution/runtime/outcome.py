"""Read Harbor's trial outcome separately from the CLI process exit code."""
import json
from pathlib import Path


def trial_outcome(trial: Path) -> dict:
    result = json.loads((Path(trial) / 'result.json').read_text())
    exception = result.get('exception_info')
    if exception:
        message = exception.get('exception_message', '')
        result = {'execution_status': 'failed',
                  'failure': exception.get('exception_type', 'HarborTrialError')}
        if 'non-overlapping IPv4 address pool' in message:
            result.update(failure='docker_network_pool_exhausted', failure_attribution='infrastructure_fail')
        elif result['failure'] == 'RuntimeError' and 'Docker compose command failed' in message:
            result['failure_attribution'] = 'infrastructure_fail'
        return result
    if not result.get('finished_at'):
        return {'execution_status': 'failed', 'failure': 'HarborTrialIncomplete'}
    return {'execution_status': 'completed'}


def job_outcome(job: Path) -> dict:
    """Inspect exactly one completed Harbor trial before requiring score export."""
    files = list(Path(job).glob('*/result.json'))
    if len(files) != 1:
        return {'execution_status': 'failed', 'failure': 'HarborTrialMissingOrAmbiguous'}
    return trial_outcome(files[0].parent)
