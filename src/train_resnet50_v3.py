"""V3: isolate train-only brightness and contrast jitter against the frozen V1a model."""
from torchvision import transforms

import train_resnet50_baseline as v0
from day1 import BASE, RUNS
from train_resnet50_v1 import fit, training_parser


def train_transform(brightness, contrast):
    pipeline = v0.transform(train=True)
    # Keep the original geometry and apply jitter to the PIL image before normalization.
    index = next(i for i, op in enumerate(pipeline.transforms) if isinstance(op, transforms.ToTensor))
    pipeline.transforms.insert(index, transforms.ColorJitter(brightness=brightness, contrast=contrast))
    return pipeline


def add_jitter_args(parser):
    parser.add_argument('--brightness', type=float, default=0.1)
    parser.add_argument('--contrast', type=float, default=0.1)


def plan(argv=None):
    parser = training_parser(__doc__, BASE['batch_size'], BASE['accum_steps'])
    parser.add_argument('--base', choices=('v1a',), default='v1a')
    add_jitter_args(parser)
    parser.add_argument('--sanity', action='store_true', help='One short epoch in a separate run')
    args = parser.parse_args(argv)
    if not (0 <= args.brightness <= 1 and 0 <= args.contrast <= 1):
        parser.error('Brightness and contrast must each be between 0 and 1.')
    stages = [{'name': 'head', 'layers': [], 'epochs': 1 if args.sanity else args.epochs,
               'head_lr': BASE['lr'], 'backbone_lr': None}]
    return args, RUNS['v3'] + ('_sanity' if args.sanity else ''), stages


def main():
    args, run, stages = plan()
    fit(args, run, args.base, stages, sanity=args.sanity,
        train_transform=train_transform(args.brightness, args.contrast))


if __name__ == '__main__':
    main()
