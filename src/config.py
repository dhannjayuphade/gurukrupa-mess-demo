# ── व्यवसायाची सर्व माहिती इथे बदला, मग:  python3 build.py
DEMO = True                       # मालकाची मंजुरी मिळाल्यावर False (डेमो पट्टी, noindex, "पुष्टी बाकी" खुणा जातात)
SITE_URL = "https://example.com"  # [PLACEHOLDER] खरा डोमेन, शेवटी / नको

# ✅ Google Business Profile वरून पडताळलेले (1 जाने 2027)
NAME_MR = "गुरुकृपा मेस"          # Google वर "गुरुकृपा मिस" असे लिहिले आहे
NAME_EN = "Gurukrupa Mess"
PHONE = "+918605858187"
PHONE_TEXT = "86058 58187"
OPEN, CLOSE = "08:30", "21:30"    # आठवड्याचे ७ दिवस
HOURS_MR = "सकाळी ८:३० ते रात्री ९:३०"
LAT, LNG = 19.9783883, 73.8045647
RATING, REVIEW_COUNT, RATING_DATE = "4.6", "90", "१ जानेवारी २०२७"
MAPS_URL = "https://maps.app.goo.gl/9tvnNsb7FfkghtXd8"

# ⚠️ पुष्टी बाकी (तृतीय-पक्ष / अंदाज)
ADDRESS_MR = "अशोका मार्ग, नाशिक ४२२०११"
ADDRESS_CONFIRMED = False         # True केल्यावर structured data मध्ये पत्ता जाईल
STREET_EN, PIN = "Ashoka Marg", "422011"
WHATSAPP = "918605858187"         # हा नंबर WhatsApp वर आहे का ते विचारा; नसेल तर "" ठेवा
FORM_ENDPOINT = ""                # ऐच्छिक: Formspree इ. URL; रिकामे = WhatsApp वर चौकशी
PRICES = [                        # [PLACEHOLDER] दर रिकामे असल्यास "फोनवर विचारा"
    ("एक वेळचा डबा", "एकदा चव पाहण्यासाठी", ""),
    ("मासिक डबा – एक वेळ", "दुपार किंवा रात्र", ""),
    ("मासिक डबा – दोन वेळ", "दुपार आणि रात्र", ""),
]
# खरे फोटो: assets/img/ मध्ये टाका आणि फाइलचे नाव बदला
GALLERY = [
    ("thali.svg", "जेवणाची थाळी"), ("dabba.svg", "जेवणाचा डबा"),
    ("roti.svg", "गरम पोळ्या"), ("varan.svg", "वरण-भात"),
    ("soup.svg", "गरम सूप"), ("delivery.svg", "डबा पोहोचवणे"),
]
# Google वरील सार्वजनिक रिव्ह्यूंमधील लहान, जशाच्या तशा ओळी
REVIEWS = [
    ("Food quality is just like home and taste is awesome.", "घरच्यासारखी चव"),
    ("Tasty Food and proper Delivery, Service is Excellent.", "डिलिव्हरी आणि सेवा"),
    ("they provide Best taste & Good Quantity with affordable price", "प्रमाण आणि दर"),
    ("The food is nice and less spicy and less oily", "कमी तिखट, कमी तेल"),
    ("Attentive and tasty and sufficient food", "पोटभर जेवण"),
    ("very very good quality, recommended food and soups in hospital", "रुग्णालयात डबा व सूप"),
]
