"""Progressive V2 fine-tuning. --base selects the data and loss strategy."""
from day1 import BASE, RUNS
from train_resnet50_v1 import fit, training_parser


def plan(argv=None, *, combined=False):
    parser = training_parser(__doc__, batch_size=4, accum_steps=8)
    parser.add_argument('--base', required=True, choices=('v0', 'v1a', 'v1'))
    parser.add_argument('--unfreeze', choices=('layer4', 'layer3+layer4'), default='layer4')
    parser.add_argument('--optimizer', choices=('adam',), default='adam')
    parser.add_argument('--warmup-epochs', type=int, default=5)
    parser.add_argument('--head-lr', type=float, default=1e-4)
    parser.add_argument('--backbone-lr', type=float, default=1e-5)
    parser.add_argument('--sanity', action='store_true', help='One small epoch per stage in a separate run')
    if combined:
        from train_resnet50_v3 import add_jitter_args
        add_jitter_args(parser)
    args = parser.parse_args(argv)
    if not args.sanity and not 0 < args.warmup_epochs < args.epochs:
        parser.error('Warm-up must leave at least one epoch for fine-tuning.')
    if min(args.head_lr, args.backbone_lr) <= 0:
        parser.error('Learning rates must be positive.')
    run = RUNS['v2a' if args.unfreeze == 'layer4' else 'v2b']
    if combined:
        run = RUNS['v4']
    stages = [
        {'name': 'head', 'layers': [], 'epochs': 1 if args.sanity else args.warmup_epochs,
         'head_lr': BASE['lr'], 'backbone_lr': None},
        {'name': 'fine_tune', 'layers': args.unfreeze.split('+'),
         'epochs': 1 if args.sanity else args.epochs - args.warmup_epochs,
         'head_lr': args.head_lr, 'backbone_lr': args.backbone_lr},
    ]
    return args, run + ('_sanity' if args.sanity else ''), stages


def main():
    args, run, stages = plan()
    fit(args, run, args.base, stages, sanity=args.sanity)


if __name__ == '__main__':
    main()
