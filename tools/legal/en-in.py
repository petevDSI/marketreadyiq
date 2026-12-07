# Legal pages, English (India): the English text with Indian date style and the India (DPDP Act) section.
import os, importlib.util
_s = importlib.util.spec_from_file_location('legal_en_base', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'en.py'))
_e = importlib.util.module_from_spec(_s); _s.loader.exec_module(_e)
LANGNAME = 'English (India)'
UPDATED = 'Last updated: 7 December 2026'
ON_PAGE, OTHER = _e.ON_PAGE, _e.OTHER
TERMS, PRIVACY, COOKIES = _e.TERMS, _e.PRIVACY, _e.COOKIES
REGIONS_H, REGIONS = _e.REGIONS_H, _e.REGIONS
MY_REGIONS = ['IN']
