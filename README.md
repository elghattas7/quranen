# The Noble Quran - Online Reader 📖

A modern and responsive website for reading the Noble Quran in English with an intuitive browsing interface.

## ✨ Features

- **Smooth Reading** : Page-by-page navigation with intuitive controls
- **Responsive Interface** : Compatible with mobile, tablet and desktop
- **Adaptive Zoom** : Size adjustment for comfortable reading
- **Keyboard Navigation** : Keyboard shortcuts for quick navigation
- **Fullscreen Mode** : Immersive reading experience
- **PWA** : Can be installed as an application
- **Smart Cache** : Offline reading after first load
- **SEO Optimized** : Optimized for search engines

## 🚀 Installation

### Local Usage (recommended)

1. **Download** all files to a folder
2. **Verify** that the `quranEN.pdf` file is present
3. **Double-click** on `index.html` to open the site
4. **Enjoy** reading the Quran!

### Web Server Usage (optional)

If you prefer to use a web server:

```bash
# With Python 3
python3 server.py

# Or simple server
python3 -m http.server 8002
```

Then open http://localhost:8002 in your browser

### Production Deployment

1. **Upload** all files to your web server
2. **Modify** URLs in `sitemap.xml` and `robots.txt`
3. **Add** PWA icons in the `images/` folder

## 📁 Project Structure

```
QuranEN/
├── index.html          # Main page (all-in-one)
├── quranEN.pdf         # Quran PDF file
├── server.py           # Python server (optional)
├── manifest.json       # PWA Manifest
├── sitemap.xml         # Site map
├── robots.txt          # Robot instructions
├── sw.js               # Service Worker
└── README.md           # Documentation
```

## 🎮 Usage

### Navigation
- **Left/Right arrows** : Previous/Next page
- **Up/Down arrows** : Previous/Next page
- **+/-** : Zoom in/out
- **F or F11** : Fullscreen mode

### Interface
- **Navigation buttons** : Visual controls
- **Page field** : Go directly to a page
- **Zoom controls** : Adjust display size
- **Fullscreen mode** : Immersive reading

## 🔧 Customization

### Colors
Modify CSS variables in `index.html` :

```css
:root {
    --primary-color: #2c5530;    /* Primary green */
    --secondary-color: #d4af37;  /* Gold */
    --accent-color: #8b4513;     /* Brown */
}
```

### Content
- Modify texts in `index.html`
- Adjust SEO metadata
- Customize interface messages

## 📱 PWA (Progressive Web App)

The site can be installed as an application:

1. **Chrome/Edge** : Click the install icon in the address bar
2. **Firefox** : Menu → "Install this application"
3. **Safari** : Share → "Add to Home Screen"

## 🔍 SEO and Performance

### Included optimizations
- Complete metadata (Open Graph, Twitter Cards)
- Semantic HTML structure
- Schema.org markup
- XML Sitemap
- Service Worker for caching
- Optimized images (to be added)

### Target keywords
- "quran"
- "quran english"
- "read quran online"
- "quran pdf"
- "noble quran"
- "english quran translation"

## 🛠️ Development

### Technologies used
- **HTML5** : Semantic structure
- **CSS3** : Responsive design with Grid and Flexbox
- **JavaScript ES6+** : Application logic
- **Service Worker** : Cache and offline functionality

### Possible improvements
- [ ] Text search function
- [ ] Custom bookmarks
- [ ] Dark/light mode
- [ ] Audio (recitation)
- [ ] Multiple translations
- [ ] Personal notes

## 📄 License

This project is under MIT license. See the LICENSE file for more details.

## 🤝 Contribution

Contributions are welcome! Feel free to:
- Report bugs
- Suggest improvements
- Submit pull requests

## 📞 Support

For any questions or issues:
- Open an issue on GitHub
- Contact the development team

---

**May the peace and blessings of Allah be upon you** 🤲
