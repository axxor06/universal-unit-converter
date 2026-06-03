<div align="center">
[![Live Demo](https://img.shields.io/badge/Live-Demo-22c55e?style=for-the-badge&logo=googlechrome&logoColor=white)](https://arjunkrishnanps.pythonanywhere.com/converter/)
<br/>

```
 ██╗   ██╗██╗   ██╗ ██████╗
 ██║   ██║██║   ██║██╔════╝
 ██║   ██║██║   ██║██║
 ██║   ██║██║   ██║██║
 ╚██████╔╝╚██████╔╝╚██████╗
  ╚═════╝  ╚═════╝  ╚═════╝
```

# Universal Unit Converter

**A professional-grade unit converter built with Django.**  
Clean dark UI · Live currency rates · 10 categories · 100+ units

<br/>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-4.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://djangoproject.com)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES2022-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![HTML5](https://img.shields.io/badge/HTML5-Templates-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-Custom_Properties-1572B6?style=for-the-badge&logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)

[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-22c55e?style=for-the-badge)]()
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-5b8dee?style=for-the-badge)]()

<br/>

</div>

---

## ✦ Overview

**UUC** is a fully-featured, responsive unit converter built on Django. It started as a simple length-only converter and was completely remastered into a production-ready application with a polished dark interface, real-time currency exchange via a free API, and instant conversions across 10 measurement categories.

Designed for engineers, students, developers, and anyone who needs accurate, fast unit conversions — without the clutter of ad-filled web tools.

---

## ⚡ Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/universal-unit-converter.git
cd universal-unit-converter

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply migrations
python manage.py migrate

# 5. Run the development server
python manage.py runserver
```

Open your browser at **http://127.0.0.1:8000** 🚀

---

## 🗂 Conversion Categories

| # | Category | Units | Notes |
|---|----------|-------|-------|
| 1 | 📏 **Length** | 12 | km, m, cm, mm, mi, ft, in, nm, ly… |
| 2 | ⚖️ **Weight / Mass** | 10 | kg, g, lb, oz, tonne, stone… |
| 3 | 🌡️ **Temperature** | 4 | Celsius, Fahrenheit, Kelvin, Rankine |
| 4 | ⏱️ **Time** | 12 | ns, ms, s, min, hr, day, week, year, century… |
| 5 | 📐 **Area** | 10 | m², km², ft², acre, hectare… |
| 6 | 💧 **Volume** | 14 | L, mL, m³, gallon, pint, cup, tsp… |
| 7 | ⚡ **Speed** | 7 | m/s, km/h, mph, knot, Mach, speed of light |
| 8 | 💾 **Data Storage** | 10 | bit, B, KB, MB, GB, TB, PB… |
| 9 | 📡 **Frequency** | 7 | Hz, kHz, MHz, GHz, THz, RPM |
| 10 | 💱 **Currency** | 30 | Live rates via open.er-api.com |

> **Temperature** uses special conversion formulas (not simple factor multiplication).  
> **Currency** rates refresh automatically every **30 minutes** with no API key required.

---

## 💱 Supported Currencies

<details>
<summary>View all 30 currencies</summary>

| Code | Currency | Code | Currency |
|------|----------|------|----------|
| USD | 🇺🇸 US Dollar | EUR | 🇪🇺 Euro |
| GBP | 🇬🇧 British Pound | JPY | 🇯🇵 Japanese Yen |
| CNY | 🇨🇳 Chinese Yuan | INR | 🇮🇳 Indian Rupee |
| AUD | 🇦🇺 Australian Dollar | CAD | 🇨🇦 Canadian Dollar |
| CHF | 🇨🇭 Swiss Franc | HKD | 🇭🇰 Hong Kong Dollar |
| SGD | 🇸🇬 Singapore Dollar | SEK | 🇸🇪 Swedish Krona |
| NOK | 🇳🇴 Norwegian Krone | DKK | 🇩🇰 Danish Krone |
| NZD | 🇳🇿 New Zealand Dollar | MXN | 🇲🇽 Mexican Peso |
| BRL | 🇧🇷 Brazilian Real | ZAR | 🇿🇦 South African Rand |
| AED | 🇦🇪 UAE Dirham | SAR | 🇸🇦 Saudi Riyal |
| KRW | 🇰🇷 South Korean Won | TRY | 🇹🇷 Turkish Lira |
| RUB | 🇷🇺 Russian Ruble | MYR | 🇲🇾 Malaysian Ringgit |
| THB | 🇹🇭 Thai Baht | IDR | 🇮🇩 Indonesian Rupiah |
| PHP | 🇵🇭 Philippine Peso | PKR | 🇵🇰 Pakistani Rupee |
| BDT | 🇧🇩 Bangladeshi Taka | EGP | 🇪🇬 Egyptian Pound |

</details>

---

## 🛠 Tech Stack

<table>
<tr>
<td align="center" width="100">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="40"/><br/>
  <strong>Python 3.10+</strong><br/>
  <sub>Core language</sub>
</td>
<td align="center" width="100">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/django/django-plain.svg" width="40"/><br/>
  <strong>Django 4.2</strong><br/>
  <sub>Web framework</sub>
</td>
<td align="center" width="100">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg" width="40"/><br/>
  <strong>JavaScript</strong><br/>
  <sub>Frontend logic</sub>
</td>
<td align="center" width="100">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/html5/html5-original.svg" width="40"/><br/>
  <strong>HTML5</strong><br/>
  <sub>Django templates</sub>
</td>
<td align="center" width="100">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/css3/css3-original.svg" width="40"/><br/>
  <strong>CSS3</strong><br/>
  <sub>Custom properties</sub>
</td>
<td align="center" width="100">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/sqlite/sqlite-original.svg" width="40"/><br/>
  <strong>SQLite</strong><br/>
  <sub>Database</sub>
</td>
</tr>
</table>

### External Services

| Service | Purpose | Key Required |
|---------|---------|:------------:|
| [open.er-api.com](https://open.er-api.com) | Live exchange rates | ❌ Free, no key |
| [Google Fonts](https://fonts.google.com) | DM Serif + DM Sans + DM Mono | ❌ Free |

### Python Packages

```
Django>=4.2,<5.0   — Web framework, routing, templating, cache
requests>=2.31.0   — HTTP client for currency rate API calls
```

---

## 📁 Project Structure

```
universal_unit_converter/
│
├── 📄 manage.py                        # Django CLI entry point
├── 📄 requirements.txt                 # Python dependencies
├── 📄 README.md                        # This file
├── 📄 .gitignore
│
├── 📂 uuc/                             # Django project config
│   ├── settings.py                     # App settings, cache, static files
│   ├── urls.py                         # Root URL routing
│   ├── wsgi.py                         # WSGI entry point
│   └── asgi.py                         # ASGI entry point
│
├── 📂 converter/                       # Main Django app
│   ├── views.py                        # ← All conversion logic + API endpoints
│   ├── urls.py                         # App URL routing
│   ├── apps.py
│   ├── models.py                       # (no DB models needed)
│   │
│   ├── 📂 templatetags/
│   │   └── converter_extras.py         # Custom template filter (first_unit_label)
│   │
│   ├── 📂 static/converter/
│   │   ├── css/
│   │   │   └── main.css                # Full design system (CSS variables, dark theme)
│   │   └── js/
│   │       ├── main.js                 # Hamburger menu, fade-in animations
│   │       └── convert.js              # Live conversion, debounce, ref table, copy
│   │
│   └── 📂 templates/converter/
│       ├── home.html                   # Landing page with category grid
│       ├── convert.html                # Converter UI with sidebar + result table
│       └── icons.html                  # SVG icon include (Feather-style)
│
└── 📂 templates/
    └── base.html                       # Shared navbar, footer, font imports
```

---

## 🔌 API Reference

The app exposes two lightweight JSON endpoints used by the frontend JS.

### `GET /api/convert/`

Convert a value between any two units.

**Parameters**

| Param | Type | Required | Description |
|-------|------|:--------:|-------------|
| `category` | string | ✅ | One of: `length`, `weight`, `temperature`, `time`, `area`, `volume`, `speed`, `data_storage`, `frequency`, `currency` |
| `from_unit` | string | ✅ | Source unit key (e.g. `kilometre`, `USD`) |
| `to_unit` | string | ✅ | Target unit key (e.g. `mile`, `INR`) |
| `value` | number | ✅ | Numeric value to convert |

**Example Request**
```http
GET /api/convert/?category=length&from_unit=kilometre&to_unit=mile&value=10
```

**Example Response**
```json
{
  "result": 6.213712,
  "formatted": "6.213712"
}
```

---

### `GET /api/currency-rates/`

Returns the current live exchange rates (base: USD), cached for 30 minutes.

**Example Response**
```json
{
  "rates": {
    "USD": 1,
    "EUR": 0.921,
    "INR": 83.12,
    "GBP": 0.789,
    ...
  }
}
```

---

## ✨ Features

- **Instant conversion** — debounced 180ms as you type, no form submission
- **Swap units** — click the ⇄ button or press `Shift + Tab`
- **Copy result** — one-click copy to clipboard with visual confirmation
- **Quick Reference table** — all units shown with live values, click any row to switch target
- **Live currency** — fetches from open.er-api.com, cached 30 min, graceful fallback to static rates if offline
- **Responsive** — full desktop sidebar, mobile hamburger menu, stacked inputs on small screens
- **No dependencies in the browser** — pure vanilla JS, no jQuery, no React, no bundler needed

---

## 🎨 Design System

The UI is built entirely with CSS custom properties — no framework, no Tailwind.

```css
--bg:       #0d0f11   /* Page background        */
--bg-2:     #13161a   /* Card background         */
--accent:   #5b8dee   /* Primary blue accent     */
--green:    #3ecf8e   /* Live indicator / success */
--text-1:   #edf0f4   /* Primary text            */
--text-2:   #9aa3b0   /* Secondary text          */
--font-serif: 'DM Serif Display'
--font-sans:  'DM Sans'
--font-mono:  'DM Mono'
```

---

## 🚀 Deployment Notes

For production deployment:

```python
# uuc/settings.py — update these for production

DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')

# Use Redis for cache instead of LocMemCache
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': os.environ.get('REDIS_URL'),
    }
}
```

Recommended: deploy on **Railway**, **Render**, or **Fly.io** with a `Procfile`:

```
web: gunicorn uuc.wsgi:application --bind 0.0.0.0:$PORT
```

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

```bash
# Fork → clone → create branch
git checkout -b feature/new-category

# Make changes, then
git commit -m "feat: add energy conversion category"
git push origin feature/new-category
# → Open a Pull Request
```

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for details.

---

<div align="center">

Made with ♥ using Django &nbsp;·&nbsp; Dark theme, no ads, no tracking

<br/>

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white)](https://djangoproject.com)
[![Open Source](https://img.shields.io/badge/Open%20Source-❤-red?style=flat-square)](https://github.com)

</div>
