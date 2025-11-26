
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).parent.absolute()
sys.path.insert(0, str(ROOT))

from uvm_assembler.cli import main

if __name__ == "__main__":
    main()