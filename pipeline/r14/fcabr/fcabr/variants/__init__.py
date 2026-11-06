"""Off-by-default variants built on a frozen configuration without touching it.

Modules here live in a subpackage on purpose: the frozen manifest (``fcabr.frozen.manifest``) hashes only the
top-level ``fcabr/*.py`` files, so adding a variant leaves every frozen tree hash unchanged.
"""
