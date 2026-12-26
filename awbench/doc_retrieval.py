"""
Centralized (global-corpus) document retrieval for the `classical` method and
the classic_ir baseline.

The hosted AgentWebBench API only supports per-website search, so centralized
search needs a local copy of the global index. This module fails fast with an
explicit error when that index is not available, instead of sending a global
request the API rejects (HTTP 400) and aborting each question silently.
"""
import os
from typing import Dict, List, Union

from awbench.config import GLOBAL_INDEX_DIR, GLOBAL_DOC_INDEX_PATH, GLOBAL_DOC_IDS_PATH


class GlobalIndexUnavailableError(RuntimeError):
    """Raised when centralized search is requested without a local global index."""


_HOW_TO = (
    "The hosted AgentWebBench API only supports per-website search, so the "
    "`classical` method and classic_ir need centralized search over a local global index.\n"
    "  1. Download global_doc_index.faiss and global_doc_ids.npy from "
    "https://huggingface.co/datasets/cx-cmu/AgentWebBench-corpus\n"
    "  2. Set AWBENCH_GLOBAL_INDEX_DIR to the directory that contains them.\n"
    "Document text also requires ClueWeb22 category B (https://lemurproject.org/clueweb22/)."
)


def check_global_index() -> None:
    """Raise GlobalIndexUnavailableError unless the local global index files exist."""
    if not GLOBAL_INDEX_DIR:
        raise GlobalIndexUnavailableError(
            "Local global index not configured: AWBENCH_GLOBAL_INDEX_DIR is not set.\n" + _HOW_TO
        )
    missing = [p for p in (GLOBAL_DOC_INDEX_PATH, GLOBAL_DOC_IDS_PATH) if not os.path.isfile(p)]
    if missing:
        raise GlobalIndexUnavailableError(
            f"Local global index not found in AWBENCH_GLOBAL_INDEX_DIR={GLOBAL_INDEX_DIR}; "
            f"missing: {', '.join(missing)}\n" + _HOW_TO
        )


def query_docs(query: Union[Dict, str], num_docs: int = 10) -> List[dict]:
    """
    Centralized top-k retrieval over the global corpus.

    Args:
        query: {"query": query string} or a raw string query.
        num_docs: the number of documents to return

    Raises:
        GlobalIndexUnavailableError: the local global index is missing, or
            present but no local centralized-retrieval backend is installed.
    """
    check_global_index()
    raise GlobalIndexUnavailableError(
        f"Global index found in {GLOBAL_INDEX_DIR}, but this release does not include "
        "a local centralized-retrieval backend (FAISS search + query encoder + ClueWeb22 "
        "text lookup). Plug one in here to run `classical`."
    )
