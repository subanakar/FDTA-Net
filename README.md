# FDTA-Net

**Frequency-Domain Transformer with Multi-Dimensional and Directional Attention for Efficient Image Deblurring**

FDTA-Net is a 4-level encoder-decoder Transformer for single-image motion deblurring. It combines:

| Module | File | Purpose |
|---|---|---|
| **MDTA** – Multi-Dconv head Transposed Attention | `models/mdta.py` | Channel-wise self-attention with linear complexity in pixels |
| **GDA** – Gated Directional Attention | `models/gda.py` | Horizontal / vertical strip convolutions + directional gates to model anisotropic motion blur |
| **GDFN** – Gated-Dconv Feed-Forward Network | `models/gdfn.py` | Gated local feature transformation |
| **Frequency Refinement** | `models/frequency_refinement.py` | FFT-based amplitude / phase refinement with a global receptive field |

Training uses an L1 loss plus an FFT-domain L1 loss.

## Project structure
```
FDTA-Net/
├── README.md
├── requirements.txt
├── config.py
├── models/            # fdta_net.py, mdta.py, gdfn.py, gda.py, frequency_refinement.py
├── datasets/          # dataset_loader.py
├── training/          # train.py
├── testing/           # test.py
└── results/sample_results/
```

## Installation
```bash
git clone https://github.com/<your-username>/FDTA-Net.git
cd FDTA-Net
pip install -r requirements.txt
```

## Dataset
Arrange paired data (e.g. GoPro, HIDE, RealBlur) as:
```
data/GoPro/
├── train/{blur,sharp}/...
└── test/{blur,sharp}/...
```
Blur and sharp folders must share the same file/sub-folder ordering.

## Training
```bash
python training/train.py --data_root ./data/GoPro --epochs 300 --batch_size 8 --patch_size 256
# resume
python training/train.py --resume ./checkpoints/last.pth
```
Checkpoints (`last.pth`, `best.pth`) are written to `./checkpoints`.

## Testing
```bash
python testing/test.py \
    --input_dir  ./data/GoPro/test/blur \
    --target_dir ./data/GoPro/test/sharp \
    --weights    ./checkpoints/best.pth \
    --output_dir ./results/sample_results
```
`--target_dir` is optional; if given, PSNR and SSIM are reported.

## Quick model check
```bash
python models/fdta_net.py
```

## Citation
```
@article{fdtanet,
  title  = {FDTA-Net: Frequency-Domain Transformer with Multi-Dimensional and Directional Attention for Efficient Image Deblurring},
  author = {Your Name},
  year   = {2026}
}
```

## License
MIT
