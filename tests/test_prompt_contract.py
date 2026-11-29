from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROMPTS = ROOT / 'prompts'


class PromptContractTests(unittest.TestCase):
    def test_prompts_use_runtime_paths_only(self):
        for path in PROMPTS.rglob('*.md'):
            text = path.read_text(encoding='utf-8')
            self.assertNotIn('/u01/zhengyawen/pipline', text, path)
            self.assertNotIn('stage1-datacard&downlond', text, path)
            self.assertNotIn('stage2-TasksConstruction&Verify', text, path)
            self.assertNotIn('stage3-TasksRun&Verify', text, path)

    def test_stage2_compatibility_tools_are_named_stably(self):
        text = (PROMPTS / 'stage2/01_construct.md').read_text(encoding='utf-8')
        for name in ('paths.json', 'pipeline_tools/authoring_package.py',
                     'pipeline_tools/preflight.py', 'pipeline_tools/scoring_smoke.py'):
            self.assertIn(name, text)

    def test_solver_guidance_asset_mapping_matches_current_prompts(self):
        import hashlib
        import json
        assets = ROOT / 'src/pipeline/_implementation/stage3-TasksRun&Verify/assets'
        control = ROOT / 'src/pipeline/_implementation/stage3-TasksRun&Verify/prompt/03_solver_instruction.md'
        binding = json.loads((assets / 'solver_guidance.mapping.json').read_text(encoding='utf-8'))
        self.assertEqual(binding['control_sha256'], hashlib.sha256(control.read_bytes()).hexdigest())
        self.assertEqual(binding['execution_sha256'], hashlib.sha256((assets / 'solver_guidance.en.md').read_bytes()).hexdigest())

    def test_project_guidance_binding_used_by_default_cli_matches(self):
        import hashlib
        import json
        assets = ROOT / 'src/pipeline/_implementation/stage3-TasksRun&Verify/assets'
        public = PROMPTS / 'stage3'
        binding = json.loads((public / 'solver_guidance.mapping.json').read_text())
        self.assertEqual(binding['control_sha256'], hashlib.sha256((public / '03_solver_instruction.md').read_bytes()).hexdigest())
        self.assertEqual(binding['execution_sha256'], hashlib.sha256((public / 'solver_guidance.en.md').read_bytes()).hexdigest())
        for name in ('solver_guidance.en.md', 'solver_guidance.mapping.json'):
            self.assertEqual((public / name).read_bytes(), (assets / name).read_bytes())

    def test_solver_prompt_keeps_container_boundary(self):
        text = (PROMPTS / 'stage3/03_solver_instruction.md').read_text(encoding='utf-8')
        self.assertIn('/task/problem/', text)
        self.assertIn('/workspace/', text)
        self.assertIn('assets/solver_guidance.mapping.json', text)


if __name__ == '__main__':
    unittest.main()
