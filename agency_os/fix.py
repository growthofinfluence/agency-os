"""Mechanical fixes for `agency-os lint --fix`.

Only fixes that cannot change meaning live here. Today that is MOC membership: a note
sitting in a MOC folder that its MOC does not list gets a link appended to the MOC, under
one marked heading, so a person can move it to the right section later. Running it twice
adds nothing.
"""

from .lint import check_mocs

HEADING = "## Added by agency-os lint --fix"


def _link_for(vault, rel):
    name = rel.rsplit("/", 1)[-1][:-3] if rel.endswith(".md") else rel.rsplit("/", 1)[-1]
    # A bare name is ambiguous when two notes share it; link by path then.
    if vault.resolve_one(name) == rel:
        return "[[{}]]".format(name)
    return "[[{}]]".format(rel[:-3] if rel.endswith(".md") else rel)


def fix_mocs(vault):
    """Append missing members to their MOCs. Return a list of (moc rel, note rel) pairs added."""
    missing = {}
    for finding in check_mocs(vault):
        if not finding.message.startswith("not listed in "):
            continue  # "folder has no MOC": creating notes is not a mechanical fix
        folder = finding.note.rsplit("/", 1)[0]
        moc_rel = vault.config["mocs"].get(folder)
        if moc_rel and moc_rel in vault.notes:
            missing.setdefault(moc_rel, []).append(finding.note)
    added = []
    for moc_rel, members in sorted(missing.items()):
        path = vault.path(moc_rel)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        lines = ["- {}".format(_link_for(vault, rel)) for rel in sorted(members)]
        if HEADING in text:
            text = text.rstrip("\n") + "\n" + "\n".join(lines) + "\n"
        else:
            text = text.rstrip("\n") + "\n\n" + HEADING + "\n\n" + "\n".join(lines) + "\n"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        added.extend((moc_rel, rel) for rel in sorted(members))
    return added
