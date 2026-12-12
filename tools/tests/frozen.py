"""Frozen vanilla data for tests pinned to particular builds.

vanilla-164289-164393.json.gz is docs/vanilla.json as of commit a2164cd:
previous 1.29.163709, stable 1.30.164289, hotfix 1.30.164200, exp 1.30.164393.
Tests whose cases exist only in those builds use it, so they keep passing when
docs/vanilla.json moves on to newer builds.
"""
import gzip, os, shutil, tempfile

_SRC = os.path.join(os.path.dirname(__file__), 'fixtures', 'vanilla-164289-164393.json.gz')
_PATH = None


def frozen():
    global _PATH
    if _PATH is None:
        _PATH = os.path.join(tempfile.mkdtemp(), 'vanilla-164289-164393.json')
        with gzip.open(_SRC, 'rb') as src, open(_PATH, 'wb') as dst:
            shutil.copyfileobj(src, dst)
    return _PATH
