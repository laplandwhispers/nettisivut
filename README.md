# nettisivut

Verkkosivustot, yksi kansio per sivusto.

## laplandwhispers.com/

Staattinen sivusto (HTML, CSS, vähän JavaScriptiä). Julkaisu: Cloudflare Pages, juurikansio `laplandwhispers.com`, ei käännösvaihetta.

- `index.html`, `inari/`, `privacy/`, `404.html`: sivut
- `fi/`, `ja/`, `zh/`, `ko/`, `ar/`: kieliversiot, jotka `tools/build_i18n.py` luo. Älä muokkaa niitä käsin: muuta englanninkielistä sivua tai `tools/translations.py`-tiedostoa ja aja `python3 tools/build_i18n.py`
- `css/lang.css`: kielivalikko ja kielikohtainen typografia
- `assets/`: kuvat (WebP) ja filmi; `fonts/`: Newsreader ja Albert Sans (OFL)
- `js/site.js`: filmi, mukana kulkeva painike, lomakkeet
- `functions/api/enquiry.js`: lomakkeen vastaanotto (Pages Function; KV-sidos `ENQUIRIES`, valinnainen sähköpostisidos `EMAIL`)
- `_headers`, `_redirects`: välimuisti, esikatselun piilotus hakukoneilta, ohjaukset vanhoista osoitteista

Muut `tools/`-kansion skriptit tuottivat alkuperäiset englanninkieliset sivut. Ne lukevat kuvat työkoneen kansioista, joten sivuja ei rakenneta tästä reposta sellaisenaan.
