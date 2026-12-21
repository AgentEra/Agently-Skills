"""把项目内 Skill 安装为 SkillLibrary 的不可变 revision。"""

from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory

from agently.core import SkillLibrary


def install_local_skills(library: SkillLibrary, source_root: Path) -> list[str]:
    revision_refs: list[str] = []
    for folder in sorted(source_root.glob("*")):
        # 示例嵌在宿主的技能目录内。只在安装进项目库时展开模板。
        if (folder / "SKILL.md").is_file():
            revision = library.install(folder, trust="trusted")
        elif (folder / "SKILL.md.in").is_file():
            with TemporaryDirectory() as temp:
                package = copytree(folder, Path(temp) / folder.name, symlinks=True)
                (package / "SKILL.md.in").rename(package / "SKILL.md")
                revision = library.install(package, trust="trusted")
        else:
            continue
        revision_refs.append(revision.revision_ref)
    return revision_refs


__all__ = ["install_local_skills"]
