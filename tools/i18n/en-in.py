# English homepage for India. Indian exporters already work in English, so this page keeps the English
# copy and changes only what is specific to India (who we help, contact apps, time zones).
CODE = 'en-IN'
PATH = 'en-in'
LANGNAME = 'English (India)'
KEEP_ENGLISH = True
T = {
"Your product deserves instructions as good as its engineering. Don't let unclear English cost you sales, customer satisfaction and profitability. We help manufacturers in China, Vietnam, Taiwan, Mexico, India, Türkiye, Thailand and beyond, and the US importers and private-label brands that buy from them, reduce avoidable returns and protect their brand reputation with American customers.": "Your product deserves instructions as good as its craftsmanship. Most Indian exporters already write in English, but US buyers expect a particular kind of English: short steps, American terms and units, and warnings placed where people will see them. We help exporters of wood furnishings, metal homewares and household products polish their existing English, write clear product-use instructions and retail packaging, and reduce avoidable returns with American customers.",
"Your current manuals, spec sheets and photos, in any language": "Your current manuals, spec sheets and photos, in English or Hindi",
"Native-English rewrite, facts confirmed by you": "US-English rewrite, facts confirmed by you",
"WhatsApp / WeChat / LINE": "WhatsApp",
"We work in English and Chinese, and schedule calls across Asian, European and American time zones.": "We work in English and schedule calls to suit Indian Standard Time and US business hours.",
"Business WeChat QR<br>(verified account added before launch)": "WhatsApp Business QR<br>(verified account coming soon)",
"WhatsApp QR<br>(verified account added before launch)": "Book a video call<br>(link coming soon)",
"An @MarketReadyIQ.com business email is set up once the domain is registered.": "An @MarketReadyIQ.com business email address is coming soon.",
"Terms · Privacy (added before launch)": "Terms · Privacy (coming soon)",
"Sending failed. Please try again or contact us on WeChat.": "Sending failed. Please try again or contact us on WhatsApp.",
"Clear English instructions, packaging copy, sales sheets and product materials for manufacturers and importers selling to the United States. Human-reviewed.": "Clear US-English instructions, packaging copy, sales sheets and product materials for Indian exporters selling to the United States. Human-reviewed.",
"MarketReadyIQ | Clear English instructions for manufacturers selling to the US": "MarketReadyIQ | Clear US-English instructions for Indian exporters",
"Product link (Alibaba, Amazon or your website)": "Product link (IndiaMART, Amazon or your website)",
"产品说明书": "User manual",
"规格：60×40×35 cm": "Size: 60×40×35 cm",
"工厂资料": "Factory docs",
}

# About page. Name forms from Pete (2026-12-07): Pete Volk; Hindi पीट वोल्क; "Pete ji"; closest Indian name पार्थ (Parth).
ABOUT_TITLE = 'About | MarketReadyIQ'
ABOUT_DESC = 'MarketReadyIQ founder Pete Volk (पीट वोल्क): about 25 years selling manufactured equipment to US buyers.'
ABOUT = dict(
    h1='About MarketReadyIQ',
    name='Founded by Pete Volk (पीट वोल्क)',
    intro=[
        'I have spent about 25 years selling manufactured equipment to buyers in the United States, working with factories, distributors and end customers. Again and again I have seen good products earn returns, poor reviews and support calls because the manual was hard to follow or the packaging was unclear. The problem was rarely the product. It was the information that came with it.',
        'MarketReadyIQ helps Indian exporters give US buyers the product information they expect: clear manuals, accurate packaging copy and professional sales materials. Your team already writes in English; we make it read the way American customers expect. Every document is reviewed by a person and uses only technical facts you supply and approve.',
    ],
    goals_h='What we work toward',
    goals=['Fewer returns', 'Fewer complaints', 'Better reviews', 'Higher profits'],
    name_h='About my name',
    name_ps=[
        'In Hindi my name is written पीट वोल्क (Pīṭ Volk). In business I simply go by Pete Volk, and I am always happy to be called Pete ji.',
        'The closest traditional Indian name to mine is पार्थ (Parth), another name for Arjuna in the Mahabharata. It shares the "P" of Pete and stands for focus, which is how I try to work.',
    ],
    cta='Get in touch',
    photos=[
        ('Reviewing a printed quilt and its product photo with a textile team', 'Starting on the factory floor, learning how the product is made.', '/img/markets/in-textiles.jpg'),
        ('Reviewing a speaker manual draft on a video call', 'Working remotely: confirming each page together on a video call.'),
        ('Reviewing product images for a desk fan with a marketing team', 'Working through product images and copy together with your team.', '/img/markets/in-product-review.jpg'),
    ],
)

# Pete's own photo for this market (2026-12-07), shown beside "Returns are a real cost" on the homepage.
HOME_PHOTO = ('/img/markets/in-textiles.jpg', 'Reviewing a printed quilt and its product photo with a textile team', 'We check the real product against its photos and labels before we write a word.')

# Local currency beside USD prices and in the calculator switch. Rate from tradingeconomics.com, 2026-12-07; refresh with the RMB rate in tools/src.html.
LOCAL = dict(rate=92.97, step=100, loc='en-IN', pre='₹', post='', unit='₹', approx='approx. ', label='Currency', usd='US dollar $', name='Indian rupee ₹', note='Converted at 1 USD ≈ ₹92.97 (7 December 2026)')
