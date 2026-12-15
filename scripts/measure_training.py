"""Run one training command and record energy locally with offline CodeCarbon."""
import argparse
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--country', default='VNM', help='Three-letter ISO code of the training location')
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    cmd = args.command[1:] if args.command[:1] == ['--'] else args.command
    if not cmd:
        parser.error('Supply a training command after --')
    from codecarbon import OfflineEmissionsTracker, OutputMethod

    args.out.mkdir(parents=True, exist_ok=True)
    tracker = OfflineEmissionsTracker(country_iso_code=args.country, project_name=args.out.name,
                                      output_dir=str(args.out), output_methods=[OutputMethod.CSV])
    tracker.start()
    try:
        result = subprocess.run(cmd, check=False)
    finally:
        tracker.stop()
    raise SystemExit(result.returncode)


if __name__ == '__main__':
    main()
