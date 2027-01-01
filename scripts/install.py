"""Install the checked-out tag. The shell entry point owns the clone."""
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile

if sys.version_info < (3, 11):
    sys.exit("Install failed: Python 3.11 or newer is required")

SOURCE = Path(__file__).resolve().parents[1]
DOCS = Path('.agent-workflows')
CLAUDE = Path('.claude/skills')
AGENTS = Path('.agents/skills')
MANIFESTS = {CLAUDE: 'SKILLS', AGENTS: 'AGENTS_SKILLS'}

OPTIONAL_GROUPS = {'game-development': {'game-design-review'}}


def read_groups(path):
    import tomllib

    # A broken symlink must not silently deselect installed groups.
    try:
        path.lstat()
    except FileNotFoundError:
        return []
    if not path.is_file():
        raise ValueError(f'{path}: expected a readable file')
    try:
        with path.open('rb') as stream:
            config = tomllib.load(stream)
    except ValueError as error:
        raise ValueError(f'{path}: {error}') from error

    skills = config.get('skills')
    if (set(config) != {'skills'} or not isinstance(skills, dict)
            or set(skills) != {'groups'}):
        raise ValueError(f'{path}: expected only the skills.groups setting')
    groups = skills['groups']
    if not isinstance(groups, list) or not all(isinstance(g, str) for g in groups):
        raise ValueError(f'{path}: skills.groups must be an array of strings')
    for group in groups:
        if group not in OPTIONAL_GROUPS:
            raise ValueError(f'{path}: unknown skill group {group!r}. '
                             f'Available groups: {", ".join(sorted(OPTIONAL_GROUPS))}')
    return groups


def selected_skills(dest):
    available = {p.name for p in (SOURCE / 'skills').iterdir() if p.is_dir()}
    selected = available.difference(*OPTIONAL_GROUPS.values())
    for group in read_groups(dest / 'agent-workflows.toml'):
        selected.update(OPTIONAL_GROUPS[group])
    return sorted(selected)


def stage(root, names, copy):
    docs = root / DOCS
    docs.mkdir()
    for name in ('README.md', 'CHANGELOG.md', 'principles.md'):
        shutil.copyfile(SOURCE / name, docs / name)
    for name in ('roles', 'stacks', 'templates', 'workflows'):
        shutil.copytree(SOURCE / name, docs / name)
    for page in docs.rglob('*.md'):
        if page.parent == docs / "templates":
            continue
        prefix = Path(os.path.relpath(root / CLAUDE, page.parent)).as_posix()
        content = re.sub(r'\]\((?:\.\./)*skills/', f']({prefix}/', page.read_text(encoding='utf-8'))
        if page == docs / 'README.md':
            content = re.sub(r'\[([^]]+)\]\(install\.sh\)', r'\1', content)
        page.write_text(content, encoding='utf-8')

    for path, manifest in MANIFESTS.items():
        (root / path).mkdir(parents=True)
        (docs / manifest).write_text(''.join(name + '\n' for name in names), encoding='utf-8')
    for name in names:
        shutil.copytree(SOURCE / 'skills' / name, root / CLAUDE / name)
        target = root / AGENTS / name
        if copy:
            shutil.copytree(root / CLAUDE / name, target)
        else:
            target.symlink_to(os.path.relpath(root / CLAUDE / name, target.parent), target_is_directory=True)


def validate(root, names):
    for name in names:
        page = root / CLAUDE / name / 'SKILL.md'
        header, sep, body = page.read_text(encoding='utf-8').partition('\n---\n')
        description = re.search(r'^description:[ \t]*(.*)$', header, re.M)
        value = description.group(1).strip() if description else ''
        if value.startswith(("'", '"')):
            if len(value) < 2 or not value.endswith(value[0]):
                raise ValueError(f'Unclosed description quote in {page}')
            value = value[1:-1].strip()
        elif ': ' in value or value.startswith('#'):
            raise ValueError(f'Quote YAML punctuation in {page}')
        if (not header.startswith('---\n') or not sep or not body.strip()
                or f'name: {name}' not in header.splitlines()
                or not value):
            raise ValueError(f'Invalid skill metadata or empty body: {page}')
    for page in root.rglob('*.md'):
        if page.parent == root / DOCS / 'templates':
            continue  # Consumers place templates in the project, checked separately.
        for link in re.findall(r'\]\(([^)#]+)', page.read_text(encoding='utf-8')):
            if '://' in link or link.startswith('mailto:'):
                continue
            target = (page.parent / link).resolve()
            boundary = root / CLAUDE if root / CLAUDE in page.parents else root
            if (boundary not in target.parents and target != boundary) or not target.exists():
                raise ValueError(f'Broken local link in {page}: {link}')


def plan(dest, names):
    paths = []
    for path, manifest in MANIFESTS.items():
        directory = dest / path
        record = dest / DOCS / manifest
        for parent in (dest / DOCS, directory.parent, directory):
            if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                raise ValueError(f'Expected a real directory: {parent}')
        if record.is_symlink():
            raise ValueError(f'Unexpected manifest link: {record}')
        previous = set(record.read_text(encoding='utf-8').splitlines()) if record.exists() else set()
        for name in sorted(previous.union(names)):
            if not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', name):
                raise ValueError(f'Invalid skill name: {name!r}')
            entry = path / name
            if name not in previous and os.path.lexists(dest / entry):
                raise ValueError(f'Unmanaged skill already exists: {dest / entry}')
            paths.append(entry)
    return paths + [DOCS]


def publish(dest, paths, new, backup):
    # Journal successful renames only. Reverse order restores the original
    # entry after moving its replacement back to staging, even for links.
    moves = []
    created = []

    def move(source, target):
        os.replace(source, target)
        moves.append((target, source))

    try:
        for path in paths:
            target = dest / path
            if os.path.lexists(target):
                (backup / path).parent.mkdir(parents=True, exist_ok=True)
                move(target, backup / path)
            if os.path.lexists(new / path):
                for directory in (target.parent.parent, target.parent):
                    if not directory.exists():
                        directory.mkdir()
                        created.append(directory)
                move(new / path, target)
    except BaseException:
        for source, target in reversed(moves):
            os.replace(source, target)
        for directory in reversed(created):
            directory.rmdir()
        raise


def install(dest, tag, copy):
    names = selected_skills(dest)
    if not names:
        raise ValueError('Empty skill set')
    paths = plan(dest, names)
    dest.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(dir=dest, prefix='.workflow-install-'))
    new, backup = work / 'new', work / 'old'
    try:
        new.mkdir()
        if not copy:
            probe = work / 'probe'
            try:
                probe.symlink_to('new', target_is_directory=True)
                if not probe.is_dir():
                    raise OSError('Cannot follow directory link')
                probe.unlink()
            except OSError as error:
                raise ValueError(f'Link probe failed ({error}). Retry with --copy') from error
        stage(new, names, copy)
        (new / DOCS / 'VERSION').write_text(tag + '\n', encoding='utf-8')
        validate(new, names)
        publish(dest, paths, new, backup)
    except BaseException:
        if backup.exists() and any(backup.iterdir()):
            # Never discard an original if rollback itself hit another OS error.
            if any(os.path.lexists(backup / path) for path in paths):
                print(f'Recovery files retained at {work}', file=sys.stderr)
                raise
        shutil.rmtree(work)
        raise
    # Once published, cleanup trouble must not masquerade as a failed upgrade.
    try:
        shutil.rmtree(work)
    except OSError as error:
        print(f'Installed, but could not remove {work}: {error}', file=sys.stderr)


if __name__ == '__main__':
    try:
        install(Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3] == '--copy')
    except (OSError, ValueError) as error:
        sys.exit(f'Install failed: {error}')
    print(f'Installed agent workflows {sys.argv[2]} in {sys.argv[1]}')
