"""Default configuration for FDTA-Net. Override any value via command-line args."""


class Config:
    # ---------------- Model ----------------
    in_channels = 3
    out_channels = 3
    dim = 48
    num_blocks = [2, 3, 3, 4]        # transformer blocks per level (enc1, enc2, enc3, latent)
    num_refinement_blocks = 2        # frequency-refinement blocks at the end
    heads = [1, 2, 4, 8]
    ffn_expansion_factor = 2.66
    gda_kernel_size = 7
    bias = False

    # ---------------- Data ----------------
    data_root = "./data/GoPro"       # expects <root>/{train,test}/{blur,sharp}
    blur_dir = "blur"
    sharp_dir = "sharp"
    patch_size = 256
    num_workers = 4

    # ---------------- Training ----------------
    batch_size = 8
    epochs = 300
    lr = 3e-4
    min_lr = 1e-6
    weight_decay = 1e-4
    freq_loss_weight = 0.1           # weight of the frequency-domain L1 loss
    grad_clip = 0.01
    use_amp = True
    val_every = 5
    save_dir = "./checkpoints"
    seed = 42
