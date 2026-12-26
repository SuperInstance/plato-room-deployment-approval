"""Entry point for `python -m plato_room_deployment_approval`.

The package can be run from source with nothing installed:
```
PYTHONPATH=$PWD python -m plato_room_deployment_approval --repo owner/repo --pr 1 --once
```
"""
from .room import main

if __name__ == "__main__":
    main()
