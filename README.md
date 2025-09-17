# 🌍 Ubuntu Image Fetcher

[![Ubuntu Philosophy](https://img.shields.io/badge/Ubuntu-I%20am%20because%20we%20are-orange?style=for-the-badge)](https://ubuntu.com/about/about-ubuntu)
[![Python](https://img.shields.io/badge/Python-3.7+-blue?style=for-the-badge)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

> *"I am because we are"* - The wisdom of Ubuntu

A Python tool for mindfully collecting images from the web, built with the Ubuntu philosophy of community, respect, sharing, and practicality.

## 🌟 Ubuntu Principles Implemented

### 🤝 Community
- Connects to the global web community
- Respects shared resources
- Enables collaborative image collection

### 🙏 Respect  
- Graceful error handling without crashes
- Proper HTTP etiquette with user-agent headers
- Timeout management to avoid hanging connections

### 📤 Sharing
- Organizes fetched images for later sharing
- Creates structured directory system
- Preserves original filenames when possible

### ⚡ Practicality
- Simple, intuitive command-line interface
- Real-world error scenarios handling
- Cross-platform compatibility

## 🚀 Features

- **Smart URL Validation**: Ensures proper HTTP/HTTPS URLs
- **Automatic Directory Creation**: Creates `Fetched_Images` folder if needed
- **Intelligent Filename Handling**: Extracts filenames from URLs or generates unique ones
- **Robust Error Handling**: Comprehensive error management for network and file system issues
- **Progress Feedback**: Clear status messages and Ubuntu-inspired output
- **Content Type Validation**: Verifies URLs point to actual image files
- **Interactive Mode**: Option to download multiple images in one session

## 📋 Requirements

- Python 3.7 or higher
- `requests` library (automatically installed via requirements.txt)

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/Ubuntu_Requests.git
   cd Ubuntu_Requests
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the script**:
   ```bash
   python ubuntu_image_fetcher.py
   ```

## 💻 Usage

### Basic Usage

Run the script and follow the prompts:

```bash
python ubuntu_image_fetcher.py
```

### Example Session

```
============================================================
        🌍 Welcome to the Ubuntu Image Fetcher 🌍
     A tool for mindfully collecting images from the web

  Ubuntu Wisdom: 'I am because we are' - ਮੈਂ ਇਸ ਲਈ ਹਾਂ ਕਿਉਂਕਿ ਅਸੀਂ ਹਾਂ
============================================================

Please enter the image URL (or 'quit' to exit): https://example.com/ubuntu-wallpaper.jpg
Connecting to: https://example.com/ubuntu-wallpaper.jpg
✓ Successfully fetched: ubuntu-wallpaper.jpg
✓ Image saved to: Fetched_Images\ubuntu-wallpaper.jpg
✓ Successfully downloaded 2048576 bytes

Connection strengthened. Community enriched.
----------------------------------------

Would you like to download another image? (y/n): n

Thank you for using Ubuntu Image Fetcher!
May your journey be filled with shared knowledge and community spirit! 🌟
```

## 📁 Project Structure

```
Ubuntu_Requests/
│
├── ubuntu_image_fetcher.py    # Main script
├── requirements.txt           # Python dependencies
├── README.md                 # This file
├── LICENSE                   # MIT License
└── Fetched_Images/           # Created automatically for downloaded images
    ├── image1.jpg
    ├── ubuntu-wallpaper.png
    └── ...
```

## 🔧 Technical Implementation

### Core Functions

- **`download_image(url, directory)`**: Main download function with comprehensive error handling
- **`get_filename_from_url(url)`**: Smart filename extraction with fallback generation
- **`validate_url(url)`**: URL format validation
- **`main()`**: Interactive user interface

### Error Handling

The script handles various error scenarios:

- **Network Issues**: Connection timeouts, DNS failures
- **HTTP Errors**: 404 Not Found, 403 Forbidden, etc.
- **File System Errors**: Permission issues, disk space
- **Content Validation**: Non-image URLs, invalid responses
- **User Input**: Malformed URLs, keyboard interrupts

### Security Features

- User-Agent header for proper identification
- Timeout limits to prevent hanging
- Content-type validation
- Safe filename handling

## 🤝 Contributing

We welcome contributions that align with Ubuntu principles:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature-ubuntu-enhancement`
3. **Commit changes**: `git commit -m "Add ubuntu-inspired feature"`
4. **Push to branch**: `git push origin feature-ubuntu-enhancement`
5. **Submit a Pull Request**

### Code of Conduct

This project follows the Ubuntu Code of Conduct - be respectful, collaborative, and inclusive.

## 📝 Assignment Compliance

This project fulfills all assignment requirements:

- ✅ Prompts user for image URL
- ✅ Creates "Fetched_Images" directory if it doesn't exist
- ✅ Downloads images using the requests library
- ✅ Saves images with appropriate filenames
- ✅ Handles errors gracefully
- ✅ Uses `os.makedirs()` with `exist_ok=True`
- ✅ Saves images in binary mode
- ✅ Implements Ubuntu principles (Community, Respect, Sharing, Practicality)

## 🎯 Ubuntu Philosophy in Code

| Principle | Implementation |
|-----------|----------------|
| **Community** | Connecting to web resources, shared image collection |
| **Respect** | Graceful error handling, proper HTTP etiquette |
| **Sharing** | Organized file structure, reusable code design |
| **Practicality** | Simple interface, real-world error handling |

## 🐛 Troubleshooting

### Common Issues

1. **ModuleNotFoundError: requests**
   ```bash
   pip install requests
   ```

2. **Permission denied when creating directory**
   - Run with appropriate permissions
   - Check disk space availability

3. **SSL Certificate errors**
   - Check internet connection
   - Verify URL accessibility in browser

4. **Timeout errors**
   - Check internet connection stability
   - Some servers may be slow to respond

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Ubuntu Community for inspiring the philosophy
- Python Requests library maintainers
- All contributors to this educational project

---

*Built with 💙 in the spirit of Ubuntu: "I am because we are"*

**Connection strengthened. Community enriched.** 🌍✨