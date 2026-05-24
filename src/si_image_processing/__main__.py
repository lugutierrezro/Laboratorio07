"""New Kedro Project file for ensuring the package is executable
as `new-kedro-project` and `python -m new_kedro_project`
"""
import os
import sys
from pathlib import Path
from typing import Any

# Ensure the 'src' directory is in the Python path
sys.path.append(str(Path(__file__).resolve().parents[1]))

# Change working directory to the project root directory
os.chdir(str(Path(__file__).resolve().parents[2]))


from kedro.framework.cli.utils import find_run_command
from kedro.framework.project import configure_project



def main(*args, **kwargs) -> Any:
    package_name = Path(__file__).parent.name
    configure_project(package_name)

    interactive = hasattr(sys, 'ps1')
    kwargs["standalone_mode"] = not interactive

    run = find_run_command(package_name)
    return run(*args, **kwargs)


if __name__ == "__main__":
    main()
