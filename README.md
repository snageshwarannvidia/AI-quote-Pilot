# 🤖 Sensai - AI Quote Pilot V3

**AI-Powered Manufacturing Cost Estimation and Quote Comparison Tool**

Sensai is an advanced AI assistant that specializes in analyzing mechanical engineering drawings and performing intelligent quote comparisons with historical data. Powered by Google's Gemini AI and featuring a modern NVIDIA-inspired interface.

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-brightgreen.svg)

## ✨ Features

### 🎯 **Drawing Analysis**
- **AI-Powered Analysis**: Advanced technical drawing interpretation using Google Gemini AI
- **Comprehensive Cost Estimation**: Detailed breakdown of material costs, labor, and manufacturing processes
- **Multi-format Support**: PDF and image files (PNG, JPG, JPEG)
- **Live Prompt Editor**: Real-time customization of analysis parameters
- **Precision Levels**: Multiple analysis depth options from Basic to Ultra-Precision

### 💰 **Enhanced Quote Comparison**
- **Advanced OCR**: Enhanced text extraction with multiple preprocessing methods
- **Fuzzy Matching**: 7+ algorithms for intelligent part number matching
- **Historical Data Analysis**: Compare supplier quotes against historical pricing
- **Savings Identification**: Automated cost-saving opportunity detection
- **Professional Reports**: Generate negotiation emails and detailed analysis reports

### 🎨 **Modern Interface**
- **NVIDIA-Inspired Design**: Futuristic dark theme with green accent colors
- **Responsive Layout**: Optimized for different screen sizes
- **Real-time Feedback**: Live status updates and progress indicators
- **Enhanced Usability**: Intuitive controls and clear information hierarchy

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Generative AI API key
- (Optional) Tesseract OCR for enhanced quote extraction

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/AI-quote-Pilot.git
   cd AI-quote-Pilot
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up API key**
   ```bash
   # Set environment variable
   export GOOGLE_API_KEY="your_api_key_here"
   
   # Or create a .env file
   echo "GOOGLE_API_KEY=your_api_key_here" > .env
   ```

5. **Run the application**
   ```bash
   python main_appV2.py
   ```

## 📖 Usage Guide

### Drawing Analysis

1. **Load Drawing**: Click "📁 LOAD DRAWING" to select a PDF or image file
2. **Set Parameters**: 
   - Adjust batch quantity
   - Select precision level
   - Add live prompt overrides if needed
3. **Analyze**: Click "🚀 ANALYZE & ESTIMATE" to start AI analysis
4. **Review Results**: View detailed cost breakdown and recommendations
5. **Export**: Copy to clipboard or export to file

### Quote Comparison

1. **Open Tool**: Click "💰 QUOTE COMPARISON" in the main interface
2. **Load Data**:
   - Load supplier quote PDF
   - Import historical orders Excel file
3. **Run Analysis**: Click "🚀 ADVANCED ANALYSIS"
4. **Review Savings**: Examine identified cost-saving opportunities
5. **Generate Email**: Use the auto-generated negotiation email template

## 🔧 Configuration

The application uses `config.json` for customization:

```json
{
  "labor_rate_per_hour": 35.0,
  "material_data": {
    "AL6061": { "price_per_kg": 8.0, "density_g_cm3": 2.8 }
  },
  "quantity_discount": {
    "threshold": 100,
    "percentage": 15.0
  }
}
```

### Key Configuration Options:
- **Labor rates**: Customize hourly manufacturing costs
- **Material database**: Extensive material pricing and density data
- **Discount rules**: Quantity-based pricing tiers
- **Tolerance surcharges**: Precision-based cost modifiers

## 🛠 Enhanced Features Setup

For optimal quote comparison performance, install additional libraries:

```bash
# Enhanced OCR and Fuzzy Matching
pip install opencv-python pytesseract jellyfish python-Levenshtein rapidfuzz

# Install Tesseract OCR
# Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
# macOS: brew install tesseract
# Linux: sudo apt-get install tesseract-ocr
```

## 📊 Expected Performance

### Quote Comparison Improvements:
- **Before**: 2-5% match rate on supplier quotes
- **After**: 17-27% match rate with enhanced algorithms
- **Savings Detection**: $15,000-25,000+ potential savings identification

### Analysis Capabilities:
- Technical drawing interpretation
- Material identification and costing
- Manufacturing process analysis
- Time estimation with precision factors
- Business pricing calculations

## 🏗 Project Structure

```
AI-quote-Pilot/
├── main_appV2.py          # Main application file
├── config.json            # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── .gitignore            # Git ignore rules
├── api_test.py           # API connectivity test
└── venv/                 # Virtual environment
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Issues**: Report bugs and request features via GitHub Issues
- **Documentation**: Check the wiki for detailed guides
- **API Support**: Ensure your Google Generative AI API key is valid

## 🙏 Acknowledgments

- **Google Gemini AI**: Advanced language model for technical analysis
- **CustomTkinter**: Modern Python GUI framework
- **PyMuPDF**: PDF processing capabilities
- **OpenCV & Tesseract**: Enhanced OCR functionality
- **NVIDIA**: Design inspiration for the modern interface

---

**Made with ❤️ for the manufacturing and procurement community**

*Combining AI Intelligence with Structured Manufacturing Analysis*
