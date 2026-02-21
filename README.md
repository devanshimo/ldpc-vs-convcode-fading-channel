Comparative Performance Analysis of LDPC and Convolutional Codes for Image Transmission over Fading Channel

📖 Overview

This project presents a comparative performance analysis of Low-Density Parity-Check (LDPC) codes and Convolutional Codes for reliable image transmission over a simulated fading channel using Python.

Wireless communication channels are affected by multipath fading and additive noise, which degrade transmission quality. To improve reliability, forward error correction (FEC) techniques are used. This project implements an end-to-end digital communication system to evaluate and compare the robustness of LDPC and Convolutional coding schemes under fading conditions.

^^ Objectives

Implement an image transmission system over a fading channel

Apply LDPC and Convolutional coding techniques

Simulate Rayleigh fading and AWGN noise

Compare performance using BER and PSNR metrics

Analyze reconstructed image quality at different SNR levels

^^ System Architecture

The implemented system follows the standard digital communication pipeline:
Image Input
   ↓
Binary Conversion
   ↓
Channel Encoding (LDPC / Convolutional)
   ↓
BPSK Modulation
   ↓
Fading Channel (Rayleigh + AWGN)
   ↓
Demodulation
   ↓
Channel Decoding
   ↓
Image Reconstruction
   ↓
Performance Evaluation

^^ Performance Metrics

Bit Error Rate (BER) – Measures transmission reliability

Signal-to-Noise Ratio (SNR) – Tested across a defined range (e.g., 0–10 dB)

Peak Signal-to-Noise Ratio (PSNR) – Evaluates reconstructed image quality

Visual Comparison – Original vs Received Image

^^ Technologies Used

Python 3.x

NumPy

SciPy

Matplotlib

Pillow

pyldpc (for LDPC implementation)

^^ Installation
1️⃣ Clone the repository
git clone https://github.com/your-username/ldpc-vs-convcode-fading-channel.git
cd ldpc-vs-convcode-fading-channel
2️⃣ Install required dependencies
pip install numpy matplotlib scipy pillow pyldpc

Or use:

pip install -r requirements.txt

^^ How to Run

Run the main script:

python main.py

You can modify the following parameters inside the script:

SNR range

Code rate

Image input file

Channel parameters

📂 Project Structure
├── main.py
├── encoder/
│   ├── ldpc_encoder.py
│   ├── conv_encoder.py
├── decoder/
│   ├── ldpc_decoder.py
│   ├── viterbi_decoder.py
├── channel/
│   ├── fading_channel.py
│   ├── awgn.py
├── utils/
│   ├── image_processing.py
│   ├── metrics.py
├── images/
├── results/
├── requirements.txt
└── README.md

^^ Expected Output

BER vs SNR comparison plots

PSNR comparison results

Reconstructed output images

Performance comparison summary

^^ Conclusion

This project demonstrates the comparative robustness of LDPC and Convolutional coding techniques under fading channel conditions. The results highlight trade-offs between error correction capability, decoding complexity, and reconstructed image quality.

^^ Author

Devanshi Mohan
