import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOCS = '.agent-workflows'
CLAUDE = '.claude/skills'
AGENTS = '.agents/skills'


CORE = {
    'debug-problem', 'edit-prose', 'gather-requirements', 'implement-spec',
    'respond-to-review', 'review-documentation', 'review-pr', 'review-skill',
    'review-spec', 'write-documentation', 'write-skill', 'write-spec', 'write-tests',
}
REVIEW = 'game-design-review'
GAME = '[skills]\ngroups = ["game-development"]\n'


def snapshot(root):
    return {str(p.relative_to(root)): os.readlink(p) if p.is_symlink() else
            p.read_bytes() if p.is_file() else None for p in root.rglob('*')}


class Installation(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.src = self.base / 'repo'
        self.project = self.base / 'my project'
        self.project.mkdir()
        shutil.copytree(ROOT, self.src, ignore=shutil.ignore_patterns('.git', '.codex', '__pycache__'))
        self.git('init', '-q')
        self.tag('first')

    @property
    def config(self):
        return self.project / 'agent-workflows.toml'

    def git(self, *args):
        subprocess.run(['git', '-c', 'user.name=test', '-c', 'user.email=test@example.invalid',
                        *args], cwd=self.src, check=True)

    def tag(self, name):
        self.git('add', '.')
        self.git('commit', '-qm', name)
        self.git('tag', name)

    def install(self, tag='first', mode='link', failure=False, **env):
        result = subprocess.run(['sh', str(ROOT / 'install.sh'), tag, str(self.project),
                                 *(['--copy'] if mode == 'copy' else [])],
                                env=dict(os.environ, AGENT_WORKFLOWS_REPO=str(self.src), **env),
                                capture_output=True, text=True)
        self.assertEqual(bool(result.returncode), failure, result.stderr)
        return result.stderr

    def test_python_minimum(self):
        (self.base / 'sitecustomize.py').write_text("""
import sys
sys.version_info = (3, 10, 0, 'final', 0)
sys.modules['tomllib'] = None
""")
        for configured in (False, True):
            if configured:
                self.config.write_text(GAME)
            before = snapshot(self.project)
            self.assertIn('Python 3.11', self.install(failure=True, PYTHONPATH=str(self.base)))
            self.assertEqual(snapshot(self.project), before)

    def assert_selection(self, expected):
        for view, manifest in ((CLAUDE, 'SKILLS'), (AGENTS, 'AGENTS_SKILLS')):
            entries = (self.project / DOCS / manifest).read_text().splitlines()
            self.assertEqual(entries, sorted(expected))
            for name in expected:
                self.assertTrue((self.project / view / name / 'SKILL.md').is_file())
            if REVIEW not in expected:
                self.assertFalse(os.path.lexists(self.project / view / REVIEW))

    def test_group_selection(self):
        for selection in (GAME, 'skills.groups = ["game-development", "game-development"]'):
            self.config.write_text(selection)
            self.check_install(CORE | {REVIEW})
            self.assertEqual(self.config.read_text(), selection)

    def test_remove_group(self):
        self.legacy()
        self.install()
        self.assert_selection(CORE)
        for remove_file in (False, True):
            self.config.write_text(GAME)
            self.install()
            self.assert_selection(CORE | {REVIEW})
            if remove_file:
                self.config.unlink()
            else:
                self.config.write_text('skills.groups = []')
            self.install()
            self.assert_selection(CORE)
            for view in (CLAUDE, AGENTS):
                self.assertEqual((self.project / view / 'personal').read_text(), 'mine')

    def test_movable_offline_and_idempotent(self):
        self.check_install(CORE)
        self.config.write_text('skills.groups = []')
        self.check_install(CORE)

    def check_install(self, expected):
        for mode in ('link', 'copy', 'link'):
            self.install(mode=mode)
            before = snapshot(self.project)
            self.install(mode=mode)
            self.assertEqual(before, snapshot(self.project))
            self.project = self.project.rename(self.base / (self.project.name + 'x'))
            root = self.project
            self.assert_selection(expected)
            for name in expected:
                skill = ROOT / 'skills' / name
                for location in (CLAUDE, AGENTS):
                    installed = root / location / skill.name
                    self.assertTrue(installed.is_dir(), installed)
                    self.assertEqual(installed.is_symlink(), location == AGENTS and mode == 'link')
                    self.assertEqual(snapshot(skill), snapshot(installed))
            for page in (root / DOCS).rglob('*.md'):
                origin = root if page.parent.name == 'templates' else page.parent
                for link in re.findall(r'\]\(([^)#]+)', page.read_text(encoding='utf-8')):
                    if '://' not in link:
                        self.assertTrue((origin / link).exists(), (page, link))

    def test_install_with_ascii_locale(self):
        marker = '“Résumé”'
        with (self.src / 'README.md').open('a', encoding='utf-8') as guide:
            guide.write(marker)
        self.tag('unicode')
        for mode in ('link', 'copy'):
            with self.subTest(mode=mode):
                self.install('unicode', mode=mode, LC_ALL='C', PYTHONUTF8='0', PYTHONCOERCECLOCALE='0')
                guide = self.project / DOCS / 'README.md'
                self.assertIn(marker, guide.read_text(encoding='utf-8'))

    def legacy(self):
        docs = self.project / DOCS
        docs.mkdir()
        (docs / 'VERSION').write_text('legacy\n')
        (docs / 'SKILLS').write_text('debug-problem\nretired\n')
        existing = self.project / CLAUDE / 'debug-problem'
        existing.mkdir(parents=True)
        (existing / 'SKILL.md').write_text('previous version')
        (self.project / CLAUDE / 'retired').mkdir(parents=True)
        for path in (CLAUDE, AGENTS):
            (self.project / path).mkdir(parents=True, exist_ok=True)
            (self.project / path / 'personal').write_text('mine')

    def test_upgrade_retire_and_preserve(self):
        self.legacy()
        self.install()
        self.assertFalse((self.project / CLAUDE / 'retired').exists())
        outside = self.base / 'outside'
        outside.mkdir()
        (outside / 'keep').write_text('mine')
        alias = self.project / AGENTS / 'write-tests'
        alias.unlink()
        alias.symlink_to(outside)
        self.install(mode='copy')
        self.assertEqual((outside / 'keep').read_text(), 'mine')
        extra = self.src / 'skills' / 'temporary'
        extra.mkdir()
        (extra / 'SKILL.md').write_text('---\nname: temporary\ndescription: test\n---\n# Test\n')
        self.tag('added')
        self.install('added')
        self.install()
        for path in (CLAUDE, AGENTS):
            self.assertFalse(os.path.lexists(self.project / path / 'temporary'))
            self.assertEqual((self.project / path / 'personal').read_text(), 'mine')

    def test_invalid_config_preserves_destination(self):
        diagnostics = {
            'skills.groups = [["game-development"]]': 'array of strings',
            'skills.groups = ["unknown"]': 'Available groups: game-development',
        }
        for upgrade in (False, True):
            if upgrade:
                self.config.write_text(GAME)
                self.install()
            for invalid in ('[', '', '[skills]', 'skills.groups = "game-development"',
                            'skills.groups = [1]', *diagnostics,
                            'skills.groups = ["../write-tests"]', GAME + 'typo = true',
                            'typo = true\n' + GAME, 'dangling', 'directory'):
                with self.subTest(upgrade=upgrade, invalid=invalid):
                    self.config.unlink(missing_ok=True)
                    if invalid == 'dangling':
                        self.config.symlink_to('missing')
                    elif invalid == 'directory':
                        self.config.mkdir()
                    else:
                        self.config.write_text(invalid)
                    before = snapshot(self.project)
                    error = self.install(failure=True)
                    self.assertIn(self.config.name, error)
                    if invalid in diagnostics:
                        self.assertIn(diagnostics[invalid], error)
                    self.assertEqual(snapshot(self.project), before)
            self.config.rmdir()

    def test_unreadable_config(self):
        for upgrade in (False, True):
            self.config.write_text(GAME)
            if upgrade:
                self.install()
            before = snapshot(self.project)
            self.config.chmod(0)
            try:
                if os.access(self.config, os.R_OK):
                    self.skipTest('Installer user can read mode 000 files')
                self.assertIn(self.config.name, self.install(failure=True))
            finally:
                self.config.chmod(0o600)
            self.assertEqual(snapshot(self.project), before)

    def test_optional_collision(self):
        self.install()
        self.config.write_text(GAME)
        for view in (AGENTS, CLAUDE):
            conflict = self.project / view / REVIEW
            conflict.mkdir()
            before = snapshot(self.project)
            self.assertIn(str(conflict), self.install(failure=True))
            self.assertEqual(snapshot(self.project), before)
            conflict.rmdir()

    def test_unmanaged_collision(self):
        self.legacy()
        for path in (AGENTS, CLAUDE):
            conflict = self.project / path / 'write-tests'
            conflict.symlink_to('missing')
            before = snapshot(self.project)
            self.assertIn(str(conflict), self.install(failure=True))
            self.assertEqual(before, snapshot(self.project))
            conflict.unlink()

    def test_preflight_and_rollback(self):
        # Inject one OS error in the installer process, without production fault switches.
        (self.base / 'sitecustomize.py').write_text("""
import os, shutil
case = os.environ['FAIL']
op = 'replace' if case == 'docs' else case
module = shutil if op == 'copytree' else os
original = getattr(module, op)
calls = 0
def fail(*args, **kwargs):
    global calls
    calls += 1
    if case == 'docs':
        # Fail after the old guide tree and both skill views have moved.
        hit = args[0].name == '.agent-workflows' and args[0].parent.name == 'new'
    else:
        hit = calls == {'symlink': 1, 'replace': 2, 'copytree': 4}[op]
    if hit:
        raise OSError('injected ' + case)
    return original(*args, **kwargs)
setattr(module, op, fail)
""")
        for legacy in (False, True):
            for op in ('symlink', 'copytree', 'replace', 'docs'):
                for mode in ('copy', 'link'):
                    shutil.rmtree(self.project)
                    self.project.mkdir()
                    if op == 'docs' and mode == 'copy':
                        self.config.write_text(GAME)
                    if legacy:
                        self.legacy()
                    before = snapshot(self.project)
                    msg = self.install(failure=True, PYTHONPATH=str(self.base), FAIL=op)
                    self.assertIn('--copy' if op == 'symlink' else 'injected', msg)
                    self.assertEqual(before, snapshot(self.project))
                    self.install(mode=mode)

    def test_invalid_package(self):
        skill = self.src / 'skills/write-tests/SKILL.md'
        original = skill.read_text(encoding='utf-8')
        for tag, content in [('wrong', original.replace('name: write-tests', 'name: wrong')),
                             ('colon', re.sub('description:.*', 'description: read spec: draft', original)),
                             ('empty', re.sub('description:.*', 'description: ""', original)),
                             ('blank', re.sub('description:.*', 'description: ', original)),
                             ('broken', original + '\n[missing](references/gone.md)')]:
            skill.write_text(content, encoding='utf-8')
            self.tag(tag)
            self.install(tag, failure=True)
            self.assertEqual(snapshot(self.project), {})
