# Multilingual Language System — NASA CHRONICLE ✦

A lightweight, zero-dependency client-side translation engine built to provide native multilingual experiences across multiple languages with dynamic Right-to-Left (RTL) layout adaptation.

---

## 🌐 Supported Languages

| Code | Language | Native Name | Text Direction |
| :--- | :--- | :--- | :--- |
| `en` | **English** | English | LTR (Left-to-Right) |
| `hi` | **Hindi** | हिन्दी | LTR (Left-to-Right) |
| `as` | **Assamese** | অসমীয়া | LTR (Left-to-Right) |
| `ar` | **Arabic** | العربية | RTL (Right-to-Left) |

---

## 🚀 Key Features

### 1. Data-Driven i18n Mapping
- All translatable text throughout the site is bound via `data-i18n="[key]"` attributes in HTML.
- Centralized dictionary object (`translations`) in `script.js` contains full localized strings for all 4 languages covering headlines, body paragraphs, category labels, CTA buttons, and metadata.

### 2. Automatic Bi-Directional Layout Adaptation (RTL Support)
- When **Arabic (`ar`)** is selected, the system automatically sets `dir="rtl"` on the document `<html>` tag.
- Custom CSS rules seamlessly invert text alignment, border accents, blockquote indicators, and navigation drawer hover animations for proper Arabic reading flow.
- Re-selecting LTR languages (`en`, `hi`, `as`) resets `dir="ltr"` instantly.

### 3. Persistent User Preference
- Stores chosen language in browser `localStorage` (`selectedLanguage`).
- On repeat visits or page reloads, the preference is restored automatically.

### 4. Zero-Dependency & Fast Performance
- Pure Vanilla JavaScript DOM manipulation (`document.querySelectorAll('[data-i18n]')`).
- Performs instant text rendering in `< 1ms` with no external translation frameworks or API overhead.

---

## 🛠️ Implementation Details

### HTML Syntax (`index.html`)
To make any DOM element translatable, attach a `data-i18n` attribute matching the translation dictionary key:

```html
<h1 class="hero-title" data-i18n="heroTitle">
  Exploring the Secrets of the Cosmos: Latest NASA Discoveries
</h1>
```

### JavaScript Engine (`script.js`)

```javascript
function setLanguage(lang) {
  const selectedLang = translations[lang] ? lang : "en";

  // Update HTML lang & dir attributes
  document.documentElement.lang = selectedLang;
  document.documentElement.dir = selectedLang === "ar" ? "rtl" : "ltr";

  // Update all data-i18n elements
  const elements = document.querySelectorAll("[data-i18n]");
  elements.forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (translations[selectedLang] && translations[selectedLang][key]) {
      el.textContent = translations[selectedLang][key];
    }
  });

  // Save preference
  localStorage.setItem("selectedLanguage", selectedLang);
}
```

---

## 💻 How to Use

1. Click the **Language Dropdown** (`#languageSelect`) in the header.
2. Select your desired language (**English**, **हिन्दी**, **অসমীয়া**, or **العربية**).
3. The page content and text orientation update instantly.
