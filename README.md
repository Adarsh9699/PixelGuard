# PixelGuard: A Secure Image Steganography Tool 🛡️🖼️

PixelGuard is a secure image steganography desktop application built with Python and Flask. It enables users to hide and retrieve encrypted text or files within images using **LSB (Least Significant Bit)** technique and **AES-256 encryption**, ensuring both secrecy and confidentiality.

## 🚀 Features

- 🔐 **AES-256 encryption** for message security
- 🖼️ **LSB-based steganography** to hide data in images
- 📤 Upload an image and hide message/file securely
- 📥 Extract and decrypt hidden message/file
- 🧑‍💻 Simple and intuitive **Flask-based web UI**
- 💽 MySQL database integration (for logging)
- 🐳 Docker support for containerized deployment

## 🧩 Tech Stack

- **Frontend**: HTML5, CSS3, JavaScript
- **Backend**: Python, Flask
- **Encryption**: `cryptography.fernet` with AES-256
- **Image Processing**: `Pillow (PIL)`
- **Database**: MySQL
- **Steganography**: Custom LSB algorithm
- **Deployment**: Docker

## 🖥️ Installation

### Prerequisites

- Python 3.8+
- pip
- MySQL server
- Git

### Clone the repo

```bash
git clone https://github.com/Adarsh9699/PixelGuard.git
cd PixelGuard
