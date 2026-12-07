# Legal pages, English (United States). Master text: the other languages follow this structure.
# Placeholders {ENTITY}, {ADDRESS}, {EMAIL}, {STATE} and {SITE} are filled from tools/legal/site.py.
# A block is a paragraph (str) or a bulleted list (list of str). Simple inline HTML (<a>, <b>) is allowed.
LANGNAME = 'English'
UPDATED = 'Last updated: December 7, 2026'
ON_PAGE = 'On this page'
OTHER = 'Other legal pages'

TERMS = dict(
title='Terms of Service | MarketReadyIQ',
desc='The terms for using MarketReadyIQ.com and for MarketReadyIQ document, translation and product-content services.',
h1='Terms of Service',
intro='These terms apply when you use MarketReadyIQ.com or ask us for a free audit, a quote or a paid project. Please read them with our <a href="/{P}/privacy/">Privacy Policy</a>.',
sections=[
('Who we are', [
 'MarketReadyIQ is operated by {ENTITY}, {ADDRESS} ("MarketReadyIQ", "we", "us"). You can reach us at <a href="mailto:{EMAIL}">{EMAIL}</a>.',
 'Our services are for businesses: manufacturers, exporters, importers and brands. By using the site or our services on behalf of a company, you confirm that you may act for that company.']),
('Our services', [
 'We write, rewrite and translate product instructions, packaging copy, sales sheets, marketplace listings, brand and product names and related product materials for sale in the United States. The website describes these services and our pilot prices.',
 'Every paid project is set out in a written quote or order that lists the scope, price, delivery date and number of revisions. If the quote and these terms differ, the quote wins for that project.']),
('Free product audit', [
 'A free audit is a short written review of one product\'s current materials. It is for information only, carries no obligation to buy, and is not a full review of every page or every rule that applies to your product.']),
('Quotes, prices and payment', [
 'Prices are in US dollars. Amounts in other currencies on the site are approximate and for reference only. Unless a quote says otherwise, we invoice in US dollars, payment is due before delivery of final files, and you pay any bank or transfer fees and any taxes that apply to you.',
 'A quote is valid for 30 days unless it states another period.']),
('Your materials and your responsibilities', [
 'You confirm that you have the right to give us the documents, images, names and other materials you send, and that our use of them for your project will not infringe anyone else\'s rights.',
 'You remain responsible for your product: its design, safety, technical data, certifications, warnings, labeling and compliance with the laws and marketplace rules that apply to it. We use only technical facts, specifications, warnings and certifications that you supply and approve, and we never invent them. Before we deliver final files, you review and approve the technical content.']),
('What we do not provide', [
 'We are not lawyers, engineers, testing laboratories or certification bodies. Our work, including notes about US labeling, packaging or marketplace practice, is not legal, regulatory or engineering advice and does not guarantee that a product, label or listing complies with any law or marketplace rule. A brand-name trademark screen is a preliminary search only, not a legal clearance; ask a trademark attorney before you adopt a name.']),
('Ownership of the work', [
 'When you have paid in full, you own the final deliverables we create for you and may use, change and publish them without limit. We keep ownership of our own templates, methods, checklists and general know-how, and you receive the right to use them as part of the deliverables.',
 'We will not show your materials or deliverables as examples of our work unless you give written permission.']),
('Confidentiality', [
 'We keep the materials you send and the deliverables we create confidential, use them only for your project and share them only with the service providers we need to do the work (see our <a href="/{P}/privacy/">Privacy Policy</a>). On request we will sign a reasonable non-disclosure agreement.']),
('Delivery, revisions and changes', [
 'Delivery dates in a quote start when we have all the materials and answers we asked for. The quote lists the included revision rounds. Changes outside the agreed scope, such as new products, extra pages or new source information after approval, are quoted separately.']),
('Cancellation and refunds', [
 'You may cancel a project by email at any time. If you cancel before we start work, we refund everything you paid. If you cancel after work starts, you pay for the work done up to that point and we deliver it to you. If we cannot complete a project, we refund the part of the price for work not delivered.']),
('Warranty and limitation of liability', [
 'We do our work with reasonable skill and care and will correct errors we made in a deliverable if you tell us within 30 days of delivery. Apart from that promise, and to the extent the law allows, the site and our services are provided "as is" without other warranties.',
 'To the extent the law allows, our total liability for any claim relating to a project is limited to the fees you paid us for that project, and neither of us is liable to the other for indirect or consequential losses such as lost profits, lost sales or recall costs. Nothing in these terms limits liability that cannot be limited by law.']),
('Using this website', [
 'The articles, examples and figures on this site are general information. Where we cite a source, the source is responsible for its data. Do not misuse the site, for example by attempting to break its security, sending automated form submissions or copying its content in bulk. Links to other sites are for convenience; we are not responsible for their content.']),
('Governing law and disputes', [
 'These terms are governed by the laws of the State of {STATE}, United States, without regard to its conflict-of-law rules. If a dispute arises, we will first try in good faith to settle it by discussion. If that fails within 30 days, the state and federal courts located in {STATE} have jurisdiction, unless the law of your country gives you a right that cannot be waived.']),
('Languages and changes', [
 'We publish these terms in several languages for your convenience. If the versions differ, the English version applies, unless the law of your country requires otherwise. We may update these terms; the date at the top shows the latest version, and the version in force when you accepted a quote applies to that project.']),
])

PRIVACY = dict(
title='Privacy Policy | MarketReadyIQ',
desc='How MarketReadyIQ collects, uses, stores and protects personal data, your rights, and information for people in China, Taiwan, Vietnam, Mexico, India, Türkiye and Thailand.',
h1='Privacy Policy',
intro='This policy explains what personal data MarketReadyIQ collects through MarketReadyIQ.com and in our work with clients, why, where it is stored and what rights you have. Information for specific countries is near the end.',
sections=[
('Who is responsible for your data', [
 'The controller of your personal data is {ENTITY}, {ADDRESS}, trading as MarketReadyIQ. For any privacy question or request, email <a href="mailto:{EMAIL}">{EMAIL}</a>.']),
('What we collect', [
 ['<b>Audit request form:</b> company name, your name, email address, chat handle (WhatsApp, WeChat, LINE or Zalo, if you give one), product category, the service you need, a product link, your message and the language of the page you used.',
  '<b>Messages and calls:</b> what you send us by email, chat app or video call, and our notes of the conversation.',
  '<b>Project materials:</b> manuals, specification sheets, photos and other files you send for a project. These are mainly business documents, but may contain names or contact details of your staff.',
  '<b>Billing details:</b> company name, billing contact and payment records for paid projects.',
  '<b>Technical data:</b> when you visit the site, our hosting provider automatically records your IP address, browser type, the page requested and the time, to deliver and protect the site.'],
 'We do not need sensitive personal data, such as health, religion, biometric or financial account data, and ask you not to send it. Our services are for businesses and are not directed to children.']),
('How we use it', [
 ['To answer your audit request, prepare a quote and talk with you about your project.',
  'To deliver the services you order, including invoicing and keeping business records.',
  'To keep the site and our systems secure and working.',
  'To meet legal, tax and accounting obligations.',
  'To send you occasional news about our services only if you ask for it. You can stop at any time.'],
 'We do not sell or rent personal data, do not use it for advertising profiles and do not make automated decisions about you. Our legal bases are taking steps at your request before a contract and performing that contract, our legitimate interest in running and protecting our business, legal obligations, and your consent where the law requires it.']),
('AI-assisted writing', [
 'We use AI writing and translation tools to help draft documents. A person reviews every result before it reaches you. We use only tools whose terms do not allow the provider to use your content to train its models, and we do not put your contact details into these tools.']),
('Who we share it with', [
 'We share personal data only with service providers that help us run the business, under contracts that limit their use of it:',
 ['<b>Vercel Inc.</b> (United States): website hosting and the form handler.',
  '<b>Supabase Inc.</b> (database hosted in the United States, Ohio): storage of audit requests.',
  '<b>Resend</b> (United States): delivery of the email that tells us about a new request.',
  'Our email, chat, video-call, file-sharing, accounting and AI-writing providers, when you use them to work with us.'],
 'We may also disclose data if the law requires it, to protect our rights, or to a buyer if the business is sold, under the same protections.']),
('International transfers', [
 'MarketReadyIQ is based in the United States, and our service providers store data in the United States. When you send us information from another country, it is transferred to and processed in the United States, where data-protection law may differ from your country\'s law. When you send the audit form you agree to this transfer by ticking the consent box. Where the law of your country requires an additional safeguard, such as a standard contract, we put it in place.']),
('How long we keep it', [
 ['Audit requests that do not become a project: up to 24 months after our last contact.',
  'Project files: up to 3 years after delivery, so we can help with updates, unless you ask us to delete them sooner.',
  'Invoices and accounting records: as long as US tax law requires, normally up to 7 years.',
  'Hosting logs: for the short period set by our hosting provider.']]),
('How we protect it', [
 'The site uses encrypted connections (HTTPS). The website can only add new requests to our database and cannot read them back. Access to stored data is limited to MarketReadyIQ and protected by strong passwords and two-factor sign-in where available. No system is perfectly secure; if a breach affects your data, we will tell you and the authorities as the law requires.']),
('Your rights', [
 'Depending on where you live, you may have the right to: know what data we hold about you and receive a copy; correct or complete it; have it deleted; restrict or object to its use; receive it in a portable form; withdraw consent at any time, without affecting earlier use; and complain to your data-protection authority. Email <a href="mailto:{EMAIL}">{EMAIL}</a> to use any of these rights. We may ask you to confirm your identity, and we answer within 30 days or sooner where your law requires. Using your rights is free.']),
('Cookies', [
 'The site does not use advertising or tracking cookies. See our <a href="/{P}/cookies/">Cookie Notice</a>.']),
('__REGIONS__', []),
('Changes to this policy', [
 'We will update this policy when our practices change and show the date at the top. If a change is significant, we will tell clients by email.']),
('Contact', [
 '{ENTITY}, {ADDRESS}. Email: <a href="mailto:{EMAIL}">{EMAIL}</a>.']),
])

# Country sections. The English page shows all of them; each market page shows its own (translated).
REGIONS_H = 'Information for specific countries'
REGIONS = dict(
CN=('People in mainland China (PIPL)', [
 'If you are in mainland China, the Personal Information Protection Law of the People\'s Republic of China (PIPL) applies to our processing of your personal information.',
 ['<b>Overseas recipient:</b> MarketReadyIQ, the United States, contact <a href="mailto:{EMAIL}">{EMAIL}</a>. Your information is provided to us and to the service providers listed above in the United States, for the purposes and in the ways described in this policy.',
  '<b>Separate consent:</b> we ask for your separate consent, through the tick box on the form, before you send personal information to us overseas. Without it we cannot receive your request online; you can still contact us by WeChat.',
  '<b>Your rights</b> under PIPL: to know and decide about the processing, to restrict or refuse it, to access and copy, to transfer, to correct and supplement, to delete, to have our rules explained, and to withdraw consent. Exercise them by emailing us; we will follow the same procedure for requests about the overseas recipient.',
  'You may complain to the Cyberspace Administration of China or other competent authorities.']]),
TW=('People in Taiwan (Personal Data Protection Act)', [
 'If you are in Taiwan, this section provides the notice required by Article 8 of the Personal Data Protection Act (PDPA).',
 ['<b>Collector:</b> MarketReadyIQ ({ENTITY}).',
  '<b>Specific purposes:</b> 069 contract, quasi-contract or other legal relationship matters; 090 consumer and customer management and services; 040 marketing (only if you ask for our news).',
  '<b>Categories of data:</b> C001 identifying information (name, email, chat handle) and C038 occupation (company and role).',
  '<b>Period, area, recipients and method of use:</b> for the retention periods above; in Taiwan, the United States and the countries where our service providers operate; by MarketReadyIQ and the service providers above; electronically.',
  '<b>Your rights</b> under Article 3: to inquire and review, to request a copy, to supplement or correct, to request that we stop collecting, processing or using your data, and to request deletion.',
  'If you do not provide your name and email, we cannot reply to your request. Providing it does not otherwise affect your rights.']]),
VN=('People in Vietnam (Personal Data Protection Law)', [
 'If you are in Vietnam, Law No. 91/2025/QH15 on Personal Data Protection, in force since January 1, 2026, and its implementing decrees apply.',
 ['We process your basic personal data only for the purposes in this policy, on the basis of your consent given through the tick box on the form, and you can withdraw consent at any time.',
  'Your data is transferred to and processed in the United States as described above.',
  '<b>Your rights</b> include being informed, consenting or withdrawing consent, accessing, correcting, deleting and restricting your data, objecting to processing, and complaining or requesting compensation as provided by law.',
  'You may contact the competent authority under the Ministry of Public Security.']]),
MX=('People in Mexico (privacy notice under the LFPDPPP)', [
 'If you are in Mexico, this policy is our comprehensive privacy notice under the Federal Law on the Protection of Personal Data Held by Private Parties (LFPDPPP) published on March 20, 2025.',
 ['<b>Data controller:</b> {ENTITY}, {ADDRESS}.',
  '<b>Primary purposes</b> (needed for the relationship): answering your request, quoting, delivering and billing services. <b>Secondary purpose:</b> sending news about our services. If you do not want your data used for the secondary purpose, email us; this will not affect the services.',
  '<b>Transfers:</b> we only share data with processors (encargados) acting on our behalf, which does not require your consent, and when the law requires it.',
  '<b>ARCO rights:</b> you may access, rectify, cancel or object to the processing of your data, revoke your consent or limit its use or disclosure by emailing <a href="mailto:{EMAIL}">{EMAIL}</a> with your name, the right you want to use and a copy of an identification document. We respond within 20 business days.',
  'If you believe your rights have been violated, you may contact the Secretaría Anticorrupción y Buen Gobierno, the authority now responsible for personal data protection.']]),
IN=('People in India (Digital Personal Data Protection Act)', [
 'If you are in India, the Digital Personal Data Protection Act, 2023 and the Digital Personal Data Protection Rules, 2025 apply as they come into force.',
 ['MarketReadyIQ acts as a Data Fiduciary. We process the personal data listed in this policy, only for the purposes listed, on the basis of the consent you give through the tick box on the form or for legitimate uses permitted by the Act.',
  'You can withdraw consent as easily as you gave it, by emailing us; we will then stop processing unless the law allows us to continue.',
  '<b>Your rights:</b> to obtain a summary of your data and of who we shared it with, to correct, complete, update or erase it, to have your grievance redressed, and to nominate another person to act for you.',
  '<b>Grievance contact:</b> <a href="mailto:{EMAIL}">{EMAIL}</a>. If you are not satisfied with our response, you may complain to the Data Protection Board of India.',
  'This notice is available in English and, on request, in any language listed in the Eighth Schedule to the Constitution of India.']]),
TR=('People in Türkiye (KVKK disclosure notice)', [
 'If you are in Türkiye, this section is our disclosure notice under Article 10 of Personal Data Protection Law No. 6698 (KVKK).',
 ['<b>Data controller:</b> {ENTITY}, {ADDRESS}.',
  '<b>Purposes and legal grounds:</b> answering your request and preparing and performing a contract (Article 5(2)(c)), meeting legal obligations (Article 5(2)(ç)) and our legitimate interest in securing our systems (Article 5(2)(f)).',
  '<b>Method of collection:</b> electronically, through the website form, email, chat and video calls.',
  '<b>Transfer abroad:</b> your data is transferred to MarketReadyIQ and its service providers in the United States. We do this on the basis of your explicit consent given through the tick box on the form (Article 9), or under standard contracts where these apply.',
  '<b>Your rights under Article 11:</b> to learn whether your data is processed and request information, to learn the purpose and whether it is used for that purpose, to know the third parties in Türkiye or abroad to whom it is transferred, to request correction, deletion or destruction and notification of these to third parties, to object to a result against you arising from automated analysis, and to claim compensation for damage from unlawful processing.',
  'Send requests in writing or by email to <a href="mailto:{EMAIL}">{EMAIL}</a>. We respond free of charge within 30 days. You may complain to the Personal Data Protection Board (KVK Kurulu).']]),
TH=('People in Thailand (Personal Data Protection Act)', [
 'If you are in Thailand, the Personal Data Protection Act B.E. 2562 (2019) (PDPA) applies.',
 ['<b>Legal bases:</b> performing a contract or taking steps at your request before one, our legitimate interests, legal obligations, and your consent for sending your data abroad.',
  '<b>Transfer abroad:</b> your data is sent to the United States, which may not have data-protection standards equal to Thailand\'s. We send it with your consent, given through the tick box on the form after reading this notice, or under another basis permitted by the PDPA.',
  '<b>Your rights:</b> to access and obtain a copy, to data portability, to object, to erasure, to restriction, to rectification and to withdraw consent.',
  'You may complain to the Office of the Personal Data Protection Committee (PDPC).']]),
US=('People in the United States', [
 'If you live in a US state with a consumer privacy law that applies to us, you can use the rights it gives you in the same way. We do not sell or share personal data for targeted advertising.']),
)
REGION_ORDER = ['CN', 'TW', 'VN', 'MX', 'IN', 'TR', 'TH', 'US']
MY_REGIONS = REGION_ORDER

COOKIES = dict(
title='Cookie Notice | MarketReadyIQ',
desc='MarketReadyIQ.com uses no advertising or tracking cookies. What the site stores in your browser and why.',
h1='Cookie Notice',
intro='Cookies and similar technologies are small pieces of data a website stores in your browser. This notice explains the very few that MarketReadyIQ.com uses.',
sections=[
('What we use', [
 ['<b>Language choice:</b> if you pick a language on the language chooser at MarketReadyIQ.com, your browser stores that choice (in local storage, under the name mriq-lang) so the site opens in that language next time. It stays on your device and is not sent to us.',
  '<b>Security:</b> our hosting provider, Vercel, may set a strictly necessary cookie if it needs to check that a visit is not an automated attack.'],
 'Both are strictly necessary to provide what you asked for, so they do not need consent.']),
('What we do not use', [
 'We do not use advertising cookies, cross-site tracking, social-media pixels or analytics that identify you. If this changes, we will update this notice and ask for your consent first where the law requires it.']),
('How to control them', [
 'You can delete stored data and block cookies in your browser settings. The site will still work; it will just not remember your language choice.']),
('Contact', [
 'Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>. See also our <a href="/{P}/privacy/">Privacy Policy</a>.']),
])
