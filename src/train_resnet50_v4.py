"""V4: test V3 train-only color jitter with V2b progressive fine-tuning."""
import train_resnet50_v2 as v2
from train_resnet50_v1 import fit
from train_resnet50_v3 import train_transform


def plan(argv=None):
    args, name, stages = v2.plan(argv, combined=True)
    if args.base != 'v1a' or args.unfreeze != 'layer3+layer4':
        raise ValueError('V4 expects --base v1a --unfreeze layer3+layer4')
    if not (0 <= args.brightness <= 1 and 0 <= args.contrast <= 1):
        raise ValueError('Brightness and contrast must each be between 0 and 1.')
    return args, name, stages


if __name__ == '__main__':
    args, run, stages = plan()
    fit(args, run, args.base, stages, sanity=args.sanity,
        train_transform=train_transform(args.brightness, args.contrast))
