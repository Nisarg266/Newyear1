# For My Rusmlai — New Year Love Story

## तैयार वेबसाइट
`index.html` को ब्राउज़र में खोलें। इसमें सभी तस्वीरें, CSS और JavaScript शामिल हैं। इंटरनेट की जरूरत नहीं है। 11 full-screen pages में नीचे Previous और Next से जाएँ।

## तस्वीरें
19 JPG में से एक बिल्कुल समान duplicate था। 18 अलग तस्वीरें और दोनों वीडियो से एक-एक स्थिर फ्रेम finale में हैं। वीडियो अपने आप नहीं चलते। पहले 10 पेजों पर अलग पोर्ट्रेट हैं।

`photos.json` में हर पेज की फोटो और `finale` में गैलरी की सूची है। बाद में अंतिम विशेष फोटो के लिए `finaleLast` में उसका path रखें। वह गैलरी के अंत में सुनहरे फ्रेम के साथ दिखेगी। फिर `python build.py` चलाएँ।

तस्वीरों की सफाई में हल्का denoise, contrast और sharpening किया गया है। मूल डाउनलोड की फाइलें बदली नहीं गईं। तैयार तस्वीरें `assets/photos/` में हैं।

## स्रोत
- `app.js`, `style.css`, `index.template.html` — वेबसाइट
- `build.py` — standalone HTML बनाता है
- `prepare_photos.py`, `photo_sources.json` — दिए गए मूल फोटो से साफ तस्वीरें बनाते हैं। इनके लिए Pillow, OpenCV और NumPy चाहिए।
- `browser-check.cjs` — Chrome पर responsive layout और navigation की जाँच

Pillow उपलब्ध होने पर build में फोटो embed करने से पहले उनका आकार और घटाया जाता है।
