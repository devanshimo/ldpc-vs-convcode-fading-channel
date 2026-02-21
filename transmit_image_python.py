import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from commpy.channelcoding import Trellis, viterbi_decode
import pyldpc
import os

# Ensure results folder exists
os.makedirs("python/results", exist_ok=True)

# Load grayscale image
image = Image.open("python/Lena-grey.jpeg").convert("L")
Iarr = np.array(image)
rows, cols = Iarr.shape
bits = np.unpackbits(Iarr)

# Convolutional Code settings
trellis_conv = Trellis(
    np.array([7]),  # constraint length = 3 → (7 in octal = 111)
    np.array([[5, 7]])  # generator polynomials (octal 5,7)
)
traceback = 15

# SNR range
SNR_dB = [0, 2, 4, 6, 8, 10]
channel = "fading"  # choose: "awgn" or "fading"

BER_conv = []
BER_ldpc = []
PSNR_conv = []
PSNR_ldpc = []

for snr in SNR_dB:
    print("Processing SNR:", snr)

    # Convolutional Encoding
    enc = Trellis.conv_encode(bits, trellis_conv)
    tx = 1 - 2 * enc  # BPSK (0→+1, 1→-1)

    # CHANNEL MODEL
    noise_std = 10**(-snr/20)
    if channel == "awgn":
        noise = noise_std * (np.random.randn(*tx.shape))
        rx = tx + noise
    else:  # Rayleigh fading
        h = (np.random.randn(*tx.shape) + 1j*np.random.randn(*tx.shape)) / np.sqrt(2)
        noise = noise_std * (np.random.randn(*tx.shape) + 1j*np.random.randn(*tx.shape)) / np.sqrt(2)
        rx = h * tx + noise
        rx = rx / h

    rx_bits = (np.real(rx) < 0).astype(int)

    # Viterbi decode
    dec = viterbi_decode(rx_bits.astype(int), trellis_conv, tb_depth=traceback, decoding_type="hard")
    dec = dec[:len(bits)]

    # Convolutional BER + PSNR
    ber_c = np.mean(dec != bits)
    BER_conv.append(ber_c)

    rec_bytes = np.packbits(dec).reshape(rows, cols)
    rec_img = rec_bytes.astype(np.uint8)
    mse = np.mean((rec_img.astype(float) - Iarr.astype(float))**2)
    psnr = 10*np.log10(255**2 / mse) if mse > 0 else 99
    PSNR_conv.append(psnr)

    Image.fromarray(rec_img).save(f"python/results/rec_conv_snr{snr}.png")

    # ---------------- LDPC -----------------
    n = 512  # codeword length
    d_v = 3
    d_c = 6
    H, G = pyldpc.make_ldpc(n, d_v, d_c, systematic=True, sparse=True)
    k = G.shape[1]

    nblocks = int(np.ceil(len(bits) / k))
    bits_pad = np.concatenate([bits, np.zeros(nblocks*k - len(bits), dtype=int)])
    dec_all = np.zeros(nblocks*k, dtype=int)

    for b in range(nblocks):
        u = bits_pad[b*k:(b+1)*k]
        x = pyldpc.encode(G, u, snr)

        txldpc = 1 - 2 * x

        if channel == "awgn":
            rxldpc = txldpc + noise_std * np.random.randn(*txldpc.shape)
        else:
            h2 = (np.random.randn(*txldpc.shape) + 1j*np.random.randn(*txldpc.shape)) / np.sqrt(2)
            noise2 = noise_std*(np.random.randn(*txldpc.shape) + 1j*np.random.randn(*txldpc.shape))/np.sqrt(2)
            rxldpc = h2 * txldpc + noise2
            rxldpc = rxldpc / h2

        llr = 2*np.real(rxldpc) / (10**(-snr/10))
        uhat = pyldpc.decode(H, llr, snr, maxiter=50)
        dec_all[b*k:(b+1)*k] = uhat[:k]

    dec_all = dec_all[:len(bits)]
    ber_l = np.mean(dec_all != bits)
    BER_ldpc.append(ber_l)

    rec_img2 = np.packbits(dec_all).reshape(rows, cols).astype(np.uint8)
    mse2 = np.mean((rec_img2.astype(float) - Iarr.astype(float))**2)
    psnr2 = 10*np.log10(255**2 / mse2) if mse2 > 0 else 99
    PSNR_ldpc.append(psnr2)

    Image.fromarray(rec_img2).save(f"python/results/rec_ldpc_snr{snr}.png")

# Plot Results
plt.figure()
plt.semilogy(SNR_dB, BER_conv, marker='o', label="Convolutional")
plt.semilogy(SNR_dB, BER_ldpc, marker='s', label="LDPC")
plt.xlabel("SNR (dB)")
plt.ylabel("BER")
plt.grid(True)
plt.legend()
plt.savefig("python/results/BER_plot.png")

plt.figure()
plt.plot(SNR_dB, PSNR_conv, marker='o', label="Convolutional")
plt.plot(SNR_dB, PSNR_ldpc, marker='s', label="LDPC")
plt.xlabel("SNR (dB)")
plt.ylabel("PSNR (dB)")
plt.grid(True)
plt.legend()
plt.savefig("python/results/PSNR_plot.png")

print("Simulation Complete!")
