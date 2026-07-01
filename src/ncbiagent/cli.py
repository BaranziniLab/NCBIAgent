"""Command-line entry point for NCBIAgent."""

import logging
import os

from ncbiagent.server import main as server_main

logger = logging.getLogger("NCBIAgent")


def main() -> None:
    log_level = os.getenv("NCBI_LOG_LEVEL", "INFO")
    logging.basicConfig(level=getattr(logging, log_level.upper(), logging.INFO))
    logger.info("Starting NCBIAgent")
    server_main(log_level=log_level)


if __name__ == "__main__":
    main()
