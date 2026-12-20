"""Install pinned tools locally and initialize one independent native workshop."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from workshop_core import decode, read, require, specification_files

MARKER = ".workshop-native.json"
ROLES = ("business-analyst", "product-manager", "product-owner", "delivery-manager")
SKILLS = {"codex": ".agents/skills", "claude": ".claude/skills"}
PRIVACY = {"OPENSPEC_TELEMETRY": "0", "DO_NOT_TRACK": "1", "OPENSPEC_NO_UPDATE_CHECK": "1"}
LOCKS = ("requirements.txt", "package.json", "package-lock.json")


def kit_root(folder):
    """The launcher and validators are also copied into runs/<name>/."""
    return folder.parent.parent if (folder / MARKER).is_file() else folder


def run_command(command, cwd, label, *, env=None, timeout=90, allow_failure=False):
    """Never use a shell, prompt for input or echo a package manager's private settings."""
    try:
        proc = subprocess.run(command, cwd=cwd, env=env, encoding="utf-8", errors="replace",
                              capture_output=True, stdin=subprocess.DEVNULL, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ValueError(f"{label} could not run. Check the prerequisites in docs/native/README.md.") from exc
    if proc.returncode and not allow_failure:
        raise ValueError(f"{label} failed (exit {proc.returncode}). See docs/native/README.md.")
    return proc


def check_runtime(base):
    require(sys.version_info >= (3, 11), "Native setup requires Python 3.11+. Omit --agent for offline mode.")
    for program, minimum in (("node", (22, 20, 0)), ("npm", (9, 0, 0))):
        binary = shutil.which(program)
        message = f"Install {program} {'.'.join(map(str, minimum))} or later, or omit --agent."
        require(binary, message)
        result = run_command([binary, "--version"], base, program)
        version = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", result.stdout.strip())
        require(version and tuple(map(int, version.groups())) >= minimum, message)


class Tools:
    """One checkout-local installation shared by both integrations."""

    def __init__(self, base):
        self.base = base.resolve()
        self.source = self.base / "native"
        # A launched client resolves python3 through the tool venv. Both interpreters
        # must locate the same installation, including on systems that copy python.exe.
        runtime = f"{sys.base_prefix} {sys.implementation.cache_tag} {sys.platform}"
        key = hashlib.sha256(f"{runtime} {self.base}".encode())
        for name in LOCKS:
            key.update((self.source / name).read_bytes())
        self.root = self.base / ".workshop" / "native" / key.hexdigest()[:16]
        require(self.root.resolve() == self.root, "Unsafe native tool directory.")
        self.venv = self.root / "venv"
        self.bin = self.venv / ("Scripts" if os.name == "nt" else "bin")
        self.python = self.bin / ("python.exe" if os.name == "nt" else "python")
        self.specify = self.bin / ("specify.exe" if os.name == "nt" else "specify")
        self.openspec = self.root / "node_modules/@fission-ai/openspec/bin/openspec.js"
        self.ready = self.root / "installed"

    def environment(self, *, interactive=False):
        env = {**os.environ, **PRIVACY}
        env["PATH"] = os.pathsep.join([str(self.bin), str(self.root / "node_modules/.bin"), env.get("PATH", "")])
        for key in list(env):
            if key.startswith("SPECIFY_"):
                del env[key]
        if not interactive:
            home = self.root / "home"
            env.update(HOME=str(home), USERPROFILE=str(home), XDG_CONFIG_HOME=str(home / "config"),
                       XDG_DATA_HOME=str(home / "data"), CI="1", NO_COLOR="1")
            for key in ("ATLASSIAN_API_KEY", "GITHUB_TOKEN", "GH_TOKEN", "OPENAI_API_KEY", "ANTHROPIC_API_KEY"):
                env.pop(key, None)
        return env

    def execute(self, tool, args, folder, *, allow_failure=False):
        prefix = [self.specify] if tool == "specify" else ["node", self.openspec]
        return run_command([*prefix, *args], folder, f"{tool} {args[0]}", env=self.environment(),
                           allow_failure=allow_failure)

    def verify(self):
        require(self.specify.is_file() and self.openspec.is_file(),
                "Missing local tools. Run python3 workshop.py native-install from the kit folder.")
        for tool, version in (("specify", "1.5.1"), ("openspec", "2.4.1")):
            actual = self.execute(tool, ["--version"], self.root).stdout.strip().split()
            require(actual and actual[-1] == version, f"Expected {tool} {version}. Check the native installation.")

    def install(self):
        check_runtime(self.base)
        if self.ready.is_file() and self.specify.is_file() and self.openspec.is_file():
            self.verify()
            return
        uv = shutil.which("uv")
        require(uv or (importlib.util.find_spec("venv") and importlib.util.find_spec("ensurepip")),
                "Install uv or Python with venv and ensurepip, or omit --agent.")
        self.root.mkdir(parents=True, exist_ok=True)
        (self.root / "home").mkdir(exist_ok=True)
        print("Installing Spec Kit 1.5.1 and OpenSpec 2.4.1 in .workshop/ …", flush=True)
        env = {**os.environ, "UV_PYTHON_DOWNLOADS": "never", "PIP_DISABLE_PIP_VERSION_CHECK": "1"}
        if uv:
            create = [uv, "venv", "--allow-existing", "--python", sys.executable, self.venv]
            install = [uv, "pip", "install", "--python", self.python]
        else:
            create = [sys.executable, "-m", "venv", self.venv]
            install = [self.python, "-m", "pip", "install", "--no-input"]
        run_command(create, self.root, "Creating the local Python environment", env=env)
        run_command([*install, "-r", self.source / "requirements.txt"], self.root,
                    "Installing Spec Kit from PyPI", env=env, timeout=600)
        for name in ("package.json", "package-lock.json"):
            shutil.copyfile(self.source / name, self.root / name)
        run_command([shutil.which("npm"), "ci", "--ignore-scripts", "--no-audit", "--no-fund"],
                    self.root, "Installing OpenSpec from npm", env=env, timeout=600)
        self.verify()
        self.ready.touch()


def active_feature(folder):
    feature = decode(read(folder / ".specify/feature.json"))["feature_directory"]
    require(isinstance(feature, str) and re.fullmatch(r"openspec/specs/[a-z0-9]+(?:-[a-z0-9]+)*", feature),
            "Set feature_directory in .specify/feature.json to openspec/specs/<capability>.")
    require((folder / feature).resolve() == folder.resolve() / feature, "Unsafe active capability.")
    return feature


def selected_agent(folder):
    require((folder / MARKER).is_file(), "Choose a native run created with --agent codex or --agent claude.")
    agent = decode(read(folder / MARKER))["agent"]
    require(agent in SKILLS, "Unknown agent in the run settings.")
    return agent


def check_changes(tools, folder, items):
    """Strict validation checks deltas. Also require each business proposal and the chosen schema."""
    changes = folder / "openspec/changes"
    require(changes.is_dir() and not changes.is_symlink(), "Missing or unsafe OpenSpec change directory.")
    active = {p.name for p in changes.iterdir()
              if p.is_dir() and not p.name.startswith(".") and p.name != "archive"}
    require(active == {item["id"] for item in items if item["type"] == "change"},
            "OpenSpec did not check every active change.")
    for name in sorted(active):
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and not (changes / name).is_symlink(),
                f"Unsafe or invalid change ID: {name}")
        read(changes / name / "proposal.md")
        status = tools.execute("openspec", ["status", "--change", name, "--json"], folder)
        info = decode(status.stdout)
        require(info["schemaName"] == "workshop" and info["isPlanningComplete"]
                and [item["id"] for item in info["artifacts"]] == ["proposal", "specs"],
                f"Use the workshop schema and complete the proposal and specification changes for {name}.")


def check_native(tools, folder):
    folder = folder.resolve()
    agent = selected_agent(folder)
    tools.verify()
    feature = active_feature(folder)
    spec_root = folder / "openspec/specs"
    require(spec_root.is_dir(), "Missing openspec/specs directory.")
    specs = specification_files(folder, allow_empty=True)
    require(not specs or folder / feature / "spec.md" in specs, "Spec Kit points to a missing capability.")
    for skill in (*ROLES, "speckit-specify", "speckit-clarify", "speckit-constitution", "openspec-propose"):
        path = folder / SKILLS[agent] / skill / "SKILL.md"
        require(path.is_file() and path.resolve().is_relative_to(folder), f"Missing or unsafe {agent} skill: {skill}")
    read(folder / ".specify/memory/constitution.md")
    read(folder / ".specify/templates/overrides/spec-template.md")
    status = tools.execute("specify", ["integration", "status", "--json"], folder)
    info = decode(status.stdout)
    require(info["status"] == "ok" and info["default_integration"] == agent
            and not any(info[k] for k in ("missing_managed_files", "modified_managed_files", "invalid_manifest_paths")),
            f"Spec Kit reported a problem with the {agent} integration.")
    require(re.search(r"^schema: workshop\s*$", read(folder / "openspec/config.yaml"), re.M),
            "Set schema: workshop in openspec/config.yaml.")
    read(folder / "openspec/schemas/workshop/schema.yaml")
    tools.execute("openspec", ["schema", "validate", "workshop", "--json"], folder)
    result = tools.execute("openspec", ["validate", "--all", "--strict", "--no-interactive", "--json"],
                           folder, allow_failure=True)
    require(result.stdout.strip(), "OpenSpec validation failed. Check the project and run native-check again.")
    items = decode(result.stdout)["items"]
    failures = [f"{i['type']} {i['id']}" for i in items if not i["valid"]]
    require(not failures and not result.returncode, "OpenSpec strict validation failed for " +
            (", ".join(failures) or "this run") + ". Check the headings, scenarios and changes.")
    require({i["id"] for i in items if i["type"] == "spec"} == {f.parent.name for f in specs},
            "OpenSpec did not check every current specification.")
    check_changes(tools, folder, items)
    checked = ", ".join(f"{i['type']} {i['id']}" for i in items)
    return (f"Spec Kit 1.5.1 · {agent} · {feature}\nOpenSpec 2.4.1 · strict checks · " +
            (checked or "no specifications or changes written yet"))


def configure(tools, folder, agent, scenario):
    tools.execute("specify", ["init", "--here", "--integration", agent, "--ignore-agent-tools",
                              "--non-interactive", "--script", "py"], folder)
    tools.execute("openspec", ["init", ".", "--tools", agent, "--scope", "project", "--profile", "core",
                               "--no-animation", "--language", "en"], folder)
    base = tools.base
    for name in ("workshop.py", "workshop_core.py", "workshop_native.py", "THIRD_PARTY_NOTICES.md",
                 "docs/native/README.md", "templates/initiative.json"):
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(base / name, folder / name)
    for pattern in ("templates/*.md", "licenses/*.txt"):
        for source in base.glob(pattern):
            target = folder / source.relative_to(base)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
    for role in ROLES:
        for location in ("skills", SKILLS[agent]):
            target = folder / location / role / "SKILL.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(base / "skills" / role / "SKILL.md", target)
    shutil.copyfile(tools.source / "AGENTS.md", folder / "AGENTS.md")
    (folder / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
    (folder / "CONSTITUTION.md").write_text(
        "Read the [workshop constitution](.specify/memory/constitution.md).\n", encoding="utf-8")
    constitution = read(base / "CONSTITUTION.md").replace("(templates/README.md)", "(../../templates/README.md)")
    (folder / ".specify/memory/constitution.md").write_text(constitution, encoding="utf-8")
    override = folder / ".specify/templates/overrides/spec-template.md"
    override.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(base / "templates/native-specification.md", override)
    feature = {"feature_directory": f"openspec/specs/{scenario}"}
    (folder / ".specify/feature.json").write_text(json.dumps(feature) + "\n", encoding="utf-8")
    shutil.copytree(tools.source / "schema", folder / "openspec/schemas/workshop")
    (folder / "openspec/config.yaml").write_text(
        "schema: workshop\nskillsScope: project\ncontext: |\n"
        "  Write in English. Use the workshop constitution and preserve stable IDs.\n"
        "  Prepare a proposal and specification changes only. Stop for human review.\n"
        "  Do not implement, estimate, publish, apply, sync or archive.\n", encoding="utf-8")
    (folder / MARKER).write_text(json.dumps({"agent": agent, "scenario": scenario}) + "\n", encoding="utf-8")


def initialize(base, destination, agent, scenario, files):
    require(agent in SKILLS, "Choose codex or claude.")
    require(not (base / MARKER).exists(), "Start a new initiative from the kit folder.")
    tools = Tools(base)
    tools.install()
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        folder = Path(temp) / "initiative"
        folder.mkdir()
        configure(tools, folder, agent, scenario)
        for name, content in files.items():
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        report = check_native(tools, folder)
        require(not destination.exists() and not destination.is_symlink(), "Run already exists. Choose a new name.")
        folder.rename(destination)
    print(report)
    if not shutil.which(agent):
        print(f"Install and sign in to {agent} before launching the conversation.")


def launch(tools, folder):
    agent = selected_agent(folder)
    command = shutil.which(agent)
    require(command, f"Install and sign in to {agent}, then try again.")
    tools.verify()
    env = tools.environment(interactive=True)
    active_feature(folder)  # Keep the pointer authoritative when switching capabilities.
    return subprocess.run([command], cwd=folder, env=env).returncode
