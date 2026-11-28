# VGG for ECE588 Final Part 1 bonus.
#   Model A: VGG built from scratch with torch.nn layers (no torchvision.models)
#   Model B: VGG with every layer's math written using for loops (no nn.Conv2d / nn.Linear / ...)
# Adapted from my CIFAR-10 VGGBlock/VGGTiny notebook, resized for 224x224 ImageNet input.
# (Cite any AI assistance here as your course requires.)
#
# Paste the cells into ECE588_FinalExam_Part1.ipynb AFTER the tutorial setup cells
# (imports, get_current_energy, print_res, repeat, and the preprocessed `image` of shape 1x3x224x224).
# Cells are separated by "# %%" lines.

# %% ========================================================================
# MODEL A - VGG from scratch with torch.nn
# ===========================================================================
import time
import torch
import torch.nn as nn
import torch.nn.functional as F

device = torch.device("cuda:0" if torch.cuda.is_available() else 'cpu')

# (out_channels, number of convs) per block. 5 blocks: 224 -> 112 -> 56 -> 28 -> 14 -> 7
VGG11_CFG = [(64, 1), (128, 1), (256, 2), (512, 2), (512, 2)]
VGG16_CFG = [(64, 2), (128, 2), (256, 3), (512, 3), (512, 3)]


class VGGBlock(nn.Module):
    """Same block as the CIFAR notebook: convs x (Conv3x3 -> BN -> ReLU), then 2x2 pool."""
    def __init__(self, in_ch, out_ch, convs=2, pool='max'):
        super().__init__()
        layers = []
        ch_in = in_ch
        for _ in range(convs):
            layers += [nn.Conv2d(ch_in, out_ch, kernel_size=3, padding=1, bias=False),
                       nn.BatchNorm2d(out_ch),
                       nn.ReLU(inplace=True)]
            ch_in = out_ch
        if pool == 'avg':
            layers += [nn.AvgPool2d(kernel_size=2, stride=2)]
        else:
            layers += [nn.MaxPool2d(kernel_size=2, stride=2)]
        self.block = nn.Sequential(*layers)

    def forward(self, x):
        return self.block(x)


class VGGScratch(nn.Module):
    """VGGTiny scaled up to ImageNet size: 5 VGGBlocks + 3-layer classifier (1000 classes)."""
    def __init__(self, cfg=VGG11_CFG, num_classes=1000, pool='max', dropout=0.5):
        super().__init__()
        blocks, in_ch = [], 3
        for out_ch, convs in cfg:
            blocks.append(VGGBlock(in_ch, out_ch, convs=convs, pool=pool))
            in_ch = out_ch
        self.features = nn.Sequential(*blocks)
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(in_ch * 7 * 7, 4096), nn.ReLU(inplace=True), nn.Dropout(dropout),
            nn.Linear(4096, 4096),          nn.ReLU(inplace=True), nn.Dropout(dropout),
            nn.Linear(4096, num_classes),
        )

    def forward(self, x):
        return self.classifier(self.features(x))


# %% ------------------------------------------------------------------------
# Model A: build it, count MACs and parameters with thop (as in the tutorial)
vgg_a = VGGScratch(cfg=VGG11_CFG).to(device).eval()
print(vgg_a)

image = image.to(device).float()
macs_a, params_a = profile(vgg_a, inputs=(image,))
print("Model A  MACs:", clever_format([macs_a], "%.3f"), " params:", clever_format([params_a], "%.3f"))


# %% ========================================================================
# MODEL B - VGG with for-loop layers (standalone: does not use Model A at all)
# ===========================================================================

def conv3x3_loop(x, w):
    """3x3 conv, stride 1, padding 1. x: (N,C,H,W), w: (O,C,3,3).
    Loops over the 9 kernel positions; each step multiplies the shifted input window
    by that kernel tap's (O x C) weight matrix and accumulates."""
    N, C, H, W = x.shape
    O = w.shape[0]
    xp = F.pad(x, (1, 1, 1, 1))                 # zero padding
    out = x.new_zeros(N, O, H, W)
    for kh in range(3):
        for kw in range(3):
            window = xp[:, :, kh:kh + H, kw:kw + W]                        # (N,C,H,W)
            out += torch.einsum('oc,nchw->nohw', w[:, :, kh, kw], window)  # sum over C
    return out


def batchnorm(x, mean, var, gamma, beta, eps):
    """Inference BatchNorm: (x - mean) / sqrt(var + eps) * gamma + beta, per channel."""
    v = lambda t: t.view(1, -1, 1, 1)
    return (x - v(mean)) / torch.sqrt(v(var) + eps) * v(gamma) + v(beta)


def relu(x):
    return torch.where(x > 0, x, torch.zeros_like(x))


def pool2x2_loop(x, mode='max'):
    """2x2 pool, stride 2: loop over the 4 positions inside each window."""
    out = None
    for i in range(2):
        for j in range(2):
            v = x[:, :, i::2, j::2]
            if out is None:
                out = v.clone()
            elif mode == 'max':
                out = torch.maximum(out, v)
            else:
                out = out + v
    return out if mode == 'max' else out / 4


def linear_loop(x, w, b, chunk=512):
    """Fully connected layer, w: (out, in). Accumulates over input features in chunks."""
    out = b.expand(x.shape[0], -1).clone()
    for k in range(0, x.shape[1], chunk):
        out += x[:, k:k + chunk] @ w[:, k:k + chunk].t()
    return out


class LoopConvBNReLU(nn.Module):
    """Conv3x3 -> BatchNorm -> ReLU. Holds its own weights; forward uses the loop functions."""
    def __init__(self, in_ch, out_ch):
        super().__init__()
        self.weight = nn.Parameter(torch.randn(out_ch, in_ch, 3, 3) * (2.0 / (in_ch * 9)) ** 0.5)
        self.bn_weight = nn.Parameter(torch.ones(out_ch))
        self.bn_bias = nn.Parameter(torch.zeros(out_ch))
        self.register_buffer('running_mean', torch.zeros(out_ch))
        self.register_buffer('running_var', torch.ones(out_ch))
        self.eps = 1e-5

    def forward(self, x):
        x = conv3x3_loop(x, self.weight)
        x = batchnorm(x, self.running_mean, self.running_var, self.bn_weight, self.bn_bias, self.eps)
        return relu(x)


class LoopVGGBlock(nn.Module):
    """Loop version of VGGBlock: convs x (Conv3x3 -> BN -> ReLU), then 2x2 pool."""
    def __init__(self, in_ch, out_ch, convs=2, pool='max'):
        super().__init__()
        self.layers = nn.ModuleList(
            [LoopConvBNReLU(in_ch if i == 0 else out_ch, out_ch) for i in range(convs)])
        self.pool = pool

    def forward(self, x):
        for layer in self.layers:
            x = layer(x)
        return pool2x2_loop(x, self.pool)


class LoopLinear(nn.Module):
    def __init__(self, in_f, out_f):
        super().__init__()
        bound = 1.0 / in_f ** 0.5
        self.weight = nn.Parameter(torch.empty(out_f, in_f).uniform_(-bound, bound))
        self.bias = nn.Parameter(torch.empty(out_f).uniform_(-bound, bound))

    def forward(self, x):
        return linear_loop(x, self.weight, self.bias)


class VGGLoop(nn.Module):
    """Same architecture as Model A, built from the loop layers above."""
    def __init__(self, cfg=VGG11_CFG, num_classes=1000, pool='max'):
        super().__init__()
        self.cfg, self.num_classes = cfg, num_classes
        blocks, in_ch = [], 3
        for out_ch, convs in cfg:
            blocks.append(LoopVGGBlock(in_ch, out_ch, convs=convs, pool=pool))
            in_ch = out_ch
        self.features = nn.ModuleList(blocks)
        self.fc1 = LoopLinear(in_ch * 7 * 7, 4096)
        self.fc2 = LoopLinear(4096, 4096)
        self.fc3 = LoopLinear(4096, num_classes)

    def forward(self, x):
        for block in self.features:
            x = block(x)
        x = x.reshape(x.shape[0], -1)            # flatten (dropout is a no-op at inference)
        x = relu(self.fc1(x))
        x = relu(self.fc2(x))
        return self.fc3(x)


def count_macs(cfg=VGG11_CFG, num_classes=1000, img=224):
    """Analytic MAC count for conv + linear layers (thop cannot see inside the loop layers)."""
    macs, in_ch, hw = 0, 3, img
    for out_ch, convs in cfg:
        for _ in range(convs):
            macs += 3 * 3 * in_ch * out_ch * hw * hw
            in_ch = out_ch
        hw //= 2
    macs += in_ch * hw * hw * 4096 + 4096 * 4096 + 4096 * num_classes
    return macs


# %% ------------------------------------------------------------------------
# Model B: build it, count MACs (analytically) and parameters
vgg_b = VGGLoop(cfg=VGG11_CFG).to(device).eval()
print(vgg_b)

macs_b = count_macs(VGG11_CFG)
params_b = sum(p.numel() for p in vgg_b.parameters())
print("Model B  MACs:", clever_format([macs_b], "%.3f"), " params:", clever_format([params_b], "%.3f"))


# %% ========================================================================
# OPTIONAL CHECK - copy Model A's weights into Model B and confirm identical outputs.
# Run this BEFORE the benchmarks (they change the models' data types).
# ===========================================================================
@torch.no_grad()
def copy_a_to_b(a, b):
    a_convs = [m for m in a.modules() if isinstance(m, nn.Conv2d)]
    a_bns = [m for m in a.modules() if isinstance(m, nn.BatchNorm2d)]
    a_fcs = [m for m in a.modules() if isinstance(m, nn.Linear)]
    b_convs = [m for m in b.modules() if isinstance(m, LoopConvBNReLU)]
    for conv, bn, lb in zip(a_convs, a_bns, b_convs):
        lb.weight.copy_(conv.weight)
        lb.bn_weight.copy_(bn.weight); lb.bn_bias.copy_(bn.bias)
        lb.running_mean.copy_(bn.running_mean); lb.running_var.copy_(bn.running_var)
    for fa, fb in zip(a_fcs, [b.fc1, b.fc2, b.fc3]):
        fb.weight.copy_(fa.weight); fb.bias.copy_(fa.bias)

with torch.no_grad():
    for m in vgg_a.modules():                # non-trivial BN statistics so BN is really tested
        if isinstance(m, nn.BatchNorm2d):
            m.running_mean.uniform_(-0.1, 0.1)
            m.running_var.uniform_(0.5, 1.5)
copy_a_to_b(vgg_a, vgg_b)
with torch.no_grad():
    y_a, y_b = vgg_a(image), vgg_b(image)
print("max |A - B| =", (y_a - y_b).abs().max().item())
print("outputs match:", torch.allclose(y_a, y_b, rtol=1e-3, atol=1e-3))


# %% ========================================================================
# BENCHMARK - MODEL A (tutorial method). Set `vgg` and `macs`, then run the dtype cells.
# ===========================================================================
vgg = vgg_a
macs = macs_a

# %% Model A - double
vgg.type(torch.double)
image = image.type(torch.double)
image = image.to(device)
vgg.eval()

energy_beg = get_current_energy()
time_beg = time.time()
for i in range(repeat):
  output=vgg(image)
time_end = time.time()
energy_end = get_current_energy()

print_res(macs,time_beg,time_end,energy_beg,energy_end)

# %% Model A - float
vgg.type(torch.float)
image = image.type(torch.float)
vgg.eval()

energy_beg = get_current_energy()
time_beg = time.time()
for i in range(repeat):
  output=vgg(image)
time_end = time.time()
energy_end = get_current_energy()

print_res(macs,time_beg,time_end,energy_beg,energy_end)

# %% Model A - float16
vgg.type(torch.float16)
image = image.type(torch.float16)
vgg.eval()

energy_beg = get_current_energy()
time_beg = time.time()
for i in range(repeat):
  output=vgg(image)
time_end = time.time()
energy_end = get_current_energy()

print_res(macs,time_beg,time_end,energy_beg,energy_end)


# %% ========================================================================
# BENCHMARK - MODEL B (tutorial method). Same cells, with `vgg` and `macs` switched.
# ===========================================================================
vgg = vgg_b
macs = macs_b

# %% Model B - double
vgg.type(torch.double)
image = image.type(torch.double)
image = image.to(device)
vgg.eval()

energy_beg = get_current_energy()
time_beg = time.time()
for i in range(repeat):
  output=vgg(image)
time_end = time.time()
energy_end = get_current_energy()

print_res(macs,time_beg,time_end,energy_beg,energy_end)

# %% Model B - float
vgg.type(torch.float)
image = image.type(torch.float)
vgg.eval()

energy_beg = get_current_energy()
time_beg = time.time()
for i in range(repeat):
  output=vgg(image)
time_end = time.time()
energy_end = get_current_energy()

print_res(macs,time_beg,time_end,energy_beg,energy_end)

# %% Model B - float16
vgg.type(torch.float16)
image = image.type(torch.float16)
vgg.eval()

energy_beg = get_current_energy()
time_beg = time.time()
for i in range(repeat):
  output=vgg(image)
time_end = time.time()
energy_end = get_current_energy()

print_res(macs,time_beg,time_end,energy_beg,energy_end)
